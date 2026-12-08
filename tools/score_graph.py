#!/usr/bin/env python3
"""Metric 4: node/edge F1 of an output graph against key.json.

Nodes: matched one-to-one within the same dgType by label similarity
  sim = max(fuzzy ratio, multilingual embedding cosine), against both `label` and `label_id`
  (so an English label in an Indonesian answer still counts). A pair counts when sim >= THRESHOLD (0.7).
  Unlabelled key nodes (gateways, start/end events, forks...) are matched in a second pass by
  how many of their already-matched neighbours agree.
Edges: an output edge matches a key edge when the type is equal and both endpoints are matched
  nodes (association/Association may point either way). One-to-one.

Usage: python3 tools/score_graph.py OUTPUT.drawio data/tasks/<id>/key.json [--lang en|id] [--no-embed] [-v]
Function: score(out_graph: dict, key: dict, lang="en") -> dict
"""
import argparse, json, os, re, sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from rapidfuzz import fuzz
from scipy.optimize import linear_sum_assignment

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drawio_to_graph import to_graph  # noqa: E402

THRESHOLD = 0.7
UNDIRECTED = {"association", "Association"}
EMBED_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
_embedder, _cache, USE_EMBED = None, {}, os.environ.get("DGPT_NO_EMBED") != "1"


def norm(s):
    s = (s or "").lower().replace("_", " ")
    s = re.sub(r"([a-z])([A-Z])", r"\1 \2", s)
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _embed(texts):
    global _embedder
    todo = [t for t in dict.fromkeys(texts) if t not in _cache]
    if todo:
        if _embedder is None:
            from fastembed import TextEmbedding
            cache = os.environ.get("DGPT_CACHE", str(Path.home() / ".cache" / "diagramgpt"))
            _embedder = TextEmbedding(EMBED_MODEL, cache_dir=cache)
        for t, v in zip(todo, _embedder.embed(todo)):
            _cache[t] = v / (np.linalg.norm(v) or 1.0)
    return np.array([_cache[t] for t in texts])


def sim_matrix(out_labels, key_label_sets):
    """out_labels: [str]; key_label_sets: [[str, ...]] (label, label_id). Returns |out| x |key| sims."""
    o = [norm(x) for x in out_labels]
    k = [[norm(x) for x in ks if norm(x)] for ks in key_label_sets]
    S = np.zeros((len(o), len(k)))
    for i, a in enumerate(o):
        for j, ks in enumerate(k):
            S[i, j] = max([fuzz.ratio(a, b) / 100 for b in ks] + [0])
    rows = [i for i, a in enumerate(o) if a and (not k or S[i].max() < 0.95)]  # embed only unclear rows
    if USE_EMBED and rows and k:
        flat = sorted({b for ks in k for b in ks})
        if flat:
            E_o, E_k = _embed([o[i] for i in rows]), _embed(flat)
            idx = {b: n for n, b in enumerate(flat)}
            C = np.zeros((len(o), len(flat)))
            C[rows] = E_o @ E_k.T
            for i in rows:
                for j, ks in enumerate(k):
                    if ks:
                        S[i, j] = max(S[i, j], max(C[i, idx[b]] for b in ks))
    return S


def _assign(S, thr):
    if S.size == 0:
        return []
    r, c = linear_sum_assignment(-S)
    return [(i, j) for i, j in zip(r, c) if S[i, j] >= thr]


