"""Shared code for the 3 control baselines: per-language output format, type lists, JSON schema, GBNF grammar,
the OpenAI-compatible client and run folder I/O.

Every type name comes from an official file or from the real diagrams, never from a list written by us:
  BPMN       element tag names of the BPMN 2.0.2 XSD (tools/xmlscore/bpmn.py, Semantic.xsd)
  ArchiMate  exchange-format names from Archi's XMLTypeMapper.java (schema/rules/archimate/)
  UML        metaclasses that real Papyrus diagrams draw (schema/rules/uml/drawn_metaclasses.json)
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request
from functools import lru_cache
from pathlib import Path

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from xmlscore import archimate, bpmn, uml  # noqa: E402
from xmlscore.common import XSD  # noqa: E402

EXT = {"bpmn": ".bpmn", "archimate": ".xml", "uml": ".uml"}
NS = {"bpmn": bpmn.MODEL, "bpmndi": bpmn.DI, "dc": bpmn.DC, "di": "http://www.omg.org/spec/DD/20100524/DI",
      "xsi": "http://www.w3.org/2001/XMLSchema-instance", "arch": archimate.NS3,
      "xmi": "http://www.omg.org/spec/XMI/20131001", "uml": "http://www.eclipse.org/uml2/5.0.0/UML"}


@lru_cache(maxsize=None)
def types(language):
    """(element types, relationship types) the format allows."""
    if language == "bpmn":
        return (sorted(bpmn.NODES_WITHOUT_DI | {"dataInput", "dataOutput"}), sorted(bpmn.EDGES))
    if language == "archimate":
        _, mapper = archimate.archi_table()
        rels = sorted(k for k, v in mapper.items() if v.endswith("Relationship"))
        elems = sorted(k for k, v in mapper.items() if not v.endswith("Relationship")) + ["Container", "Label"]
        return (elems, rels)
    shapes, connectors = uml.load_drawn()
    # attributes (Property) and Artifact are compared for tasks whose reference is PlantUML (xmlscore.plantuml.KINDS)
    return (sorted(shapes | {"Property", "Artifact"}), sorted(connectors & uml.EDGE_METACLASSES))


DETAILS = {"bpmn": "events: the tag names of their event definitions (e.g. timerEventDefinition, messageEventDefinition) "
                   "and cancelActivity=false for a non-interrupting boundaryEvent",
           "archimate": "Access: accessType=Read|Write|ReadWrite|Access; Association: isDirected=true",
           "uml": "Pseudostate: kind=initial|choice|junction|fork|join|deepHistory|shallowHistory|entryPoint|exitPoint|"
                  "terminate; Message: messageSort=synchCall|asynchCall|asynchSignal|reply|createMessage|deleteMessage; "
                  "Association: aggregation=composite|shared"}

FORMAT = {
    "bpmn": f"""Reply with one BPMN 2.0 XML file (OMG BPMN 2.0.2) and nothing else:
<?xml version="1.0" encoding="UTF-8"?>
<bpmn:definitions xmlns:bpmn="{NS['bpmn']}" xmlns:bpmndi="{NS['bpmndi']}" xmlns:dc="{NS['dc']}" xmlns:di="{NS['di']}" id="Definitions_1" targetNamespace="http://example.org/bpmn">
  (bpmn:collaboration with bpmn:participant processRef=... and bpmn:messageFlow, if there are pools)
  <bpmn:process id="Process_1"> (bpmn:laneSet, then flow nodes and bpmn:sequenceFlow sourceRef=... targetRef=..., then artifacts) </bpmn:process>
  <bpmndi:BPMNDiagram id="Diagram_1"><bpmndi:BPMNPlane id="Plane_1" bpmnElement="Process_1 or the collaboration">
    one <bpmndi:BPMNShape bpmnElement="..."><dc:Bounds x=".." y=".." width=".." height=".."/></bpmndi:BPMNShape> per element,
    one <bpmndi:BPMNEdge bpmnElement="..."><di:waypoint x=".." y=".."/><di:waypoint x=".." y=".."/></bpmndi:BPMNEdge> per flow
  </bpmndi:BPMNPlane></bpmndi:BPMNDiagram>
</bpmn:definitions>""",
    "archimate": f"""Reply with one ArchiMate Model Exchange File (The Open Group, format 3.1) and nothing else:
<?xml version="1.0" encoding="UTF-8"?>
<model xmlns="{NS['arch']}" xmlns:xsi="{NS['xsi']}" identifier="id-model">
  <name xml:lang="en">...</name>
  <elements><element identifier="id-..." xsi:type="BusinessActor"><name xml:lang="en">...</name></element> ...</elements>
  <relationships><relationship identifier="id-..." source="id-..." target="id-..." xsi:type="Serving"/> ...</relationships>
  <views><diagrams><view identifier="id-view" xsi:type="Diagram"><name xml:lang="en">...</name>
    <node identifier="id-n.." elementRef="id-..." xsi:type="Element" x=".." y=".." w=".." h=".."> (nested nodes) </node>
    <connection identifier="id-c.." relationshipRef="id-..." xsi:type="Relationship" source="id-n.." target="id-n.."/>
  </view></diagrams></views>
