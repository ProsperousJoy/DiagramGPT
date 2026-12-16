"""Read a PlantUML diagram (a reference written by people) into the same Graph that uml.read_xmi gives for a model
output, so the two can be compared element by element.

PlantUML has no coordinates, so every node has bounds None and layout_match is None for these tasks.

read(path, kind) supports six kinds. The table below is the complete mapping from PlantUML keywords to UML 2.5.1
metaclass names (the names uml.read_xmi uses). Rows marked (judgement) are choices where PlantUML has no direct UML
counterpart; they are documented here so they can be checked and changed in one place.

class
  class X, abstract class X, entity X ...... Class
  interface X ............................... Interface
  enum X { A, B } ........................... Enumeration, with EnumerationLiteral A, B nested in it
  attribute line inside a class body ........ Property nested in its class (label = the attribute's name;
                                              lines with "(" are operations and are skipped)
  A <|-- B .................................. Generalization from B (child) to A (parent)
  A <|.. B .................................. InterfaceRealization from B to A
  A -- B, A --> B, A - B .................... Association
  A o-- B ................................... Association|aggregation=shared
  A *-- B ................................... Association|aggregation=composite
  A ..> B, A .. B ........................... Dependency
  (A, B) .. C ............................... C is a Class; the A-B association becomes AssociationClass (label C)
usecase
  actor X, :X: .............................. Actor
  usecase X, (X) ............................ UseCase
  package X { } ............................. Package (its contents nested in it)
  rectangle X (empty, no braces) ............ (judgement) not compared, nor its relations: not a UML use case
                                              element (e.g. a box drawn for a data store)
  rectangle X { } ........................... Subject: the system boundary, i.e. the classifier the use cases
                                              inside it apply to (UseCase.subject); "Subject" is the
                                              scorer's name for that role, not a UML metaclass (see uml.py)
  A .> B : <<include>> ...................... Include from A (base) to B (addition)
  A .> B : <<extend>> ....................... Extend from A (extension) to B (extended case)
  A <|-- B .................................. Generalization from B to A
  any other line between two elements ....... Association
  an undeclared bare name in a relation ..... Actor (what PlantUML itself draws)
sequence
  participant, actor, boundary, control, entity, database, collections, queue X ..... Lifeline
  A -> B : m ................................ Message|messageSort=synchCall (label m)
  A ->> B : m ............................... Message|messageSort=asynchCall
  A --> B : m, A -->> B : m ................. Message|messageSort=reply
  activate, deactivate, alt/else/opt/loop/par/group/break/critical/end, ref, return, notes, dividers:
                                              not read (counted in Graph.notes)
activity (the current PlantUML activity syntax; the legacy "(*) -->" syntax raises UnsupportedSyntax)
  start ..................................... InitialNode
  stop, end ................................. ActivityFinalNode
  kill, detach .............................. FlowFinalNode
  :text; .................................... OpaqueAction
  if (c) then (g) ... else ... endif ........ DecisionNode (label c) and a MergeNode where two or more branches meet
  elseif (c) then (g) ....................... another branch of the same DecisionNode, guard g
  while (c) is (g) ... endwhile ............. (judgement) one DecisionNode (label c), the body flows back to it,
                                              as PlantUML draws it
  repeat ... repeat while (c) ............... (judgement) MergeNode at the start, DecisionNode (label c) at the end
  fork / fork again / end fork .............. ForkNode and JoinNode
  end merge ................................. ForkNode and MergeNode
  |Lane| .................................... ActivityPartition, later actions nested in it
  partition X { } ........................... ActivityPartition, its actions nested in it
  arrows between nodes ...................... ControlFlow (label = the guard or the arrow's text)
component
  component X, [X] .......................... Component
  interface X, () X ......................... Interface
  node X, cloud X ........................... Node
  database X ................................ (judgement) Component: a data store drawn as a part of the system
  package, folder, frame, rectangle X { } ... Package
  actor X ................................... Actor
  A ..> B, A --> B, A -> B .................. Dependency (from tail to head)
  A -( B, A )- B, A -0)- B .................. Usage (lollipop / socket notation)
  A <|.. B .................................. InterfaceRealization; A <|-- B: Generalization
  A -- B (no arrow head) .................... Association
deployment
  node X, cloud X, database X, storage X, queue X, stack X, collections X ... Node (judgement for all but node)
  device X .................................. Device
  artifact X, file X, card X ................ Artifact (judgement for file and card)
  component X, [X] .......................... Component
  interface X, () X ......................... Interface
  actor X ................................... Actor
  package, folder, frame, rectangle X { } ... Package
  A -- B (no arrow head) .................... CommunicationPath
  A --> B, A ..> B .......................... Dependency
  elements written inside { } of another .... nested in it (an artifact inside a node is nesting, not a
                                              Deployment relationship)

Everything not in the table (skinparam, title, notes, legends, hide/show, directives) is skipped and counted in
Graph.notes, never silently turned into an element.
"""
import re

