#!/usr/bin/env python3
"""Reverse-engineer a uml_class answer key from a SQL schema file (DDL).

Usage:
  python3 schema_to_key.py --schema FILE [--tables t1,t2,...] [--out key.json]
  python3 schema_to_key.py --schema FILE --list          # list tables, classes, junctions

Conversion rules (see data/sources/uml_public/README.md):
  * CREATE TABLE  -> class. Label = singular PascalCase of the table name.
                     attributes = non-FK columns as "name: Type".
  * FOREIGN KEY   -> association, source = referencing class, target = referenced class,
                     label "". Two FKs from one table to the same table -> one edge.
  * Junction table (exactly 2 FKs, nothing references it, and every non-audit column is an
                     FK column) -> a single
                     association between the two classes, label = junction table name.
                     Junction tables are not classes.
  * Audit columns (last_update, modifieddate, rowguid, created/updated timestamps) are
    ignored when deciding whether a table is a junction.
  * --tables restricts the key to those tables; edges kept only if both ends are included.
    Junction status is decided on the full schema, so a junction with one end outside the
    subset is dropped.

Parser: a small tokenizer strips comments (-- , /* */, MySQL #, Oracle 'rem' lines) and
keeps quoted strings intact; statements are split on ';' and on T-SQL 'GO' lines. Only
CREATE TABLE and ALTER TABLE statements are interpreted. No SQL engine is used.
"""
import argparse
import json
import re
import sys
from collections import OrderedDict

AUDIT_COLS = {"last_update", "lastupdate", "modifieddate", "rowguid", "created_at", "updated_at",
              "last_updated", "modified_at"}
CONSTRAINT_WORDS = {"NOT", "NULL", "DEFAULT", "PRIMARY", "REFERENCES", "CONSTRAINT", "UNIQUE",
                    "CHECK", "COLLATE", "AUTO_INCREMENT", "COMMENT", "GENERATED", "ON", "IDENTITY",
                    "CHARACTER", "KEY", "AS", "ENCODE", "SORTKEY", "UNSIGNED"}
IDENT = r'(?:\[[^\]]+\]|`[^`]+`|"[^"]+"|\w+)'
QNAME = rf'({IDENT}(?:\s*\.\s*{IDENT})*)'


def strip_comments(text):
    """Remove comments, keep quoted strings and identifiers intact."""
    out, i, n = [], 0, len(text)
    at_line_start = True
    while i < n:
        c = text[i]
        if c == "\n":
            at_line_start = True
            out.append(c)
            i += 1
            continue
        if at_line_start and re.match(r"(rem|prompt|set|spool|define)(\s|$)", text[i:i + 8], re.I):
            # SQL*Plus directives (Oracle) and session SET lines are not DDL
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c in " \t\r":
            out.append(c)
            i += 1
            continue
        at_line_start = False
        if text.startswith("--", i) or c == "#":
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            out.append(" ")
            continue
        if c in "'\"`":
            # quoted string / identifier; doubled quote is an escape. No backslash escapes
            # (Postgres bytea literals would otherwise swallow the rest of the file).
            j = i + 1
            while j < n:
                if text[j] == c:
                    if j + 1 < n and text[j + 1] == c:
                        j += 2
                        continue
                    break
                j += 1
            out.append(text[i:j + 1])
            i = j + 1
            continue
        if c == "[":
            j = text.find("]", i)
            j = n - 1 if j < 0 else j
            out.append(text[i:j + 1])
            i = j + 1
            continue
        out.append(c)
        i += 1
    return "".join(out)


def split_statements(text):
    text = re.sub(r"(?im)^\s*GO\s*$", ";", text)
    stmts, buf, quote = [], [], None
    for ch in text:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "'\"`":
            quote = ch
            buf.append(ch)
            continue
        if ch == ";":
            stmts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    stmts.append("".join(buf))
    return [re.sub(r"\s+", " ", s).strip() for s in stmts if s.strip()]


