"""Build the chat messages for the first LLM call (step "Susun prompt LLM").

build_messages(prompt_text, diagram_type, lang, task_id=None, shots=1, mode="json")
    -> list of {"role", "content"}; mode "json" = intermediate graph, "xml" = draw.io directly

Message layout:
  system    : role + output format + allowed types + edge directions + notation rules
  user/asst : `shots` worked examples from data/dev (same diagram type, same language),
              never the task itself (leave-one-out when task_id is a dev task)
  user      : the task prompt, verbatim

Only data/dev is ever read here (benchmark rule: never few-shot on data/tasks).
"""
import json
import re
from pathlib import Path

import inter

ROOT = Path(__file__).resolve().parents[2]
DEV = ROOT / "data" / "dev"

# ----------------------------------------------------------------------------- edge directions (spec section 1)
DIRECTIONS = {
    "bpmn": [
        ("sequenceFlow", "from node", "to node"),
        ("messageFlow", "sender (pool or node)", "receiver (pool or node), in a different pool"),
        ("association", "data object / data store", "activity"),
    ],
    "uml_class": [
        ("generalization", "subclass", "superclass"),
        ("realization", "implementing class", "interface"),
        ("composition / aggregation", "whole (diamond end)", "part"),
        ("association / dependency", "navigable-from / client", "navigable-to / supplier"),
    ],
    "uml_sequence": [("every message", "sender lifeline/actor", "receiver lifeline/actor")],
    "uml_activity": [("controlFlow / objectFlow", "from node", "to node (guard text goes in label)")],
    "uml_usecase": [
        ("association", "actor", "use case"),
        ("include", "base use case", "included use case"),
        ("extend", "extending use case", "base use case"),
        ("generalization", "child", "parent"),
    ],
    "uml_state": [("transition", "from state", "to state (label: trigger [guard] / effect)")],
    "uml_component": [
        ("provides / requires", "component", "providedInterface / requiredInterface"),
        ("assembly", "requiring component", "providing component"),
        ("dependency / realization", "client", "supplier"),
    ],
    "archimate": [
        ("Serving", "the element that serves", "the element served"),
        ("Realization", "realizing element", "realized element"),
        ("Assignment", "active structure / actor", "behavior / role"),
        ("Access", "behavior", "passive object"),
        ("Composition / Aggregation", "whole", "part"),
        ("Triggering / Flow / Influence", "from", "to"),
        ("Specialization", "specific", "general"),
    ],
}

# ----------------------------------------------------------------------------- notation rules per diagram
# Mirrors tools/check_notation.py so the first answer already respects what the validator checks.
RULES = {
    "bpmn": [
        "Every process (and every pool that has content) has at least one start event and one end event.",
        "Every activity has at least one incoming and one outgoing sequenceFlow.",
        "A gateway either splits (2+ outgoing) or joins (2+ incoming). When branches come together again, "
        "add a separate joining gateway of the same kind with an empty label, even if the text only says "
        "the paths 'join' or 'merge'.",
        "Put the branch conditions (e.g. 'yes' / 'no') in the label of the outgoing sequenceFlows of a splitting gateway.",
        "Use the plain types (task, startEvent, endEvent, intermediateEvent) unless the text clearly says the "
        "element sends/receives a message, waits for a timer, is a user/service/script task, etc.",
        "Use pool and lane only when the text describes separate participants (pools) or roles/departments "
        "inside one participant (lanes). A lane's parent is its pool; a flow node's parent is its lane "
        "(or its pool when the pool has no lanes).",
        "sequenceFlow never connects to a pool or lane and never crosses pools; between pools use messageFlow.",
        "A pool whose inside is not described (black box) has no children; messageFlows connect to the pool itself.",
        "A boundaryEvent's parent is the activity it is attached to; it has no incoming sequenceFlow.",
    ],
    "uml_class": [
        "Use abstractClass for classes the text calls abstract, interface for interfaces, enumeration for enums.",
        "realization always points to an interface; generalization connects class to class or interface to interface.",
        "Put the association name (e.g. 'places') in the edge label when the text gives one.",
    ],
    "uml_sequence": [
        "Use actor for human participants and lifeline for systems/objects.",
        "List the edges (messages) in the exact time order they happen; the order of the list IS the message order.",
        "syncMessage = a call that waits, asyncMessage = a call that does not wait, replyMessage = the answer "
        "to an earlier call, createMessage = creates the receiver. The message text goes in the label.",
    ],
    "uml_activity": [
        "Exactly one initialNode. activityFinal ends the whole activity; flowFinal ends only one branch.",
        "A decision has 2+ outgoing flows and EVERY outgoing flow of a decision has a guard label such as '[yes]'.",
        "Branches of a decision come together in a merge node; parallel branches start at a fork "
        "(1 in, 2+ out) and end at a join (2+ in, 1 out). Add these nodes even when unlabelled.",
        "Use partition only when the text assigns actions to swimlanes; an action's parent is then its partition.",
    ],
    "uml_usecase": [
        "Actors are outside the system: an actor's parent is null.",
        "Every use case's parent is the systemBoundary node (named after the system).",
        "association goes from actor to use case; include and extend connect use case to use case.",
    ],
    "uml_state": [
        "Exactly one initialState at top level and one inside each compositeState that has sub-states.",
        "initialState has no incoming transition; finalState has no outgoing transition.",
        "Transition label format: trigger [guard] / effect (leave out parts the text does not give).",
    ],
    "uml_component": [
        "provides goes from a component to a providedInterface; requires goes from a component to a "
        "requiredInterface; assembly goes from the requiring component to the providing component.",
        "Create one interface node per provided/required interface named in the text.",
    ],
    "archimate": [
        "Choose the element type from its layer: Business*, Application*, Technology*; DataObject is the "
        "application-layer data, BusinessObject the business-layer information; Node, Device, SystemSoftware "
        "and Artifact are technology.",
        "Only use relationships allowed by ArchiMate 3.2 between the two element types.",
    ],
}