from .common import Graph

KINDS = {
    "class": ({"Class", "Interface", "Enumeration", "EnumerationLiteral", "Property"},
              {"Generalization", "InterfaceRealization", "Association", "AssociationClass", "Dependency"}),
    "usecase": ({"Actor", "UseCase", "Package", "Subject"},
                {"Association", "Include", "Extend", "Generalization"}),
    "sequence": ({"Lifeline"}, {"Message"}),
    "activity": ({"InitialNode", "ActivityFinalNode", "FlowFinalNode", "OpaqueAction", "DecisionNode", "MergeNode",
                  "ForkNode", "JoinNode", "ActivityPartition"},
                 {"ControlFlow"}),
    "component": ({"Component", "Interface", "Node", "Package", "Actor"},
                  {"Dependency", "Usage", "InterfaceRealization", "Generalization", "Association"}),
    "deployment": ({"Node", "Device", "Artifact", "Component", "Interface", "Actor", "Package"},
                   {"CommunicationPath", "Dependency", "Association"}),
}


class UnsupportedSyntax(ValueError):
    """The file uses PlantUML syntax this reader does not read faithfully."""


def base_type(t):
    """'Message|messageSort=reply' -> 'Message'."""
    return t.split("|", 1)[0]


# ---------------------------------------------------------------- text preparation

SKIP_LINE = re.compile(r"^(skinparam|title|header|footer|caption|scale|hide|show|left to right direction|"
                       r"top to bottom direction|autonumber|!|newpage|allowmixing|allow_mixing|set |"
                       r"mainframe|legend|endlegend|end legend|center header|right header|left footer|"
                       r"\|\|\||\.\.\.|==|together)", re.I)


def _body(text):
    """Lines of the first @startuml block with comments, notes and styling removed."""
    m = re.search(r"@startuml[^\n]*\n(.*?)@enduml", text, re.S | re.I)
    text = m.group(1) if m else text
    text = re.sub(r"/'.*?'/", "", text, flags=re.S)
    lines, skipped, in_block = [], [], None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("'"):
            continue
        if in_block:
            if re.match(in_block, line, re.I):
                in_block = None
            continue
        if re.match(r"^(note|hnote|rnote)\b", line, re.I):
            skipped.append("note")
            if ":" not in line and not re.search(r"\bas\s+\w+\s*$", line):
                in_block = r"^end\s*(note|hnote|rnote)"
            continue
        if re.match(r"^end\s*note", line, re.I):
            continue
        if re.match(r"^legend\b", line, re.I):
            skipped.append("legend")
            in_block = r"^end\s*legend"
            continue
        if re.match(r"^skinparam\b.*\{\s*$", line, re.I) or re.match(r"^<style>", line, re.I):
            skipped.append("skinparam")
            in_block = r"^(\}|</style>)"
            continue
        if SKIP_LINE.match(line):
            skipped.append(line.split()[0].lower())
            continue
        lines.append(line)
    return lines, skipped


def clean_label(s):
    s = (s or "").strip()
    s = re.sub(r"<<[^>]*>>", "", s)
    if len(s) >= 2 and s[0] == s[-1] == '"':
        s = s[1:-1]
    s = s.replace("\\n", " ").replace("\\t", " ")
    s = re.sub(r"</?[biu]>|\*\*|__|//", "", s)
    return " ".join(s.split())


