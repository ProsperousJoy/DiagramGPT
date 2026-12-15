"""Compare a model output's graph with the reference diagram's graph (both read from XML by the readers).

Pairing elements (the one rule that is ours, since a model cannot know the reference's ids):
- Only elements of the same type are paired (type = the standard's name as the readers return it).
- Labels are compared with sim = max(fuzzy ratio, multilingual embedding cosine) after lowercasing and splitting
  camelCase/underscores; a pair counts when sim >= THRESHOLD (0.7). Embedding model:
  sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (via fastembed), so an Indonesian label can still pair
  with an English one.
- One-to-one assignment (Hungarian method); near-ties are broken by how many already paired neighbours agree
  (neighbours: elements linked by a relationship, and the element's container and contents).
- Unlabelled reference elements (gateways, start events, pseudostates...) are paired afterwards by neighbours.
Metrics:
- element P/R/F1: paired elements / output elements, / reference elements.
- relationship P/R/F1: an output relationship pairs with a reference relationship of the same type whose two ends are
  paired elements (undirected types may point either way).
- nesting F1: (parent, child) pairs of the reference reproduced between paired elements. None when neither diagram
  nests anything.
- layout match: share of the reference's pairwise left/right and above/below relations (between elements with
  positions) that the output reproduces for paired elements. Two centres closer than half the smaller box count as
  aligned. None when the reference has fewer than two positioned elements; 0 when the output has no positions.
"""
import os
import re
from collections import defaultdict
from pathlib import Path

import numpy as np
from rapidfuzz import fuzz
from scipy.optimize import linear_sum_assignment

THRESHOLD = 0.7
UNDIRECTED = {"association", "Association", "Extension", "CommunicationPath", "AssociationClass", "Connector", "Line"}
EMBED_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
_embedder, _cache = None, {}
USE_EMBED = os.environ.get("DGPT_NO_EMBED") != "1"


def undirected(t):
    return t.split("|")[0] in UNDIRECTED and "isDirected=true" not in t


def norm(s):
    s = re.sub(r"([a-z])([A-Z])", r"\1 \2", s or "")
    s = s.lower().replace("_", " ")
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


def sim_matrix(out_labels, ref_labels):
    o, r = [norm(x) for x in out_labels], [norm(x) for x in ref_labels]
    S = np.zeros((len(o), len(r)))
    for i, a in enumerate(o):
        for j, b in enumerate(r):
            S[i, j] = fuzz.ratio(a, b) / 100 if a and b else 0.0
    rows = [i for i, a in enumerate(o) if a and (not r or S[i].max() < 0.95)]
    cols = [j for j, b in enumerate(r) if b]
    if USE_EMBED and rows and cols:
        E_o, E_r = _embed([o[i] for i in rows]), _embed([r[j] for j in cols])
        C = E_o @ E_r.T
        for a, i in enumerate(rows):
            for b, j in enumerate(cols):
                S[i, j] = max(S[i, j], float(C[a, b]))
    return S


def _assign(S, thr):
    if S.size == 0:
        return []
    rr, cc = linear_sum_assignment(-S)
    return [(i, j) for i, j in zip(rr, cc) if S[i, j] >= thr]


def _neighbours(g):
    """Neighbours used to break near-ties: elements linked by a relationship, and the element's container and
    contents (so two attributes called "name" pair with the attributes of the right classes)."""
    nb = defaultdict(set)
    for e in g.edges:
        both = undirected(e["type"])
        nb[e["source"]].add(("-" if both else "o", e["target"]))
        nb[e["target"]].add(("-" if both else "i", e["source"]))
    for parent, child in g.nesting:
        nb[child].add(("p", parent))
        nb[parent].add(("c", child))
    return nb


