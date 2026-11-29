#!/usr/bin/env python3
"""Génère les PDF du cours COMPLÉTÉS : les diapos d'origine restent intactes ; seules des pages de complément
(mêmes dimensions 4:3, même palette) sont insérées juste après la diapo concernée.

Entrées :
  --cours DIR   dossier contenant les PDF d'origine de l'enseignant (NON versionnés : dépôt public)
  complements/*.md  contenu à ajouter, une section « ## Diapo N : ... » par diapo concernée
Sortie :
  --out DIR     PDF « (complété) » + un PDF combiné

Exemple :  python3 tools/build_pdfs.py --cours ~/cours --out ~/sortie
Dépendances : python3 (markdown, pypdf, playwright + chromium), mmdc (Mermaid CLI), polices Montserrat/DejaVu.
Voir HANDOFF.md, section « Pipeline des PDF complétés ».
"""
import argparse
import hashlib
import html
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import markdown
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
COMP = os.path.join(REPO, "complements")
BUILD = os.path.join(REPO, "build")
SVG_DIR = os.path.join(BUILD, "svg")

# pdf d'origine -> fichiers de compléments, avec les cas sans numéro de diapo (clé = début du titre de section)
CHAPTERS = [
    {"pdf": "Automatisme - Chap. 1.pdf", "md": ["chap1-definitions-automatisme.md"], "after": {}},
    {"pdf": "Automatisme - Chap. 2.pdf", "md": ["chap2-architecture-systemes.md"], "after": {}},
    {"pdf": "Automatisme - Chap. 3.pdf", "md": ["chap3-robotique.md"], "after": {}},
    {"pdf": "Automatisme - Chap. 4.pdf", "md": ["chap4-programmation.md"], "after": {}},
    {"pdf": "Automatisme - Chap. 5.pdf", "md": ["chap5-arduino.md"], "after": {}},
    {"pdf": "Automatisme - Chap. 6 et 7.pdf", "md": ["chap6-raspberry-pi.md", "chap7-nouvelles-approches.md"],
     "after": {"Exemple 3": 11, "Mini-projet : robot piloté": 11}},
]
SKIP = re.compile(r"doublon|^auto-test", re.I)
LABEL_LINE = re.compile(r"^\*\*À ajouter(?: / à corriger)?\s*:?\*\*\s*:?\s*$", re.M | re.I)
WHY_LINE = re.compile(r"^\*\*Problème\s*:\*\*\s*(.+)$", re.M)
TITLE_PREFIX = re.compile(r"^Diapos?\s+\d+(?:\s+(?:et|à)\s+\d+)?(?:\s*\([^)]*\))?\s*:\s*")


# ------------------------------------------------------------------ lecture des compléments
def read_sections(md_path, overrides):
    text = open(md_path, encoding="utf-8").read().replace("\r", "")
    parts = re.split(r"^## ", text, flags=re.M)[1:]
    out = []
    for p in parts:
        title_line, _, body = p.partition("\n")
        title_line = title_line.strip()
        if SKIP.search(title_line):
            continue
        m = re.match(r"Diapos?\s+(\d+)(?:\s+(?:et|à)\s+(\d+))?", title_line)
        after, absent = None, False
        if m:
            after = int(m.group(2) or m.group(1))
        else:
            for k, v in overrides.items():
                if title_line.startswith(k):
                    after, absent = v, True
        if after is None:
            print(f"  [ignoré, pas de diapo associée] {title_line}", file=sys.stderr)
            continue
        title = TITLE_PREFIX.sub("", title_line)
        title = re.sub(r"\s*\((?:absent|présent)[^)]*\)\s*$", "", title).strip()
        why = ""
        mw = WHY_LINE.search(body)
        if mw:
            why = "Repéré : " + re.sub(r"[*_`]", "", mw.group(1)).strip()
            if len(why) > 190:
                why = why[:187].rstrip() + "…"
            body = body[:mw.start()] + body[mw.end():]
        body = LABEL_LINE.sub("", body)
        body = re.sub(r"^---\s*$", "", body, flags=re.M)
        kicker = ("absent des diapos · présent dans le support de cours" if absent
                  else f"à insérer après la diapo {after}")
        out.append(dict(after=after, title=title, why=why, kicker=kicker, body=body.strip()))
    return out