class _Builder:
    def __init__(self, kind):
        self.g = Graph("uml")
        self.kind = kind
        self.by_name = {}  # name or alias -> node id
        self.n = 0
        self.parents = []  # stack of container ids
        self.skipped = set()  # names of elements that are not compared

    def new_id(self, prefix):
        self.n += 1
        return f"{prefix}{self.n}"

    def add(self, mc, label, names=(), nest=True):
        i = self.new_id("n")
        self.g.nodes[i] = {"type": mc, "label": clean_label(label), "bounds": None}
        for nm in names:
            if nm:
                self.by_name[nm] = i
        if nest and self.parents:
            self.g.nesting.add((self.parents[-1], i))
        return i

    def edge(self, t, s, d, label=""):
        i = self.new_id("e")
        self.g.edges.append({"id": i, "type": t, "source": s, "target": d, "label": clean_label(label)})
        return self.g.edges[-1]


# ---------------------------------------------------------------- shared pieces for name/alias declarations

NAME = r'(?:"[^"]+"|[^\s{}:;"]+)'


def _decl(rest):
    """'"Long name" as X <<st>> {' or 'X as "Long name"' -> (label, names, opens_block, inline_body)."""
    opens = rest.rstrip().endswith("{")
    body = None
    m = re.match(r'^(.*?)\{(.*)\}\s*$', rest)
    if m:
        rest, body, opens = m.group(1), m.group(2), False
    rest = re.sub(r"<<[^>]*>>", "", rest).rstrip(" {")
    rest = re.sub(r"#\S+", "", rest).strip()
    m = re.match(rf'^({NAME})\s+as\s+({NAME})', rest)
    if m:
        a, b = m.group(1), m.group(2)
        if a.startswith('"'):
            return clean_label(a), [a.strip('"'), b.strip('"')], opens, body
        return clean_label(b), [a.strip('"'), b.strip('"')], opens, body
    m = re.match(rf'^({NAME})', rest)
    if not m:
        return None, [], opens, body
    nm = m.group(1)
    return clean_label(nm), [nm.strip('"')], opens, body


# ---------------------------------------------------------------- class diagrams

CLASS_DECL = re.compile(r"^(abstract\s+class|abstract|class|interface|enum|entity|annotation|struct|protocol)\s+(.*)$",
                        re.I)
CLASS_TYPE = {"abstract class": "Class", "abstract": "Class", "class": "Class", "entity": "Class",
              "struct": "Class", "interface": "Interface", "protocol": "Interface", "enum": "Enumeration",
              "annotation": "Interface"}
ARROW = r"[-.<>|*o#x+^}{\[\]()0a-zA-Z#]*?(?:--|\.\.|-|\.)[-.<>|*o#x+^}{\[\]()0a-zA-Z#]*?"
END = r'(?:\([^()]*,[^()]*\)|"[^"]+"|[\w.$:]+|\[[^\]]+\]|\(\)\s*"?[^"\s]+"?|\([^()]+\)|:[^:]+:)'
REL = re.compile(rf'^({END})\s*("[^"]*")?\s*(\S*?(?:--|\.\.|->|<-|-|\.)\S*?)\s*("[^"]*")?\s*({END})\s*(?::\s*(.*))?$')


def _arrow_norm(a):
    """Drop colours, directions and lengths inside an arrow: '-[#red]up->' -> '->'."""
    a = re.sub(r"\[[^\]]*\]", "", a)
    a = re.sub(r"(up|down|left|right|u|d|l|r)(?=[-.])", "", a)
    return a


def _attr_name(line):
    line = re.sub(r"\{[^}]*\}", "", line).strip()
    line = line.lstrip("+-#~ ").strip()
    if not line or "(" in line or re.match(r"^(--|==|\.\.|__)", line):
        return None
    if ":" in line:
        left = line.split(":", 1)[0].strip()
        return left.split()[-1] if left else None
    parts = line.split()
    return parts[-1].rstrip(";,") if parts else None


