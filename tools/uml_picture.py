"""Pictures for the leaderboard's UML pages, drawn by PlantUML.

- Answer key: the original .puml file, unchanged, rendered by PlantUML (the picture its authors saw).
- Model output: the output's UML model has no picture, so to_plantuml() writes PlantUML text for what the scorer
  read from it (the compared elements and relationships) and PlantUML renders that. Activity diagrams are written in
  PlantUML's DOT mode (Graphviz), because an activity read from XMI is a graph of nodes and flows, which PlantUML's
  activity syntax (a structured script of if/while/fork blocks) cannot state in general.

The pictures are for people looking at the comparison; scoring never uses them.
"""
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path

NODE_KW = {"Class": "class", "Interface": "interface", "Enumeration": "enum", "Actor": "actor", "UseCase": "usecase",
           "Component": "component", "Node": "node", "Device": "node", "Artifact": "artifact", "Package": "package",
           "Subject": "rectangle"}
STEREO = {"Device": " <<device>>"}


def available():
    return shutil.which("plantuml") is not None


def _q(s):
    return " ".join(str(s or "").replace('"', "'").split())


def _base(t):
    return t.split("|", 1)[0]


def to_plantuml(g, kind):
    """g: {"nodes": {id: [type, label, bounds]}, "edges": [[id, type, source, target, label]], "nesting": [[p, c]]}."""
    nodes, edges = g.get("nodes", {}), g.get("edges", [])
    if not nodes:
        return None
    alias = {i: f"n{k}" for k, i in enumerate(nodes)}
    if kind == "activity":
        return _activity_dot(nodes, edges, g.get("nesting", []), alias)
    children = defaultdict(list)
    parent = {}
    for p, c in g.get("nesting", []):
        if p in nodes and c in nodes:
            children[p].append(c)
            parent[c] = p
    lines = ["@startuml", "hide empty members" if kind == "class" else "skinparam shadowing false"]
    if kind == "usecase":
        lines.append("left to right direction")

    def label(i):
        t, lab = nodes[i][0], nodes[i][1]
        return _q(lab) or f"({_base(t)})"

    seen = set()

    def emit(i, depth):
        if i in seen:  # containment that loops back (possible in a model output) is drawn once
            return
        seen.add(i)
        t = _base(nodes[i][0])
        pad = "  " * depth
        if t in ("Property", "EnumerationLiteral"):
            return
        if kind == "sequence":
            lines.append(f'participant "{label(i)}" as {alias[i]}')
            return
        kw = NODE_KW.get(t)
        if kw is None:
            lines.append(f"' not drawn: {t} {label(i)}")
            return
        head = f'{pad}{kw} "{label(i)}" as {alias[i]}{STEREO.get(t, "")}'
        if kind == "class" and t in ("Class", "Interface", "Enumeration"):
            feats = [_q(nodes[c][1]) for c in children.get(i, []) if _base(nodes[c][0]) in ("Property", "EnumerationLiteral")]
            lines.append(head + (" {" if feats else ""))
            if feats:
                lines.extend(f"{pad}  {x}" for x in feats if x)
                lines.append(pad + "}")
            return
        inner = [c for c in children.get(i, []) if _base(nodes[c][0]) not in ("Property", "EnumerationLiteral")]
        if inner and kw in ("package", "node", "component", "artifact", "rectangle"):
            lines.append(head + " {")
            for c in inner:
                emit(c, depth + 1)
            lines.append(pad + "}")
        else:
            lines.append(head)

    for i in nodes:
        if i not in parent or kind == "sequence":
            emit(i, 0)
    for i in nodes:  # elements whose containers form a loop have no top-level ancestor
        emit(i, 0)
    for eid, t, s, d, lab in edges:
        if s not in alias or d not in alias:
            continue
        b, S, D = _base(t), alias[s], alias[d]
        text = f" : {_q(lab)}" if _q(lab) else ""
        if b == "Message":
            sort = t.split("messageSort=", 1)[-1] if "messageSort=" in t else "synchCall"
            arrow = {"reply": "-->", "asynchCall": "->>", "asynchSignal": "->>"}.get(sort, "->")
            lines.append(f"{S} {arrow} {D}{text}")
        elif b == "Generalization":
            lines.append(f"{D} <|-- {S}")
        elif b == "InterfaceRealization":
            lines.append(f"{D} <|.. {S}")
        elif b == "Include":
            lines.append(f"{S} ..> {D} : <<include>>")
        elif b == "Extend":
            lines.append(f"{S} ..> {D} : <<extend>>")
        elif b == "Usage":
            lines.append(f"{S} ..> {D} : <<use>>{(' ' + _q(lab)) if _q(lab) else ''}")
        elif b == "Dependency":
            lines.append(f"{S} ..> {D}{text}")
        elif b in ("Association", "CommunicationPath", "AssociationClass"):
            arrow = "o--" if "aggregation=shared" in t else "*--" if "aggregation=composite" in t else "--"
            lines.append(f"{S} {arrow} {D}{'' if b == 'AssociationClass' else text}")
            if b == "AssociationClass" and eid in alias:
                lines.append(f"({S}, {D}) .. {alias[eid]}")
        else:
            lines.append(f"' not drawn: {t} {S} -> {D}")
    lines.append("@enduml")
    return "\n".join(lines) + "\n"