# ------------------------------------------------------------------ schémas Mermaid
def render_mermaid(code):
    os.makedirs(SVG_DIR, exist_ok=True)
    h = hashlib.sha1(code.encode("utf-8")).hexdigest()[:12]
    svg = os.path.join(SVG_DIR, h + ".svg")
    if os.path.exists(svg):
        return svg
    src = os.path.join(SVG_DIR, h + ".mmd")
    open(src, "w", encoding="utf-8").write(code)
    r = subprocess.run(["mmdc", "-q", "-i", src, "-o", svg, "-b", "white", "-c", os.path.join(HERE, "mermaid.json")],
                       capture_output=True, text=True, timeout=180)
    if not os.path.exists(svg):
        raise RuntimeError("mmdc a échoué : " + (r.stderr or r.stdout)[-400:])
    s = open(svg, encoding="utf-8").read()
    m = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', s)
    if m:
        w, hh = float(m.group(1)), float(m.group(2))
        s = re.sub(r"(<svg[^>]*?)\swidth=\"100%\"", rf'\1 width="{w:.0f}" height="{hh:.0f}"', s, count=1)
        open(svg, "w", encoding="utf-8").write(s)
    return svg


def prepare_diagrams(sections):
    jobs = {}
    for s in sections:
        for code in re.findall(r"```mermaid\n(.*?)```", s["body"], flags=re.S):
            jobs[code] = None
    with ThreadPoolExecutor(max_workers=4) as ex:
        for code, path in zip(jobs, ex.map(render_mermaid, list(jobs))):
            jobs[code] = path
    return jobs


# ------------------------------------------------------------------ markdown -> HTML
def math_to_html(m):
    t = m.group(1)
    for _ in range(3):
        t = re.sub(r"\\overline\{([^{}]*)\}", r'<span class="ov">\1</span>', t)
    t = t.replace("\\cdot", "·").replace("\\qquad", "&emsp;").replace("\\,", " ")
    return f'<span class="math">{t.strip()}</span>'


ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+")


def fix_lists(text):
    """Python-Markdown exige une ligne vide avant une liste et 4 espaces pour une sous-liste (hors blocs de code)."""
    out, in_code, prev = [], False, ""
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            prev = line
            continue
        if not in_code:
            m = ITEM.match(line)
            if m:
                n = len(m.group(1))
                if 0 < n < 4:
                    line = " " * (n * 2) + line[n:]
                if prev.strip() and not ITEM.match(prev) and not prev.startswith(" ") and not prev.startswith("|"):
                    out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def to_html(body, diagrams):
    body = fix_lists(body)

    def mm(m):
        path = diagrams[m.group(1)]
        return f'\n\n<div class="diagram"><img src="file://{path}"></div>\n\n'
    body = re.sub(r"```mermaid\n(.*?)```", mm, body, flags=re.S)
    body = re.sub(r"\$\$(.+?)\$\$", lambda m: "\n\n" + math_to_html(m) + "\n\n", body, flags=re.S)
    return markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists"])


def build_html(sections, diagrams):
    css = open(os.path.join(HERE, "slide.css"), encoding="utf-8").read()
    js = open(os.path.join(HERE, "paginate.js"), encoding="utf-8").read()
    parts = []
    for s in sections:
        parts.append(
            '<section data-after="{a}" data-title="{t}" data-kicker="{k}" data-why="{w}">{b}</section>'.format(
                a=s["after"], t=html.escape(s["title"], quote=True), k=html.escape(s["kicker"], quote=True),
                w=html.escape(s["why"], quote=True), b=to_html(s["body"], diagrams)))
    return ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>' + css + '</style></head><body>'
            '<div id="src">' + "".join(parts) + '</div><div id="out"></div><script>' + js + '</script></body></html>')


