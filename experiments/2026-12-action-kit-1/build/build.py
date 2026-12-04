"""Build rollenspiel.html from rollenspiel-prompt.md (single source for the prompt text).

    python3 -I build/build.py

Inputs: rollenspiel-prompt.md (the two ```text blocks and the colleague paragraph) and build/rollenspiel.template.html
(page, form script, claims). Output: rollenspiel.html, fonts and page system inlined by the shared inline.py.
v3: the template moved here from a session scratch directory; the intermediate source is a temporary file.
Checks: node build/check.js (Playwright; run it from a scratch directory, it writes screenshots to the working dir).
"""
import html, json, re, subprocess, sys, os, tempfile
KIT = "/home/user/beautiful-explanation/experiments/2026-12-action-kit-1"
SHARED = "/home/user/beautiful-explanation/experiments/2026-12-first-four/shared"
HERE = os.path.dirname(os.path.abspath(__file__))
md = open(f"{KIT}/rollenspiel-prompt.md", encoding="utf-8").read()
blocks = re.findall(r"```text\n(.*?)\n```", md, re.S)
assert len(blocks) == 2, len(blocks)
p1, p2 = blocks
assert "```" not in p1 + p2 and "</script" not in p1 + p2
colleague = re.search(r"## Mit einer Kollegin oder einem Kollegen statt mit einer KI\n\n(.*?)\n\n", md, re.S).group(1)
colleague = " ".join(colleague.split()).replace("„", "„")

def radios(name, legend, options, default, hint=""):
    out = [f'<fieldset><legend>{legend}</legend>']
    if hint:
        out.append(f'<p class="hint">{hint}</p>')
    out.append('<div class="opts">')
    for val, lab in options:
        chk = " checked" if val == default else ""
        out.append(f'<label><input type="radio" name="{name}" value="{html.escape(val)}"{chk}> {lab}</label>')
    out.append('</div></fieldset>')
    return "\n".join(out)

form = "\n".join([
    radios("ursache", "Ursache des Leistungsproblems (verdeckt)",
           [("zufällig", "zufällig (empfohlen)"), ("nicht können", "nicht können"),
            ("nicht wollen", "nicht wollen"), ("gehindert", "gehindert")], "zufällig",
           "Bei „zufällig“ legt die Seite eine Fallnummer fest; die KI leitet daraus die Ursache ab und verrät sie erst in der Rückmeldung."),
    '<p class="fall js-only" id="fall-row">Fallnummer: <output id="fall" aria-live="polite">–</output> '
    '<button type="button" class="plain" id="reroll">neue Fallnummer</button></p>',
    radios("schwierigkeit", "Schwierigkeit",
           [("leicht", "leicht"), ("mittel", "mittel"), ("schwer", "schwer")], "mittel",
           "Wie oft und wie hartnäckig Jörg ausweicht. Welche Art überwiegt, legst du darunter fest."),
    radios("ausweichen", "Was bei Jörg überwiegt",
           [("gemischt", "gemischt"), ("Rückzug", "Rückzug"), ("Verteidigung", "Verteidigung"),
            ("Nebenthemen", "Nebenthemen")], "gemischt",
           "Ein Rückzug kommt in jedem Fall vor: Er ist das häufigste Kippzeichen."),
    radios("frage", "Fragt Jörg „Warum ist das plötzlich ein Problem?“",
           [("ja", "ja"), ("nein", "nein")], "ja"),
])

page = open(f"{HERE}/rollenspiel.template.html", encoding="utf-8").read()
page = (page.replace("{{FORM}}", form)
            .replace("{{P1_TEXT}}", html.escape(p1, quote=False))
            .replace("{{P2_TEXT}}", html.escape(p2, quote=False))
            .replace("{{COLLEAGUE}}", html.escape(colleague, quote=False))
            .replace("{{P1_JSON}}", json.dumps(p1, ensure_ascii=False))
            .replace("{{SHARED}}", SHARED))
assert "{{" not in page, re.findall(r"\{\{\w+\}\}", page)
fd, src = tempfile.mkstemp(suffix=".src.html", dir=HERE)
try:
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(page)
    subprocess.run([sys.executable, "-I", f"{SHARED}/inline.py", src, f"{KIT}/rollenspiel.html"], check=True)
finally:
    os.remove(src)