</model>
Identifiers must start with a letter.""",
    "uml": f"""Reply with one UML 2.5 model in XMI (Eclipse UML2 .uml) and nothing else:
<?xml version="1.0" encoding="UTF-8"?>
<uml:Model xmi:version="20131001" xmlns:xmi="{NS['xmi']}" xmlns:uml="{NS['uml']}" xmi:id="model" name="...">
  <packagedElement xmi:type="uml:Class" xmi:id="..." name="..."> <ownedAttribute xmi:type="uml:Property" xmi:id="..." name="..."/> </packagedElement>
  ... each element is written inside its owner under the UML property that owns it (packagedElement, ownedAttribute,
  ownedOperation, region, subvertex, transition, node, edge, lifeline, message, fragment, include, extend,
  generalization ...), with references as attributes holding xmi:ids (general, source, target, client, supplier,
  memberEnd, type, covered, sendEvent, receiveEvent, addition, extendedCase).
</uml:Model>""",
}


def type_lines(language):
    e, r = types(language)
    return f"Element types: {', '.join(e)}\nRelationship types: {', '.join(r)}\nType details: {DETAILS[language]}"


def xml_system_prompt(language):
    return f"""You draw diagrams in their standard XML format.
{FORMAT[language]}
- Use only these type names:
{type_lines(language)}
- Use every label exactly as written in the request. Escape &, < and " in attribute values.
- Give every element a position and size so boxes do not overlap."""


def json_system_prompt(language):
    return f"""You list the content of a diagram as JSON. Reply with JSON only:
{{"elements": [{{"id": "e1", "type": "TYPE", "details": [], "label": "LABEL", "parent": null}}],
  "relationships": [{{"id": "r1", "type": "TYPE", "details": [], "source": "e1", "target": "e2", "label": ""}}]}}
- "parent" is the id of the element this one is drawn inside (lane, pool, sub-process, container, owner), or null.
- Use only these type names:
{type_lines(language)}
- Use every label exactly as written in the request."""


def json_schema(language):
    e, r = types(language)
    item = lambda extra, enum: {"type": "object", "required": ["id", "type", "details", "label", *extra],  # noqa: E731
                                "properties": {"id": {"type": "string"}, "type": {"type": "string", "enum": enum},
                                               "details": {"type": "array", "items": {"type": "string"}},
                                               "label": {"type": "string"},
                                               **{k: {"type": ["string", "null"]} for k in extra}}}
    return {"type": "object", "required": ["elements", "relationships"],
            "properties": {"elements": {"type": "array", "items": item(["parent"], e)},
                           "relationships": {"type": "array", "items": item(["source", "target"], r)}}}


# ---------------------------------------------------------------- grammar
def _xsd_names(*files):
    names = set()
    for f in files:
        for el in etree.parse(str(f)).getroot().iter("{http://www.w3.org/2001/XMLSchema}element"):
            if el.get("name"):
                names.add(el.get("name"))
    return names


@lru_cache(maxsize=None)
def tag_names(language):
    """The element names the format can contain, read from its official schema or metamodel."""
    if language == "bpmn":
        d = XSD / "bpmn"
        return sorted({f"bpmn:{n}" for n in _xsd_names(d / "Semantic.xsd")} - {"bpmn:definitions"}
                      | {f"bpmndi:{n}" for n in _xsd_names(d / "BPMNDI.xsd")}
                      | {f"dc:{n}" for n in _xsd_names(d / "DC.xsd")} | {f"di:{n}" for n in _xsd_names(d / "DI.xsd")})
    if language == "archimate":
        d = XSD / "archimate"
        return sorted(_xsd_names(d / "archimate3_Model.xsd", d / "archimate3_View.xsd", d / "archimate3_Diagram.xsd")
                      - {"model"})
    names = set()  # UML XMI: child elements are named after the owning property of the UML metamodel
    for a in etree.parse(str(uml.UML_XMI)).getroot().iter("ownedAttribute"):
        if a.get("name") and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", a.get("name")):
            names.add(a.get("name"))
    return sorted(names)


ROOT_OPEN = {
    "bpmn": (f'<bpmn:definitions xmlns:bpmn="{NS["bpmn"]}" xmlns:bpmndi="{NS["bpmndi"]}" xmlns:dc="{NS["dc"]}" '
             f'xmlns:di="{NS["di"]}" id="Definitions_1" targetNamespace="http://example.org/bpmn">', "</bpmn:definitions>"),
    "archimate": (f'<model xmlns="{NS["arch"]}" xmlns:xsi="{NS["xsi"]}" identifier="id-model">', "</model>"),
    "uml": (f'<uml:Model xmi:version="20131001" xmlns:xmi="{NS["xmi"]}" xmlns:uml="{NS["uml"]}" xmi:id="model" '
            f'name="model">', "</uml:Model>"),
}


def _lit(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def grammar(language):
    """GBNF for llama.cpp: well-formed XML whose element names are the format's own (from its schema/metamodel)."""
    names = tag_names(language)
    opn, close = ROOT_OPEN[language]
    declaration = '<?xml version="1.0" encoding="UTF-8"?>\n'
    rules = [f"root ::= {_lit(declaration)} {_lit(opn)} content {_lit(close)}",
             "content ::= (ws (elem | text))* ws",
             "elem ::= " + " | ".join(f"e{i}" for i in range(len(names))),
             'attrs ::= (" " aname "=\\"" aval "\\"")*',
             "aname ::= [a-zA-Z_] [a-zA-Z0-9_:.-]*",
             'aval ::= ([^"<&] | "&amp;" | "&lt;" | "&quot;")*',
             'text ::= ([^<&\\n] | "&amp;" | "&lt;" | "&gt;")+',
             "ws ::= [ \\t\\n]*"]
    for i, n in enumerate(names):
        rules.append(f'e{i} ::= "<{n}" attrs ws ("/>" | ">" content "</{n}>")')
    return "\n".join(rules) + "\n"