# ------------------------------------------------------------------ rendu PDF
def render_pdf(html_text, pdf_path, tag):
    from playwright.sync_api import sync_playwright
    os.makedirs(BUILD, exist_ok=True)
    html_path = os.path.join(BUILD, f"{tag}.html")
    open(html_path, "w", encoding="utf-8").write(html_text)
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 960, "height": 720})
        pg.goto("file://" + html_path)
        pg.wait_for_function("window.__done === true", timeout=120000)
        meta = pg.eval_on_selector_all(
            ".slide", "els => els.map(e => [+e.dataset.after, e.querySelector('.bar span').textContent])")
        pg.pdf(path=pdf_path, width="960px", height="720px", print_background=True,
               margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        br.close()
    return meta


def merge(original, extra_pdf, meta, out_path):
    src, ext = PdfReader(original), PdfReader(extra_pdf)
    assert len(ext.pages) == len(meta), (len(ext.pages), len(meta))
    n = len(src.pages)
    w = PdfWriter()
    by_after = {}
    for i, (after, title) in enumerate(meta):
        by_after.setdefault(after, []).append((i, title))
    for a in by_after:
        if not 1 <= a <= n:
            raise ValueError(f"diapo {a} inexistante (PDF de {n} pages)")
    last_title = None
    for i in range(n):
        w.add_page(src.pages[i])
        for j, title in by_after.get(i + 1, []):
            w.add_page(ext.pages[j])
            if title.replace(" (suite)", "") != last_title:
                w.add_outline_item(f"Complément (après diapo {i + 1}) : " + title.replace(" (suite)", ""),
                                   len(w.pages) - 1)
                last_title = title.replace(" (suite)", "")
    with open(out_path, "wb") as f:
        w.write(f)
    return n, len(meta)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cours", required=True, help="dossier des PDF d'origine")
    ap.add_argument("--out", required=True, help="dossier de sortie")
    ap.add_argument("--only", default="", help="numéros de chapitres à traiter, ex. 1,3 (1 = Chap. 1 ... 6 = Chap. 6 et 7)")
    ap.add_argument("--no-combined", action="store_true", help="ne pas produire le PDF combiné")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    wanted = {int(x) for x in a.only.split(",") if x.strip()}
    made = []
    for idx, ch in enumerate(CHAPTERS, 1):
        if wanted and idx not in wanted:
            continue
        orig = os.path.join(a.cours, ch["pdf"])
        if not os.path.exists(orig):
            print(f"[{idx}] PDF d'origine introuvable : {orig}", file=sys.stderr)
            continue
        secs = []
        for f in ch["md"]:
            secs += read_sections(os.path.join(COMP, f), ch["after"])
        print(f"[{idx}] {ch['pdf']} : {len(secs)} sections de complément")
        diagrams = prepare_diagrams(secs)
        extra = os.path.join(BUILD, f"extra_{idx}.pdf")
        meta = render_pdf(build_html(secs, diagrams), extra, f"extra_{idx}")
        out = os.path.join(a.out, ch["pdf"].replace(".pdf", " (complété).pdf"))
        n, k = merge(orig, extra, meta, out)
        print(f"    -> {os.path.basename(out)} : {n} diapos d'origine + {k} pages de complément = {n + k} pages")
        made.append(out)
    if len(made) > 1 and not a.no_combined:
        w = PdfWriter()
        for p in made:
            w.append(PdfReader(p))
        comb = os.path.join(a.out, "Automatisme et Robotique - cours complété.pdf")
        with open(comb, "wb") as f:
            w.write(f)
        print("PDF combiné :", comb, f"({len(w.pages)} pages)")


if __name__ == "__main__":
    main()
