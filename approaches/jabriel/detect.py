"""Detect the diagram type from the prompt text (EN or ID). No LLM call.

detect(text) -> a key of schema/vocab.yaml, or raises ValueError.

BPMN: the prompt does not reliably say basic vs advanced, so every BPMN prompt maps to
`bpmn_advanced`, whose vocabulary is a superset of `bpmn_basic`.
Patterns are whole phrases ("class diagram", "diagram kelas"), because single words such as
"class" or "state" can appear in the case background.
"""
import re

_PATTERNS = [
    ("uml_sequence",  r"sequence\s+diagram|diagram\s+(?:urutan|sekuens|sequence)"),
    ("uml_usecase",   r"use[\s-]?case\s+diagram|diagram\s+(?:kasus\s+penggunaan|use[\s-]?case)"),
    ("uml_state",     r"state\s*(?:machine|chart)?\s+diagram|diagram\s+(?:mesin\s+keadaan|keadaan|state)"),
    ("uml_activity",  r"activity\s+diagram|diagram\s+(?:aktivitas|activity)"),
    ("uml_component", r"component\s+diagram|diagram\s+(?:komponen|component)"),
    ("uml_class",     r"class\s+diagram|diagram\s+(?:kelas|class)"),
    ("archimate",     r"archimate"),
    ("bpmn_advanced", r"\bbpmn\b"),
]
_COMPILED = [(t, re.compile(p, re.I)) for t, p in _PATTERNS]


def detect(text):
    """Return the diagram type whose phrase appears first in the text."""
    hits = [(m.start(), t) for t, rx in _COMPILED if (m := rx.search(text))]
    if not hits:
        raise ValueError("cannot detect diagram type from prompt")
    return min(hits)[1]