def match_nodes(out, ref, pair_by="type"):
    """{reference node id: output node id}. pair_by="type": only identical types pair; "kind": BPMN flow nodes pair
    within their official supertype (activities, events, gateways; see bpmn.kind), everything else by type."""
    by_o, by_r = defaultdict(list), defaultdict(list)
    for i, n in out.nodes.items():
        by_o[n.get(pair_by, n["type"])].append(i)
    for i, n in ref.nodes.items():
        by_r[n.get(pair_by, n["type"])].append(i)
    nb_o, nb_r = _neighbours(out), _neighbours(ref)
    m, sims = {}, {}
    for t, rs in by_r.items():
        rl = [i for i in rs if norm(ref.nodes[i]["label"])]
        os_ = by_o.get(t, [])
        if not rl or not os_:
            continue
        S = sim_matrix([out.nodes[i]["label"] for i in os_], [ref.nodes[i]["label"] for i in rl])
        sims[t] = (S, rl, os_)
        for i, j in _assign(S, THRESHOLD):
            m[rl[j]] = os_[i]
    first = dict(m)
    for t, (S, rl, os_) in sims.items():  # neighbour agreement breaks near-ties
        B = np.zeros_like(S)
        for i, oi in enumerate(os_):
            for j, ri in enumerate(rl):
                mapped = {(d, first[x]) for d, x in nb_r[ri] if x in first}
                B[i, j] = len(mapped & nb_o[oi]) / max(1, len(nb_r[ri]))
        for ri in rl:
            m.pop(ri, None)
        for i, j in _assign(np.where(S >= THRESHOLD, S + 0.05 * B, 0), THRESHOLD):
            m[rl[j]] = os_[i]
    used = set(m.values())
    for rnd in range(3):  # unlabelled reference nodes, by neighbours; repeated so chains resolve
        for t, rs in by_r.items():
            ru = [i for i in rs if i not in m and not norm(ref.nodes[i]["label"])]
            os_ = [i for i in by_o.get(t, []) if i not in used]
            if not ru or not os_:
                continue
            S = np.zeros((len(os_), len(ru)))
            for i, oi in enumerate(os_):
                for j, ri in enumerate(ru):
                    mapped = {(d, m[x]) for d, x in nb_r[ri] if x in m}
                    agree = len(mapped & nb_o[oi])
                    S[i, j] = 0.5 + 0.5 * agree / max(1, len(nb_r[ri])) if (agree or rnd == 2) else 0
            for i, j in _assign(S, 0.5):
                m[ru[j]] = os_[i]
                used.add(os_[i])
    return m


def _attached(g):
    """edge id -> {(type, role, other end)} of the relationships attached to that relationship."""
    ids = {e["id"] for e in g.edges}
    att = defaultdict(set)
    for e in g.edges:
        if e["source"] in ids:
            att[e["source"]].add((e["type"], "s", e["target"]))
        if e["target"] in ids:
            att[e["target"]].add((e["type"], "t", e["source"]))
    return att


def match_edges(out, ref, nm):
    """A reference relationship pairs with an output relationship of the same type whose ends are the paired ends.
    When several share type and ends (parallel relationships), the one-to-one pairing prefers equal labels and
    agreeing attached relationships. Relationships with an end that is itself a relationship (e.g. an annotation on a
    message flow) are paired in a second round, using the relationships paired in the first as ends."""
    def key(t, s, g):
        return (t, s, g) if not undirected(t) else (t,) + tuple(sorted((str(s), str(g))))
    out_by_key = defaultdict(list)
    for e in out.edges:
        out_by_key[key(e["type"], e["source"], e["target"])].append(e)
    att_o, att_r = _attached(out), _attached(ref)
    hits, ends, used, done = [], dict(nm), set(), set()
    for _round in range(2):
        groups = defaultdict(list)
        for e in ref.edges:
            s, t = ends.get(e["source"]), ends.get(e["target"])
            if e["id"] not in done and s is not None and t is not None:
                groups[key(e["type"], s, t)].append(e)
        for k, rs in groups.items():
            cands = [o for o in out_by_key.get(k, []) if o["id"] not in used]
            if not cands:
                continue
            S = np.ones((len(cands), len(rs)))
            for i, o in enumerate(cands):
                for j, r in enumerate(rs):
                    mapped = {(tp, role, ends.get(x)) for tp, role, x in att_r.get(r["id"], ()) if ends.get(x)}
                    S[i, j] += (norm(o["label"]) == norm(r["label"])) + len(mapped & att_o.get(o["id"], set()))
            for i, j in _assign(S, 1):
                hits.append((rs[j]["id"], cands[i]["id"]))
                used.add(cands[i]["id"])
                done.add(rs[j]["id"])
        ends.update({r: o for r, o in hits})
    return hits


