#!/usr/bin/env python3
"""Build the archimate task folders from the ArchiSurance exchange file.

Usage: python3 build_tasks.py MODEL.xml
Writes data/tasks/archisurance-archimate-<name>/{task.json,key.json,prompt.en.md} for each view in VIEWS.
Keys come from convert.py; the prompt names every node label verbatim and describes every edge in plain words.
"""
import json
import sys
from pathlib import Path

from convert import convert

REPO = Path(__file__).resolve().parents[3]
ORIGIN = ("https://pubs.opengroup.org/architecture/case-study-models/archisurance-html/"
          "id-1af2944d-77b2-4f6a-b0ec-06cf89d9043e/elements/model.html")

BACKGROUND = (
    "ArchiSurance is a fictitious insurance company formed by merging three previously independent insurers: "
    "Home & Away, which sells homeowners' and travel insurance; PRO-FIT, which sells auto insurance; and "
    "Legally Yours, which sells legal expense insurance. Each former company is now a division with its own "
    "back office, and ArchiSurance sells directly to customers through print, web and direct marketing."
)

# short name, exchange view id, topic sentence (after "Create an ArchiMate <viewpoint> view of ")
VIEWS = [
    ("layered", "id-4056", "how ArchiSurance's business services, applications and technology support one another across the layers of its architecture"),
    ("business_process", "id-3761", "how ArchiSurance handles a customer's damage claim and how contracts are created, from the damage event through registration, acceptance, valuation and payment"),
    ("business_cooperation", "id-4224", "how the claim and contract business processes are supported by business services and application services"),
    ("actor_cooperation", "id-4165", "how ArchiSurance's business actors, roles and interfaces cooperate with customers, intermediaries and the divisions, including the front office, back office and shared service center"),
    ("business_function", "id-3722", "the business functions ArchiSurance performs, such as claims handling and contracting, and the roles that use them"),
    ("organisation_tree", "id-3965", "how ArchiSurance's organisation is divided into its board, divisions, departments and directors"),
    ("application_cooperation", "id-4279", "how ArchiSurance's application components, such as the policy administration, CRM and web portal systems, work together"),
    ("application_behaviour", "id-3865", "the functions of the Home & Away policy administration application and the data objects it uses to create insurance policies"),
    ("information_structure", "id-3821", "the business objects and data objects that describe customers, insurance requests, insurance policies and damage claims, and how they relate to each other"),
    ("infrastructure", "id-3893", "the technology infrastructure behind ArchiSurance's applications, including servers, the mainframe, file and database services, the network and firewalls"),
    ("implementation", "id-4318", "how the financial and bank applications are installed on servers and devices, and the network connecting them"),
    ("motivation", "id-16fe3cf9", "the goals and principles that guide ArchiSurance's architecture, such as client satisfaction, costs, treatment time and total cost of ownership"),
]

VIEWPOINT = {
    "layered": "Layered", "business_process": "Business Process", "business_cooperation": "Business Process Co-operation",
    "actor_cooperation": "Actor Co-operation", "business_function": "Business Function",
    "organisation_tree": "Organization", "application_cooperation": "Application Co-operation",
    "application_behaviour": "Application Behavior", "information_structure": "Information Structure",
    "infrastructure": "Infrastructure", "implementation": "Implementation and Deployment", "motivation": "Motivation",
}

KIND = {
    "BusinessActor": "business actor", "BusinessRole": "business role", "BusinessCollaboration": "business collaboration",
    "BusinessInterface": "business interface", "BusinessProcess": "business process", "BusinessFunction": "business function",
    "BusinessInteraction": "business interaction", "BusinessEvent": "business event", "BusinessService": "business service",
    "BusinessObject": "business object", "Contract": "contract", "Representation": "representation", "Product": "product",
    "ApplicationComponent": "application component", "ApplicationCollaboration": "application collaboration",
    "ApplicationInterface": "application interface", "ApplicationFunction": "application function",
    "ApplicationInteraction": "application interaction", "ApplicationProcess": "application process",
    "ApplicationEvent": "application event", "ApplicationService": "application service", "DataObject": "data object",
    "Node": "node", "Device": "device", "SystemSoftware": "system software", "TechnologyCollaboration": "technology collaboration",
    "TechnologyInterface": "technology interface", "Path": "path", "CommunicationNetwork": "communication network",
    "TechnologyFunction": "technology function", "TechnologyProcess": "technology process",
    "TechnologyInteraction": "technology interaction", "TechnologyEvent": "technology event",
    "TechnologyService": "technology service", "Artifact": "artifact", "Stakeholder": "stakeholder", "Driver": "driver",
    "Assessment": "assessment", "Goal": "goal", "Outcome": "outcome", "Principle": "principle",
    "Requirement": "requirement", "Constraint": "constraint", "Meaning": "meaning", "Value": "value",
    "Resource": "resource", "Capability": "capability", "ValueStream": "value stream", "CourseOfAction": "course of action",
    "Location": "location", "Grouping": "grouping", "Junction": "junction",
}

RELATION = {
    "Serving": '"{s}" serves "{t}"',
    "Realization": '"{s}" realizes "{t}"',
    "Assignment": '"{s}" is assigned to "{t}"',
    "Access": '"{s}" accesses "{t}"',
    "Aggregation": '"{s}" groups "{t}" as one of its parts',
    "Composition": '"{s}" is composed of "{t}"',
    "Association": '"{s}" is associated with "{t}"',
    "Flow": '"{s}" flows to "{t}"',
    "Triggering": '"{s}" triggers "{t}"',
    "Specialization": '"{s}" is a specialization of "{t}"',
    "Influence": '"{s}" influences "{t}"',
}


def article(word):
    return "an" if word[0].lower() in "aeiou" else "a"


def join_and(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def build_prompt(key, viewpoint, topic):
    labels = {n["id"]: n["label"] for n in key["nodes"]}
    parts = [BACKGROUND, "",
             f"Create an ArchiMate {viewpoint} view of {topic}.", ""]
    el = [f'{article(KIND[n["type"]])} {KIND[n["type"]]} "{n["label"]}"' for n in key["nodes"]]
    parts.append("The view shows " + join_and(el) + ".")
    parts.append("")
    rel = []
    for e in key["edges"]:
        s = RELATION[e["type"]].format(s=labels[e["source"]], t=labels[e["target"]])
        rel.append(s[0].upper() + s[1:] + ".")
    parts.append(" ".join(rel) if rel else "The elements are not connected by relationships in this view.")
    return "\n".join(parts) + "\n"


def difficulty(n):
    return "S" if n <= 10 else "M" if n <= 25 else "L"


def main(argv):
    model = argv[0]
    for short, view_id, topic in VIEWS:
        key, warnings, view_name = convert(model, view_id)
        for w in warnings:
            print(f"WARN {short}: {w}", file=sys.stderr)
        tid = f"archisurance-archimate-{short}"
        d = REPO / "data" / "tasks" / tid
        d.mkdir(parents=True, exist_ok=True)
        task = {
            "id": tid, "diagram_type": "archimate", "source": "archisurance", "case_id": None,
            "difficulty": difficulty(len(key["nodes"])),
            "origin": f"{ORIGIN} (view '{view_name}', exchange-format id {view_id})",
            "license": "CC BY-SA 3.0",
        }
        (d / "task.json").write_text(json.dumps(task, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (d / "key.json").write_text(json.dumps(key, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (d / "prompt.en.md").write_text(build_prompt(key, VIEWPOINT[short], topic), encoding="utf-8")
        print(f"{tid}\t{len(key['nodes'])} nodes\t{len(key['edges'])} edges\t{task['difficulty']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
