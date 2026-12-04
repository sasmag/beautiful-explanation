"""Build the two trainer files of action kit 1 from markdown.

    python3 -I build/build_pruefbogen.py      (or build/build_pages.py, which also checks links)

1. trainer-pruefbogen.md -> trainer-pruefbogen.html: the trainer's questions D1-D17 (owner decision 6.2, the active
   trigger). Every item has an exclusive status (radio buttons; "genau eins ankreuzen" on paper), an answer field, and
   the page can copy or download all answers as text (review 2, fix 10). Learner pages link here (#D1 ... #D17).
2. trainer-schluessel.md -> trainer-schluessel.html: the check's draft keys, rationales and option notes (Teil A,
   filled from DATA in pruefung.src.html, so the trainer sees the learners' exact wording), the C5 rubric (Teil B) and
   the drill resolutions (Teil C). No page links here (review 2, fix 1: the keys were one click from the lesson).

"Zurück an" on the sheet is filled from RETURN below by whoever sends the kit. While it is empty the sheet prints blank
lines to fill in by hand; no name is invented. Both pages are inlined with the shared inline.py.
v2: review 1 fixes 1, 3, 7, 9. v3: review 2 fixes 1, 10, 11.
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile

KIT = "/home/user/beautiful-explanation/experiments/2026-12-action-kit-1"
SHARED = "/home/user/beautiful-explanation/experiments/2026-12-first-four/shared"

# Filled in by the person who sends the kit to a trainer (name, channel such as an e-mail address, date "bis ...").
RETURN = {"name": "", "channel": "", "by": ""}

_src = open(f"{KIT}/pruefung.src.html", encoding="utf-8").read()
_m = re.search(r"\nconst DATA = (\{.*?\n\});", _src, re.S)
DATA = json.loads(subprocess.run(["node", "-e", "const DATA = " + _m.group(1) + "; process.stdout.write(JSON.stringify(DATA));"],
                                 capture_output=True, text=True, check=True).stdout)
FLOOR_NAME = {"sandwich": "Lob-Sandwich", "person": "Urteil über die Person"}
# Questions to the trainer about single items (shown in Teil A of the trainer key, not on the learner-reachable sheet).
ITEM_Q = {
    "C1": "Ist D (erst Daten sammeln) vertretbar, wenn keine Zahlen vorliegen? In dieser Situation ist die Quote bekannt.",
    "C3": "Der Schlüssel folgt der Wahl der erfahrenen Führungskraft: den Rückzug ansprechen, nicht drängen und keine Pause. In anderen Schulen sind B und C vertretbar. Ist das auch Ihre Linie?",
    "C4": "Ist die Frage nach dem Unterschied zu den zwei Kollegen erlaubt, oder ist sie schon ein Vergleich, der Abwehr auslöst? Welche zweite Antwort wäre vertretbar?",
}


def anhang_a():
    out = []
    for n, it in enumerate(DATA["items"], 1):
        out.append(f'<div class="ck-item" id="A-{it["id"]}"><h3>{it["id"]} · Situation {n} <span class="dref">(D1.{n})</span></h3>')
        out.append('<p class="stem">' + " ".join(html.escape(s) for s in it["stem"]) + "</p>")
        out.append('<table class="plain-t"><thead><tr><th class="l">Antwort</th><th class="t">Wortlaut</th>'
                   '<th class="n">Hinweis nach dieser Wahl</th></tr></thead><tbody>')
        for letter, text in it["options"]:
            if letter == it["key"]:
                lab, note = f"<b>{letter}</b> Schlüssel-Entwurf", "– (Lernende sehen die Begründung)"
            else:
                lab, note = letter, html.escape(it["notes"].get(letter, ""))
                if letter in it["floor"]:
                    lab += f' · nie gewertet ({FLOOR_NAME[it["floor"][letter]]})'
            out.append(f'<tr><th class="l" data-h="Antwort">{lab}</th><td class="t" data-h="Wortlaut">{html.escape(text)}</td>'
                       f'<td class="n" data-h="Hinweis nach dieser Wahl">{note}</td></tr>')
        out.append("</tbody></table>")
        out.append(f'<p class="why"><b>Begründung, die alle sehen:</b> {html.escape(it["rationale"])}</p>')
        if it["id"] in ITEM_Q:
            out.append(f'<p class="iq"><b>Frage an Sie:</b> {html.escape(ITEM_Q[it["id"]])}</p>')
        out.append("</div>")
    return "\n".join(out)


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)
    return s


def return_html():
    def field(v, hint):
        return f"<b>{html.escape(v)}</b>" if v else f'<span class="blank">{hint}</span>'
    return (field(RETURN["name"], "Name") + ", per " + field(RETURN["channel"], "E-Mail oder Kanal") +
            ", bis " + field(RETURN["by"], "Datum"))


def row_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    lines = md.split("\n")
    title = lines[0].lstrip("# ").strip()
    meta, i = [], 1
    while i < len(lines) and lines[i].strip() == "":
        i += 1
    while i < len(lines) and lines[i].strip():
        for part in lines[i].strip().split(" · "):
            m = re.match(r"\*\*(.+?):\*\*\s*(.*)", part.strip())
            if m:
                meta.append((m.group(1), m.group(2)))
        i += 1
    sections = [("__intro__", [])]
    para = []

    def flush():
        if para:
            sections[-1][1].append(("p", " ".join(para)))
        para.clear()

    while i < len(lines):
        l = lines[i]
        if l.startswith("## "):
            flush()
            sections.append((l[3:].strip(), []))
        elif l.startswith("|"):
            flush()
            tbl = []
            while i < len(lines) and lines[i].startswith("|"):
                tbl.append(row_cells(lines[i]))
                i += 1
            sections[-1][1].append(("table", tbl[0], tbl[2:]))
            continue
        elif l.strip() == "":
            flush()
        else:
            para.append(l.strip())
        i += 1
    flush()
    return title, meta, sections


def ditem(hdr, r):
    """One trainer item: number, where / situation, draft, question, exclusive status, answer field."""
    st_i = hdr.index("Status")
    nr = r[0]
    rid = nr.replace(".", "-")
    labels = [x.strip() for x in r[st_i].split("☐") if x.strip()]
    cells = {hdr[k]: c for k, c in enumerate(r) if k not in (0, st_i)}
    out = [f'<div class="ditem" id="{rid}">']
    where = cells.get("Wo im Kit (dort kommt Ihre Antwort hin)")
    sit = cells.get("Situation (konstruiert)")
    out.append(f'<p class="dhead"><b class="nr">{html.escape(nr)}</b> '
               + (f'<span class="where">→ {inline(where)}</span>' if where else f'<span class="sit">{inline(sit)}</span>') + "</p>")
    for h, cls in (("Entwurf jetzt", "draft"), ("Frage an Sie", "q")):
        c = cells.get(h)
        if c and c != "–":
            out.append(f'<p class="{cls}"><span class="lbl">{html.escape(h)}</span>{inline(c)}</p>')
    out.append(f'<fieldset class="stat"><legend class="lbl">Status, genau eins ankreuzen</legend>'
               + "".join(f'<label><input type="radio" name="st-{rid}" value="{html.escape(l)}"> {html.escape(l)}</label>' for l in labels)
               + "</fieldset>")
    out.append(f'<label class="ans" for="ans-{rid}"><span class="lbl">Ihre Antwort oder Fassung</span></label>'
               f'<textarea id="ans-{rid}" name="ans-{rid}" rows="2"></textarea>')
    out.append("</div>")
    return "".join(out)


def render(sections, appendix_break=False):
    out = []
    for head, items in sections:
        if head == "__intro__":
            out.append('<section class="intro">' + "".join(f"<p>{inline(t)}</p>" for k, t in items if k == "p") + "</section>")
            continue
        m = re.match(r"(D\d+)\b", head)
        sid = m.group(1) if m else re.sub(r"\W+", "-", head.lower()).strip("-")
        out.append(f'<section id="s-{sid}" class="sec">')
        h = inline(head).replace(" · ", ' <span class="dot">·</span> ')
        out.append(f'<h2{" id=" + chr(34) + sid + chr(34) if m and sid != "D2" else ""}>{h}</h2>')
        for it in items:
            if it[0] == "p" and it[1].strip() == "{{ANHANG_A}}":
                out.append(anhang_a())
            elif it[0] == "p":
                out.append(f"<p>{inline(it[1])}</p>")
            elif "Status" not in it[1]:
                hdr, rows = it[1], it[2]
                out.append('<table class="plain-t rub"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in hdr) + "</tr></thead><tbody>")
                for r in rows:
                    out.append("<tr>" + "".join((f'<th data-h="{html.escape(hdr[k])}">' if k == 0 else f'<td data-h="{html.escape(hdr[k])}">')
                                                + inline(c) + ("</th>" if k == 0 else "</td>") for k, c in enumerate(r)) + "</tr>")
                out.append("</tbody></table>")
            else:
                hdr, rows = it[1], it[2]
                cls = "dlist d1" if sid == "D1" else "dlist"
                out.append(f'<div class="{cls}">' + "".join(ditem(hdr, r) for r in rows) + "</div>")
        out.append("</section>")
    return "".join(out)


CSS = r"""
  .sheet { max-width: calc(var(--measure) * var(--w-wide)); margin: 0 auto; padding: 0 var(--gutter) 3em; }
  .sheet h1 { font-size: 1.6em; margin: 1em 0 0.3em; }
  .kicker { font-size: var(--label-size); color: var(--ink-soft); font-variant-caps: all-small-caps; letter-spacing: 0.05em; margin: 1.2em 0 0; }
  p.meta { font-size: 0.9rem; margin: 0 0 0.8em; }
  p.meta span { margin-right: 1.2em; }
  p.meta b { color: var(--ink-head); }
  .intro p { font-size: 0.95rem; line-height: 1.5; margin-bottom: 0.5em; }
  dl.meta div { display: flex; gap: 0.4em; }
  dl.meta dt { font-weight: 700; color: var(--ink-head); white-space: nowrap; }
  dl.meta dd { margin: 0; }
  .sec h2 { font-size: 1.15em; margin: 1.5em 0 0.4em; padding-top: 0.3em; border-top: 2px solid var(--ink-head); }
  .sec h2 .dot { color: var(--ink-soft); }
  .sec p { font-size: 0.95rem; line-height: 1.5; margin-bottom: 0.6em; }
  .lbl { display: block; font-size: 0.74rem; font-variant-caps: all-small-caps; letter-spacing: 0.05em; color: var(--ink-soft); }
  .cards { display: grid; grid-template-columns: 1fr 1fr; gap: 0.8em; margin: 0.6em 0 0.8em; }
  .card { border: 1px solid var(--rule); border-top: 3px solid var(--ink-head); background: var(--ground-raised); padding: 0.5em 0.7em 0.6em; border-radius: 0 0 var(--radius) var(--radius); }
  .card h3 { font-size: 0.95rem; line-height: 1.35; margin: 0 0 0.4em; }
  .card h3 .nr { display: inline-block; font-size: 0.8rem; border: 1px solid var(--ink-head); border-radius: var(--radius); padding: 0 0.3em; margin-right: 0.2em; }
  .card p { font-size: 0.86rem; line-height: 1.4; margin: 0 0 0.35em; }
  .card p.key { border-left: 3px dashed var(--ink-head); padding-left: 0.45em; }
  .card p.write { border-bottom: 1px solid var(--context); padding-bottom: 2.4em; margin-top: 0.4em; }
  .st { display: inline-flex; align-items: center; gap: 0.3em; margin-right: 0.9em; white-space: nowrap; font-size: 0.86rem; }
  .box { flex: none; display: inline-block; width: 0.85em; height: 0.85em; border: 1.2px solid var(--ink-head); border-radius: 2px; }
  table.items { width: 100%; border-collapse: collapse; font-size: 0.84rem; line-height: 1.38; margin: 0.4em 0 0.8em; }
  table.items th, table.items td { text-align: left; vertical-align: top; padding: 0.35em 0.45em 0.4em 0; border-top: 1px solid var(--rule); }
  table.items thead th { font-size: 0.74rem; font-weight: 400; color: var(--ink-soft); font-variant-caps: all-small-caps; letter-spacing: 0.05em; border-top: 0; }
  table.items tbody th { font-weight: 700; color: var(--ink-head); white-space: nowrap; }
  table.items { table-layout: fixed; }
  table.items .nr { width: 4.6em; } table.items .where { width: 15%; } table.items .draft { width: 40%; } table.items .q { width: auto; }
  .stline { display: block; margin-top: 0.25em; }
  .stline .st { margin-right: 0.8em; }
  table.d1 .sit { width: 24%; } table.d1 .key { width: 25%; } table.d1 .oth { width: 24%; } table.d1 .why { width: auto; }
  table.items td.q { color: var(--ink-head); }
  code { font-family: var(--font-mono); font-size: 0.85em; }
  .foot { font-size: 0.8rem; color: var(--ink-soft); border-top: 1px solid var(--rule); margin-top: 1.2em; padding-top: 0.4em; }
  .foot p { margin: 0 0 0.3em; }
  .tools { font-size: var(--label-size); margin: 0.2em 0 0.8em; }
  .tools button { font: inherit; color: var(--ink); background: var(--ground-raised); cursor: pointer; border: 1px solid var(--context); border-radius: var(--radius); padding: 0.2em 0.7em; }
  table.dlist, table.dlist tbody, table.dlist tr, table.dlist th, table.dlist td { display: block; width: auto; }
  table.dlist thead { display: none; }
  table.dlist .nr, table.dlist .where, table.dlist .draft, table.dlist .q { width: auto; }
  table.dlist tbody { columns: 2; column-gap: 6mm; }
  table.dlist tr { break-inside: avoid; border-top: 1px solid var(--rule); padding: 0.25em 0 0.35em; }
  table.dlist th, table.dlist td { border: 0; padding: 0; }
  table.dlist th.nr, table.dlist td.where { display: inline; font-weight: 700; color: var(--ink-head); }
  table.dlist td.where { font-weight: 400; color: var(--ink-soft); margin-left: 0.4em; }
  table.dlist td.where::before { content: "→ "; }
  table.dlist td.draft::before, table.dlist td.q::before { content: attr(data-h) ": "; font-size: 0.9em; font-variant-caps: all-small-caps; letter-spacing: 0.05em; color: var(--ink-soft); }
  table.dlist td.draft { margin-top: 0.1em; }
  table.dlist.single tbody { columns: 1; }
  table.dlist td.sit, table.dlist td.key, table.dlist td.oth, table.dlist td.why { width: auto; margin-top: 0.1em; }
  table.dlist td.sit::before, table.dlist td.key::before, table.dlist td.oth::before, table.dlist td.why::before, table.dlist.single td.where::before { content: attr(data-h) ": "; font-size: 0.9em; font-variant-caps: all-small-caps; letter-spacing: 0.05em; color: var(--ink-soft); }
  table.dlist.single td.where { display: block; margin: 0; font-weight: 400; color: var(--ink); }
  table.dlist.d1 td.key { border-left: 3px dashed var(--ink-head); padding-left: 0.4em; }
  /* Appendix: plain tables (no status column) and the four check items from pruefung.src.html */
  .ck-item { margin: 0 0 1em; break-inside: avoid; }
  .ck-item h3 { font-size: 1em; margin: 0.8em 0 0.2em; }
  .ck-item p.stem, .ck-item p.why { font-size: 0.9rem; line-height: 1.45; margin: 0 0 0.4em; }
  table.plain-t { width: 100%; border-collapse: collapse; font-size: 0.84rem; line-height: 1.38; margin: 0.3em 0 0.6em; }
  table.plain-t th, table.plain-t td { text-align: left; vertical-align: top; padding: 0.3em 0.5em 0.35em 0; border-top: 1px solid var(--rule); }
  table.plain-t thead th { font-size: 0.74rem; font-weight: 400; color: var(--ink-soft); font-variant-caps: all-small-caps; letter-spacing: 0.05em; border-top: 0; }
  table.plain-t tbody th { font-weight: 400; color: var(--ink-head); }
  table.plain-t th.l { width: 8.5em; } table.plain-t .n { width: 40%; }
  table.rub th:first-child { width: 17%; } table.rub tbody th { font-weight: 700; }
  table.dlist.d1 td.write { border-bottom: 1px solid var(--context); padding-bottom: 1.8em; margin-top: 0.2em; }
  table.dlist.d1 td.write .lbl { display: block; }
  table.dlist.d1 th.nr { display: inline; }
  table.dlist.d1 td.sit { display: inline; font-weight: 700; color: var(--ink-head); margin-left: 0.3em; }
  table.dlist.d1 td.sit::before { content: none; }
  table.dlist td.q .stline { display: inline-block; margin: 0 0 0 0.6em; }
  table.dlist td.q .stline .st { margin-right: 0.5em; }
  @media (max-width: 40em) {
    table.dlist tbody { columns: 1; }
    .cards { grid-template-columns: 1fr; }
    table.items, table.items tbody, table.items tr, table.items th, table.items td { display: block; width: auto; }
    table.items thead { display: none; }
    table.items .nr, table.items .where, table.items .draft, table.items .q, table.d1 .sit, table.d1 .key, table.d1 .oth, table.d1 .why { width: auto; }
    table.items tr { border-top: 1px solid var(--rule); padding: 0.4em 0; }
    table.items th, table.items td { border-top: 0; padding: 0.08em 0; }
    table.items td::before { content: attr(data-h) ": "; font-size: 0.74rem; font-variant-caps: all-small-caps; letter-spacing: 0.05em; color: var(--ink-soft); }
    table.plain-t, table.plain-t tbody, table.plain-t tr, table.plain-t th, table.plain-t td { display: block; width: auto !important; }
    table.plain-t thead { display: none; }
    table.plain-t tr { border-top: 1px solid var(--rule); padding: 0.35em 0; }
    table.plain-t th, table.plain-t td { border-top: 0; padding: 0.05em 0; }
    table.plain-t td::before { content: attr(data-h) ": "; font-size: 0.74rem; font-variant-caps: all-small-caps; letter-spacing: 0.05em; color: var(--ink-soft); }
  }
  @page { size: A4; margin: 8mm 9mm 7mm; }
  @media print {
    html { font-size: 6.9pt; }
    body { background: #fff; color: #222; line-height: 1.3; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .sheet { max-width: none; padding: 0; }
    .tools { display: none; }
    .kicker { margin-top: 0; }
    .sheet h1 { font-size: 1.75em; margin: 0 0 0.2em; }
    p.meta { font-size: 1em; margin-bottom: 0.3em; }
    .intro p { font-size: 1em; line-height: 1.3; margin-bottom: 0.3em; }
    .sec h2 { font-size: 1.2em; margin: 0.45em 0 0.2em; padding-top: 0.1em; border-top-width: 1.5px; }
    .sec p { font-size: 1em; line-height: 1.3; margin-bottom: 0.35em; }
    .card { padding: 0.3em 0.5em 0.4em; break-inside: avoid; }
    .card h3, .card p { font-size: 1em; line-height: 1.28; }
    .card p.write { padding-bottom: 2.2em; }
    .card h3 { margin-bottom: 0.2em; }
    table.items td.stc .st { margin: 0; }
    .st { font-size: 1em; }
    table.items { font-size: 1em; line-height: 1.26; }
    table.items th, table.items td { padding: 0.22em 0.4em 0.26em 0; }
    table.items tr { break-inside: avoid; }
    table.dlist th, table.dlist td { padding: 0; }
    table.dlist tr { padding: 0.2em 0 0.3em; }
    table.dlist.d1 td.write { padding-bottom: 0.9em; }
    .kicker { display: none; }
    table.dlist.single tr { break-inside: auto; }
    table.dlist.single td { break-inside: avoid; }
    table.dlist:not(.d1):not(.single) tbody { columns: 3; column-gap: 4.5mm; }
    table.dlist:not(.d1):not(.single) tr { break-inside: auto; }
    table.dlist:not(.d1):not(.single) th, table.dlist:not(.d1):not(.single) td.where { break-after: avoid; }
    table.dlist td { orphans: 2; widows: 2; }
    table.dlist td.q .stline { display: block; margin: 0.05em 0 0; white-space: nowrap; }
    table.dlist .stline .st { margin-right: 0.45em; gap: 0.2em; }
    .sec h2 { break-after: avoid; }
    .card .lbl { display: inline; margin-right: 0.3em; }
    .card p.write .lbl { display: block; }
    .foot { font-size: 0.92em; margin-top: 0.2em; padding-top: 0.2em; }
    a { text-decoration: none; }
    .appendix-start { break-before: page; }
    .ck-item p.stem, .ck-item p.why, table.plain-t { font-size: 1em; line-height: 1.28; }
    table.plain-t th, table.plain-t td { padding: 0.18em 0.4em 0.2em 0; }
    table.plain-t tr { break-inside: avoid; }
    .ck-item { margin-bottom: 0.5em; }
    .ck-item h3 { margin-top: 0.4em; }
  }
"""

CSS_V3 = r"""
  .blank { display: inline-block; min-width: 9em; border-bottom: 1px solid var(--ink-head); color: var(--ink-mute);
           font-size: 0.78em; vertical-align: -0.1em; padding: 0 0.2em; }
  .dref { font-weight: 400; color: var(--ink-soft); font-size: 0.85em; }
  .ck-item p.iq { font-size: 0.9rem; line-height: 1.45; border-left: 3px dashed var(--ink-head); padding-left: 0.5em; }
  .dlist { display: block; }
  .ditem { border-top: 1px solid var(--rule); padding: 0.45em 0 0.6em; font-size: 0.9rem; line-height: 1.42; break-inside: avoid; }
  .ditem p { margin: 0 0 0.2em; font-size: 1em; line-height: 1.42; }
  .ditem .dhead .nr { color: var(--ink-head); margin-right: 0.3em; }
  .ditem .dhead .where { color: var(--ink-soft); }
  .ditem .dhead .sit { color: var(--ink-head); font-weight: 700; }
  .ditem .lbl { display: inline; margin-right: 0.35em; }
  .ditem .q { color: var(--ink-head); }
  .ditem fieldset.stat { border: 0; padding: 0; margin: 0.25em 0 0.2em; display: flex; flex-wrap: wrap; gap: 0.1em 1em; align-items: center; }
  .ditem fieldset.stat legend { padding: 0; margin: 0 0 0.1em; }
  .ditem fieldset.stat label { display: inline-flex; gap: 0.3em; align-items: center; white-space: nowrap; }
  .ditem fieldset.stat input { accent-color: var(--ink-head); margin: 0; }
  .ditem label.ans { display: block; margin-top: 0.2em; }
  .ditem textarea { display: block; width: 100%; font: inherit; font-size: 0.95em; color: var(--ink); background: var(--ground-raised);
                    border: 1px solid var(--context); border-radius: var(--radius); padding: 0.3em 0.45em; min-height: 3.2em; resize: vertical; }
  .answers { margin: 1.2em 0 0; padding: 0.6em 0.8em; border: 1px solid var(--rule); border-radius: var(--radius); background: var(--ground-raised); font-size: 0.9rem; }
  .answers p { margin: 0 0 0.4em; }
  .answers button { font: inherit; color: var(--ink); background: var(--ground); cursor: pointer; border: 1px solid var(--context);
                    border-radius: var(--radius); padding: 0.25em 0.8em; margin-right: 0.5em; }
  .answers output { display: block; color: var(--ink-soft); margin-top: 0.3em; min-height: 1.3em; text-align: left; font-weight: 400; }
  @media print {
    .dlist:not(.d1) { columns: 2; column-gap: 6mm; }
    .ditem { font-size: 1em; line-height: 1.26; padding: 0.25em 0 0.3em; }
    .ditem p { line-height: 1.26; margin-bottom: 0.1em; }
    .ditem fieldset.stat { margin: 0.1em 0; }
    .ditem fieldset.stat legend { display: none; }  /* "genau eins ankreuzen" is in the intro; keeps the boxes on one line */
    .ditem fieldset.stat input { width: 0.9em; height: 0.9em; }
    .ditem label.ans { display: none; }
    .ditem textarea { min-height: 0; height: 3.4em; resize: none; background: #fff; border-color: #888; overflow: hidden; }
    .answers, .js-only { display: none !important; }
    .ck-item { break-inside: auto; }
    .ck-item p.iq { font-size: 1em; line-height: 1.28; }
    .ck-item table.plain-t tr { break-inside: avoid; }
  }
"""

SHEET_JS = r"""
<script>
/* Trainer sheet: keep answers in this browser, copy or download them as text (review 2, fix 10). No network. */
(function () {
  var KEY = "kit1-trainer-pruefbogen-v3";
  var items = Array.prototype.slice.call(document.querySelectorAll(".ditem"));
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { saved = {}; }
  items.forEach(function (d) {
    var s = saved[d.id] || {};
    var t = d.querySelector("textarea");
    if (s.text) t.value = s.text;
    d.querySelectorAll('input[type="radio"]').forEach(function (r) { if (r.value === s.status) r.checked = true; });
  });
  function collect() {
    var o = {};
    items.forEach(function (d) {
      var r = d.querySelector('input[type="radio"]:checked');
      o[d.id] = { status: r ? r.value : "", text: d.querySelector("textarea").value.trim() };
    });
    return o;
  }
  document.addEventListener("input", function () { try { localStorage.setItem(KEY, JSON.stringify(collect())); } catch (e) {} });
  document.addEventListener("change", function () { try { localStorage.setItem(KEY, JSON.stringify(collect())); } catch (e) {} });
  function asText() {
    var o = collect(), lines = [document.querySelector("h1").textContent.trim(), "Antworten vom " + new Date().toLocaleDateString("de-DE"), ""];
    items.forEach(function (d) {
      var a = o[d.id];
      lines.push(d.querySelector(".nr").textContent + ": " + (a.status || "kein Status angekreuzt"));
      if (a.text) lines.push("  " + a.text.replace(/\n/g, "\n  "));
    });
    return lines.join("\n");
  }
  var out = document.getElementById("ans-status");
  document.getElementById("ans-copy").addEventListener("click", function () {
    var text = asText();
    function fallback() {
      var t = document.createElement("textarea"); t.value = text; t.style.position = "fixed"; t.style.opacity = "0";
      document.body.appendChild(t); t.select(); var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      t.remove(); out.textContent = ok ? "Kopiert. Jetzt in eine E-Mail oder Nachricht einfügen." : "Kopieren ging nicht; bitte Herunterladen nutzen.";
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(function () { out.textContent = "Kopiert. Jetzt in eine E-Mail oder Nachricht einfügen."; }, fallback);
    else fallback();
  });
  document.getElementById("ans-download").addEventListener("click", function () {
    var name = "trainer-pruefbogen-kit1_" + new Date().toISOString().slice(0, 10) + ".txt";
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([asText()], { type: "text/plain;charset=utf-8" })); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    out.textContent = "Gespeichert als " + name + " (meist im Ordner Downloads).";
  });
})();
</script>
"""


def page(md_name, out_name, kicker, print_label, sheet):
    title, meta, sections = parse(open(f"{KIT}/{md_name}", encoding="utf-8").read())
    meta_html = " ".join(f"<span><b>{inline(k)}:</b> {inline(v)}</span>" for k, v in meta).replace(html.escape("{{RETURN}}"), return_html()).replace("{{RETURN}}", return_html())
    answers = ""
    if sheet:
        answers = ('<section class="answers js-only" aria-labelledby="ans-h"><p id="ans-h"><b>Antworten zurückschicken</b> '
                   '(sie bleiben in diesem Browser gespeichert, bis Sie den Browserspeicher löschen)</p>'
                   '<button type="button" id="ans-copy">Antworten kopieren</button>'
                   '<button type="button" id="ans-download">Herunterladen (Textdatei)</button>'
                   '<output id="ans-status" aria-live="polite"></output></section>'
                   '<p class="no-js-only" style="font-size:0.9rem">Ohne JavaScript: drucken, ausfüllen und zurückgeben.</p>')
    doc = f"""<!DOCTYPE html>
<html lang="de" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title.split(":")[0])}: Kit „Leistung kritisieren“, Beispiel 1</title>
<!-- Action kit 1, trainer file. GENERATED from {md_name} by build/build_pruefbogen.py: edit the markdown and run
     python3 -I build/build_pages.py . Fonts and page system inlined from experiments/2026-12-first-four/shared/. -->
