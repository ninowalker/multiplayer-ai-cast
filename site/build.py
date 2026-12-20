#!/usr/bin/env python3
"""Render the page from CAST.md. CAST.md is the source for every table, rule and scenario step."""
import html
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"

# One generic glyph per name (Phosphor icon names). Names without one get DEFAULT_ICON.
ICONS = {
    "Alice": "crown", "Bob": "pencil-simple", "Carol": "eye",
    "Igor": "flask", "Pinky": "mouse-simple", "Ra": "sun", "Thing": "hand",
    "Minions": "users-three", "Lucien": "books", "Tock": "clock", "Cerberus": "dog",
    "Sphinx": "question", "Thoth": "feather", "Horus": "eyes", "Osiris": "scales",
    "Monty": "money", "Homer": "hamburger", "Marthe": "mask-happy",
    "Black Knight": "sword", "Beavis": "fire", "HAL": "record", "Gru": "rocket",
    "Brain": "brain", "Dogbert": "gavel", "Mallory": "detective", "Gollum": "fish",
    "Etta": "vault", "Boris & Natasha": "binoculars",
}
DEFAULT_ICON = "user-circle"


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


def icon(name):
    return ICONS.get(name, DEFAULT_ICON)


def card(row, i, cls=""):
    name = row["name"]
    kind = row.get("kind", "person")
    desc = row.get("role") or row.get("failure")
    ref = row.get("reference", "")
    ref_html = f'<p class="ref">{inline(ref)}</p>' if ref else ""
    return (
        f'<li class="card reveal {cls}" style="--i:{i % 6}">'
        f'<span class="glyph" aria-hidden="true"><i class="ph ph-{icon(name)}"></i></span>'
        f'<div class="card-body"><p class="card-top"><span class="card-name">{esc(name)}</span>'
        f'<span class="tag">{esc(kind)}</span></p>'
        f'<p class="card-desc">{inline(desc)}</p>{ref_html}</div></li>'
    )


def scenario(steps, cast, sid, label, bad):
    names = sorted(cast, key=len, reverse=True)
    pat = re.compile(r"(?<![\w])(" + "|".join(re.escape(n) for n in names) + r")(?![\w])")
    parsed, roster = [], []
    for raw in steps:
        fail = raw.startswith("**") and raw.endswith("**")
        text = raw.strip("*")
        found = []
        for m in pat.finditer(text):
            if m.group(1) not in found:
                found.append(m.group(1))
        assert found, f"no cast name in step: {raw}"
        pm = re.search(r",\s+(?:still\s+)?for\s+(" + "|".join(re.escape(n) for n in names) + r")\b", text)
        principal = pm.group(1) if pm else ""
        for n in found:
            if n not in roster:
                roster.append(n)
        marked = pat.sub(lambda m: f'<span class="who">{esc(m.group(1))}</span>', esc(text))
        parsed.append(dict(actor=found[0], principal=principal, mentions=found[1:], fail=fail, html=marked))
    chips = "".join(
        f'<li class="chip{" bad" if n in bad else ""}" data-name="{esc(n)}"><i class="ph ph-{icon(n)}" aria-hidden="true"></i><span>{esc(n)}</span></li>'
        for n in roster
    )
    items = []
    for i, p in enumerate(parsed):
        a = p["actor"]
        attrs = (
            f'data-actor="{esc(a)}" data-kind="{esc(cast[a])}" data-icon="{icon(a)}" '
            f'data-principal="{esc(p["principal"])}" data-mentions="{esc("|".join(p["mentions"]))}"'
            + (' data-fail="1"' if p["fail"] else "") + (' data-bad="1"' if a in bad else "")
        )
        flag = '<p class="flag"><i class="ph ph-warning" aria-hidden="true"></i> This is the step that goes wrong</p>' if p["fail"] else ""
        items.append(
            f'<li class="step{" fail" if p["fail"] else ""}" {attrs}>'
            f'<span class="step-n">{i + 1:02d}</span><div><p class="step-text">{p["html"]}</p>{flag}</div></li>'
        )
    return (
        f'<div class="scrolly" id="{sid}"><div class="stage" aria-hidden="true">'
        f'<p class="stage-label">{esc(label)}</p><ul class="roster">{chips}</ul>'
        f'<div class="now"><span class="now-glyph"><i class="ph"></i></span>'
        f'<div><p class="now-name"></p><p class="now-kind"></p></div></div>'
        f'<p class="stage-foot"><span class="count"></span><span class="alarm">'
        f'<i class="ph ph-warning"></i> unreported change</span></p></div>'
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

    bad = {r["name"] for r in fails}
    fail_intro = blocks(sec["Failure modes"])[0]
    areas = []
    for r in fails:
        if r["area"] not in areas:
            areas.append(r["area"])
    fail_html = "".join(
        f'<div class="area"><h3 class="reveal">{esc(a)}</h3><ul class="grid">'
        + "".join(card(r, i, "bad") for i, r in enumerate(x for x in fails if x["area"] == a))
        + "</ul></div>"
        for a in areas
    )

    rules = []
    for i, item in enumerate(olist(sec["Rules"])):
        m = re.match(r"\*\*(.+?)\*\*\s*(.*)$", item)
        assert m, f"rule without a bold lead: {item}"
        rules.append(
            f'<li class="rule reveal" style="--i:{i}"><span class="rule-n">{i + 1}</span>'
            f'<div><h3>{inline(m.group(1)).rstrip(".")}</h3><p>{inline(m.group(2))}</p></div></li>'
        )

    sb = blocks(sec["Writing a scenario"])
    lists = [b for b in sb if re.match(r"^\d+\.", b)]
    paras = [b for b in sb if not re.match(r"^\d+\.", b)]
    assert len(lists) == 2 and len(paras) == 4, "scenario section changed shape"

    slots = {
        "COUNT_PEOPLE": str(len(people)),
        "COUNT_AGENTS": str(len(agents)),
        "COUNT_FAILS": str(len(fails)),
        "WALL": "".join(
            f'<span class="tile{" bad" if n in {r["name"] for r in fails} else ""}" style="--i:{i}" title="{esc(n)}">'
            f'<i class="ph ph-{icon(n)}" aria-hidden="true"></i></span>'
            for i, n in enumerate(cast)
        ),
        "PEOPLE": "".join(card(r, i) for i, r in enumerate(people)),
        "AGENTS": "".join(card(r, i) for i, r in enumerate(agents)),
        "FAIL_INTRO": inline(fail_intro),
        "FAILS": fail_html,
        "RULES": "".join(rules),
        "SCENARIO_QUESTION": inline(paras[1]),
        "SCENARIO_OK": scenario(olist(lists[0]), cast, "happy", "The happy path", bad),
        "SCENARIO_FAIL_LEAD": inline(paras[2]),
        "SCENARIO_FAIL": scenario(olist(lists[1]), cast, "failure", "The failure", bad),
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
    for f in ("site/404.html", "CAST.md", "llms.txt"):
        shutil.copy(ROOT / f, OUT / pathlib.Path(f).name)
    (OUT / ".nojekyll").write_text("")
    print(f"built {OUT / 'index.html'}: {len(people)} people, {len(agents)} agents, {len(fails)} failure modes")


if __name__ == "__main__":
    sys.exit(main())