def unquote(name):
    name = name.strip()
    parts = re.findall(IDENT, name)
    last = parts[-1] if parts else name
    if len(last) >= 2 and last[0] in "[`\"" and last[-1] in "]`\"":
        last = last[1:-1]
    return last


def split_top(s, sep=","):
    items, depth, quote, buf = [], 0, None, []
    for ch in s:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "'\"`":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch == sep and depth == 0:
            items.append("".join(buf).strip())
            buf = []
            continue
        buf.append(ch)
    if "".join(buf).strip():
        items.append("".join(buf).strip())
    return items


def col_list(s):
    return [unquote(re.split(r"\s+", x.strip())[0]) for x in split_top(s) if x.strip()]


def singular(word):
    w = word
    lw = w.lower()
    if lw.endswith("ies") and len(w) > 3:
        return w[:-3] + "y"
    if lw.endswith(("sses", "ches", "shes", "xes")):
        return w[:-2]
    if lw.endswith("s") and not lw.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def pascal(table):
    """customer_demographics -> CustomerDemographic; InvoiceLine -> InvoiceLine."""
    parts = [p for p in re.split(r"_+", table) if p]
    parts[-1] = singular(parts[-1])
    return "".join(p[0].upper() + p[1:] for p in parts)


class Table:
    def __init__(self, name):
        self.name = name
        self.columns = OrderedDict()  # name -> type
        self.pk = set()
        self.fks = []  # list of (tuple(cols), target_table)
        self.column_fk = set()

    def fk_cols(self):
        return {c for cols, _ in self.fks for c in cols}


def parse_schema(text):
    tables = OrderedDict()
    text = strip_comments(text)
    stmts = split_statements(text)
    for st in stmts:
        m = re.match(rf"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?{QNAME}\s*\(", st, re.I)
        if m:
            name = unquote(m.group(1))
            body_start = m.end()
            depth, j, quote = 1, body_start, None
            while j < len(st) and depth:
                ch = st[j]
                if quote:
                    if ch == quote:
                        quote = None
                elif ch in "'\"`":
                    quote = ch
                elif ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
                j += 1
            body = st[body_start:j - 1]
            t = tables.setdefault(name, Table(name))
            parse_body(t, body)
            continue
        m = re.match(rf"ALTER\s+TABLE\s+(?:ONLY\s+)?(?:IF\s+EXISTS\s+)?{QNAME}\s+(.*)$", st, re.I)
        if m:
            t = tables.setdefault(unquote(m.group(1)), Table(unquote(m.group(1))))
            parse_constraints(t, m.group(2))
    return tables


def parse_body(t, body):
    for item in split_top(body):
        if re.match(r"(CONSTRAINT\s|PRIMARY\s+KEY|FOREIGN\s+KEY|UNIQUE|CHECK|KEY\s|INDEX|FULLTEXT|"
                    r"INDEX\s|UNIQUE\s+KEY)", item, re.I):
            parse_constraints(t, item)
            continue
        m = re.match(rf"({IDENT})\s*(.*)$", item, re.S)
        if not m:
            continue
        col = unquote(m.group(1))
        rest = m.group(2)
        toks = re.findall(r"[^\s()]+(?:\([^)]*\))?", rest)
        type_toks = []
        for tok in toks:
            if tok.upper().split("(")[0] in CONSTRAINT_WORDS:
                break
            type_toks.append(tok)
        ctype = " ".join(type_toks).replace("[", "").replace("]", "").strip() or "computed"
        t.columns[col] = ctype
        if re.search(r"PRIMARY\s+KEY(?!\s*\()", rest, re.I):
            t.pk.add(col)
        mr = re.search(rf"REFERENCES\s+{QNAME}\s*(?:\(([^)]*)\))?", rest, re.I)
        if mr:
            t.fks.append(((col,), unquote(mr.group(1))))