def prf(tp, n_out, n_ref):
    p = tp / n_out if n_out else 0.0
    r = tp / n_ref if n_ref else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


def nesting_f1(out, ref, nm):
    if not ref.nesting and not out.nesting:
        return None, 0
    tp = sum(1 for p, c in ref.nesting if nm.get(p) and nm.get(c) and (nm[p], nm[c]) in out.nesting)
    return prf(tp, len(out.nesting), len(ref.nesting))[2], tp


def _rel(a, b):
    ca, cb = a[0] + a[2] / 2, b[0] + b[2] / 2
    ma, mb = a[1] + a[3] / 2, b[1] + b[3] / 2
    h = 0 if abs(ca - cb) <= min(a[2], b[2]) / 2 else (1 if ca > cb else -1)
    v = 0 if abs(ma - mb) <= min(a[3], b[3]) / 2 else (1 if ma > mb else -1)
    return h, v


def layout_match(out, ref, nm):
    rb = [i for i, n in ref.nodes.items() if n.get("bounds")]
    if len(rb) < 2:
        return None, {}
    total = len(rb) * (len(rb) - 1) // 2
    if not any(n.get("bounds") for n in out.nodes.values()):
        return 0.0, {"pairs": total, "agree": 0, "reason": "output has no positions"}
    paired = [i for i in rb if nm.get(i) and out.nodes[nm[i]].get("bounds")]
    agree = 0
    for a in range(len(paired)):
        for b in range(a + 1, len(paired)):
            x, y = paired[a], paired[b]
            if _rel(ref.nodes[x]["bounds"], ref.nodes[y]["bounds"]) == _rel(out.nodes[nm[x]]["bounds"],
                                                                            out.nodes[nm[y]]["bounds"]):
                agree += 1
    return agree / total, {"pairs": total, "agree": agree, "paired_positioned": len(paired)}


def compare(out, ref, pair_by="type"):
    nm = match_nodes(out, ref, pair_by)
    eh = match_edges(out, ref, nm)
    npr = prf(len(nm), len(out.nodes), len(ref.nodes))
    if ref.edges or out.edges:
        epr = prf(len(eh), len(out.edges), len(ref.edges))
    else:
        epr = (None, None, None)
    nf, ntp = nesting_f1(out, ref, nm)
    lay, lay_d = layout_match(out, ref, nm)
    hit_out_e = {o for _, o in eh}
    hit_ref_e = {r for r, _ in eh}
    return {
        "element_p": npr[0], "element_r": npr[1], "element_f1": npr[2],
        "relation_p": epr[0], "relation_r": epr[1], "relation_f1": epr[2],
        "nesting_f1": nf, "layout_match": lay,
        "type_accuracy": (sum(1 for r, o in nm.items() if ref.nodes[r]["type"] == out.nodes[o]["type"]) / len(nm)
                          if nm else None),
        "n_out_elements": len(out.nodes), "n_ref_elements": len(ref.nodes),
        "n_out_relations": len(out.edges), "n_ref_relations": len(ref.edges),
        "n_out_nesting": len(out.nesting), "n_ref_nesting": len(ref.nesting), "nesting_tp": ntp,
        "layout_detail": lay_d,
        "node_map": nm, "edge_map": dict(eh),
        "missed_elements": [i for i in ref.nodes if i not in nm],
        "extra_elements": [i for i in out.nodes if i not in set(nm.values())],
        "missed_relations": [e["id"] for e in ref.edges if e["id"] not in hit_ref_e],
        "extra_relations": [e["id"] for e in out.edges if e["id"] not in hit_out_e],
    }