def _class_body(b, owner, kind, body_lines):
    for ln in body_lines:
        ln = ln.strip()
        if not ln or ln in ("}",):
            continue
        if kind == "Enumeration":
            for lit in re.split(r"[,;]", ln):
                lit = lit.strip().split()[0] if lit.strip() else ""
                lit = re.sub(r"\W.*$", "", lit)
                if lit and "(" not in ln:
                    b.parents.append(owner)
                    b.add("EnumerationLiteral", lit, nest=True)
                    b.parents.pop()
        else:
            nm = _attr_name(ln)
            if nm:
                b.parents.append(owner)
                b.add("Property", nm, nest=True)
                b.parents.pop()


def _read_class(lines, b):
    i = 0
    rels = []
    while i < len(lines):
        ln = lines[i]
        m = CLASS_DECL.match(ln)
        if m:
            kw = " ".join(m.group(1).lower().split())
            mc = CLASS_TYPE[kw]
            label, names, opens, inline = _decl(m.group(2))
            nid = b.by_name.get(names[0]) if names else None
            if nid is None:
                nid = b.add(mc, label, names)
            else:
                b.g.nodes[nid]["type"] = mc
            body = []
            if inline is not None:
                body = [x for x in re.split(r"[\n;]", inline)] if mc != "Enumeration" else [inline]
            elif opens:
                i += 1
                while i < len(lines) and lines[i].strip() != "}":
                    body.append(lines[i])
                    i += 1
            _class_body(b, nid, mc, body)
            i += 1
            continue
        if ln.startswith("<>"):
            raise UnsupportedSyntax("n-ary association diamond '<>' has no two-ended form in the XMI reader")
        if re.match(r"^(package|namespace)\b", ln, re.I) or ln == "}":
            b.g.notes.append(f"class: package/namespace grouping not read: {ln[:60]}")
            i += 1
            continue
        rels.append(ln)
        i += 1
    for ln in rels:
        m = REL.match(ln)
        if not m:
            b.g.notes.append(f"class: line not read: {ln[:80]}")
            continue
        left, _, arrow, _, right, label = m.groups()
        arrow = _arrow_norm(arrow)
        if left.startswith("(") and "," in left:  # (A, B) .. C : association class
            a, c = [x.strip().strip('"') for x in left[1:-1].split(",")]
            cid = _class_node(b, right)
            ia, ic = _class_node(b, a), _class_node(b, c)
            e = next((x for x in b.g.edges if x["type"].startswith("Association")
                      and {x["source"], x["target"]} == {ia, ic}), None)
            if e is None:
                e = b.edge("Association", ia, ic)
            e["type"] = "AssociationClass"
            e["label"] = b.g.nodes[cid]["label"]
            e["id"] = cid
            continue
        s, d = _class_node(b, left), _class_node(b, right)
        dotted = "." in arrow
        if "<|" in arrow or "^" in arrow.lstrip("-.")[:1]:
            b.edge("InterfaceRealization" if dotted else "Generalization", d, s, label)
        elif "|>" in arrow:
            b.edge("InterfaceRealization" if dotted else "Generalization", s, d, label)
        elif dotted:
            if arrow.startswith("<"):
                s, d = d, s
            b.edge("Dependency", s, d, label)
        else:
            agg = ""
            if arrow.startswith("*") or arrow.endswith("*"):
                agg = "|aggregation=composite"
            elif arrow.startswith("o") or arrow.endswith("o"):
                agg = "|aggregation=shared"
            b.edge("Association" + agg, s, d, label)


def _class_node(b, name):
    nm = name.strip().strip('"')
    if nm in b.by_name:
        return b.by_name[nm]
    return b.add("Class", nm, [nm], nest=False)


# ---------------------------------------------------------------- use case diagrams

UC_DECL = re.compile(r"^(actor|usecase|package|rectangle)(/)?\s+(.*)$", re.I)


def _uc_node(b, tok, default="Actor", parent=None):
    """The node a relation end names; a node first named inside a container (rectangle/package) is nested in it."""
    tok = tok.strip()
    m = re.match(r'^\((.+)\)$', tok)
    if m:
        mc, nm = "UseCase", m.group(1).strip()
    else:
        m = re.match(r'^:(.+):$', tok)
        mc, nm = ("Actor", m.group(1).strip()) if m else (default, tok.strip('"'))
    if nm in b.by_name:
        return b.by_name[nm]
    i = b.add(mc, nm, [nm], nest=False)
    if parent:
        b.g.nesting.add((parent, i))
    return i