# ---------------------------------------------------------------- client and I/O
class Rejected(RuntimeError):
    """The server refused a request option (e.g. this form of response_format) without generating."""


class Client:
    """Minimal OpenAI-compatible chat client (llama.cpp server, Ollama /v1, LM Studio, vLLM...)."""

    def __init__(self, endpoint, model, api_key="none", timeout=1800):
        self.url = endpoint.rstrip("/") + "/chat/completions"
        self.model, self.key, self.timeout = model, api_key, timeout

    def chat(self, system, user, temperature=0.0, seed=0, max_tokens=8192, **extra):
        body = {"model": self.model, "temperature": temperature, "seed": seed, "max_tokens": max_tokens,
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}], **extra}
        req = urllib.request.Request(self.url, data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.key}"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                d = json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read()[:400].decode("utf-8", "replace")
            if e.code in (400, 422, 500) and ("response_format" in msg or "json_schema" in msg or "schema" in msg):
                raise Rejected(msg) from e
            raise RuntimeError(f"HTTP {e.code}: {msg}") from e
        ch = d["choices"][0]
        return ch["message"].get("content") or "", ch.get("finish_reason"), d.get("usage", {})


ROOT_TAG = {"bpmn": "definitions", "archimate": "model", "uml": "Model"}


def extract_xml(text, language):
    """The XML document in a reply (from <?xml or the root tag to the root's end tag); a truncated reply is kept as it
    is so the scorer sees the cutoff."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    tag = ROOT_TAG[language]
    m = re.search(rf"(<\?xml[^>]*>\s*)?<([A-Za-z_][\w.-]*:)?{tag}\b.*?</([A-Za-z_][\w.-]*:)?{tag}>", text, flags=re.S)
    if m:
        return m.group(0)
    i = text.find("<?xml")
    if i < 0:
        m = re.search(rf"<([A-Za-z_][\w.-]*:)?{tag}\b", text)
        i = m.start() if m else -1
    return text[i:] if i >= 0 else text


def extract_json(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"\{.*\}", text, flags=re.S)
    return json.loads(m.group(0)) if m else json.loads(text)


class RunWriter:
    def __init__(self, run_dir, run_json):
        self.dir = Path(run_dir)
        (self.dir / "out").mkdir(parents=True, exist_ok=True)
        (self.dir / "raw").mkdir(parents=True, exist_ok=True)
        (self.dir / "run.json").write_text(json.dumps(run_json, indent=2))
        self.log = open(self.dir / "log.jsonl", "a")

    def path(self, task, lang):
        return self.dir / "out" / f"{task['id']}.{lang}{EXT[task['language']]}"

    def done(self, task, lang):
        return self.path(task, lang).exists()

    def write(self, task, lang, xml, raw, seconds, calls, finish):
        self.path(task, lang).write_text(xml)
        (self.dir / "raw" / f"{task['id']}.{lang}.txt").write_text(raw)
        self.log.write(json.dumps({"task_id": task["id"], "lang": lang, "seconds": round(seconds, 2),
                                   "llm_calls": calls, "finish_reason": finish}) + "\n")
        self.log.flush()


def now():
    return time.time()
