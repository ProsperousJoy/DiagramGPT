"""Shared code for the 3 control baselines: prompts, the OpenAI-compatible client, run folder I/O."""
import json, re, time, urllib.error, urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VOCAB = yaml.safe_load((ROOT / "schema/vocab.yaml").read_text())

DIRECTION = {
    "bpmn": ["sequenceFlow: from node -> to node", "messageFlow: sender (pool or node) -> receiver (pool or node)",
             "association: artifact/data -> activity",
             "A boundaryEvent's parent is the activity it is attached to; lanes have their pool as parent."],
    "uml_class": ["generalization: subclass -> superclass", "realization: implementing class -> interface",
                  "composition/aggregation: whole -> part", "association/dependency: client -> supplier"],
    "uml_sequence": ["every message: sender lifeline -> receiver lifeline; add dgOrder=N; (1, 2, 3...) to its style"],
    "uml_activity": ["controlFlow/objectFlow: from node -> to node; a guard goes in the edge label",
                     "Nodes inside a partition have the partition as parent."],
    "uml_usecase": ["association: actor -> use case", "include: base use case -> included use case",
                    "extend: extending use case -> base use case", "generalization: child -> parent",
                    "Use cases inside the system boundary have it as parent."],
    "uml_state": ["transition: from state -> to state; label 'trigger [guard] / effect'",
                  "States inside a composite state have it as parent."],
    "uml_component": ["provides/requires: component -> providedInterface/requiredInterface",
                      "assembly: requiring component -> providing component", "dependency/realization: client -> supplier"],
    "archimate": ["Serving: the element that serves -> the element served", "Realization: realizing -> realized",
                  "Assignment: active structure/actor -> behavior/role", "Access: behavior -> passive object",
                  "Composition/Aggregation: whole -> part", "Triggering/Flow/Influence: from -> to",
                  "Specialization: specific -> general"],
}


def direction_rules(dt):
    return DIRECTION["bpmn" if dt.startswith("bpmn") else dt]


def types_text(dt):
    v = VOCAB[dt]
    return f"Node types: {', '.join(v['nodes'])}\nEdge types: {', '.join(v['edges'])}"


def xml_system_prompt(dt):
    seq = "\n- Every message edge also gets dgOrder=N; in its style (1 for the first message, 2, 3, ...)." \
        if dt == "uml_sequence" else ""
    return f"""You draw diagrams as draw.io XML. Reply with one uncompressed draw.io file and nothing else.

Format:
<mxfile><diagram name="Page-1"><mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
... one mxCell per node and per edge ...
</root></mxGraphModel></diagram></mxfile>

- Node: <mxCell id="..." value="LABEL" style="...;dgType=TYPE;" vertex="1" parent="1 or the id of its container"><mxGeometry x=".." y=".." width=".." height=".." as="geometry"/></mxCell>
- Edge: <mxCell id="..." value="LABEL" style="...;dgType=TYPE;" edge="1" parent="1" source="NODE_ID" target="NODE_ID"><mxGeometry relative="1" as="geometry"/></mxCell>
- TYPE must be one of these ({dt}):
{types_text(dt)}{seq}
- Edge direction (source -> target):
""" + "\n".join("  - " + r for r in direction_rules(dt)) + """
- Use every label exactly as written in the request. Escape &, < and " in values.
- Give every node a position and size so boxes do not overlap."""


def json_system_prompt(dt):
    seq = ' Every edge needs "order": 1, 2, 3... in the order the messages happen.' if dt == "uml_sequence" else ""
    return f"""You extract the elements of a diagram as JSON. Reply with JSON only:
{{"nodes": [{{"id": "n1", "type": "TYPE", "label": "LABEL", "parent": null}}],
  "edges": [{{"id": "e1", "type": "TYPE", "source": "n1", "target": "n2", "label": "", "order": null}}]}}

- "parent" is the id of the containing node (lane in pool, element in lane/partition/boundary/composite state) or null.
- TYPE must be one of these ({dt}):
{types_text(dt)}
- Edge direction (source -> target):
""" + "\n".join("  - " + r for r in direction_rules(dt)) + f"""
- Use every label exactly as written in the request.{seq}"""