FORMAT_JSON = """You convert a textual description into a {name} as a graph in JSON.

Output ONLY one JSON object, no explanation, of this form:
{{"nodes": [{{"id": "n1", "type": "...", "label": "...", "parent": null}}, ...],
 "edges": [{{"type": "...", "source": "n1", "target": "n2", "label": ""}}, ...]}}

General rules:
- Create a node for every element the text names, and an edge for every relationship it describes. Do not invent elements the text does not mention (except unlabelled joining/merging nodes required by the notation).
- label: copy the name exactly as written in the text (keep its language, words and capitalisation; drop surrounding quotes). Use "" for unlabelled nodes and edges.
- id: short unique ids (n1, n2, ...). source, target and parent must be ids of nodes in the same answer.
- parent: id of the containing node, or null when the node is not inside another node.
- List all nodes first, then all edges."""

FORMAT_XML = """You draw a {name} described in text as a draw.io file (uncompressed XML).

Output ONLY the XML, no explanation, of this form:
<mxfile>
<diagram id="d1">
<mxGraphModel>
<root>
<mxCell id="0"/>
<mxCell id="1" parent="0"/>
<mxCell id="n1" value="Label" style="rounded=1;dgType={ex_node};" vertex="1" parent="1"><mxGeometry x="40" y="40" width="120" height="50" as="geometry"/></mxCell>
<mxCell id="n2" value="Other label" style="rounded=1;dgType={ex_node};" vertex="1" parent="1"><mxGeometry x="220" y="40" width="120" height="50" as="geometry"/></mxCell>
<mxCell id="e1" value="" style="endArrow=block;dgType={ex_edge};" edge="1" parent="1" source="n1" target="n2"><mxGeometry relative="1" as="geometry"/></mxCell>
</root>
</mxGraphModel>
</diagram>
</mxfile>

General rules:
- Create one vertex cell for every element the text names, and one edge cell for every relationship it describes. Do not invent elements the text does not mention (except unlabelled joining/merging nodes required by the notation).
- Every vertex and every edge MUST have dgType=<type>; in its style, using the allowed types below.
- value: copy the name exactly as written in the text (keep its language, words and capitalisation; drop surrounding quotes). Use value="" for unlabelled cells. Escape & < > " as &amp; &lt; &gt; &quot;.
- Ids are unique (n1, n2, ... for vertices, e1, e2, ... for edges). Every edge has source and target set to vertex ids.
- Containment: a contained element has parent="<id of its container>" and x/y relative to that container; the container must be big enough to hold its children. Top-level cells have parent="1".
- Layout: give every vertex x, y, width, height so that boxes do not overlap and the main flow reads left to right (class diagrams: top to bottom). Leave about 60 px between boxes.
- Write every cell in full. Never abbreviate, never write "..." or comments, never stop before </mxfile>.{seq}"""

SEQ_XML = "\n- Every message edge also has dgOrder=N; in its style (1, 2, 3, ... in time order)."

TYPES = """

Allowed node types: {node_types}
Allowed edge types: {edge_types}

Edge direction (source -> target):
{directions}

Notation rules:
{rules}"""


def family(diagram_type):
    return "bpmn" if diagram_type.startswith("bpmn") else diagram_type


NAMES = {
    "bpmn_basic": "BPMN process diagram", "bpmn_advanced": "BPMN diagram",
    "uml_class": "UML class diagram", "uml_sequence": "UML sequence diagram",
    "uml_activity": "UML activity diagram", "uml_usecase": "UML use case diagram",
    "uml_state": "UML state machine diagram", "uml_component": "UML component diagram",
    "archimate": "ArchiMate view",
}


