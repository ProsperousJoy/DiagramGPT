#!/usr/bin/env python3
"""Convert one document of the PET dataset (Bellan et al. 2022) into a BPMN answer key.

Usage:
  python3 data/sources/pet/convert_pet.py --parquet <test.parquet> --doc doc-1.1 \
      --task-id pet-bpmn-01 --out-dir data/tasks/pet-bpmn-01 --license "MIT" [--print]

Writes into --out-dir: key.json, task.json (difficulty computed from node count) and
prompt.en.md ("Create a BPMN process diagram of the following process description." + text).
The text is rebuilt from the space-tokenised words (punctuation re-attached), so it may
differ from the original document in spacing and quoting only.

Mapping (PET entity/relation -> BPMN key):
  Activity                  -> task; label = activity words + words of its "uses" Activity Data
  XOR Gateway / AND Gateway -> exclusiveGateway / parallelGateway (label = gateway words);
                               gateways linked by "same gateway" are merged into one node
  flow                      -> sequenceFlow; a "Condition Specification" that sits between a
                               gateway and its target becomes the edge label (flow is kept)
  actor performer           -> lane of the performing actor (only if 2+ distinct performers,
                               then diagram_type bpmn_advanced with one pool "Process")
  actor recipient, further specification, Activity Data, Actor, Condition Specification
                            -> not nodes (used only as text above)
  start/end                 -> one startEvent before every node without incoming flow and one
                               endEvent after every node without outgoing flow
"""
import argparse
import json
import re
import sys
from pathlib import Path

NO_SPACE_BEFORE = re.compile(r"^[.,;:!?)%]$")
NO_SPACE_AFTER = {"("}
ARTICLES = {"the", "a", "an"}


# ---------------------------------------------------------------- reading PET
def load_doc(parquet, name):
    import pyarrow.parquet as pq  # local import: only needed for conversion
    for row in pq.read_table(parquet).to_pylist():
        if row["document name"] == name:
            return row
    raise SystemExit(f"document {name} not found in {parquet}")


def spans(doc):
    """BIO tags -> list of entity spans (dicts with type, start, end token index, text)."""
    toks, tags, sent = doc["tokens"], doc["ner_tags"], doc["sentence-IDs"]
    out, cur = [], None
    for i, tag in enumerate(tags):
        if tag == "O":
            if cur:
                out.append(cur)
            cur = None
            continue
        bio, typ = tag.split("-", 1)
        if bio == "B" or cur is None or cur["type"] != typ or cur["sent"] != sent[i]:
            if cur:
                out.append(cur)
            cur = {"type": typ, "start": i, "end": i, "sent": sent[i]}
        else:
            cur["end"] = i
    if cur:
        out.append(cur)
    for s in out:
        s["text"] = detok(toks[s["start"]:s["end"] + 1])
    return out


def detok(words):
    out = ""
    for i, w in enumerate(words):
        if i and not NO_SPACE_BEFORE.match(w) and words[i - 1] not in NO_SPACE_AFTER:
            out += " "
        out += w
    return out


def token_index(doc):
    return {(s, w): i for i, (s, w) in enumerate(zip(doc["sentence-IDs"], doc["tokens-IDs"]))}


def normalise_actor(text):
    words = text.split()
    if words and words[0].lower() in ARTICLES:
        words = words[1:]
    t = " ".join(words)
    return t[:1].upper() + t[1:]