def json_schema(dt):
    v = VOCAB[dt]
    return {"type": "object", "required": ["nodes", "edges"], "properties": {
        "nodes": {"type": "array", "items": {"type": "object", "required": ["id", "type", "label", "parent"],
                                             "properties": {"id": {"type": "string"},
                                                            "type": {"type": "string", "enum": v["nodes"]},
                                                            "label": {"type": "string"},
                                                            "parent": {"type": ["string", "null"]}}}},
        "edges": {"type": "array", "items": {"type": "object", "required": ["id", "type", "source", "target", "label",
                                                                            "order"],
                                             "properties": {"id": {"type": "string"},
                                                            "type": {"type": "string", "enum": v["edges"]},
                                                            "source": {"type": "string"},
                                                            "target": {"type": "string"},
                                                            "label": {"type": "string"},
                                                            "order": {"type": ["integer", "null"]}}}}}}


def drawio_grammar(dt):
    """GBNF for llama.cpp: forces a well-formed draw.io file with allowed dgTypes (XSD-valid by construction)."""
    v = VOCAB[dt]
    alt = lambda xs: " | ".join(f'"{x}"' for x in xs)  # noqa: E731
    order = '"dgOrder=" [1-9] [0-9]* ";"' if dt == "uml_sequence" else '""'
    return rf'''root ::= "<mxfile><diagram name=\"Page-1\"><mxGraphModel><root>\n<mxCell id=\"0\"/>\n<mxCell id=\"1\" parent=\"0\"/>\n" cells "</root></mxGraphModel></diagram></mxfile>"
cells ::= (cell "\n")+
cell ::= vertex | edge
vertex ::= "<mxCell id=\"" id "\" value=\"" text "\" style=\"" shape "whiteSpace=wrap;html=1;dgType=" ntype ";\" vertex=\"1\" parent=\"" id "\"><mxGeometry x=\"" num "\" y=\"" num "\" width=\"" num "\" height=\"" num "\" as=\"geometry\"/></mxCell>"
edge ::= "<mxCell id=\"" id "\" value=\"" text "\" style=\"html=1;dgType=" etype ";" {order} "\" edge=\"1\" parent=\"1\" source=\"" id "\" target=\"" id "\"><mxGeometry relative=\"1\" as=\"geometry\"/></mxCell>"
shape ::= "" | "ellipse;" | "rhombus;" | "swimlane;" | "rounded=1;" | "shape=umlActor;" | "shape=umlLifeline;"
ntype ::= {alt(v["nodes"])}
etype ::= {alt(v["edges"])}
id ::= [a-zA-Z0-9_]{{1,12}}
text ::= ([^"<>&\n] | "&amp;" | "&quot;"){{0,80}}
num ::= [0-9]{{1,5}}
'''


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
                                     headers={"Content-Type": "application/json",
                                              "Authorization": f"Bearer {self.key}"})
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


def extract_mxfile(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"<mxfile.*?</mxfile>", text, flags=re.S)
    if m:
        return m.group(0)
    i = text.find("<mxfile")
    return text[i:] if i >= 0 else text  # truncated or missing: keep it, the harness scores it as such


def extract_json(text):
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"\{.*\}", text, flags=re.S)
    return json.loads(m.group(0)) if m else json.loads(text)


def task_dirs(split, pattern="*"):
    import fnmatch
    base = ROOT / ("data/tasks" if split == "test" else "data/dev")
    return sorted(p for p in base.iterdir() if p.is_dir() and fnmatch.fnmatch(p.name, pattern))


class RunWriter:
    def __init__(self, run_dir, run_json):
        self.dir = Path(run_dir)
        (self.dir / "out").mkdir(parents=True, exist_ok=True)
        (self.dir / "raw").mkdir(parents=True, exist_ok=True)
        (self.dir / "run.json").write_text(json.dumps(run_json, indent=2))
        self.log = open(self.dir / "log.jsonl", "a")

    def done(self, task_id, lang):
        return (self.dir / "out" / f"{task_id}.{lang}.drawio").exists()

    def write(self, task_id, lang, xml, raw, seconds, calls, finish):
        (self.dir / "out" / f"{task_id}.{lang}.drawio").write_text(xml)
        (self.dir / "raw" / f"{task_id}.{lang}.txt").write_text(raw)
        self.log.write(json.dumps({"task_id": task_id, "lang": lang, "seconds": round(seconds, 2),
                                   "llm_calls": calls, "finish_reason": finish}) + "\n")
        self.log.flush()


def now():
    return time.time()