def parse_constraints(t, s):
    for mpk in re.finditer(r"PRIMARY\s+KEY\s*(?:CLUSTERED\s+|NONCLUSTERED\s+)?\(([^)]*)\)", s, re.I):
        t.pk.update(col_list(mpk.group(1)))
    for mfk in re.finditer(rf"FOREIGN\s+KEY\s*(?:{IDENT}\s*)?\(([^)]*)\)\s*REFERENCES\s+{QNAME}",
                           s, re.I):
        cols = tuple(col_list(mfk.group(1)))
        t.fks.append((cols, unquote(mfk.group(2))))


def build_key(tables, subset=None):
    # junction detection on the full schema
    junction = {}
    referenced = {tgt for t in tables.values() for _, tgt in t.fks}
    for name, t in tables.items():
        fks = t.fks
        if len(fks) != 2 or name in referenced:
            continue
        fkcols = t.fk_cols()
        others = [c for c in t.columns if c not in fkcols and c.lower() not in AUDIT_COLS]
        if not others and fkcols and t.fks[0][1] != t.fks[1][1]:
            junction[name] = (t.fks[0][1], t.fks[1][1])
    included = set(tables) if subset is None else set(subset)
    missing = included - set(tables)
    if missing:
        sys.exit(f"tables not in schema: {sorted(missing)}")
    classes = [n for n in tables if n in included and n not in junction]
    nodes, node_of = [], {}
    for i, name in enumerate(classes, 1):
        nid = f"n{i}"
        node_of[name] = nid
        t = tables[name]
        fkcols = t.fk_cols()
        attrs = [f"{c}: {ty}" for c, ty in t.columns.items() if c not in fkcols]
        nodes.append({"id": nid, "type": "class", "label": pascal(name), "label_id": "",
                      "parent": None, "attributes": attrs, "operations": []})
    edges, seen = [], set()

    def add_edge(src, dst, label):
        key = (src, dst, label)
        if key in seen:
            return
        seen.add(key)
        edges.append({"id": f"e{len(edges) + 1}", "type": "association",
                      "source": node_of[src], "target": node_of[dst], "label": label,
                      "label_id": "", "order": None})

    for name in tables:
        t = tables[name]
        if name in junction:
            a, b = junction[name]
            if a in included and b in included:
                add_edge(a, b, name)
            continue
        if name not in included:
            continue
        targets = []
        for _, tgt in t.fks:
            if tgt not in targets:
                targets.append(tgt)
        for tgt in targets:
            if tgt in included and tgt not in junction:
                add_edge(name, tgt, "")
            elif tgt in junction:
                sys.exit(f"FK to junction table {tgt} not supported")
    key = {"diagram_type": "uml_class", "nodes": nodes, "edges": edges}
    return key, junction


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--schema", required=True)
    ap.add_argument("--tables", help="comma-separated table names to include (default all)")
    ap.add_argument("--out", help="write key.json here (default stdout)")
    ap.add_argument("--list", action="store_true", help="list tables, junctions and classes")
    args = ap.parse_args()
    text = open(args.schema, encoding="utf-8", errors="replace").read()
    tables = parse_schema(text)
    if args.list:
        _, junction = build_key(tables)
        for name, t in tables.items():
            kind = "junction" if name in junction else "class"
            fks = ", ".join(f"{','.join(c)}->{x}" for c, x in t.fks)
            print(f"{kind:8} {name:35} cols={len(t.columns):2} pk={sorted(t.pk)} fk=[{fks}]")
        return
    subset = [s.strip() for s in args.tables.split(",")] if args.tables else None
    key, _ = build_key(tables, subset)
    out = json.dumps(key, indent=1, ensure_ascii=False)
    if args.out:
        open(args.out, "w", encoding="utf-8").write(out + "\n")
        print(f"wrote {args.out}: {len(key['nodes'])} nodes, {len(key['edges'])} edges", file=sys.stderr)
    else:
        print(out)


if __name__ == "__main__":
    main()
