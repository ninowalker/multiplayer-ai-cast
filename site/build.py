#!/usr/bin/env python3
"""Render the page from CAST.md. CAST.md is the source for every table, rule and scenario step."""
import html
import math
import pathlib
import re
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import flows  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
NODE_H = 44


def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    """Escape, then drop markdown emphasis. The page uses no italics."""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\*(.+?)\*", r"\1", s)


def sections(md):
    out, name = {}, None
    for line in md.splitlines():
        m = re.match(r"^## (.+)$", line)
        if m:
            name = m.group(1).strip()
            out[name] = []
        elif name:
            out[name].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def blocks(text):
    return [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]


def table(text):
    rows = [l for l in text.splitlines() if l.startswith("|")]
    assert len(rows) >= 3, "table not found"
    cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    head = [h.lower() for h in cells(rows[0])]
    return [dict(zip(head, cells(r))) for r in rows[2:]]


def olist(block):
    items = re.findall(r"^\d+\.\s+(.*)$", block, re.M)
    assert items, "ordered list not found"
    return items


# ---------- diagrams ----------

def node_w(label):
    return max(76, int(len(label) * 10.6) + 34)


def clip(cx, cy, tx, ty, hw, hh, gap=7):
    dx, dy = tx - cx, ty - cy
    d = math.hypot(dx, dy) or 1
    s = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    return cx + dx * s + dx / d * gap, cy + dy * s + dy / d * gap


def diagram(spec, cast, stepped=False):
    pos = {}
    for name, x, y, kind in spec["nodes"]:
        if kind != "res":
            assert name in cast, f"diagram node is not a cast name: {name}"
        pos[name] = (x, y, kind, node_w(name))
    first = {}
    edges_svg = []
    n = 0
    for a, b, label, o in spec["edges"]:
        n += 0 if o.get("same") else 1
        ax, ay, _, aw = pos[a]
        bx, by, _, bw = pos[b]
        first.setdefault(a, n)
        first.setdefault(b, n)
        curve = o.get("curve", 0)
        mx, my = (ax + bx) / 2, (ay + by) / 2
        if curve:
            d = math.hypot(bx - ax, by - ay) or 1
            px, py = -(by - ay) / d, (bx - ax) / d
            cx, cy = mx + px * curve * 2, my + py * curve * 2
            sx, sy = clip(ax, ay, cx, cy, aw / 2, NODE_H / 2)
            ex, ey = clip(bx, by, cx, cy, bw / 2, NODE_H / 2, gap=9)
            path = f"M{sx:.1f},{sy:.1f} Q{cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}"
            lx, ly = 0.25 * sx + 0.5 * cx + 0.25 * ex, 0.25 * sy + 0.5 * cy + 0.25 * ey
            ang = math.atan2(ey - cy, ex - cx)
        else:
            sx, sy = clip(ax, ay, bx, by, aw / 2, NODE_H / 2)
            ex, ey = clip(bx, by, ax, ay, bw / 2, NODE_H / 2, gap=9)
            path = f"M{sx:.1f},{sy:.1f} L{ex:.1f},{ey:.1f}"
            lx, ly = (sx + ex) / 2, (sy + ey) / 2
            ang = math.atan2(ey - sy, ex - sx)
        tip = (ex + math.cos(ang) * 2, ey + math.sin(ang) * 2)
        left = (ex - math.cos(ang - 0.42) * 12, ey - math.sin(ang - 0.42) * 12)
        right = (ex - math.cos(ang + 0.42) * 12, ey - math.sin(ang + 0.42) * 12)
        head = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in (tip, left, right))
        horizontal = abs(by - ay) < abs(bx - ax) * 0.3
        dx = o.get("dx", 0)
        dy = o.get("dy", -12 if horizontal else 4)
        anchor = o.get("anchor", "middle")
        cls = "edge" + (" deleg" if o.get("deleg") else "") + (" bad" if o.get("bad") else "")
        num = f'<tspan class="n">{n}</tspan> ' if stepped else ""
        lab = ""
        if label:
            text = esc(label)
            text = re.sub(r"(for \w+)$", r'<tspan class="for">\1</tspan>', text)
            lab = f'<text class="lab" x="{lx + dx:.1f}" y="{ly + dy:.1f}" text-anchor="{anchor}">{num}{text}</text>'
        under = f'<path class="hl" d="{path}" pathLength="1"/>' if o.get("deleg") else ""
        edges_svg.append(
            f'<g class="{cls}" data-step="{n}" data-a="{esc(a)}" data-b="{esc(b)}">{under}'
            f'<path class="ln" d="{path}" pathLength="1"/><polygon class="hd" points="{head}"/>{lab}</g>'
        )
    nodes_svg = []
    roles = spec.get("roles", {})
    zones = "".join(
        f'<g class="zone"><rect x="{zx}" y="{zy}" width="{zw}" height="{zh}"/>'
        f'<text x="{zx + 2}" y="{zy - 10}">{esc(zl)}</text></g>'
        for zl, zx, zy, zw, zh in spec.get("zones", [])
    )
    for name, (x, y, kind, w) in pos.items():
        stack = ""
        if kind == "swarm":
            stack = "".join(
                f'<rect class="back" x="{x - w / 2 + k:.1f}" y="{y - NODE_H / 2 - k:.1f}" width="{w}" height="{NODE_H}"/>'
                for k in (10, 5)
            )
        nodes_svg.append(
            f'<g class="node {kind}" data-name="{esc(name)}" data-first="{first.get(name, 1)}">{stack}'
            f'<rect x="{x - w / 2:.1f}" y="{y - NODE_H / 2:.1f}" width="{w}" height="{NODE_H}"/>'
            f'<text x="{x}" y="{y + 6}" text-anchor="middle">{esc(name)}</text>'
            + (
                f'<text class="role" x="{x}" y="{y - NODE_H / 2 - 12 if y < spec["h"] * 0.7 else y + NODE_H / 2 + 22}" '
                f'text-anchor="middle">{esc(roles[name])}</text>'
                if name in roles else ""
            )
            + "</g>"
        )
    return (
        f'<svg class="flow" viewBox="0 0 {spec["w"]} {spec["h"]}" role="img" '
        f'aria-label="{esc(spec.get("title", "Flow diagram"))}">{zones}{"".join(edges_svg)}{"".join(nodes_svg)}</svg>'
    )