EXAMPLE_TYPES = {   # real type names for the XML skeleton (a placeholder like TYPE gets copied verbatim)
    "bpmn": ("task", "sequenceFlow"), "uml_class": ("class", "association"),
    "uml_sequence": ("lifeline", "syncMessage"), "uml_activity": ("action", "controlFlow"),
    "uml_usecase": ("useCase", "include"), "uml_state": ("state", "transition"),
    "uml_component": ("component", "dependency"), "archimate": ("BusinessProcess", "Triggering"),
}


def system_prompt(diagram_type, mode="json"):
    v = inter.VOCAB[diagram_type]
    fam = family(diagram_type)
    head = (FORMAT_JSON if mode == "json" else FORMAT_XML).format(
        name=NAMES[diagram_type], seq=SEQ_XML if diagram_type == "uml_sequence" else "",
        ex_node=EXAMPLE_TYPES[fam][0], ex_edge=EXAMPLE_TYPES[fam][1])
    return head + TYPES.format(
        node_types=", ".join(v["nodes"]),
        edge_types=", ".join(v["edges"]),
        directions="\n".join(f"- {t}: {s} -> {d}" for t, s, d in DIRECTIONS[fam]),
        rules="\n".join(f"- {r}" for r in RULES[fam]),
    )


def dump(g):
    """Compact JSON, one node/edge per line: few tokens, still easy for the model to imitate."""
    def obj(d):
        return json.dumps(d, ensure_ascii=False, separators=(", ", ": "))
    nodes = ",\n".join(obj(n) for n in g["nodes"])
    edges = ",\n".join(obj(e) for e in g["edges"])
    return f'{{"nodes": [\n{nodes}\n],\n"edges": [\n{edges}\n]}}'


def dev_examples(diagram_type, lang, exclude=None):
    """Dev tasks usable as examples for this diagram type, smallest first."""
    fam = family(diagram_type)
    out = []
    for d in sorted(p for p in DEV.iterdir() if p.is_dir()):
        if d.name == exclude:
            continue
        task = json.loads((d / "task.json").read_text(encoding="utf-8"))
        if family(task["diagram_type"]) != fam:
            continue
        key = json.loads((d / "key.json").read_text(encoding="utf-8"))
        text = (d / f"prompt.{lang}.md").read_text(encoding="utf-8").strip()
        out.append((len(text) + len(json.dumps(key)), d.name, text, inter.from_key(key, lang)))
    out.sort(key=lambda x: x[:2])
    return [(name, text, g) for _, name, text, g in out]


_POOLS = re.compile(r"collaboration|kolaborasi|\bpools?\b|\blanes?\b|swimlane", re.I)


def pick_examples(prompt_text, diagram_type, lang, exclude=None):
    """Dev examples ordered by fit: for BPMN, examples with pools first when the prompt talks
    about collaboration/pools/lanes (and without pools otherwise); then smallest first."""
    ex = dev_examples(diagram_type, lang, exclude)
    if family(diagram_type) == "bpmn":
        want_pools = bool(_POOLS.search(prompt_text))
        ex.sort(key=lambda e: any(n["type"] == "pool" for n in e[2]["nodes"]) != want_pools)
    return ex


def answer_text(g, diagram_type, mode):
    """The ideal answer for an example graph, in the pipeline's output format."""
    if mode == "json":
        return dump(g)
    from render import compact, render
    return compact(render(g, diagram_type)).strip()


def build_messages(prompt_text, diagram_type, lang, task_id=None, shots=1, mode="json"):
    """mode: "json" (intermediate graph, pipelines P4/P5) or "xml" (draw.io directly, P1-P3)."""
    msgs = [{"role": "system", "content": system_prompt(diagram_type, mode)}]
    for name, text, g in pick_examples(prompt_text, diagram_type, lang, exclude=task_id)[:shots]:
        ex_type = json.loads((DEV / name / "task.json").read_text(encoding="utf-8"))["diagram_type"]
        msgs.append({"role": "user", "content": text})
        msgs.append({"role": "assistant", "content": answer_text(g, ex_type, mode)})
    msgs.append({"role": "user", "content": prompt_text.strip()})
    return msgs


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Print the messages for one dev task.")
    ap.add_argument("task_dir")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--shots", type=int, default=1)
    ap.add_argument("--mode", choices=["json", "xml"], default="json")
    a = ap.parse_args()
    from detect import detect
    d = Path(a.task_dir)
    text = (d / f"prompt.{a.lang}.md").read_text(encoding="utf-8")
    for m in build_messages(text, detect(text), a.lang, d.name, a.shots, a.mode):
        print(f"===== {m['role']}\n{m['content']}\n")