<link rel="stylesheet" href="{SHARED}/fonts.css" data-inline>
<link rel="stylesheet" href="{SHARED}/page-system.css" data-inline>
<style>{CSS}{CSS_V3}</style>
<script>document.documentElement.className = document.documentElement.className.replace("no-js", "js");</script>
</head>
<body>
<main class="sheet">
<p class="kicker">{kicker}</p>
<h1>{inline(title)}</h1>
<p class="meta">{meta_html}</p>
<p class="tools js-only"><button type="button" onclick="window.print()">{print_label}</button></p>
{render(sections)}
{answers}
</main>
{SHEET_JS if sheet else ""}
</body>
</html>
"""
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, out_name.replace(".html", ".src.html"))
        open(src, "w", encoding="utf-8").write(doc)
        subprocess.run([sys.executable, "-I", f"{SHARED}/inline.py", src, f"{KIT}/{out_name}"], check=True)


page("trainer-pruefbogen.md", "trainer-pruefbogen.html", "Kit „Leistung kritisieren“ · Teil D · Trainer-Prüfbogen",
     "Drucken (A4)", sheet=True)
page("trainer-schluessel.md", "trainer-schluessel.html", "Kit „Leistung kritisieren“ · Teil D · Trainer-Schlüssel (nur für Trainer:innen)",
     "Drucken (A4)", sheet=False)
