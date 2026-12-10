#!/usr/bin/env python3
"""Validate uncompressed draw.io files (benchmark metrics 1, 2, 3 and the dgType check).

Usage: python3 tools/validate_drawio.py FILE.drawio [...] [--type DIAGRAM_TYPE] [--json]
Harness: validate(path, diagram_type=None) -> dict
"""
import argparse, json, re, sys
from pathlib import Path
from lxml import etree
import yaml

ROOT = Path(__file__).resolve().parents[1]
_XSD = None
PLACEHOLDER = re.compile(
    r"\.\.\.|…|rest\s+(?:is\s+|are\s+)?omitted|remaining\s+\w+\s+omitted|and\s+so\s+on|omitted\s+for\s+brevity",
    re.I)


def _xsd():
    global _XSD
    if _XSD is None:
        _XSD = etree.XMLSchema(etree.parse(str(ROOT / "schema/drawio.xsd")))
    return _XSD


def style_dict(style):
    d = {}
    for part in (style or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            d[k.strip()] = v.strip()
    return d


def cells(diagram):
    """Yield (cell_id, mxCell element, wrapper element or None) in a diagram element."""
    for root in diagram.iter("root"):
        for ch in root:
            if not isinstance(ch.tag, str):
                continue
            if ch.tag == "mxCell":
                yield ch.get("id"), ch, None
            elif ch.tag in ("object", "UserObject"):
                inner = ch.find("mxCell")
                if inner is not None:
                    yield ch.get("id"), inner, ch


def _placeholders(tree, raw):
    hits = []
    for el in tree.iter():
        if el.tag is etree.Comment:
            if PLACEHOLDER.search(el.text or ""):
                hits.append("comment: " + (el.text or "").strip()[:60])
        elif isinstance(el.tag, str):
            for k in ("value", "label"):
                v = el.get(k)
                if v and PLACEHOLDER.search(v):
                    hits.append(f"{k}={v[:60]!r}")
    return hits


def validate(path, diagram_type=None):
    path = Path(path)
    res = {"file": str(path), "parses": False, "parse_error": None, "xsd_valid": False,
           "xsd_errors": [], "compressed": False, "link_integrity": False, "dangling": [],
           "dgtype_ok": False, "dgtype_problems": [], "cutoff": False, "cutoff_reasons": []}
    raw = path.read_bytes()
    text = raw.decode("utf-8", "replace")
    try:
        tree = etree.fromstring(raw, etree.XMLParser(resolve_entities=False, no_network=True))
        tree = tree.getroottree()
        res["parses"] = True
    except etree.XMLSyntaxError as e:
        res["parse_error"] = str(e)
        res["xsd_errors"] = ["not well-formed XML: " + str(e)]
        stripped = text.rstrip()
        if not stripped.endswith("</mxfile>"):
            res["cutoff"] = True
            res["cutoff_reasons"].append("file does not end with </mxfile> and does not parse (truncated)")
        elif re.search(r"unexpected end|premature end|expected '>'|opening and ending tag", str(e), re.I):
            res["cutoff"] = True
            res["cutoff_reasons"].append("unclosed element: " + str(e))
        for m in re.finditer(r'(?:value|label)="([^"]*)"', text):
            if PLACEHOLDER.search(m.group(1)):
                res["cutoff"] = True
                res["cutoff_reasons"].append(f"placeholder text {m.group(1)[:40]!r}")
                break
        return res

    el = tree.getroot()
    # compressed diagram?
    for d in el.iter("diagram"):
        if d.find("mxGraphModel") is None and (d.text or "").strip():
            res["compressed"] = True
    if res["compressed"]:
        res["xsd_errors"] = ["compressed <diagram> (base64 text instead of <mxGraphModel>); "
                             "uncompressed XML is required (File > Properties > uncheck Compressed)"]
    elif not _xsd().validate(tree):
        res["xsd_errors"] = [f"line {e.line}: {e.message}" for e in _xsd().error_log][:5]
    else:
        res["xsd_valid"] = True

    hits = _placeholders(tree, raw)
    if hits:
        res["cutoff"] = True
        res["cutoff_reasons"] += ["placeholder text in " + h for h in hits[:3]]

    # link integrity + dgType, per diagram
    vocab = yaml.safe_load((ROOT / "schema/vocab.yaml").read_text())
    allowed_n = allowed_e = None
    if diagram_type:
        if diagram_type not in vocab:
            raise ValueError(f"unknown diagram_type {diagram_type!r}")
        allowed_n, allowed_e = set(vocab[diagram_type]["nodes"]), set(vocab[diagram_type]["edges"])
    dangling, problems = [], []
    for d in el.iter("diagram"):
        cs = list(cells(d))
        vertex_ids = {i for i, c, _ in cs if c.get("vertex") == "1"}
        for cid, c, _w in cs:
            is_v, is_e = c.get("vertex") == "1", c.get("edge") == "1"
            if is_e:
                for end in ("source", "target"):
                    v = c.get(end)
                    if not v:
                        dangling.append(f"{cid}.{end}=<missing>")
                    elif v not in vertex_ids:
                        dangling.append(f"{cid}.{end}={v}")
            if is_v or is_e:
                t = style_dict(c.get("style")).get("dgType")
                if not t:
                    problems.append(f"{cid}: no dgType in style")
                elif allowed_n is not None and t not in (allowed_e if is_e else allowed_n):
                    problems.append(f"{cid}: dgType={t} not allowed for {'edge' if is_e else 'node'} in {diagram_type}")
    res["dangling"], res["dgtype_problems"] = dangling, problems
    res["link_integrity"] = not dangling
    res["dgtype_ok"] = not problems
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--type", dest="dtype")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    out = [validate(f, a.dtype) for f in a.files]
    if a.json:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        for r in out:
            print(r["file"])
            print(f"  parses={r['parses']} xsd_valid={r['xsd_valid']} link_integrity={r['link_integrity']} "
                  f"dgtype_ok={r['dgtype_ok']} cutoff={r['cutoff']}")
            for k in ("xsd_errors", "dangling", "dgtype_problems", "cutoff_reasons"):
                for m in r[k]:
                    print(f"    {k}: {m}")
    return 0 if all(r["parses"] and r["xsd_valid"] and r["link_integrity"] and r["dgtype_ok"]
                    and not r["cutoff"] for r in out) else 1


if __name__ == "__main__":
    sys.exit(main())