def figures(specs, cast, cls=""):
    return "".join(
        f'<figure class="fig reveal {cls}"><h3>{esc(s["title"])}</h3>{diagram(s, cast)}'
        f'<figcaption>{esc(s["caption"])}</figcaption></figure>'
        for s in specs
    )


# ---------- cast index ----------

def index(rows, cls="", bad=()):
    out = []
    for r in rows:
        kind = r.get("kind", "person")
        desc = r.get("role") or r.get("failure")
        ref = r.get("reference", "")
        out.append(
            f'<li class="entry reveal {cls}{" bad" if r["name"] in bad else ""}"><h3 class="name">{esc(r["name"])}</h3>'
            f'<p class="kind">{esc(kind)}</p><p class="desc">{inline(desc)}</p>'
            f'<p class="ref">{inline(ref)}</p></li>'
        )
    return "".join(out)


# ---------- scenarios ----------

def scenario(steps, cast, spec, sid, bad):
    names = sorted(cast, key=len, reverse=True)
    pat = re.compile(r"(?<![\w])(" + "|".join(re.escape(n) for n in names) + r")(?![\w])")
    lead = [e for e in spec["edges"] if not e[3].get("same")]
    assert len(steps) == len(lead), f"{sid}: {len(steps)} steps in CAST.md, {len(lead)} in flows.py"
    items = []
    for i, raw in enumerate(steps):
        fail = raw.startswith("**") and raw.endswith("**")
        text = raw.strip("*")
        m = pat.search(text)
        assert m, f"no cast name in step: {raw}"
        assert m.group(1) == lead[i][0], f"{sid} step {i + 1}: CAST.md actor {m.group(1)}, flows.py edge from {lead[i][0]}"
        marked = pat.sub(lambda k: f'<span class="who{" bad" if k.group(1) in bad else ""}">{esc(k.group(1))}</span>', esc(text))
        flag = '<p class="flag">This is the step that goes wrong.</p>' if fail else ""
        items.append(
            f'<li class="step{" fail" if fail else ""}"{" data-fail" if fail else ""}>'
            f'<span class="step-n">{i + 1}</span><div><p class="step-text">{marked}</p>{flag}</div></li>'
        )
    return (
        f'<div class="scrolly" id="{sid}"><div class="stage">{diagram(spec, cast, stepped=True)}'
        f'<p class="legend"><span class="k person">a person</span><span class="k agent">an agent</span>'
        f'<span class="k res">a resource</span><span class="k deleg">acting for someone</span>'
        f'{"<span class=k-bad>a failure mode</span>" if sid == "failure" else ""}</p></div>'
        f'<ol class="steps">{"".join(items)}</ol></div>'
    )


