"""How much of a reference diagram a text names: the rule that decides whether a real text + real diagram pair is
good enough to be a test task.

Rule (strict): an element counts as named only if EVERY content word of its label appears in the text as a whole
word. Case is ignored, camelCase is split, and the endings -ing, -ed, -es, -s, -en, -e are ignored on words longer
than 4 letters. Stop words (articles, prepositions, conjunctions in English, Dutch and German) do not count.
Elements without a label (gateways, start/end events, pseudostates) are left out.

Which labels count:
- every labelled node of the reference, except attributes (Property), enumeration literals and text annotations,
  which are details inside elements rather than elements;
- for UML sequence diagrams, also the message labels, because the messages are what such a diagram says.

A pair passes at coverage >= 0.70 (PASS_AT) with at least MIN_LABELS checkable labels. Labels in a script the
word pattern cannot read (e.g. Chinese or Japanese) have no checkable words, so such diagrams cannot pass.
"""
import re

PASS_AT = 0.70
MIN_LABELS = 4
STOP = set("""the a an of to and or in on for is be by with from as at it its this that are was if into per
de het een van en of in op voor is te met door bij aan als die dat der den des und oder für mit von zu im""".split())
NOT_COUNTED = ("Property", "EnumerationLiteral", "textAnnotation")


def _norm(w):
    for suf in ("ing", "ed", "es", "s", "en", "e"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def words(s):
    s = re.sub(r"([a-z])([A-Z])", r"\1 \2", s or "")
    return [_norm(w) for w in re.findall(r"[a-zà-ÿß0-9]+", s.lower()) if w not in STOP and len(w) > 1]


def labels(g, kind=None):
    out = [n["label"] for n in g.nodes.values()
           if n["label"] and not n["type"].split("|")[0].startswith(NOT_COUNTED)]
    if kind == "sequence":
        out += [e["label"] for e in g.edges if e["label"]]
    return out


def coverage(label_list, text):
    """(number of labels that have content words, number named in the text, the labels not named)."""
    found = set(words(text))
    labs = [x for x in label_list if words(x)]
    named = [x for x in labs if all(w in found for w in words(x))]
    missed = [x for x in labs if x not in named]
    return len(labs), len(named), missed


def passes(n_labels, n_named):
    return n_labels >= MIN_LABELS and n_named / n_labels >= PASS_AT