# ---------------------------------------------------------------- conversion
def convert(doc):
    sp = spans(doc)
    ti = token_index(doc)
    rel = doc["relations"]

    def entity_at(tok_pos):
        for k, s in enumerate(sp):
            if s["start"] <= tok_pos <= s["end"]:
                return k
        return None

    rels = []  # (type, source entity, target entity)
    for sa, wa, rt, sb, wb in zip(rel["source-head-sentence-ID"], rel["source-head-word-ID"],
                                  rel["relation-type"], rel["target-head-sentence-ID"],
                                  rel["target-head-word-ID"]):
        a = entity_at(ti[(sa, wa)])
        b = entity_at(ti[(sb, wb)])
        if a is not None and b is not None:
            rels.append((rt, a, b))

    # union-find for "same gateway"
    parent = list(range(len(sp)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for rt, a, b in rels:
        if rt == "same gateway":
            parent[find(a)] = find(b)

    def is_gateway(k):
        return sp[k]["type"] in ("XOR Gateway", "AND Gateway")

    # process elements in text order; a merged gateway is represented by its first member
    def node_key(k):
        return find(k) if is_gateway(k) else k

    elements = {}
    for k, s in enumerate(sp):
        if s["type"] in ("Activity", "XOR Gateway", "AND Gateway"):
            key = node_key(k)
            elements.setdefault(key, []).append(k)
    order = sorted(elements, key=lambda key: min(sp[m]["start"] for m in elements[key]))

    # performers and activity data
    performer = {}
    for rt, a, b in rels:
        if rt == "actor performer" and sp[a]["type"] == "Activity" and sp[b]["type"] == "Actor":
            performer.setdefault(a, normalise_actor(sp[b]["text"]))
    actors = sorted({v for v in performer.values()})
    advanced = len(actors) >= 2

    node_list = []  # dicts for key nodes
    node_of = {}
    counts = {}
    for key in order:
        first = min(elements[key], key=lambda m: sp[m]["start"])
        s = sp[first]
        if s["type"] == "Activity":
            words = [s["text"]]
            for rt, a, b in rels:
                if rt == "uses" and a == first and sp[b]["type"] == "Activity Data":
                    words.append(sp[b]["text"])
            ntype, label = "task", " ".join(words)
        else:
            ntype = "exclusiveGateway" if s["type"] == "XOR Gateway" else "parallelGateway"
            label = s["text"]
        node = {"id": f"n{len(node_list) + 1}", "type": ntype, "label": label,
                "parent": None, "_members": elements[key], "_first": first}
        if ntype == "task" and advanced and first in performer:
            node["_actor"] = performer[first]
        node_list.append(node)
        for m in elements[key]:
            node_of[m] = node

    # Dedupe: same type and label -> " (2)", " (3)", ...
    seen = {}
    for n in node_list:
        k2 = (n["type"], n["label"])
        if k2 in seen:
            seen[k2] += 1
            n["label"] = f"{n['label']} ({seen[k2]})"
        else:
            seen[k2] = 1

    # flows (with condition pass-through)
    cond_text = {k: sp[k]["text"] for k in range(len(sp)) if sp[k]["type"] == "Condition Specification"}
    flow_out = {}
    for rt, a, b in rels:
        if rt == "flow":
            flow_out.setdefault(a, []).append(b)

    edges = {}  # (src node id, tgt node id) -> label
    for rt, a, b in rels:
        if rt != "flow":
            continue
        if a in cond_text or a not in node_of:
            continue  # condition entities are handled from the gateway side; skip actors etc.
        # Condition / Further Specification targets are pass-through: the flow continues to
        # their successors. The condition text labels the edge only when leaving a gateway.
        targets = [(b, "")]
        if b in cond_text:
            targets = [(c, cond_text[b]) for c in flow_out.get(b, [])]
        elif sp[b]["type"] == "Further Specification":
            targets = [(c, "") for c in flow_out.get(b, [])]
        for t, lab in targets:
            if t not in node_of:
                continue
            label = lab if is_gateway(a) else ""
            src_node, tgt_node = node_of[a], node_of[t]
            if src_node is tgt_node:
                continue
            k2 = (src_node["id"], tgt_node["id"])
            if k2 not in edges or (label and not edges[k2]):
                edges[k2] = label

    # remove gateways that neither split nor join (one incoming, one outgoing flow):
    # splice the flow through them
    gateway_types = ("exclusiveGateway", "parallelGateway")
    changed = True
    while changed:
        changed = False
        for g in node_list:
            if g["type"] not in gateway_types:
                continue
            ins = [k for k in edges if k[1] == g["id"]]
            outs = [k for k in edges if k[0] == g["id"]]
            if len(ins) == 1 and len(outs) == 1:
                (a, _), (_, b) = ins[0], outs[0]
                lab = edges.pop(ins[0]) or edges.pop(outs[0])
                edges.pop(outs[0], None)
                if a != b and (a, b) not in edges:
                    edges[(a, b)] = lab
                elif a != b and not edges[(a, b)] and lab:
                    edges[(a, b)] = lab
                node_list.remove(g)
                changed = True
                break

    edge_list = []
    for (s_id, t_id), lab in sorted(edges.items(), key=lambda kv: (int(kv[0][0][1:]), int(kv[0][1][1:]))):
        edge_list.append({"id": "", "type": "sequenceFlow", "source": s_id, "target": t_id,
                          "label": lab, "order": None})

    # lanes for advanced: one pool, one lane per performer
    nodes_out = []
    lane_ids = {}
    if advanced:
        pool_id = "n0"
        nodes_out.append({"id": pool_id, "type": "pool", "label": "Process", "parent": None})
        for i, actor in enumerate(actors, 1):
            lid = f"lane{i}"
            lane_ids[actor] = lid
            nodes_out.append({"id": lid, "type": "lane", "label": actor, "parent": pool_id})
    for n in node_list:
        if "_actor" in n:
            n["parent"] = lane_ids[n["_actor"]]
    if advanced:
        # every flow node must sit in a lane (no flow may cross pools): gateways, tasks without
        # performer, start and end events take the lane of a flow neighbour (predecessor first)
        lane_of = {n["id"]: n["parent"] for n in node_list if n["parent"]}
        for _ in range(len(node_list) + 1):
            for n in node_list:
                if n["id"] in lane_of:
                    continue
                preds = [s for (s, t) in edges if t == n["id"] and s in lane_of]
                succs = [t for (s, t) in edges if s == n["id"] and t in lane_of]
                if preds:
                    lane_of[n["id"]] = lane_of[preds[0]]
                elif succs:
                    lane_of[n["id"]] = lane_of[succs[0]]
        first_lane = next(iter(lane_ids.values()))
        for n in node_list:
            n["parent"] = lane_of.get(n["id"], first_lane)
    body = [{k: v for k, v in n.items() if not k.startswith("_")} for n in node_list]
    nodes_out.extend(body)
    lane_by_body = {n["id"]: n["parent"] for n in body}

    # start/end events
    has_in = {e["target"] for e in edge_list}
    has_out = {e["source"] for e in edge_list}
    start_id, end_id = "start", "end"
    start_lane = None
    end_lane = None
    for n in node_list:
        if n["id"] not in has_in:
            edge_list.append({"id": "", "type": "sequenceFlow", "source": start_id, "target": n["id"],
                              "label": "", "order": None})
            start_lane = start_lane or lane_by_body[n["id"]]
    for n in node_list:
        if n["id"] not in has_out:
            edge_list.append({"id": "", "type": "sequenceFlow", "source": n["id"], "target": end_id,
                              "label": "", "order": None})
            end_lane = end_lane or lane_by_body[n["id"]]
    start_node = {"id": start_id, "type": "startEvent", "label": "", "parent": start_lane}
    end_node = {"id": end_id, "type": "endEvent", "label": "", "parent": end_lane}
    nodes_out = [start_node] + nodes_out + [end_node]

    # rename ids to n1.. and e1..
    rename = {}
    for i, n in enumerate(nodes_out, 1):
        rename[n["id"]] = f"n{i}"
        n["id"] = f"n{i}"
    for n in nodes_out:
        if n["parent"] is not None:
            n["parent"] = rename[n["parent"]]
    for i, e in enumerate(edge_list, 1):
        e["source"] = rename[e["source"]]
        e["target"] = rename[e["target"]]
        e["id"] = f"e{i}"

    dtype = "bpmn_advanced" if advanced else "bpmn_basic"
    key = {"diagram_type": dtype, "nodes": nodes_out, "edges": edge_list}
    return key, dtype


def difficulty(n):
    return "S" if n <= 10 else "M" if n <= 25 else "L"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--parquet", required=True, help="PET test split parquet file")
    ap.add_argument("--doc", required=True, help="document name, e.g. doc-1.1")
    ap.add_argument("--task-id", help="task id, e.g. pet-bpmn-01 (needed with --out-dir)")
    ap.add_argument("--out-dir", help="write key.json, task.json, prompt.en.md here")
    ap.add_argument("--license", default="MIT")
    ap.add_argument("--print", action="store_true", help="print the key to stdout")
    args = ap.parse_args()

    doc = load_doc(args.parquet, args.doc)
    key, dtype = convert(doc)
    text = detok(doc["tokens"])  # full document text, sentence breaks kept as spaces
    n = len(key["nodes"])
    if args.print or not args.out_dir:
        json.dump(key, sys.stdout, indent=1, ensure_ascii=False)
        print()
    if args.out_dir:
        if not args.task_id:
            raise SystemExit("--task-id required with --out-dir")
        out = Path(args.out_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        task = {"id": args.task_id, "diagram_type": dtype, "source": "pet", "case_id": None,
                "difficulty": difficulty(n),
                "origin": f"PET dataset, document {args.doc}, https://huggingface.co/datasets/patriziobellan/PET",
                "license": args.license}
        (out / "task.json").write_text(json.dumps(task, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (out / "prompt.en.md").write_text(
            "Create a BPMN process diagram of the following process description.\n\n" + text + "\n",
            encoding="utf-8")
        print(f"{args.task_id}: {args.doc} {dtype} nodes={n} edges={len(key['edges'])} difficulty={task['difficulty']}")


if __name__ == "__main__":
    main()