def _activity_dot(nodes, edges, nesting, alias):
    shape = {"InitialNode": 'shape=circle style=filled fillcolor=black label="" width=0.25',
             "ActivityFinalNode": 'shape=doublecircle style=filled fillcolor=black label="" width=0.18',
             "FlowFinalNode": 'shape=circle label="X" width=0.25',
             "DecisionNode": "shape=diamond", "MergeNode": "shape=diamond",
             "ForkNode": 'shape=box style=filled fillcolor=black label="" height=0.06 width=1.4',
             "JoinNode": 'shape=box style=filled fillcolor=black label="" height=0.06 width=1.4'}
    part = {c: p for p, c in nesting if p in nodes and _base(nodes[p][0]) == "ActivityPartition"}
    lines = ["@startdot", "digraph activity {", '  graph [rankdir=TB fontname="Helvetica"];',
             '  node [fontname="Helvetica" fontsize=11 shape=box style=rounded];', '  edge [fontname="Helvetica" fontsize=10];']
    groups = defaultdict(list)
    for i, (t, lab, _) in nodes.items():
        b = _base(t)
        if b == "ActivityPartition":
            continue
        attrs = shape.get(b, "")
        if "label=" not in attrs:
            attrs += f' label="{_q(lab)}"'
        groups[part.get(i)].append(f"    {alias[i]} [{attrs.strip()}];")
    for p, members in groups.items():
        if p is None:
            lines += [m[2:] for m in members]
        else:
            lines.append(f'  subgraph cluster_{alias[p]} {{ label="{_q(nodes[p][1])}"; style=rounded;')
            lines += members
            lines.append("  }")
    for eid, t, s, d, lab in edges:
        if s in alias and d in alias and _base(nodes[s][0]) != "ActivityPartition" and _base(nodes[d][0]) != "ActivityPartition":
            lines.append(f'  {alias[s]} -> {alias[d]}' + (f' [label="{_q(lab)}"]' if _q(lab) else "") + ";")
    lines += ["}", "@enddot"]
    return "\n".join(lines) + "\n"


def render(puml_files, timeout=600):
    """Render .puml files to .png next to each (one PlantUML process for all). Returns the PNGs that exist."""
    files = [str(Path(f)) for f in puml_files]
    if not files or not available():
        return []
    for k in range(0, len(files), 200):
        subprocess.run(["plantuml", "-tpng", "-charset", "UTF-8", *files[k:k + 200]], capture_output=True,
                       timeout=timeout)
    return [f for f in (str(Path(x).with_suffix(".png")) for x in files) if Path(f).exists()]