def match_nodes(out, key):
    """Return dict key_node_id -> out_node_id."""
    by_type_o, by_type_k = defaultdict(list), defaultdict(list)
    for n in out["nodes"]:
        by_type_o[n["type"]].append(n)
    for n in key["nodes"]:
        by_type_k[n["type"]].append(n)
    m = {}
    nb_k, nb_o = defaultdict(set), defaultdict(set)
    for e in key["edges"]:
        nb_k[e["source"]].add(("o", e["target"]))
        nb_k[e["target"]].add(("i", e["source"]))
    for e in out["edges"]:
        nb_o[e["source"]].add(("o", e["target"]))
        nb_o[e["target"]].add(("i", e["source"]))
    # pass 1: labelled key nodes by label similarity; then one refinement where neighbour
    # agreement breaks near-ties (e.g. two tasks with almost the same label)
    sims = {}
    for t, ks in by_type_k.items():
        ks_l = [n for n in ks if norm(n.get("label")) or norm(n.get("label_id"))]
        os_ = by_type_o.get(t, [])
        if not ks_l or not os_:
            continue
        S = sim_matrix([n.get("label") for n in os_], [[n.get("label"), n.get("label_id")] for n in ks_l])
        sims[t] = (S, ks_l, os_)
        for i, j in _assign(S, THRESHOLD):
            m[ks_l[j]["id"]] = os_[i]["id"]
    first = dict(m)
    for t, (S, ks_l, os_) in sims.items():
        B = np.zeros_like(S)
        for i, on in enumerate(os_):
            for j, kn in enumerate(ks_l):
                mapped = {(d, first[x]) for d, x in nb_k[kn["id"]] if x in first}
                B[i, j] = len(mapped & nb_o[on["id"]]) / max(1, len(nb_k[kn["id"]]))
        for kn in ks_l:
            m.pop(kn["id"], None)
        ok = S >= THRESHOLD
        for i, j in _assign(np.where(ok, S + 0.05 * B, 0), THRESHOLD):
            m[ks_l[j]["id"]] = os_[i]["id"]
    # pass 2: unlabelled key nodes, by neighbour agreement
    used = set(m.values())
    for _round in range(3):  # repeat so chains of unlabelled nodes resolve
        for t, ks in by_type_k.items():
            ks_u = [n for n in ks if n["id"] not in m and not (norm(n.get("label")) or norm(n.get("label_id")))]
            os_ = [n for n in by_type_o.get(t, []) if n["id"] not in used]
            if not ks_u or not os_:
                continue
            S = np.zeros((len(os_), len(ks_u)))
            for i, on in enumerate(os_):
                for j, kn in enumerate(ks_u):
                    mapped = {(d, m[x]) for d, x in nb_k[kn["id"]] if x in m}
                    agree = len(mapped & nb_o[on["id"]])
                    S[i, j] = 0.5 + 0.5 * agree / max(1, len(nb_k[kn["id"]])) if (agree or _round == 2) else 0
            for i, j in _assign(S, 0.5):
                m[ks_u[j]["id"]] = os_[i]["id"]
                used.add(os_[i]["id"])
    return m


def match_edges(out, key, nm):
    pool = defaultdict(list)  # (type, src, tgt) in output-id space -> [edge ids]
    for e in out["edges"]:
        pool[(e["type"], e["source"], e["target"])].append(e["id"])
    hits = []
    for e in key["edges"]:
        s, t = nm.get(e["source"]), nm.get(e["target"])
        if s is None or t is None:
            continue
        for k in [(e["type"], s, t)] + ([(e["type"], t, s)] if e["type"] in UNDIRECTED else []):
            if pool.get(k):
                hits.append((e["id"], pool[k].pop()))
                break
    return hits


def _prf(tp, n_out, n_key):
    p = tp / n_out if n_out else 0.0
    r = tp / n_key if n_key else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def score(out, key, lang="en"):
    nm = match_nodes(out, key)
    eh = match_edges(out, key, nm)
    np_, nr, nf = _prf(len(nm), len(out["nodes"]), len(key["nodes"]))
    ep, er, ef = _prf(len(eh), len(out["edges"]), len(key["edges"]))
    return {"node_p": np_, "node_r": nr, "node_f1": nf, "edge_p": ep, "edge_r": er, "edge_f1": ef,
            "n_out_nodes": len(out["nodes"]), "n_key_nodes": len(key["nodes"]),
            "n_out_edges": len(out["edges"]), "n_key_edges": len(key["edges"]),
            "node_map": nm, "edge_map": dict(eh), "missed_nodes": [n["id"] for n in key["nodes"] if n["id"] not in nm]}


def main(argv=None):
    global USE_EMBED
    ap = argparse.ArgumentParser()
    ap.add_argument("output")
    ap.add_argument("key")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--no-embed", action="store_true")
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args(argv)
    USE_EMBED = USE_EMBED and not a.no_embed
    key = json.loads(Path(a.key).read_text())
    r = score(to_graph(a.output, key["diagram_type"]), key, a.lang)
    if not a.v:
        r.pop("node_map")
    print(json.dumps(r, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