def main():
    md = (ROOT / "CAST.md").read_text()
    sec = sections(md)
    people = table(sec["People"])
    agents = table(sec["Agents"])
    fails = table(sec["Failure modes"])
    cast = {r["name"]: "person" for r in people}
    cast.update({r["name"]: r["kind"] for r in agents})
    cast.update({r["name"]: r["kind"] for r in fails})
    villains = {r["name"] for r in people if "well intentioned" not in r["role"]}
    bad = {r["name"] for r in fails} | villains

    areas = []
    for r in fails:
        if r["area"] not in areas:
            areas.append(r["area"])
    fail_html = "".join(
        f'<div class="area"><h3 class="area-h reveal">{esc(a)}</h3><ul class="index">'
        + index([x for x in fails if x["area"] == a], "bad")
        + "</ul></div>"
        for a in areas
    )

    rules = []
    for i, item in enumerate(olist(sec["Rules"])):
        m = re.match(r"\*\*(.+?)\*\*\s*(.*)$", item)
        assert m, f"rule without a bold lead: {item}"
        rules.append(
            f'<li class="rule reveal"><span class="numeral" aria-hidden="true">{i + 1}</span>'
            f'<div><h3>{inline(m.group(1)).rstrip(".")}</h3><p>{inline(m.group(2))}</p></div></li>'
        )

    sb = blocks(sec["Writing a scenario"])
    lists = [b for b in sb if re.match(r"^\d+\.", b)]
    paras = [b for b in sb if not re.match(r"^\d+\.", b)]
    assert len(lists) == 2 and len(paras) == 4, "scenario section changed shape"

    slots = {
        "COVER": diagram(flows.HAPPY, cast),
        "MAP": diagram(flows.MAP, cast),
        "FLOWS": figures(flows.SMALL, cast),
        "FAIL_FLOWS": figures(flows.FAILS, cast, "bad"),
        "PEOPLE": index(people, bad=villains),
        "PEOPLE_NOTE": inline(blocks(sec["People"])[-1]),
        "AGENTS": index(agents),
        "AGENT_NOTE": inline(blocks(sec["Agents"])[0]),
        "FAIL_INTRO": inline(blocks(sec["Failure modes"])[0]),
        "FAIL_OUTRO": inline(blocks(sec["Failure modes"])[-1]),
        "FAILS": fail_html,
        "RULES": "".join(rules),
        "SCENARIO_QUESTION": inline(paras[1]),
        "SCENARIO_OK": scenario(olist(lists[0]), cast, flows.HAPPY, "happy", bad),
        "SCENARIO_FAIL_LEAD": inline(paras[2]),
        "SCENARIO_FAIL": scenario(olist(lists[1]), cast, flows.FAILURE, "failure", bad),
        "SCENARIO_CLOSE": inline(paras[3]),
    }
    page = (ROOT / "site" / "template.html").read_text()
    for k, v in slots.items():
        assert f"<!--@{k}-->" in page, f"slot missing in template: {k}"
        page = page.replace(f"<!--@{k}-->", v)
    left = re.findall(r"<!--@\w+-->", page)
    assert not left, f"unfilled slots: {left}"

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    (OUT / "index.html").write_text(page)
    for f in ("site/404.html", "site/og.png", "CAST.md", "llms.txt"):
        shutil.copy(ROOT / f, OUT / pathlib.Path(f).name)
    (OUT / ".nojekyll").write_text("")
    print(f"built {OUT / 'index.html'}: {len(people)} people, {len(agents)} agents, {len(fails)} failure modes")


if __name__ == "__main__":
    sys.exit(main())
