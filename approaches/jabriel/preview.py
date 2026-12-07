"""Rough local preview of .drawio files as an HTML page of SVGs (boxes + straight edges).

Not draw.io's renderer: only for checking positions, sizes and containment quickly.
Usage: python approaches/jabriel/preview.py FILE.drawio [...] -o preview.html
"""
import argparse
import html
import re
from pathlib import Path

from lxml import etree


def style_dict(s):
    return dict(p.split("=", 1) for p in (s or "").split(";") if "=" in p)


def svg_for(path):
    root = etree.parse(str(path)).getroot()
    cells = {c.get("id"): c for c in root.iter("mxCell")}
    absb = {}

    def box(cid):
        if cid in absb:
            return absb[cid]
        c = cells[cid]
        g = c.find("mxGeometry")
        x, y = float(g.get("x", 0)), float(g.get("y", 0))
        p = c.get("parent")
        if p in cells and cells[p].get("vertex") == "1":
            px, py, _, _ = box(p)
            x, y = x + px, y + py
        absb[cid] = (x, y, float(g.get("width", 0)), float(g.get("height", 0)))
        return absb[cid]

    parts, W, H = [], 0, 0
    for cid, c in cells.items():
        if c.get("vertex") != "1":
            continue
        x, y, w, h = box(cid)
        W, H = max(W, x + w), max(H, y + h)
        st = style_dict(c.get("style"))
        t = st.get("dgType", "")
        label = html.escape(re.sub(r"<[^>]+>", " ", html.unescape(c.get("value") or "")))
        fill = st.get("fillColor", "#ffffff")
        if fill == "#000000":
            fill = "#333"
        rx = w / 2 if "ellipse" in (c.get("style") or "") else 6
        if "rhombus" in (c.get("style") or ""):
            shape = (f'<polygon points="{x + w/2},{y} {x + w},{y + h/2} {x + w/2},{y + h} {x},{y + h/2}" '
                     f'fill="{fill}" stroke="#555"/>')
        else:
            dash = ' stroke-dasharray="4 3"' if st.get("shape") == "umlLifeline" else ""
            shape = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
                     f'fill-opacity="0.85" stroke="#555"{dash}/>')
        ty = y + 14 if st.get("container") == "1" or st.get("shape") == "umlLifeline" else y + h / 2 + 4
        tx = x + (16 if st.get("horizontal") == "0" else w / 2)
        rot = f' transform="rotate(-90 {tx} {y + h / 2})"' if st.get("horizontal") == "0" else ""
        if st.get("horizontal") == "0":
            ty = y + h / 2
        if st.get("verticalLabelPosition") == "bottom":
            ty = y + h + 12
        parts.append(shape + f'<text x="{tx}" y="{ty}" font-size="11" text-anchor="middle"{rot}>'
                     f'{label}</text><title>{t}</title>')
    for cid, c in cells.items():
        if c.get("edge") != "1" or c.get("source") not in absb or c.get("target") not in absb:
            continue
        st = style_dict(c.get("style"))
        sx, sy, sw, sh = absb[c.get("source")]
        tx_, ty_, tw, th = absb[c.get("target")]
        if "exitY" in st:
            y1, y2 = sy + sh * float(st["exitY"]), ty_ + th * float(st["entryY"])
            x1, x2 = sx + sw * float(st["exitX"]), tx_ + tw * float(st["entryX"])
        else:
            x1, y1, x2, y2 = sx + sw / 2, sy + sh / 2, tx_ + tw / 2, ty_ + th / 2
        dash = ' stroke-dasharray="5 4"' if st.get("dashed") == "1" else ""
        label = html.escape(c.get("value") or "")
        way = [(float(p.get("x")), float(p.get("y"))) for p in c.iter("mxPoint")
               if p.getparent().tag == "Array"]
        pts = [(x1, y1)] + way + [(x2, y2)]
        if way:   # leave/enter the boxes toward the first/last waypoint
            pts[0] = (sx + sw / 2, sy + sh / 2)
            pts[-1] = (tx_ + tw / 2, ty_ + th / 2)
        mid = pts[len(pts) // 2 - 1], pts[len(pts) // 2]
        lx, ly = (mid[0][0] + mid[1][0]) / 2, (mid[0][1] + mid[1][1]) / 2
        parts.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="#2266aa" '
                     f'marker-end="url(#a)"{dash}><title>{st.get("dgType")}</title></polyline>'
                     + (f'<text x="{lx}" y="{ly - 3}" font-size="10" fill="#2266aa">{label}</text>' if label else ""))
    defs = ('<defs><marker id="a" markerWidth="8" markerHeight="8" refX="8" refY="4" orient="auto">'
            '<path d="M0,0 L8,4 L0,8" fill="none" stroke="#2266aa"/></marker></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W + 40}" height="{H + 40}" '
            f'font-family="sans-serif">{defs}{"".join(parts)}</svg>')


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("-o", "--out", default="preview.html")
    a = ap.parse_args()
    body = "".join(f"<h3>{html.escape(Path(f).name)}</h3>{svg_for(f)}" for f in a.files)
    Path(a.out).write_text(f"<!doctype html><meta charset='utf-8'><body style='font-family:sans-serif'>{body}</body>",
                           encoding="utf-8")
    print(a.out)