def _read_usecase(lines, b):
    rels = []
    boundary_depth = []
    for ln in lines:
        if ln == "}":
            if boundary_depth and boundary_depth[-1] == "boundary":
                boundary_depth.pop()
            elif boundary_depth:
                boundary_depth.pop()
                b.parents.pop()
            continue
        m = UC_DECL.match(ln)
        if m:
            kw = m.group(1).lower()
            label, names, opens, _ = _decl(m.group(3).replace(":", "") if kw == "actor" else m.group(3))
            if kw == "rectangle" and not opens:
                # a box with nothing inside is not a system boundary and has no UML use case counterpart
                b.g.notes.append(f"usecase: rectangle without contents is not a UML use case element, not compared: {label}")
                b.skipped.update(names)
                continue
            mc = {"actor": "Actor", "usecase": "UseCase", "package": "Package", "rectangle": "Subject"}[kw]
            if mc == "UseCase":
                label = label.strip("()")
                names = [n.strip("()") for n in names]
            nid = b.add(mc, label, names)
            if opens:
                boundary_depth.append("package")
                b.parents.append(nid)
            continue
        m = re.match(r'^(\([^()]+\)|:[^:]+:)\s+as\s+(\S+)\s*$', ln)
        if m:
            nid = _uc_node(b, m.group(1))
            b.by_name[m.group(2)] = nid
            if b.parents:
                b.g.nesting.add((b.parents[-1], nid))
            continue
        m = re.match(r'^(\([^()]+\)|:[^:]+:)\s*$', ln)
        if m:
            nid = _uc_node(b, m.group(1))
            if b.parents:
                b.g.nesting.add((b.parents[-1], nid))
            continue
        rels.append((ln, b.parents[-1] if b.parents else None))
    for ln, parent in rels:
        m = REL.match(ln)
        if not m:
            b.g.notes.append(f"usecase: line not read: {ln[:80]}")
            continue
        left, _, arrow, _, right, label = m.groups()
        arrow = _arrow_norm(arrow)
        if left.strip().strip('"') in b.skipped or right.strip().strip('"') in b.skipped:
            b.g.notes.append(f"usecase: relation to an element that is not compared, not compared: {ln[:80]}")
            continue
        s, d = _uc_node(b, left, parent=parent), _uc_node(b, right, parent=parent)
        lab = (label or "") + " " + arrow
        if "<|" in arrow:
            b.edge("Generalization", d, s)
        elif "|>" in arrow:
            b.edge("Generalization", s, d)
        elif re.search(r"include", lab, re.I) or re.search(r"extend", lab, re.I):
            t = "Include" if re.search(r"include", lab, re.I) else "Extend"
            if arrow.startswith("<"):
                s, d = d, s
            b.edge(t, s, d)
        else:
            b.edge("Association", s, d, re.sub(r"<<[^>]*>>", "", label or ""))


# ---------------------------------------------------------------- sequence diagrams

SEQ_DECL = re.compile(r"^(participant|actor|boundary|control|entity|database|collections|queue)\s+(.*)$", re.I)
SEQ_IGNORE = re.compile(r"^(activate|deactivate|destroy|create|alt|else|opt|loop|par|group|break|critical|end|ref|"
                        r"return|box|end box|delay|space)\b", re.I)
MSG = re.compile(r'^("[^"]+"|[\w.$]+|\[|\])\s*([<\\/xo]*-{1,2}[>\\/xo]{0,2}|<-{1,2}[<\\/xo]*-*)\s*'
                 r'("[^"]+"|[\w.$]+|\[|\])\s*(?:\+\+|--|\*\*|!!)?\s*(?::\s*(.*))?$')


def _lifeline(b, tok):
    nm = tok.strip().strip('"')
    return b.by_name.get(nm) or b.add("Lifeline", nm, [nm], nest=False)


