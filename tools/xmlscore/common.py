"""Shared pieces: the graph every reader returns, safe XML parsing, the official XSDs."""
from dataclasses import dataclass, field
from pathlib import Path

from lxml import etree

ROOT = Path(__file__).resolve().parents[2]
XSD = ROOT / "schema" / "xsd"
RULES = ROOT / "schema" / "rules"
XSI = "http://www.w3.org/2001/XMLSchema-instance"


@dataclass
class Graph:
    """What a diagram contains, with the names its XML uses.

    nodes:   id -> {"type": str, "label": str, "bounds": [x, y, w, h] or None}
    edges:   [{"id", "type", "source", "target", "label"}]
    nesting: {(parent_id, child_id)}
    extra:   reader-specific indexes used by the rules (not compared)
    notes:   things the reader could not resolve (reported, never silently dropped)
    """
    language: str
    nodes: dict = field(default_factory=dict)
    edges: list = field(default_factory=list)
    nesting: set = field(default_factory=set)
    extra: dict = field(default_factory=dict)
    notes: list = field(default_factory=list)


def clean(s):
    return " ".join((s or "").split())


def local(el):
    return etree.QName(el).localname


def ns(el):
    return etree.QName(el).namespace


def elements(root):
    """All element nodes (skips comments and processing instructions)."""
    return (e for e in root.iter() if isinstance(e.tag, str))


def parse(path):
    """Parse without network access and without expanding entities."""
    parser = etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True)
    return etree.parse(str(path), parser)


class _LocalXSD(etree.Resolver):
    """Serve the W3C xml.xsd (imported by the ArchiMate and Dublin Core schemas) from schema/xsd, not the network."""

    def resolve(self, url, pubid, context):
        if url.endswith("/xml.xsd") or url == "xml.xsd":
            return self.resolve_filename(str(XSD / "archimate" / "xml.xsd"), context)
        return None


_SCHEMAS = {}


def schema(language):
    """The official XSD for a language (None for UML: the OMG publishes no XSD for UML models, only UML.xmi)."""
    if language in _SCHEMAS:
        return _SCHEMAS[language]
    parser = etree.XMLParser(no_network=False)
    parser.resolvers.add(_LocalXSD())
    if language == "bpmn":
        s = etree.XMLSchema(etree.parse(str(XSD / "bpmn" / "BPMN20.xsd"), parser))
    elif language == "archimate":
        # exchange files declare both the ArchiMate diagram schema and Dublin Core (used inside <metadata>)
        imports = "".join(
            f'<xs:import namespace="{n}" schemaLocation="{(XSD / "archimate" / f).as_uri()}"/>'
            for n, f in (("http://www.opengroup.org/xsd/archimate/3.0/", "archimate3_Diagram.xsd"),
                         ("http://purl.org/dc/elements/1.1/", "dc.xsd")))
        doc = etree.fromstring(f'<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">{imports}</xs:schema>'.encode(),
                               parser, base_url=(XSD / "archimate").as_uri() + "/")
        s = etree.XMLSchema(doc)
    else:
        s = None
    _SCHEMAS[language] = s
    return s


def check(rule, source, element_id, ok, detail=""):
    """One rule check: rule id, where the rule comes from, the element checked, pass/fail."""
    return {"rule": rule, "source": source, "element": element_id, "ok": bool(ok), "detail": detail}
