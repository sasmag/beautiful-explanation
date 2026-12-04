"""Build trainer-pruefbogen.html (printable A4: pages 1-2 questions, from page 3 appendix) from trainer-pruefbogen.md.

    python3 -I build/build_pruefbogen.py      (or build/build_pages.py, which also checks links)

Parses the markdown of the trainer sheet (header lines, sections, pipe tables), renders the D-tables as lists with
status boxes and other tables (no Status column) as plain tables, fills {{ANHANG_A}} with the four check items read
from DATA in pruefung.src.html (so the trainer sees the learners' exact wording), then inlines fonts and the page
system with the shared inline.py. v2: review 1 fixes 1, 3, 7, 9.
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

md = open(f"{KIT}/trainer-pruefbogen.md", encoding="utf-8").read()
_src = open(f"{KIT}/pruefung.src.html", encoding="utf-8").read()
_m = re.search(r"\nconst DATA = (\{.*?\n\});", _src, re.S)
DATA = json.loads(subprocess.run(["node", "-e", "const DATA = " + _m.group(1) + "; process.stdout.write(JSON.stringify(DATA));"],
                                 capture_output=True, text=True, check=True).stdout)
FLOOR_NAME = {"sandwich": "Lob-Sandwich", "person": "Urteil über die Person"}


def anhang_a():
    out = []
    for n, it in enumerate(DATA["items"], 1):
        out.append(f'<div class="ck-item" id="A-{it["id"]}"><h3>{it["id"]} · Situation {n}</h3>')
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
        out.append(f'<p class="why"><b>Begründung, die alle sehen:</b> {html.escape(it["rationale"])}</p></div>')
    return "\n".join(out)

md = re.sub(r"<!--.*?-->", "", md, flags=re.S)


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)
    return s


def status(cell):
    labels = [x.strip() for x in cell.split("☐") if x.strip()]
    return "".join(f'<span class="st"><span class="box" aria-hidden="true"></span>{html.escape(l)}</span>' for l in labels)


def colcls(h):
    if h.startswith("Wo im Kit"):
        return "where"
    c = h.lower().replace(" ", "-")
    return {"nr.": "nr", "wo-im-kit": "where", "entwurf-jetzt": "draft", "frage-an-sie": "q",
            "antwort-geht-nach": "goes", "status": "stc", "situation-(konstruiert)": "sit", "schlüssel-entwurf": "key",
            "die-anderen-antworten": "oth", "begründung-im-entwurf": "why"}.get(c, c)


def row_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


lines = md.split("\n")
title = lines[0].lstrip("# ").strip()
meta, blocks, i = [], [], 1
# header: the meta lines directly under the title (up to the first blank line); the rest is the intro
while i < len(lines) and lines[i].strip() == "":
    i += 1
while i < len(lines) and lines[i].strip():
    l = lines[i].strip()
    if not l.startswith("**Druckfassung"):
        for part in l.split(" · "):
            m = re.match(r"\*\*(.+?):\*\*\s*(.*)", part.strip())
            if m:
                meta.append((m.group(1), m.group(2)))
    i += 1

cur = ("__intro__", [])
sections = [cur]  # (heading, [items]) items: ("p", text) | ("table", header, rows)
para = []


def flush():
    global para
    if para and cur is not None:
        cur[1].append(("p", " ".join(para)))
    para = []


while i < len(lines):
    l = lines[i]
    if l.startswith("## "):
        flush()
        cur = (l[3:].strip(), [])
        sections.append(cur)
    elif l.startswith("|"):
        flush()
        tbl = []
        while i < len(lines) and lines[i].startswith("|"):
            tbl.append(row_cells(lines[i]))
            i += 1
        cur[1].append(("table", tbl[0], [r for r in tbl[2:]]))
        continue
    elif l.strip() == "---":
        flush()
        cur = ("__footer__", [])
        sections.append(cur)
    elif l.strip() == "":
        flush()
    else:
        para.append(l.strip())
    i += 1
flush()

out = []
for head, items in sections:
    if head == "__intro__":
        out.append('<section class="intro">' + "".join(f"<p>{inline(t)}</p>" for k, t in items if k == "p") + "</section>")
        continue
    if head == "__footer__":
        out.append('<footer class="foot">' + "".join(f"<p>{inline(t)}</p>" for k, t in items if k == "p") + "</footer>")
        continue
    m = re.match(r"(D\d+)\b", head)
    sid = m.group(1) if m else re.sub(r"\W+", "-", head.lower()).strip("-")
    out.append(f'<section id="s-{sid}" class="sec{" appendix-start" if head.startswith("Anhang A") else ""}">')
    h = inline(head).replace(" · ", ' <span class="dot">·</span> ')
    out.append(f'<h2{" id=" + chr(34) + sid + chr(34) if m and sid != "D2" else ""}>{h}</h2>')
    for it in items:
        if it[0] == "p" and it[1].strip() == "{{ANHANG_A}}":
            out.append(anhang_a())
        elif it[0] == "p":
            out.append(f"<p>{inline(it[1])}</p>")
        elif it[0] == "table" and "Status" not in it[1]:
            hdr, rows = it[1], it[2]
            out.append('<table class="plain-t rub"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in hdr) + "</tr></thead><tbody>")
            for r in rows:
                out.append("<tr>" + "".join((f'<th data-h="{html.escape(hdr[k])}">' if k == 0 else f'<td data-h="{html.escape(hdr[k])}">')
                                            + inline(c) + ("</th>" if k == 0 else "</td>") for k, c in enumerate(r)) + "</tr>")
            out.append("</tbody></table>")
        elif it[0] == "table":
            hdr, rows = it[1], it[2]
            d1 = sid == "D1"
            st_i = hdr.index("Status")
            cols = [c for k, c in enumerate(hdr) if k != st_i]
            tcls = "items dlist" + (" d1" if d1 else "") + ("" if hdr[0] == "Nr." else " single")
            out.append(f'<table class="{tcls}"><thead><tr>' + "".join(f'<th class="{colcls(c)}">{inline(c)}</th>' for c in cols) + ('<th class="write">Ihre Antwort</th>' if d1 else "") + "</tr></thead><tbody>")
            for r in rows:
                rid = r[0].replace(".", "-") if re.fullmatch(r"D[\d.]+", r[0]) else ""
                st_html = f'<span class="stline">{status(r[st_i])}</span>'
                tds = []
                for k, c in enumerate(r):
                    if k == st_i:
                        continue
                    cls = colcls(hdr[k])
                    if c == "–":
                        continue
                    body = inline(c)
                    if not d1 and cls == "q":
                        body += st_html
                    tag = "th" if k == 0 and hdr[0] == "Nr." else "td"
                    tds.append(f'<{tag} class="{cls}" data-h="{html.escape(hdr[k])}">{body}</{tag}>')
                if d1:
                    tds.append(f'<td class="write">{st_html}<span class="lbl">Ihre Fassung, zweite vertretbare Antwort, Begründung für Lernende</span></td>')
                out.append(f'<tr class="main"{" id=" + chr(34) + rid + chr(34) if rid else ""}>' + "".join(tds) + "</tr>")
            out.append("</tbody></table>")
    out.append("</section>")

meta_html = " ".join(f"<span><b>{inline(k)}:</b> {inline(v)}</span>" for k, v in meta)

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

page = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Trainer-Prüfbogen: Kit „Leistung kritisieren“, Beispiel 1</title>
<!-- Part D of action kit 1 (plan.md, section 3D). GENERATED from trainer-pruefbogen.md by build/build_pruefbogen.py:
     edit the markdown and run  python3 -I build/build_pages.py . Anchors #D1 ... #D17 are the targets of the
     "Entwurf - Trainer:in prüft (Dn)" badges in the lesson and the job aid. Fonts and page system inlined from
     experiments/2026-12-first-four/shared/. -->
<link rel="stylesheet" href="{SHARED}/fonts.css" data-inline>
<link rel="stylesheet" href="{SHARED}/page-system.css" data-inline>
<style>{CSS}</style>
</head>
<body>
<main class="sheet">
<p class="kicker">Kit „Leistung kritisieren“ · Teil D · Trainer-Prüfbogen</p>
<h1>{inline(title)}</h1>
<p class="meta">{meta_html}</p>
<p class="tools"><button type="button" onclick="window.print()">Drucken (A4; Seiten 1–2 Fragen, danach Anhang)</button></p>
{"".join(out)}
</main>
</body>
</html>
"""

with tempfile.TemporaryDirectory() as td:
    src = os.path.join(td, "trainer-pruefbogen.src.html")
    open(src, "w", encoding="utf-8").write(page)
    subprocess.run([sys.executable, "-I", f"{SHARED}/inline.py", src, f"{KIT}/trainer-pruefbogen.html"], check=True)