def _read_sequence(lines, b):
    for ln in lines:
        m = SEQ_DECL.match(ln)
        if m:
            label, names, _, _ = _decl(re.sub(r"\border\s+\d+", "", m.group(2)))
            if names and names[0] in b.by_name:
                continue
            b.add("Lifeline", label, names, nest=False)
            continue
        if SEQ_IGNORE.match(ln):
            b.g.notes.append(f"sequence: not read: {ln.split()[0].lower()}")
            continue
        ln2 = re.sub(r"\[#[^\]]*\]", "", ln)
        m = MSG.match(ln2)
        if not m:
            b.g.notes.append(f"sequence: line not read: {ln[:80]}")
            continue
        left, arrow, right, label = m.groups()
        if left in "[]" or right in "[]":
            b.g.notes.append("sequence: found/lost message not read")
            continue
        s, d = _lifeline(b, left), _lifeline(b, right)
        if arrow.startswith("<"):
            s, d = d, s
            arrow = arrow[::-1].replace("<", ">")
        if "--" in arrow:
            sort = "reply"
        elif ">>" in arrow or "\\" in arrow or "/" in arrow:
            sort = "asynchCall"
        else:
            sort = "synchCall"
        b.edge(f"Message|messageSort={sort}", s, d, label or "")


# ---------------------------------------------------------------- activity diagrams

