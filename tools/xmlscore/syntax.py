"""Syntactic accuracy: how well the output follows the notation's own rules.

Two parts, each a share of checks passed; the score is their mean (UML has no schema part). When no check applies
(a UML model none of whose elements a rule covers) the score is None: not applicable, left out of averages.
- schema: the output against the official XSD (BPMN 2.0.2: BPMN20.xsd + BPMNDI.xsd from the OMG; ArchiMate: the Open
  Group exchange-format XSDs 3.1 + Dublin Core). One check per XML element: it fails when the validator reports an
  error on that element's line. The OMG publishes no XSD for UML models (only UML.xmi), so UML has no schema part.
- rules: rules quoted from the specifications, checked on every element they apply to
  (bpmn.RULES, archimate.SOURCE, uml.rules: OCL constraints and lower bounds read from UML.xmi).
"""
import statistics

from lxml import etree

from . import archimate, bpmn, uml
from .common import elements, parse, schema

MODULES = {"bpmn": bpmn, "archimate": archimate, "uml": uml}


def read(language, path):
    if language == "bpmn":
        return bpmn.read(path)
    if language == "archimate":
        return archimate.read(path)
    return uml.read_xmi(path)


def syntactic_accuracy(language, path, graph=None):
    res = {"score": 0.0, "schema": None, "rules": None, "schema_errors": [], "rules_summary": {}, "failed": []}
    try:
        tree = parse(path)
    except (etree.XMLSyntaxError, OSError) as e:
        res["parse_error"] = str(e)[:300]
        return res
    parts = []
    s = schema(language)
    if s is not None:
        s.validate(tree)
        errs = list(s.error_log)
        bad_lines = {e.line for e in errs}
        els = list(elements(tree.getroot()))
        bad = sum(1 for e in els if e.sourceline in bad_lines)
        res["schema"] = 1 - bad / len(els) if els else 0.0
        res["schema_errors"] = [f"line {e.line}: {e.message}" for e in errs[:50]]
        res["schema_error_count"] = len(errs)
        parts.append(res["schema"])
    try:
        g = graph if graph is not None else read(language, path)
        checks = MODULES[language].rules(g)
    except Exception as e:  # noqa: BLE001 - a reader failure is a finding, not a crash
        res["rules_error"] = f"{type(e).__name__}: {e}"[:300]
        checks = []
    if checks:
        res["rules"] = sum(c["ok"] for c in checks) / len(checks)
        parts.append(res["rules"])
        summ = {}
        for c in checks:
            d = summ.setdefault(c["rule"], {"source": c["source"], "passed": 0, "failed": 0})
            d["passed" if c["ok"] else "failed"] += 1
        res["rules_summary"] = summ
        res["failed"] = [{k: c[k] for k in ("rule", "element", "detail")} for c in checks if not c["ok"]][:200]
    res["score"] = statistics.mean(parts) if parts else None  # nothing to check (e.g. UML without applicable rules)
    return res