def _read_activity(lines, b):
    if any(re.search(r"\(\*\)", ln) for ln in lines):
        raise UnsupportedSyntax("legacy activity syntax '(*) -->' is not read")
    # join multi-line actions ':a\nb;'
    toks, buf = [], None
    for ln in lines:
        if buf is not None:
            buf += " " + ln
            if re.search(r"[;|<>\]}/]\s*$", ln):
                toks.append(buf)
                buf = None
            continue
        if ln.startswith(":") and not re.search(r"[;|<>\]}/]\s*$", ln):
            buf = ln
            continue
        toks.append(ln)
    if buf:
        toks.append(buf)

    cur = []  # [(node_id, pending edge label)]
    stack = []
    lanes = {}
    lane = [None]
    pending = [None]

    def link(nid):
        for p, lab in cur:
            b.edge("ControlFlow", p, nid, lab or pending[0] or "")
        pending[0] = None

    def node(mc, label=""):
        nid = b.add(mc, label, nest=False)
        if lane[0]:
            b.g.nesting.add((lane[0], nid))
        elif b.parents:
            b.g.nesting.add((b.parents[-1], nid))
        return nid

    def seq(mc, label=""):
        nid = node(mc, label)
        link(nid)
        cur[:] = [(nid, None)]
        return nid

    for t in toks:
        tl = t.lower()
        if re.match(r"^\|.*\|", t):
            nm = clean_label(t.strip("|").split("|")[-1])
            if nm not in lanes:
                lanes[nm] = b.add("ActivityPartition", nm, nest=False)
            lane[0] = lanes[nm]
            continue
        m = re.match(r'^partition\s+(.*?)\s*\{\s*$', t, re.I)
        if m:
            pid = b.add("ActivityPartition", clean_label(m.group(1)), nest=False)
            b.parents.append(pid)
            stack.append({"t": "partition"})
            continue
        if t == "}" and stack and stack[-1]["t"] == "partition":
            stack.pop()
            b.parents.pop()
            continue
        if tl == "start":
            seq("InitialNode")
            continue
        if tl in ("stop", "end"):
            seq("ActivityFinalNode")
            cur[:] = []
            continue
        if tl in ("kill", "detach"):
            seq("FlowFinalNode")
            cur[:] = []
            continue
        m = re.match(r"^:(.*?)[;|<>\]}/]\s*$", t, re.S)
        if m:
            seq("OpaqueAction", m.group(1))
            continue
        m = re.match(r"^-+>\s*(.*?);?\s*$", t)
        if m:
            pending[0] = clean_label(m.group(1))
            continue
        m = re.match(r"^if\s*\((.*?)\)\s*(?:then|is)?\s*(?:\((.*?)\))?\s*$", t, re.I)
        if m:
            d = seq("DecisionNode", m.group(1))
            stack.append({"t": "if", "d": d, "ends": [], "else": False})
            cur[:] = [(d, m.group(2) or "")]
            continue
        m = re.match(r"^else\s*if\s*\((.*?)\)\s*(?:then)?\s*(?:\((.*?)\))?\s*$", t, re.I)
        if m and stack and stack[-1]["t"] == "if":
            f = stack[-1]
            f["ends"] += cur
            cur[:] = [(f["d"], " ".join(x for x in (m.group(1), m.group(2)) if x))]
            continue
        m = re.match(r"^else\s*(?:\((.*?)\))?\s*$", t, re.I)
        if m and stack and stack[-1]["t"] == "if":
            f = stack[-1]
            f["ends"] += cur
            f["else"] = True
            cur[:] = [(f["d"], m.group(1) or "")]
            continue
        if re.match(r"^end\s*if$", tl) and stack and stack[-1]["t"] == "if":
            f = stack.pop()
            ends = f["ends"] + cur
            if not f["else"]:
                ends.append((f["d"], ""))
            if len(ends) >= 2:
                mnode = node("MergeNode")
                for p, lab in ends:
                    b.edge("ControlFlow", p, mnode, lab or "")
                cur[:] = [(mnode, None)]
            else:
                cur[:] = ends
            continue
        m = re.match(r"^while\s*\((.*?)\)\s*(?:is\s*\((.*?)\))?\s*$", t, re.I)
        if m:
            d = seq("DecisionNode", m.group(1))
            stack.append({"t": "while", "d": d})
            cur[:] = [(d, m.group(2) or "")]
            continue
        m = re.match(r"^end\s*while\s*(?:\((.*?)\))?\s*$", t, re.I)
        if m and stack and stack[-1]["t"] == "while":
            f = stack.pop()
            for p, lab in cur:
                b.edge("ControlFlow", p, f["d"], lab or "")
            cur[:] = [(f["d"], m.group(1) or "")]
            continue
        if tl == "repeat" or re.match(r"^repeat\s*:", t, re.I):
            mnode = seq("MergeNode")
            stack.append({"t": "repeat", "m": mnode})
            rest = re.match(r"^repeat\s*:(.*?);\s*$", t, re.I)
            if rest:
                seq("OpaqueAction", rest.group(1))
            continue
        m = re.match(r"^repeat\s*while\s*\((.*?)\)\s*(?:is\s*\((.*?)\))?\s*(?:not\s*\((.*?)\))?\s*$", t, re.I)
        if m and stack and stack[-1]["t"] == "repeat":
            f = stack.pop()
            d = seq("DecisionNode", m.group(1))
            b.edge("ControlFlow", d, f["m"], m.group(2) or "")
            cur[:] = [(d, m.group(3) or "")]
            continue
        if tl in ("fork", "split"):
            fk = seq("ForkNode")
            stack.append({"t": "fork", "f": fk, "ends": []})
            continue
        if tl in ("fork again", "split again") and stack and stack[-1]["t"] == "fork":
            f = stack[-1]
            f["ends"] += cur
            cur[:] = [(f["f"], None)]
            continue
        m = re.match(r"^end\s*(fork|merge|split)\b", tl)
        if m and stack and stack[-1]["t"] == "fork":
            f = stack.pop()
            ends = f["ends"] + cur
            j = node("JoinNode" if m.group(1) == "fork" else "MergeNode")
            for p, lab in ends:
                b.edge("ControlFlow", p, j, lab or "")
            cur[:] = [(j, None)]
            continue
        b.g.notes.append(f"activity: line not read: {t[:80]}")


# ---------------------------------------------------------------- component and deployment diagrams

DESC_DECL = re.compile(r"^(component|interface|node|database|package|folder|frame|rectangle|cloud|actor|artifact|"
                       r"device|storage|queue|stack|collections|file|card|agent|boundary|control|entity|usecase|"
                       r"label|hexagon|person|port|portin|portout)\s+(.*)$", re.I)
TYPES = {
    "component": {"component": "Component", "interface": "Interface", "node": "Node", "cloud": "Node",
                  "database": "Component", "package": "Package", "folder": "Package", "frame": "Package",
                  "rectangle": "Package", "actor": "Actor"},
    "deployment": {"node": "Node", "cloud": "Node", "database": "Node", "storage": "Node", "queue": "Node",
                   "stack": "Node", "collections": "Node", "device": "Device", "artifact": "Artifact",
                   "file": "Artifact", "card": "Artifact", "component": "Component", "interface": "Interface",
                   "actor": "Actor", "package": "Package", "folder": "Package", "frame": "Package",
                   "rectangle": "Package"},
}


def _desc_node(b, tok):
    tok = tok.strip()
    m = re.match(r'^\[(.+)\]$', tok)
    if m:
        nm = m.group(1).strip()
        return b.by_name.get(nm) or b.add("Component", nm, [nm], nest=bool(b.parents))
    m = re.match(r'^\(\)\s*"?([^"]+?)"?$', tok)
    if m:
        nm = m.group(1).strip()
        return b.by_name.get(nm) or b.add("Interface", nm, [nm], nest=bool(b.parents))
    m = re.match(r'^:(.+):$', tok)
    if m:
        nm = m.group(1).strip()
        return b.by_name.get(nm) or b.add("Actor", nm, [nm], nest=bool(b.parents))
    nm = tok.strip('"')
    if nm in b.by_name:
        return b.by_name[nm]
    b.g.notes.append(f"{b.kind}: undeclared name read as Component: {nm}")
    return b.add("Component", nm, [nm], nest=False)


def _read_description(lines, b):
    table = TYPES[b.kind]
    depth = []
    rels = []
    for ln in lines:
        if ln == "}":
            if depth:
                if depth.pop():
                    b.parents.pop()
            continue
        m = DESC_DECL.match(ln)
        if m:
            kw = m.group(1).lower()
            label, names, opens, _ = _decl(m.group(2))
            mc = table.get(kw)
            if mc is None:
                b.g.notes.append(f"{b.kind}: element kind '{kw}' has no UML counterpart here, not compared: {label}")
                if opens:
                    depth.append(False)
                continue
            if mc == "Component":
                label = label.strip("[]")
                names = [n.strip("[]") for n in names]
            nid = b.add(mc, label, names)
            if opens:
                depth.append(True)
                b.parents.append(nid)
            continue
        m = re.match(r'^(\[[^\]]+\]|\(\)\s*"?[^"]+"?)\s*(?:as\s+(\S+))?\s*(\{)?\s*$', ln)
        if m:
            nid = _desc_node(b, m.group(1))
            if m.group(2):
                b.by_name[m.group(2)] = nid
            if m.group(3):
                depth.append(True)
                b.parents.append(nid)
            continue
        rels.append(ln)
    b.parents.clear()
    for ln in rels:
        m = REL.match(ln)
        if not m:
            b.g.notes.append(f"{b.kind}: line not read: {ln[:80]}")
            continue
        left, _, arrow, _, right, label = m.groups()
        arrow = _arrow_norm(arrow)
        s, d = _desc_node(b, left), _desc_node(b, right)
        dotted = "." in arrow
        head_r = arrow.endswith(">")
        head_l = arrow.startswith("<")
        if "<|" in arrow:
            b.edge("InterfaceRealization" if dotted else "Generalization", d, s, label or "")
        elif "|>" in arrow:
            b.edge("InterfaceRealization" if dotted else "Generalization", s, d, label or "")
        elif b.kind == "component" and ("(" in arrow or ")" in arrow):
            b.edge("Usage", s, d, label or "")
        elif head_r or head_l or dotted:
            if head_l and not head_r:
                s, d = d, s
            b.edge("Dependency", s, d, label or "")
        else:
            b.edge("CommunicationPath" if b.kind == "deployment" else "Association", s, d, label or "")


READERS = {"class": _read_class, "usecase": _read_usecase, "sequence": _read_sequence, "activity": _read_activity,
           "component": _read_description, "deployment": _read_description}


def read(path, kind):
    if kind not in READERS:
        raise ValueError(f"unknown PlantUML kind {kind!r}; one of {sorted(READERS)}")
    text = open(path, encoding="utf-8", errors="replace").read()
    lines, skipped = _body(text)
    b = _Builder(kind)
    READERS[kind](lines, b)
    for s in sorted(set(skipped)):
        b.g.notes.append(f"skipped: {s}")
    b.g.extra["kind"] = kind
    return b.g
