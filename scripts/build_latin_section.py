#!/usr/bin/env python3
"""Build the 'Svensk filosofi på latin (1650–1850)' section for Fria klassiker.

Generates:
  - site/nedladdning/latin/*-omslag.svg       (4 editorial book covers)
  - site/latin.html                           (section hub + terminology & argument browsers)
  - site/verk/hartman-1801.html               (Vol. I: full L1–L4 + apparatus)
  - site/verk/hartman-1804.html               (Vol. II: full L1–L4 + apparatus)
  - site/verk/hasselbom-1732.html             (Vol. III: L0–L2 transcription, translation coming soon)
  - site/verk/miltopaeus-1665.html            (Vol. IV: L0–L2 transcription, translation coming soon)

Also exports latin_homepage_section_html() for scripts/enhance_site.py.
"""
from __future__ import annotations

import csv
import csv
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LATIN_DIR = ROOT / "latin"
SITE = ROOT / "site"
VERK_DIR = SITE / "verk"
DL_DIR = SITE / "nedladdning" / "latin"

REPO_URL = "https://github.com/FriaKlassiker/fria-klassiker"
SITE_URL = "https://friaklassiker.github.io/fria-klassiker/"


def q(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


def md_to_html(text: str, link_map: dict[str, str] | None = None) -> str:
    """Lightweight dependency-free Markdown renderer for our Latin/Swedish files."""
    lines = text.splitlines()
    out: list[str] = []
    in_ul = False
    in_ol = False
    in_code = False
    table_rows: list[list[str]] = []
    para: list[str] = []

    def inline(s: str) -> str:
        # Handle Markdown links first using placeholders so escaping doesn't break URLs
        links: list[str] = []
        def _repl_link(m):
            lbl = m.group(1)
            href = m.group(2).strip()
            if link_map and href in link_map:
                href = link_map[href]
            lbl_html = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", html.escape(lbl))
            ext = ' target="_blank" rel="noopener noreferrer"' if href.startswith(("http://", "https://")) else ""
            idx = len(links)
            links.append(f'<a href="{q(href)}"{ext}>{lbl_html}</a>')
            return f"@@LINK{idx}@@"

        s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _repl_link, s)
        s = html.escape(s)
        s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
        for idx, tag in enumerate(links):
            s = s.replace(f"@@LINK{idx}@@", tag)
        return s

    def flush_para():
        nonlocal para
        if para:
            joined = " ".join(x.strip() for x in para if x.strip())
            if joined:
                out.append(f"<p>{inline(joined)}</p>")
            para = []

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    def flush_table():
        nonlocal table_rows
        if not table_rows:
            return
        head = table_rows[0]
        body = [r for r in table_rows[1:] if not all(re.match(r"^:?-{2,}:?$", c.strip()) for c in r)]
        th = "".join(f"<th>{inline(c.strip())}</th>" for c in head)
        tb = "".join("<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in r) + "</tr>" for r in body)
        out.append(f'<div class="latin-table-wrap"><table class="latin-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
        table_rows = []

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            flush_para(); close_lists(); flush_table()
            if not in_code:
                out.append("<pre class='latin-pre'><code>")
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            continue
        if in_code:
            out.append(html.escape(raw))
            continue

        stripped = line.strip()
        if not stripped:
            flush_para(); close_lists(); flush_table()
            continue

        if stripped.startswith("|") and stripped.endswith("|"):
            flush_para(); close_lists()
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            table_rows.append(cells)
            continue
        else:
            flush_table()

        if stripped == "---":
            flush_para(); close_lists()
            out.append("<hr>")
            continue

        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            flush_para(); close_lists()
            level = min(len(m.group(1)) + 1, 4)  # shift H1 -> H2 inside reader
            title = m.group(2).strip()
            slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:50]
            out.append(f"<h{level} id='sec-{q(slug)}'>{inline(title)}</h{level}>")
            continue

        if stripped.startswith("- ") or stripped.startswith("* "):
            flush_para()
            if in_ol:
                out.append("</ol>"); in_ol = False
            if not in_ul:
                out.append("<ul>"); in_ul = True
            out.append(f"<li>{inline(stripped[2:].strip())}</li>")
            continue

        m_ol = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m_ol:
            flush_para()
            if in_ul:
                out.append("</ul>"); in_ul = False
            if not in_ol:
                out.append("<ol>"); in_ol = True
            out.append(f"<li>{inline(m_ol.group(1).strip())}</li>")
            continue

        if stripped.startswith("> "):
            flush_para(); close_lists()
            out.append(f"<blockquote><p>{inline(stripped[2:].strip())}</p></blockquote>")
            continue

        # Preserve explicit two-space Markdown line breaks (used on Latin title pages)
        if raw.endswith("  "):
            para.append(stripped + " <br> ")
        else:
            para.append(stripped)

    flush_para(); close_lists(); flush_table()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out).replace("&lt;br&gt;", "<br>")


def site_alert(status_html: str) -> str:
    return f'<div class="edition-alert" role="note">{status_html}</div>'


def site_header(base: str, active: str = "") -> str:
    return f'''<header class="site-nav"><div class="site-container nav-inner">
 <a class="nav-brand" href="{base}index.html" aria-label="Fria klassiker – startsidan"><img src="{base}assets/brand-mark.svg" alt="" width="48" height="48">Fria klassiker</a>
 <nav class="nav-links" aria-label="Huvudnavigation">
 <a href="{base}index.html#bibliotek" {'aria-current="page"' if active=='books' else ''}>Biblioteket</a>
 <a href="{base}latin.html" {'aria-current="page"' if active=='latin' else ''}>Svensk filosofi på latin</a>
 <a href="{base}filosofregister.html" {'aria-current="page"' if active=='filosofer' else ''}>Filosofregister</a>
 <a href="{base}om.html" {'aria-current="page"' if active=='about' else ''}>Om projektet</a>
 <a href="{base}rattelser.html" {'aria-current="page"' if active=='errors' else ''}>Rättelser</a>
 <a class="nav-cta" href="{REPO_URL}" rel="noopener noreferrer">GitHub ↗</a>
 </nav></div></header>'''


def site_footer(base: str) -> str:
    return f'''<footer class="site-footer"><div class="site-container footer-inner">
 <div><div class="footer-brand"><img src="{base}assets/brand-mark.svg" alt="" width="43" height="43">Fria klassiker</div>
 <p>Antik filosofi och svensk akademisk filosofi på latin (1650–1850). Gratis att läsa, dela och förbättra. Oberoende öppet textprojekt med transparent redovisning av källor, lager och granskningsstatus.</p></div>
 <nav class="footer-links" aria-label="Sidfot"><a href="{base}index.html#bibliotek">Antik filosofi</a><a href="{base}latin.html">Svensk filosofi på latin</a><a href="{base}filosofregister.html">Filosofregister</a><a href="{base}om.html">Metod &amp; källor</a><a href="{base}rattelser.html">Rapportera fel</a><a href="{REPO_URL}">Källkod</a></nav>
 </div><div class="site-container footer-bottom">Fria klassiker · Öppet textarbete · Historiska källtexter &amp; AI-assisterade arbetsutgåvor (Q0) utan påstådd extern fackgranskning. Kontrollera viktiga citat mot originaltrycket.</div></footer>'''


def make_cover_svg(vol: str, year: str, author: str, title_lines: list[str], latin_sub: str, status_tag: str, accent: str, footer_inst: str = "ÅBO AKADEMI") -> str:
    t_y = 148
    t_svg = []
    for i, ln in enumerate(title_lines):
        t_svg.append(
            f'<text x="160" y="{t_y + i*34}" text-anchor="middle" font-family="Georgia, serif" '
            f'font-size="25" fill="#f9f3e8" letter-spacing="-0.3">{q(ln)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512" width="320" height="512" role="img" aria-label="{q(author)} – {q(' '.join(title_lines))}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="#1d181a"/>
    </linearGradient>
  </defs>
  <rect width="320" height="512" fill="url(#bg)"/>
  <rect x="16" y="16" width="288" height="480" fill="none" stroke="#c8a46b" stroke-width="1.2" opacity="0.78"/>
  <rect x="23" y="23" width="274" height="466" fill="none" stroke="#c8a46b" stroke-width="0.6" opacity="0.45"/>
  <text x="160" y="58" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#dfc18f" letter-spacing="2.4">SVENSK FILOSOFI PÅ LATIN</text>
  <line x1="88" y1="74" x2="232" y2="74" stroke="#c8a46b" stroke-width="0.8" opacity="0.6"/>
  <text x="160" y="102" text-anchor="middle" font-family="Georgia, serif" font-size="13.5" fill="#e8d6b8">{q(author)}</text>
  {''.join(t_svg)}
  <text x="160" y="295" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="12" fill="#d9c6a9">{q(latin_sub[:44])}</text>
  <text x="160" y="313" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="12" fill="#d9c6a9">{q(latin_sub[44:88])}</text>
  <circle cx="160" cy="368" r="30" fill="none" stroke="#c8a46b" stroke-width="1" opacity="0.7"/>
  <text x="160" y="365" text-anchor="middle" font-family="Georgia, serif" font-size="12" fill="#dfc18f">{q(vol)}</text>
  <text x="160" y="382" text-anchor="middle" font-family="Georgia, serif" font-size="14" fill="#f9f3e8">{q(year)}</text>
  <rect x="46" y="426" width="228" height="24" rx="4" fill="#f8f4eb" fill-opacity="0.12" stroke="#c8a46b" stroke-width="0.7"/>
  <text x="160" y="442" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700" fill="#f2dfc0" letter-spacing="1.2">{q(status_tag)}</text>
  <text x="160" y="476" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9" fill="#c7b6a2" letter-spacing="1.8">FRIA KLASSIKER · {q(footer_inst)}</text>
</svg>'''


ALERT_REVISED = (
    "<strong>Arbetsutgåva v0.1 (Q0 · Svensk filosofi på latin).</strong> Utkast av Gemma 3 27B, "
    "reviderat i grunden mot latinet av Claude Opus 5.6. Den latinska texten är jämförd med faksimilen med AI-stöd. "
    "Ingen extern fackgranskning har utförts."
)

ALERT_PAKET = (
    "<strong>Arbetsutgåva v0.1 (Q0 · Svensk filosofi på latin).</strong> Översättningsutkast med Gemma 3 27B "
    "utifrån dubbel OCR (PP-OCRv6 + CATMuS-Print) och bildkontrollerad latinsk arbetsbas. "
    "Ingen extern fackgranskning har utförts."
)

VOLUMES = [
    {
        "slug": "hartman-1801",
        "dir": "hartman_1801",
        "kind": "full",
        "vol": "Volym I",
        "year": "1801",
        "author": "Gabriel Israel Hartman",
        "respondent": "Nicolaus Åkerman",
        "title_sv": "Kunskapens grundvalar",
        "full_title_sv": "Meditationer över axiomens natur, ursprung och sanning, i synnerhet de yttersta principerna för mänsklig kunskap",
        "title_la": "Meditationes de natura, origine, & veritate axiomatum, imprimis ultimorum principiorum cognitionis humanae",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym I · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#5b2b2d",
        "cover_lines": ["Kunskapens", "grundvalar"],
        "cover_sub": "Meditationes de natura, origine & veritate axiomatum",
        "summary": "Hur uppstår axiomatisk kunskap, varför räcker inte induktion för absolut nödvändighet och vad kan medvetandet uppvisa som evident? Fullständig arbetsutgåva med latin (L1–L2), svensk översättning (L3–L4), 41 begrepp, 29 argument och 21 alternativa läsningar.",
        "downloads": [
            ("DOCX (kommenterad)", "nedladdning/latin/Hartman_1801_kommenterad_oversattning_v0.1.docx"),
            ("Svensk MD (L4)", "nedladdning/latin/hartman_1801_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/hartman_1801_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/hartman_1801_terminology.json"),
            ("Argument JSON", "nedladdning/latin/hartman_1801_arguments.json"),
        ],
    },
    {
        "slug": "hartman-1804",
        "dir": "hartman_1804",
        "kind": "full",
        "vol": "Volym II",
        "year": "1804",
        "author": "Gabriel Israel Hartman",
        "respondent": "Lundgren, Westzynthius, Edman & Appelgren",
        "title_sv": "Instrumentella och reala begrepp",
        "full_title_sv": "Om skillnaden mellan instrumentella och reala begrepp (del I–IV)",
        "title_la": "Specimen philosophicum de differentia notionum instrumentalium et realium",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym II · Översättning + apparat (Q0)",
        "cover_tag": "DEL I–IV · ÖVERSÄTTNING · Q0",
        "accent": "#4d2730",
        "cover_lines": ["Instrumentella", "och reala", "begrepp"],
        "cover_sub": "De differentia notionum instrumentalium et realium",
        "summary": "Fyra sammanhängande dissertationer om tecken, kommunikation, representation och hur filosofiskt innehåll förmedlas bortom blotta ord. Över 18 400 svenska ord med parallellvisning (L1–L4), 70 begrepp, 43 argument och 41 alternativa läsningar.",
        "downloads": [
            ("DOCX (kommenterad)", "nedladdning/latin/Hartman_1804_kommenterad_oversattning_v0.1.docx"),
            ("Svensk MD (L4)", "nedladdning/latin/hartman_1804_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/hartman_1804_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/hartman_1804_terminology.json"),
            ("Argument JSON", "nedladdning/latin/hartman_1804_arguments.json"),
        ],
    },
    {
        "slug": "hasselbom-1732",
        "dir": "hasselbom_1732",
        "kind": "full",
        "vol": "Volym III",
        "year": "1732",
        "author": "Nils Hasselbom",
        "respondent": "Johan Lundmarck",
        "title_sv": "Den mänskliga kunskapens grader",
        "full_title_sv": "Filosofisk avhandling om den mänskliga kunskapens grader",
        "title_la": "Dissertatio philosophica de gradibus cognitionis humanæ",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym III · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#2b3b49",
        "cover_lines": ["Den mänskliga", "kunskapens", "grader"],
        "cover_sub": "De gradibus cognitionis humanæ (1732)",
        "summary": "Före-kantiansk kunskapsteori om skillnaden mellan att veta att något sker (som att vatten kokar över eld) och att förstå dess orsaker. Fullständig femlagersutgåva (L0–L4) med originalskanning, svensk översättning, 43 begrepp, 10 argument, 20 alternativa läsningar och 28 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Hasselbom_Lundmarck_1732_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Hasselbom_Lundmarck_1732_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/hasselbom_1732_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/hasselbom_1732_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/hasselbom_1732_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/hasselbom_1732_terminology.json"),
            ("Argument JSON", "nedladdning/latin/hasselbom_1732_arguments.json"),
        ],
    },
    {
        "slug": "miltopaeus-1665",
        "dir": "miltopaeus_1665",
        "kind": "full",
        "vol": "Volym IV",
        "year": "1665",
        "author": "Mårten Miltopaeus",
        "respondent": "Petter Platinus",
        "title_sv": "Abstraktion och begreppsbildning",
        "full_title_sv": "Filosofisk avhandling om abstraktion och begrepp samt deras användning",
        "title_la": "Dissertatio philosophica de abstractione et conceptu, eorumq; usu",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym IV · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#2f3d35",
        "cover_lines": ["Abstraktion", "och begrepps-", "bildning"],
        "cover_sub": "De abstractione et conceptu, eorumq; usu (1665)",
        "summary": "1600-talets skolastisk-filosofiska analys av abstraktion (abstractio), begrepp (conceptus), förstånd (intellectus) och förhållandet mellan det sinnliga och det allmänna. Fullständig femlagersutgåva (L0–L4) med originalskanning, svensk översättning, 69 begrepp, 24 argument, 18 alternativa läsningar och 50 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Miltopaeus_Platinus_1665_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Miltopaeus_Platinus_1665_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/miltopaeus_1665_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/miltopaeus_1665_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/miltopaeus_1665_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/miltopaeus_1665_terminology.json"),
            ("Argument JSON", "nedladdning/latin/miltopaeus_1665_arguments.json"),
        ],
    },
    {
        "slug": "hartman-1808",
        "dir": "hartman_1808",
        "kind": "full",
        "vol": "Volym V",
        "year": "1808",
        "author": "Gabriel Israel Hartman",
        "respondent": "Gustavus Fredericus Frosterus",
        "title_sv": "Försanthållandets tre grader",
        "full_title_sv": "Om försanthållandets tre grader: tro, antagande och vetande",
        "title_la": "De tribus gradibus persvasionis (des Fürwahrhaltens): credere: opinari: scire.",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym V · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#513245",
        "cover_lines": ["Försant-", "hållandets", "tre grader"],
        "cover_sub": "De tribus gradibus persvasionis (1808)",
        "summary": "Hartmans sena kunskapsteoretiska analys av försanthållandets tre grader — tro (credere), antagande (opinari) och vetande (scire) — i dialog med Kant. Fullständig arbetsutgåva (L1–L4) med 40 passager, 40 begrepp, 19 argument och 12 alternativa läsningar.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Hartman_Frosterus_1808_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Hartman_Frosterus_1808_kommenterad_oversattning_v0.1.docx"),
            ("Svensk MD (L4)", "nedladdning/latin/hartman_1808_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/hartman_1808_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/hartman_1808_terminology.json"),
            ("Argument JSON", "nedladdning/latin/hartman_1808_arguments.json"),
        ],
    },
    {
        "slug": "bilmark-1792",
        "dir": "bilmark_1792",
        "kind": "bilmark",
        "vol": "Volym VI",
        "year": "1792",
        "author": "Johan Bilmark",
        "respondent": "Lars (Laurentius) Wadell",
        "title_sv": "Om den goda smaken vid översättning",
        "full_title_sv": "Om den goda smaken, särskilt nödvändig vid översättning av böcker",
        "title_la": "De bono gustu, in vertendis libris apprime necessario",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym VI · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#3e3447",
        "cover_lines": ["Om den goda", "smaken vid", "översättning"],
        "cover_sub": "De bono gustu, in vertendis libris (1792)",
        "summary": "Hur återger översättaren en författares mening när ordagrann överföring brister? 1700-talets smakbegrepp (bonus gustus) i dialog med Anne Dacier och Montesquieu. Komplett arbetsutgåva (L0–L4) med originalskanning, 24 parallellavsnitt, 20 begreppsposter, argumentanalys, sakkommentar och granskningsrapport.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Bilmark_Wadell_1792_kommenterad.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Bilmark_Wadell_1792_kommenterad.docx"),
            ("Original PDF (L0)", "nedladdning/latin/bilmark_1792_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/bilmark_1792_svenska_lasutgava.md"),
            ("Latin MD (L2)", "nedladdning/latin/bilmark_1792_latin_transkription.md"),
            ("Begrepp CSV", "nedladdning/latin/bilmark_1792_begreppsregister.csv"),
            ("Underlag JSON", "nedladdning/latin/bilmark_1792_underlag.json"),
        ],
    },
    {
        "slug": "miltopaeus-1668",
        "dir": "miltopaeus_1668",
        "kind": "full",
        "vol": "Volym XIII",
        "year": "1668",
        "author": "Mårten Miltopaeus",
        "respondent": "Georg Prytz",
        "title_sv": "Om affekterna i allmänhet",
        "full_title_sv": "Filosofisk avhandling om affekterna i allmänhet",
        "title_la": "Dissertatio philosophica de affectibus in genere",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XIII · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#5a3a26",
        "cover_lines": ["Om affekterna", "i allmänhet"],
        "cover_sub": "De affectibus in genere (1668)",
        "alert": ALERT_REVISED,
        "summary": "Är affekter sjukdomar i själen, kan den vise ha dem och har djuren dem? Sexton teser i 1600-talets affektlära, riktade mot stoikerna, och ett corollarium om musikens makt. Arbetsutgåva (L0–L4) med originalskanning, 24 passager, 30 begrepp, 15 argument, 4 öppna frågor och 28 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Miltopaeus_Prytz_1668_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Miltopaeus_Prytz_1668_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/miltopaeus_1668_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/miltopaeus_1668_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/miltopaeus_1668_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/miltopaeus_1668_terminology.json"),
            ("Argument JSON", "nedladdning/latin/miltopaeus_1668_arguments.json"),
        ],
    },
    {
        "slug": "haartman-1730",
        "dir": "haartman_1730",
        "kind": "full",
        "vol": "Volym XIV",
        "year": "1730",
        "author": "Johan Haartman",
        "respondent": "Jacob Sirelius",
        "title_sv": "Om fördomar",
        "full_title_sv": "Om fördomar. Filosofisk avhandling",
        "title_la": "De præjudiciis, dissertatio philosophica",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XIV · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#27414a",
        "cover_lines": ["Om fördomar"],
        "cover_sub": "De præjudiciis (1730)",
        "alert": ALERT_REVISED,
        "summary": "Vad är en fördom, kommer den ur förståndet eller viljan och hur blir man av med den? Tidig upplysningsfilosofi från Åbo i dialog med Clauberg, Thomasius, Syrbius och Descartes. Arbetsutgåva (L0–L4) med originalskanning, 25 passager, 33 begrepp, 14 argument, 8 öppna frågor och 27 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Haartman_Sirelius_1730_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Haartman_Sirelius_1730_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/haartman_1730_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/haartman_1730_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/haartman_1730_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/haartman_1730_terminology.json"),
            ("Argument JSON", "nedladdning/latin/haartman_1730_arguments.json"),
        ],
    },
    {
        "slug": "mesterton-1750",
        "dir": "mesterton_1750",
        "kind": "full",
        "vol": "Volym XV",
        "year": "1750",
        "author": "Karl Mesterton",
        "respondent": "Karl Jerfvelin",
        "title_sv": "Om filosofisk synkretism",
        "full_title_sv": "Akademiskt prov om filosofisk synkretism",
        "title_la": "Specimen academicum de syncretismo philosophico",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XV · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#3a4028",
        "cover_lines": ["Om filosofisk", "synkretism"],
        "cover_sub": "De syncretismo philosophico (1750)",
        "alert": ALERT_REVISED,
        "summary": "Kan Platon och Aristoteles, eller filosofin och Skriften, göras eniga? En kritisk historia över försöken att sammanjämka oeniga läror, och ett försvar för tolerans utan falsk endräkt. Arbetsutgåva (L0–L4) med originalskanning, 18 passager, 29 begrepp, 8 argument, 3 öppna frågor och 41 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Mesterton_Jerfvelin_1750_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Mesterton_Jerfvelin_1750_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/mesterton_1750_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/mesterton_1750_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/mesterton_1750_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/mesterton_1750_terminology.json"),
            ("Argument JSON", "nedladdning/latin/mesterton_1750_arguments.json"),
        ],
    },
    {
        "slug": "lagus-1804",
        "dir": "lagus_1804",
        "kind": "full",
        "vol": "Volym XVI",
        "year": "1804",
        "author": "Anders Johan Lagus",
        "respondent": "Henrik Arenius",
        "title_sv": "Immanuel Kants lära om tiden, I",
        "full_title_sv": "Immanuel Kants lära om tiden, i korthet belyst. I. Metafysisk utredning",
        "title_la": "Immanuëlis Kant de tempore doctrina, breviter dilucidata. I",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XVI · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#2c3354",
        "cover_lines": ["Immanuel Kants", "lära om tiden, I"],
        "cover_sub": "Immanuëlis Kant de tempore doctrina (1804)",
        "alert": ALERT_REVISED,
        "summary": "Tidig nordisk Kantreception: tiden som sinnlighetens rena form, försvarad mot Eberhard, Locke, Leibniz och Fichte, med noter om Aristoteles, stoikerna och Epikuros. Arbetsutgåva (L0–L4) med originalskanning, 25 passager, 35 begrepp, 17 argument, 5 öppna frågor och 36 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Lagus_Arenius_1804_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Lagus_Arenius_1804_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/lagus_1804_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/lagus_1804_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/lagus_1804_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/lagus_1804_terminology.json"),
            ("Argument JSON", "nedladdning/latin/lagus_1804_arguments.json"),
        ],
    },
    {
        "slug": "mesterton-1751",
        "dir": "mesterton_1751",
        "kind": "paket",
        "vol": "Volym VIII",
        "year": "1751",
        "author": "Karl Mesterton",
        "respondent": "Petter Lindfors",
        "title_sv": "Om kunskap",
        "full_title_sv": "Filosofisk avhandling om kunskap",
        "title_la": "De cognitione, dissertatio philosophica",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym VIII · Översättning + OCR (Q0)",
        "cover_tag": "ÖVERSÄTTNING + OCR · Q0",
        "accent": "#2d4c5a",
        "cover_lines": ["Om kunskap"],
        "cover_sub": "De cognitione, dissertatio philosophica",
        "alert": ALERT_PAKET,
        "summary": "Kunskapsteori och kognition vid Kungliga Akademien i Åbo: vad kunskap är, dess grader och grunder i själen. Arbetsutgåva (L0–L4) med originalskanning, dubbel OCR, svensk läsutgåva och kommenterad utgåva.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/mesterton_1751_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/mesterton_1751_original.pdf"),
            ("Kommenterad MD", "nedladdning/latin/mesterton_1751_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/mesterton_1751_latin_arbetsbas.txt"),
        ],
    },
    {
        "slug": "mesterton-1752",
        "dir": "mesterton_1752",
        "kind": "paket",
        "vol": "Volym IX",
        "year": "1752",
        "author": "Karl Mesterton",
        "respondent": "Sven Algeér",
        "title_sv": "Om metafysikens nytta och nödvändighet I",
        "full_title_sv": "Om metafysikens nytta och nödvändighet. Första delen",
        "title_la": "Dissertatio philosophica de utilitate et necessitate metaphysicae, pars prior",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym IX · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#344e5e",
        "cover_lines": ["Om metafysikens", "nytta och", "nödvändighet I"],
        "cover_sub": "De utilitate et necessitate metaphysicae I",
        "alert": ALERT_PAKET,
        "summary": "Försvar för metafysiken som den första filosofin och dess epistemiska och teologiska nödvändighet. Arbetsutgåva (L0–L4) med originalskanning, bildkontrollerad arbetsbas, 31 begrepp, läsutgåva, textnära översättning och kommentarer.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/mesterton_1752_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/mesterton_1752_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/mesterton_1752_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/mesterton_1752_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/mesterton_1752_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/mesterton_1752_termer.csv"),
        ],
    },
    {
        "slug": "wallenius-1737",
        "dir": "wallenius_1737",
        "kind": "paket",
        "vol": "Volym X",
        "year": "1737",
        "author": "Johan Wallenius",
        "respondent": "Gustav Haartman",
        "title_sv": "Om definitioner",
        "full_title_sv": "Filosofisk avhandling om definitioner",
        "title_la": "Commentatio philosophica de definitionibus",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym X · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#4b3b52",
        "cover_lines": ["Filosofisk", "avhandling om", "definitioner"],
        "cover_sub": "Commentatio philosophica de definitionibus",
        "alert": ALERT_PAKET,
        "summary": "Systematisk begreppsanalys och logik kring nominal- och realdefinitioner, tydliga begrepp och vetenskaplig metod i 1730-talets Åbo. Arbetsutgåva (L0–L4) med originalskanning, arbetsbas, 30 begrepp och textnära översättning.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/wallenius_1737_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/wallenius_1737_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/wallenius_1737_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/wallenius_1737_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/wallenius_1737_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/wallenius_1737_termer.csv"),
        ],
    },
    {
        "slug": "hassel-1736",
        "dir": "hassel_1736",
        "kind": "paket",
        "vol": "Volym XI",
        "year": "1736",
        "author": "Henrik Hassel",
        "respondent": "Johan Bergstedt",
        "title_sv": "Om sanningskriteriet",
        "full_title_sv": "Om sanningskriteriet",
        "title_la": "De criterio veritatis",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XI · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#58422a",
        "cover_lines": ["Om sannings-", "kriteriet"],
        "cover_sub": "De criterio veritatis",
        "alert": ALERT_PAKET,
        "summary": "Hur avgör man om ett omdöme stämmer överens med den föreställda saken? En uppgörelse med sanningskriterier, skeptiska invändningar och kunskapssäkerhet. Arbetsutgåva (L0–L4) med originalskanning, 30 begrepp och 41 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/hassel_1736_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/hassel_1736_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/hassel_1736_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/hassel_1736_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/hassel_1736_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/hassel_1736_termer.csv"),
        ],
    },
    {
        "slug": "hassel-1744",
        "dir": "hassel_1744",
        "kind": "paket",
        "vol": "Volym XII",
        "year": "1744",
        "author": "Henrik Hassel",
        "respondent": "Jonas Dahlgren",
        "title_sv": "Om friheten att filosofera I",
        "full_title_sv": "Om friheten att filosofera, del I",
        "title_la": "De libertate philosophandi I",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XII · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#664928",
        "cover_lines": ["Om friheten", "att filosofera", "del I"],
        "cover_sub": "De libertate philosophandi I",
        "alert": ALERT_PAKET,
        "summary": "Filosofins och tänkandets frihet i förhållande till auktoritet, fördomar och vetenskaplig prövning vid Kungliga Akademien i Åbo. Arbetsutgåva (L0–L4) med originalskanning, 31 begrepp och 50 dokumenterade läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/hassel_1744_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/hassel_1744_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/hassel_1744_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/hassel_1744_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/hassel_1744_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/hassel_1744_termer.csv"),
        ],
    },
    {
        "slug": "bilmark-1798",
        "dir": "bilmark_1798",
        "kind": "full",
        "vol": "Volym XVIII",
        "year": "1798",
        "author": "Johan Bilmark",
        "respondent": "Abraham Liljenstrand",
        "title_sv": "Det moraliskt rätta och den allmänna nyttan",
        "full_title_sv": "Akademisk avhandling om konflikten mellan det moraliskt rätta och den allmänna nyttan",
        "title_la": "De collisione inter honestum & utilitatem publicam",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XVIII · Översättning + apparat (Q0)",
        "cover_tag": "ÖVERSÄTTNING + APPARAT · Q0",
        "accent": "#54303a",
        "cover_lines": ["Det moraliskt", "rätta och den", "allmänna nyttan"],
        "cover_sub": "De collisione inter honestum & utilitatem",
        "alert": ALERT_REVISED,
        "summary": "Får staten göra orätt för det allmännas bästa? En naturrättslig uppgörelse med Machiavelli och statsräsonen, prövad på Camillus, Aristides, Miltiades och Zopyros. Arbetsutgåva (L0–L4) med originalskanning, 18 passager, 28 begrepp, 14 argument, 2 öppna frågor och 25 läsnoter.",
        "downloads": [
            ("Kommenterad PDF", "nedladdning/latin/Bilmark_Liljenstrand_1798_kommenterad_oversattning_v0.1.pdf"),
            ("Kommenterad DOCX", "nedladdning/latin/Bilmark_Liljenstrand_1798_kommenterad_oversattning_v0.1.docx"),
            ("Original PDF (L0)", "nedladdning/latin/bilmark_1798_original.pdf"),
            ("Svensk MD (L4)", "nedladdning/latin/bilmark_1798_svenska_lasutgava.md"),
            ("Latin TXT (L2)", "nedladdning/latin/bilmark_1798_latin_normalized.txt"),
            ("Begrepp JSON", "nedladdning/latin/bilmark_1798_terminology.json"),
            ("Argument JSON", "nedladdning/latin/bilmark_1798_arguments.json"),
        ],
    },
    {
        "slug": "bilmark-1778",
        "dir": "bilmark_1778",
        "kind": "paket",
        "vol": "Volym XIX",
        "year": "1778",
        "author": "Johan Bilmark",
        "respondent": "Abraham Erik Arckenholtz",
        "title_sv": "Om medborgerlig frihet",
        "full_title_sv": "Om medborgerlig frihet",
        "title_la": "De libertate civili",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XIX · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#5d2d3d",
        "cover_lines": ["Om medborgerlig", "frihet"],
        "cover_sub": "De libertate civili",
        "alert": ALERT_PAKET,
        "summary": "Politisk filosofi och naturrätt: vad som skiljer medborgerlig frihet under lag från godtycke, självsvåld och ofrihet. Arbetsutgåva (L0–L4) med originalskanning, arbetsbas, 30 begrepp och 26 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/bilmark_1778_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/bilmark_1778_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/bilmark_1778_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/bilmark_1778_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/bilmark_1778_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/bilmark_1778_termer.csv"),
        ],
    },
    {
        "slug": "franzen-1798",
        "dir": "franzen_1798",
        "kind": "paket",
        "vol": "Volym XX",
        "year": "1798",
        "author": "Frans Mikael Franzén",
        "respondent": "Karl Henrik Forssman",
        "title_sv": "Människans plikter och moralens grund",
        "full_title_sv": "Om den yttersta principen för människans plikter",
        "title_la": "De principio ultimo officiorum hominis",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XX · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#384d3a",
        "cover_lines": ["Om den yttersta", "principen för", "människans plikter"],
        "cover_sub": "De principio ultimo officiorum hominis",
        "alert": ALERT_PAKET,
        "summary": "Moralfilosofisk undersökning i brytningstiden mellan 1700-talets naturrätt och Kants pliktetik: vilken yttersta princip bär upp människans moraliska förpliktelser? Arbetsutgåva (L0–L4) med originalskanning, 29 begrepp och 24 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/franzen_1798_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/franzen_1798_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/franzen_1798_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/franzen_1798_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/franzen_1798_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/franzen_1798_termer.csv"),
        ],
    },
    {
        "slug": "browallius-1745",
        "dir": "browallius_1745",
        "kind": "paket",
        "vol": "Volym XXI",
        "year": "1745",
        "author": "Johan Browallius",
        "respondent": "Gabriel Holmudd",
        "title_sv": "Intellektuella och moraliska dygder",
        "full_title_sv": "Om sambandet mellan intellektuella och moraliska dygder",
        "title_la": "Dissertatio philosophica de nexu inter virtutes intellectuales & morales",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XXI · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#2d5244",
        "cover_lines": ["Intellektuella", "och moraliska", "dygder"],
        "cover_sub": "De nexu inter virtutes intellectuales & morales",
        "alert": ALERT_PAKET,
        "summary": "Hur hänger förståndets odling samman med viljans och karaktärens dygd? En avhandling om samspelet mellan kunskap och etik vid Åbo akademi. Arbetsutgåva (L0–L4) med originalskanning, 30 begrepp och 29 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/browallius_1745_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/browallius_1745_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/browallius_1745_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/browallius_1745_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/browallius_1745_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/browallius_1745_termer.csv"),
        ],
    },
    {
        "slug": "scarin-1744",
        "dir": "scarin_1744",
        "kind": "paket",
        "vol": "Volym XXII",
        "year": "1744",
        "author": "Algot Scarin",
        "respondent": "Johan Frosterus",
        "title_sv": "Om filosofers klokhet",
        "full_title_sv": "Filosofisk betraktelse över filosofers klokhet",
        "title_la": "Meletema philosophicum de prudentia philosophantium",
        "institution": "Kungliga Akademien i Åbo",
        "badge": "Volym XXII · Översättning + begrepp (Q0)",
        "cover_tag": "ÖVERSÄTTNING + BEGREPP · Q0",
        "accent": "#4d4530",
        "cover_lines": ["Om filosofers", "klokhet"],
        "cover_sub": "Meletema philosophicum de prudentia philosophantium",
        "alert": ALERT_PAKET,
        "summary": "Om intellektuell klokhet, omdöme och måtta i filosofiskt arbete: hur filosofen undviker både övermodig sekterism och okritisk auktoritetstro. Arbetsutgåva (L0–L4) med originalskanning, 28 begrepp och 44 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/scarin_1744_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/scarin_1744_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/scarin_1744_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/scarin_1744_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/scarin_1744_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/scarin_1744_termer.csv"),
        ],
    },
    {
        "slug": "unonius-1666",
        "dir": "unonius_1666",
        "kind": "paket",
        "vol": "Volym XXIII",
        "year": "1666",
        "author": "Olaus Unonius",
        "respondent": "Henricus Stephani Sacklinius",
        "title_sv": "Om den naturliga kunskapen om Gud",
        "full_title_sv": "Filosofisk disputation om den naturliga kunskapen om Gud",
        "title_la": "Disputatio philosophica de cognitione Dei naturali",
        "institution": "Uppsala universitet",
        "badge": "Volym XXIII · Uppsala · Q0",
        "cover_tag": "UPPSALA · ÖVERSÄTTNING · Q0",
        "accent": "#2d3b5c",
        "cover_lines": ["Om den naturliga", "kunskapen", "om Gud"],
        "cover_sub": "Disputatio philosophica de cognitione Dei naturali",
        "alert": ALERT_PAKET,
        "summary": "Tidig svensk kunskapsteori och naturlig teologi från Uppsala universitet (1666): hur långt når det naturliga förnuftet i kunskapen om Gud, och hur förhåller den sig till uppenbarelsen? Arbetsutgåva (L0–L4) med 30 begrepp och 104 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/unonius_1666_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/unonius_1666_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/unonius_1666_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/unonius_1666_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/unonius_1666_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/unonius_1666_termer.csv"),
        ],
    },
    {
        "slug": "steuchius-1714",
        "dir": "steuchius_1714",
        "kind": "paket",
        "vol": "Volym XXIV",
        "year": "1714",
        "author": "Johannes Steuchius",
        "respondent": "Abrahamus Fougt",
        "title_sv": "Om skolastikernas filosofiska riktning",
        "full_title_sv": "Filosofisk avhandling om skolastikernas filosofiska riktning",
        "title_la": "Dissertatio philosophica de secta scholasticorum",
        "institution": "Uppsala universitet",
        "badge": "Volym XXIV · Uppsala · Q0",
        "cover_tag": "UPPSALA · ÖVERSÄTTNING · Q0",
        "accent": "#3b2f54",
        "cover_lines": ["Om skolastikernas", "filosofiska", "riktning"],
        "cover_sub": "Dissertatio philosophica de secta scholasticorum",
        "alert": ALERT_PAKET,
        "summary": "Filosofihistorisk uppgörelse från Uppsala (1714) med medeltidens skolastik: dess uppkomst, metod, begreppsapparat, förtjänster och brister. Arbetsutgåva (L0–L4) med originalskanning, 30 begrepp och 109 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/steuchius_1714_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/steuchius_1714_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/steuchius_1714_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/steuchius_1714_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/steuchius_1714_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/steuchius_1714_termer.csv"),
        ],
    },
    {
        "slug": "torner-1717",
        "dir": "torner_1717",
        "kind": "paket",
        "vol": "Volym XXV",
        "year": "1717",
        "author": "Fabianus Törner",
        "respondent": "Andreas Andreae Bergius",
        "title_sv": "Om nödfallet",
        "full_title_sv": "Filosofisk avhandling om nödfallet",
        "title_la": "Dissertatio philosophica de casu necessitatis",
        "institution": "Uppsala universitet",
        "badge": "Volym XXV · Uppsala · Q0",
        "cover_tag": "UPPSALA · ÖVERSÄTTNING · Q0",
        "accent": "#5a322d",
        "cover_lines": ["Om nödfallet"],
        "cover_sub": "Dissertatio philosophica de casu necessitatis",
        "alert": ALERT_PAKET,
        "summary": "Moral- och rättsfilosofi i Uppsala (1717): när medför extrem nöd undantag från positiva lagar, och var går gränsen mot det som aldrig får göras? Arbetsutgåva (L0–L4) med originalskanning, 32 begrepp och 36 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/torner_1717_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/torner_1717_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/torner_1717_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/torner_1717_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/torner_1717_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/torner_1717_termer.csv"),
        ],
    },
    {
        "slug": "ullen-1739",
        "dir": "ullen_1739",
        "kind": "paket",
        "vol": "Volym XXVI",
        "year": "1739",
        "author": "Petrus Ullén",
        "respondent": "Daniel Georgii Helsingius",
        "title_sv": "Om metafysikens natur och uppbyggnad",
        "full_title_sv": "Filosofisk avhandling om metafysikens natur och uppbyggnad",
        "title_la": "Dissertatio philosophica de natura et constitutione metaphysicae",
        "institution": "Uppsala universitet",
        "badge": "Volym XXVI · Uppsala · Q0",
        "cover_tag": "UPPSALA · ÖVERSÄTTNING · Q0",
        "accent": "#264653",
        "cover_lines": ["Om metafysikens", "natur och", "uppbyggnad"],
        "cover_sub": "De natura et constitutione metaphysicae",
        "alert": ALERT_PAKET,
        "summary": "Omfattande Uppsala-avhandling (1739, 52 sidor) av wolffianismens företrädare Petrus Ullén om metafysikens historia, ämnesområde, metod och nytta. Arbetsutgåva (L0–L4) med originalskanning, 28 begrepp och 41 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/ullen_1739_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/ullen_1739_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/ullen_1739_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/ullen_1739_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/ullen_1739_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/ullen_1739_termer.csv"),
        ],
    },
    {
        "slug": "sleincour-1771",
        "dir": "sleincour_1771",
        "kind": "paket",
        "vol": "Volym XXVII",
        "year": "1771",
        "author": "Johannes Petrus Sleincour",
        "respondent": "Fridericus Petri Stenhagen",
        "title_sv": "Guds allestädesnärvaro som moralisk drivkraft",
        "full_title_sv": "Att kunskapen om Guds allestädesnärvaro är den bästa drivkraften till att leva väl",
        "title_la": "Dissertatio academica, ostendens, cognitionem omnipraesentiae divinae optimum esse ad bene vivendum incitamentum",
        "institution": "Uppsala universitet",
        "badge": "Volym XXVII · Uppsala · Q0",
        "cover_tag": "UPPSALA · ÖVERSÄTTNING · Q0",
        "accent": "#3d4c3b",
        "cover_lines": ["Guds allestädes-", "närvaro som", "moralisk drivkraft"],
        "cover_sub": "Cognitionem omnipraesentiae divinae",
        "alert": ALERT_PAKET,
        "summary": "Religions- och moralfilosofi vid Uppsala universitet (1771): hur medvetandet om Guds allestädesnärvaro verkar som inre drivkraft för dygd och rättrådighet. Arbetsutgåva (L0–L4) med originalskanning, 28 begrepp och 63 läsbeslut.",
        "downloads": [
            ("Svensk MD (L4)", "nedladdning/latin/sleincour_1771_svenska_lasutgava.md"),
            ("Original PDF (L0)", "nedladdning/latin/sleincour_1771_original.pdf"),
            ("Textnära MD (L3)", "nedladdning/latin/sleincour_1771_svenska_textnara.md"),
            ("Kommenterad MD", "nedladdning/latin/sleincour_1771_svenska_kommenterad.md"),
            ("Latin TXT (L2)", "nedladdning/latin/sleincour_1771_latin_arbetsbas.txt"),
            ("Begrepp CSV", "nedladdning/latin/sleincour_1771_termer.csv"),
        ],
    },
]

def _roman_to_int(vol_label: str) -> int:
    m = re.search(r"\b([IVXLCDM]+)\b", vol_label)
    if not m:
        return 999
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    tot = prev = 0
    for ch in reversed(m.group(1)):
        v = vals[ch]
        tot = tot - v if v < prev else tot + v
        prev = v
    return tot


VOLUMES.sort(key=lambda v: _roman_to_int(v["vol"]))

PLANNED_VOLUMES = [
    ("Volym VII", "1745", "Nils Hasselbom / Henrik Poppius", "Kritik av Leibniz monadlära", "Dissertatio philosophica examen monadum Leibnitianarum quoad elementa corporum exhibens", "Planerad · Svensk 1700-talsreception av Leibniz och rationalismen (Åbo)"),
    ("Volym XVII", "1810", "Anders Johan Lagus / Fredrik Bergbom", "Representation som kunskapens yttersta princip", "Dissertatio metaphysica de repraesentatione originaria, principio cognoscendi ultimo", "Planerad · Jämförelseverk från den gemensamma akademiska traditionen i Åbo"),
]


def generate_covers():
    DL_DIR.mkdir(parents=True, exist_ok=True)
    for v in VOLUMES:
        inst = "UPPSALA UNIVERSITET" if "Uppsala" in v.get("institution", "") else "ÅBO AKADEMI"
        svg = make_cover_svg(
            v["vol"], v["year"], v["author"], v["cover_lines"],
            v["cover_sub"], v["cover_tag"], v["accent"], footer_inst=inst
        )
        (DL_DIR / f"{v['slug']}-omslag.svg").write_text(svg, encoding="utf-8")


def sync_downloads():
    """Copy public files from latin/<work>/ to site/nedladdning/latin/ for volumes with an original scan in kalla/."""
    for v in VOLUMES:
        if v.get("alert") is not ALERT_REVISED:
            continue
        w = LATIN_DIR / v["dir"]
        d = v["dir"]
        for f in w.glob("*_kommenterad_oversattning_v0.1.*"):
            shutil.copyfile(f, DL_DIR / f.name)
        shutil.copyfile(next((w / "kalla").glob("*.pdf")), DL_DIR / f"{d}_original.pdf")
        for src, dst in (
            ("svenska_lasutgava.md", "svenska_lasutgava.md"),
            ("latin_normalized.txt", "latin_normalized.txt"),
            ("terminology.json", "terminology.json"),
            ("philosophical_arguments.json", "arguments.json"),
        ):
            shutil.copyfile(w / src, DL_DIR / f"{d}_{dst}")


def latin_card_html(v: dict, base: str = "") -> str:
    cover = f"{base}nedladdning/latin/{v['slug']}-omslag.svg"
    href = f"{base}verk/{v['slug']}.html"
    first_dl_label, first_dl_path = v["downloads"][0]
    second_dl_label, second_dl_path = v["downloads"][1]
    author_line = f"{v['author']} / {v['respondent']} ({v['year']})"
    read_cta = "Öppna utgåva ↗" if v["kind"] in ("full", "bilmark", "paket") else "Läs transkription ↗"
    return f'''<article class="book-card latin-card" data-latin-status="{q(v['kind'])}">
 <a href="{q(href)}" class="book-visual latin-visual" aria-label="Öppna {q(v['title_sv'])}">
 <img loading="lazy" src="{q(cover)}" alt="Bokomslag: {q(v['title_sv'])}" width="160" height="256"><span class="book-badge">{q(v['badge'])}</span></a>
 <div class="book-content"><span class="book-author">{q(author_line)}</span><h3><a href="{q(href)}">{q(v['title_sv'])}</a></h3>
 <p class="latin-orig-title"><em>{q(v['title_la'])}</em></p>
 <p class="book-description">{q(v['summary'])}</p>
 <div class="book-links"><a href="{q(href)}">{read_cta}</a><a href="{q(base + first_dl_path)}" download>↓ {q(first_dl_label.split(' ')[0])}</a><a href="{q(base + second_dl_path)}" download>↓ {q(second_dl_label.split(' ')[0])}</a></div></div></article>'''


def latin_homepage_section_html() -> str:
    cards = "\n".join(latin_card_html(v, base="") for v in VOLUMES)
    planned_items = "".join(
        f'<li><strong>{q(vol)} ({q(yr)}) — {q(auth)}:</strong> {q(tsv)} <em>({q(tla)})</em> · <span class="muted-note">{q(note)}</span></li>'
        for vol, yr, auth, tsv, tla, note in PLANNED_VOLUMES
    )
    return f'''<section class="latin-section" id="svensk-latin"><div class="site-container section-pad">
 <div class="section-heading"><div><div class="eyebrow">Ny avdelning · 1650–1850</div><h2>Svensk filosofi på latin</h2></div>
 <p>Akademiska dissertationer på nylatin från det svenska riket — med början i Kungliga Akademien i Åbo. Byggda som öppna femlagersutgåvor (L0–L4) med parallelltext, begreppsdatabas och argumentregister.</p></div>
 <div class="latin-intro-strip">
  <div><strong>{len(VOLUMES)} kompletta arbetsutgåvor i v0.1 (1665–1808)</strong> · 20 avhandlingar från Kungliga Akademien i Åbo och 5 från Uppsala universitet — samtliga med latinsk källtext, svensk översättning, original-PDF och öppen filosofisk apparat.</div>
  <a class="btn btn-primary" href="latin.html">Utforska hela avdelningen &amp; begreppsdatabasen ↗</a>
 </div>
 <div class="book-grid latin-grid">{cards}</div>
 <div class="latin-upcoming"><h3>Kommande i utgivningsserien ({len(PLANNED_VOLUMES)} kvarvarande planerade volymer)</h3>
  <p style="margin:0 0 12px;color:#554b44">Planerade jämförelseverk vid Kungliga Akademien i Åbo. <a href="latin.html#kommande">Se tabellen på samlingssidan ↗</a></p>
  <ul>{planned_items}</ul>
 </div>
</div></section>'''


def load_work_passages(work_dir: Path, slug: str) -> list[dict]:
    align = json.loads((work_dir / "passage_alignment.json").read_text(encoding="utf-8"))
    if slug == "hartman-1801":
        norm_idx = json.loads((work_dir / "latin_normalized_index.json").read_text(encoding="utf-8"))
        p_map: dict[int, list[str]] = {}
        for entry in norm_idx:
            txt = entry.get("text", "")
            for pidx in entry.get("source_paragraphs", []):
                p_map.setdefault(int(pidx), []).append(txt)
        out = []
        for p in align:
            seen: list[str] = []
            for pidx in p.get("source_paragraphs", []):
                for seg in p_map.get(int(pidx), []):
                    if seg not in seen:
                        seen.append(seg)
            out.append({
                "id": p["id"],
                "section": p.get("section", ""),
                "kind": p.get("kind", "text"),
                "latin": "\n".join(seen),
                "swedish": p.get("translation", ""),
                "q": f"{p.get('transcription_q','Q0')} / {p.get('translation_q','Q0')}",
            })
        return out
    else:
        return [
            {
                "id": p["id"],
                "section": p.get("section", ""),
                "kind": p.get("kind", "text"),
                "latin": p.get("normalized_source") or p.get("latin_normalized") or p.get("source_reading") or p.get("source_text") or p.get("latin_original") or p.get("source_original", ""),
                "swedish": p.get("translation", ""),
                "q": p.get("status") or f"{p.get('transcription_q','Q0')} / {p.get('translation_q','Q0')}",
            }
            for p in align
        ]


def normalize_argument(a: dict, work_label: str) -> dict:
    exp = a.get("explicit_premises_reconstruction") or a.get("explicit_premises") or a.get("premises") or []
    imp = a.get("implicit_premises_editorial") or a.get("implicit_premises") or []
    if isinstance(exp, str):
        exp = [exp]
    if isinstance(imp, str):
        imp = [imp]
    inf = a.get("inference_editorial") or a.get("inference_and_conclusion") or ""
    concl = a.get("conclusion_reconstruction") or a.get("conclusion") or ""
    crit = a.get("alternative_reading_or_critique") or a.get("alternative_interpretation_or_objection") or a.get("assessment") or ""
    return {
        "work": work_label,
        "id": a.get("argument_id") or a.get("id", ""),
        "section": a.get("section") or a.get("passage_id", ""),
        "source": a.get("source") or a.get("passage_id", ""),
        "problem": a.get("philosophical_problem") or a.get("summary", ""),
        "excerpt": a.get("original_formulation_excerpt", ""),
        "explicit": exp,
        "implicit": imp,
        "inference": inf,
        "conclusion": concl,
        "critique": crit,
    }


def render_terminology_table(terms: list[dict], show_work: bool = False) -> str:
    rows = []
    for t in terms:
        sv = t.get("svenska") or t.get("swedish", "")
        alts = ", ".join(t.get("alternatives") or [])
        locs = t.get("locations")
        if not locs and t.get("units"):
            locs = ", ".join(str(x) for x in t["units"])
        search_txt = " ".join([
            str(t.get("latin", "")), str(sv), alts,
            str(t.get("comment", "")), str(t.get("work", ""))
        ]).casefold()
        work_td = f"<td>{q(t.get('work',''))}</td>" if show_work else ""
        rows.append(
            f'<tr data-search="{q(search_txt)}">'
            f'<td><strong><em>{q(t.get("latin",""))}</em></strong></td>'
            f'<td>{q(sv)}</td>'
            f'<td>{q(alts)}</td>'
            f'{work_td}'
            f'<td>{q(locs or "")}</td>'
            f'<td>{q(t.get("comment",""))}</td>'
            f'</tr>'
        )
    work_th = "<th>Verk</th>" if show_work else ""
    return f'''<div class="latin-table-wrap"><table class="latin-table">
<thead><tr><th>Latin</th><th>Vald svenska</th><th>Alternativ</th>{work_th}<th>Ställen</th><th>Kommentar</th></tr></thead>
<tbody>{"".join(rows)}</tbody></table></div>'''


def render_arguments_cards(args: list[dict], show_work: bool = False) -> str:
    cards = []
    for a in args:
        search_txt = " ".join([a["id"], a["problem"], a["excerpt"], a["conclusion"], a["inference"], a["work"]]).casefold()
        exp_li = "".join(f"<li>{q(x)}</li>" for x in a["explicit"])
        imp_li = "".join(f"<li>{q(x)}</li>" for x in a["implicit"])
        work_pill = f'<span class="arg-work">{q(a["work"])}</span>' if show_work else ""
        excerpt_html = f'<blockquote class="arg-latin">{q(a["excerpt"])}</blockquote>' if a["excerpt"] else ""
        imp_block = f'<div><strong>Implicita premisser (red.):</strong><ul>{imp_li}</ul></div>' if imp_li else ""
        inf_html = f'<p><strong>Slutledning:</strong> {q(a["inference"])}</p>' if a["inference"] else ""
        concl_html = f'<p><strong>Slutsats:</strong> {q(a["conclusion"])}</p>' if a["conclusion"] else ""
        crit_html = f'<p class="arg-crit"><strong>Alternativ läsning / bedömning:</strong> {q(a["critique"])}</p>' if a["critique"] else ""
        cards.append(f'''<article class="arg-card" data-search="{q(search_txt)}">
 <div class="arg-head"><span class="arg-id">{q(a["id"])}</span>{work_pill}<span class="arg-sec">{q(a["source"])}</span></div>
 <h4>{q(a["problem"].capitalize())}</h4>
 {excerpt_html}
 <div class="arg-grid">
  <div><strong>Premisser:</strong><ul>{exp_li}</ul></div>
  {imp_block}
 </div>
 {inf_html}{concl_html}{crit_html}
</article>''')
    return "".join(cards)


DEFAULT_ALERT = '<strong>Arbetsutgåva v0.1 (Q0 · Svensk filosofi på latin).</strong> Maskinassisterad översättning utan extern fackgranskning. Originaltrycket och den tillhandahållna latinska transkriptionen har ännu inte kollationerats oberoende.'


def build_hartman_page(v: dict):
    wdir = LATIN_DIR / v["dir"]
    meta = json.loads((wdir / "metadata.json").read_text(encoding="utf-8"))
    las_md = (wdir / "svenska_lasutgava.md").read_text(encoding="utf-8")
    komm_md = (wdir / "svenska_kommenterad.md").read_text(encoding="utf-8")
    dip_txt = (wdir / "latin_diplomatic.txt").read_text(encoding="utf-8")
    terms = json.loads((wdir / "terminology.json").read_text(encoding="utf-8"))
    raw_args = json.loads((wdir / "philosophical_arguments.json").read_text(encoding="utf-8"))
    alt_reads = json.loads((wdir / "alternative_readings.json").read_text(encoding="utf-8"))
    passages = load_work_passages(wdir, v["slug"])
    norm_args = [normalize_argument(a, f"{v['author']} ({v['year']})") for a in raw_args]

    # Parallel rows
    par_rows = []
    for p in passages:
        par_rows.append(
            f'<div class="par-row"><div class="par-meta"><span>{q(p["id"])}</span> · § {q(p["section"])} · {q(p["q"])}</div>'
            f'<div class="par-cols">'
            f'<div class="par-col par-la"><div class="par-col-label">Latin (L2 normaliserad)</div><p>{q(p["latin"]).replace(chr(10), "<br>")}</p></div>'
            f'<div class="par-col par-sv"><div class="par-col-label">Svenska (L3 textnära)</div><p>{q(p["swedish"]).replace(chr(10), "<br>")}</p></div>'
            f'</div></div>'
        )

    # Alternative readings table (supports both Hartman and Pilot 003/004 schemas)
    alt_rows = []
    for r in alt_reads:
        loc = r.get("source_location") or r.get("passage_id") or f"§ {r.get('section', '')}"
        src_r = r.get("source_reading") or r.get("anchor", "")
        prop_r = r.get("proposed_reading") or r.get("proposal", "")
        trans_r = r.get("translation", "")
        comm_r = r.get("comment") or r.get("issue", "")
        alt_rows.append(
            f'<tr><td><strong>{q(r.get("id",""))}</strong><br><small>{q(loc)}</small></td>'
            f'<td><em>{q(src_r)}</em></td>'
            f'<td><em>{q(prop_r)}</em></td>'
            f'<td>{q(trans_r)}</td>'
            f'<td>{q(comm_r)}</td></tr>'
        )
    alt_table = (
        '<div class="latin-table-wrap"><table class="latin-table">'
        '<thead><tr><th>ID / Plats</th><th>Källäsning / ankare</th><th>Föreslagen läsning</th><th>Översättning</th><th>Kommentar / fråga</th></tr></thead>'
        f'<tbody>{"".join(alt_rows)}</tbody></table></div>'
    )

    # Optional editorial transcription tabs (L0/L1 notes & page map for Hasselbom 1732 & Miltopaeus 1665)
    extra_tabs = []
    extra_panels = []
    noter_path = wdir / "redaktionellt" / "lasnoter.tsv"
    if noter_path.exists():
        n_rows = max(0, len(noter_path.read_text(encoding="utf-8").splitlines()) - 1)
        extra_tabs.append(f'<button class="layer-tab" role="tab" aria-selected="false" data-tab="noter">Läsnoter ({n_rows})</button>')
        extra_panels.append(f'<section class="layer-panel" data-panel="noter" hidden>{load_tsv_table(noter_path)}</section>')
    sid_path = wdir / "redaktionellt" / "sidkarta.tsv"
    if sid_path.exists():
        extra_tabs.append('<button class="layer-tab" role="tab" aria-selected="false" data-tab="sidkarta">Sidkarta</button>')
        extra_panels.append(f'<section class="layer-panel" data-panel="sidkarta" hidden>{load_tsv_table(sid_path)}</section>')

    dl_links = "".join(
        f'<a href="../{q(path)}" download>{q(lbl)} ↓</a>' for lbl, path in v["downloads"]
    )
    rights_txt = meta.get("rights") or "Originaltrycket är historiskt och fritt; modern transkription, översättning och redaktionella kommentarer publiceras som öppen arbetsutgåva (v0.1, Q0)."
    scope_txt = meta.get("scope") or f"{len(passages)} passager, {len(terms)} begrepp, {len(norm_args)} argument"

    doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{q(v["title_sv"])} ({q(v["year"])}) – {q(v["author"])} | Fria klassiker</title>
<meta name="description" content="{q(v['summary'])}">
<link rel="icon" type="image/svg+xml" href="../assets/brand-mark.svg">
<link rel="stylesheet" href="../stil.css"><link rel="stylesheet" href="../portal.css">
<script defer src="../portal.js"></script></head>
<body class="reader-page latin-reader-page">
{site_alert(v.get('alert') or DEFAULT_ALERT)}
{site_header('../', active='latin')}
<main class="reader-main latin-wide-main">
 <a class="reader-crumb" href="../latin.html">← Till Svensk filosofi på latin (1650–1850)</a>
 <h1>{q(v["title_sv"])}</h1>
 <p class="noindent forf">{q(v["author"])} (preses) · Respondent: {q(v["respondent"])} · {q(v["institution"])}, {q(v["year"])}</p>
 <p class="latin-subtitle"><em>{q(v["title_la"])}</em></p>

 <div class="reader-toolbar" role="group" aria-label="Läsverktyg och nedladdningar">
  <span>Läsläge &amp; öppna datafiler ({q(v["vol"])})</span>
  <div class="reader-tools">
   <button type="button" data-reader-action="smaller" aria-label="Minska textstorleken">A−</button>
   <button type="button" data-reader-action="larger" aria-label="Öka textstorleken">A+</button>
   <button type="button" data-reader-action="night" aria-pressed="false">Mörkt läsläge</button>
   {dl_links}
  </div>
 </div>

 <div class="ai latin-meta-box">
  <p><strong>Käll- och statusredovisning ({q(meta.get("version","0.1"))}):</strong> Transkription: <strong>{q(meta.get("transcription_verification","Q0"))}</strong> · Översättning: <strong>{q(meta.get("translation_verification","Q0"))}</strong> · Omfattning: {q(scope_txt)}</p>
  <p style="margin-top:.55rem"><strong>Rättighetsnotis:</strong> {q(rights_txt)}</p>
 </div>

 <div class="layer-tabs" role="tablist" aria-label="Välj textlager eller apparat">
  <button class="layer-tab" role="tab" aria-selected="true" data-tab="l4">L4 · Svensk läsutgåva</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="parallel">L2/L3 · Parallellvisning ({len(passages)})</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="komm">Kommenterad utgåva</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="l1">L1 · Diplomatisk latin</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="terms">Begrepp ({len(terms)})</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="args">Argument ({len(norm_args)})</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="alt">Alternativa läsningar ({len(alt_reads)})</button>
  {"".join(extra_tabs)}
 </div>

 <section class="layer-panel" data-panel="l4">{md_to_html(las_md)}</section>
 <section class="layer-panel" data-panel="parallel" hidden>
  <p class="panel-lead">Varje passage visas sida vid sida: normaliserat latinskt original (L2) till vänster och textnära svensk översättning (L3) till höger.</p>
  <div class="par-list">{"".join(par_rows)}</div>
 </section>
 <section class="layer-panel" data-panel="komm" hidden>{md_to_html(komm_md)}</section>
 <section class="layer-panel" data-panel="l1" hidden>
  <p class="panel-lead">Diplomatisk latinsk transkription (L1) med bevarad stavning och källmarkörer.</p>
  <pre class="latin-pre">{q(dip_txt)}</pre>
 </section>
 <section class="layer-panel" data-panel="terms" hidden>
  <div class="panel-search-row"><label class="search-box"><input type="search" class="table-filter" data-target="#terms-{q(v['slug'])}" placeholder="Filtrera latinska eller svenska begrepp…" aria-label="Filtrera begrepp"></label></div>
  <div id="terms-{q(v['slug'])}">{render_terminology_table(terms, show_work=False)}</div>
 </section>
 <section class="layer-panel" data-panel="args" hidden>
  <div class="panel-search-row"><label class="search-box"><input type="search" class="card-filter" data-target="#args-{q(v['slug'])}" placeholder="Sök i filosofiska argument…" aria-label="Sök i argument"></label></div>
  <div id="args-{q(v['slug'])}">{render_arguments_cards(norm_args, show_work=False)}</div>
 </section>
 <section class="layer-panel" data-panel="alt" hidden>
  <p class="panel-lead">Textställen med osäker källa, alternativa läsningar eller öppna tolkningsfrågor (inte tyst reparerade).</p>
  {alt_table}
 </section>
 {"".join(extra_panels)}
</main>
{site_footer('../')}</body></html>'''
    (VERK_DIR / f"{v['slug']}.html").write_text(doc, encoding="utf-8")


def load_tsv_table(path: Path) -> str:
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows:
        return "<p>Inga poster.</p>"
    head = "".join(f"<th>{q(c)}</th>" for c in rows[0])
    body = "".join(
        "<tr>" + "".join(f"<td>{q(c)}</td>" for c in r) + "</tr>"
        for r in rows[1:]
    )
    return f'<div class="latin-table-wrap"><table class="latin-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def build_transcription_page(v: dict):
    wdir = LATIN_DIR / v["dir"]
    meta = json.loads((wdir / "redaktionellt" / "metadata.json").read_text(encoding="utf-8"))
    las_md = (wdir / "transkription" / "latin_lastranskription.md").read_text(encoding="utf-8")
    rad_txt = next((wdir / "transkription").glob("*radtrogen*.txt")).read_text(encoding="utf-8")
    noter_html = load_tsv_table(wdir / "redaktionellt" / "lasnoter.tsv")
    sid_html = load_tsv_table(wdir / "redaktionellt" / "sidkarta.tsv")
    kontroll_path = wdir / "redaktionellt" / "kontrollrapport.md"
    kontroll_html = md_to_html(kontroll_path.read_text(encoding="utf-8")) if kontroll_path.exists() else ""

    dl_links = "".join(
        f'<a href="../{q(path)}" download>{q(lbl)} ↓</a>' for lbl, path in v["downloads"]
    )
    n_notes = meta.get("editorial_note_count", "")
    kontroll_tab = '<button class="layer-tab" role="tab" aria-selected="false" data-tab="kontroll">Kontrollrapport</button>' if kontroll_html else ""
    kontroll_panel = f'<section class="layer-panel" data-panel="kontroll" hidden>{kontroll_html}</section>' if kontroll_html else ""

    doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{q(v["title_sv"])} ({q(v["year"])}) – {q(v["author"])} | Fria klassiker</title>
<meta name="description" content="{q(v['summary'])}">
<link rel="icon" type="image/svg+xml" href="../assets/brand-mark.svg">
<link rel="stylesheet" href="../stil.css"><link rel="stylesheet" href="../portal.css">
<script defer src="../portal.js"></script></head>
<body class="reader-page latin-reader-page">
{site_alert(f'<strong>Latinsk transkription v0.1 klar · Svensk översättning (L3–L4) kommer snart.</strong> AI-assisterad, visuellt bildkontrollerad arbetsversion utan fristående fackgranskning.')}
{site_header('../', active='latin')}
<main class="reader-main latin-wide-main">
 <a class="reader-crumb" href="../latin.html">← Till Svensk filosofi på latin (1650–1850)</a>
 <h1>{q(v["title_sv"])}</h1>
 <p class="noindent forf">{q(v["author"])} (preses) · Respondent: {q(v["respondent"])} · {q(v["institution"])}, {q(v["year"])}</p>
 <p class="latin-subtitle"><em>{q(v["title_la"])}</em></p>

 <div class="reader-toolbar" role="group" aria-label="Läsverktyg och nedladdningar">
  <span>Läsläge &amp; källfiler ({q(v["vol"])})</span>
  <div class="reader-tools">
   <button type="button" data-reader-action="smaller" aria-label="Minska textstorleken">A−</button>
   <button type="button" data-reader-action="larger" aria-label="Öka textstorleken">A+</button>
   <button type="button" data-reader-action="night" aria-pressed="false">Mörkt läsläge</button>
   {dl_links}
  </div>
 </div>

 <div class="coming-soon-banner">
  <strong>Svensk översättning kommer snart (L3–L4).</strong> För denna volym finns redan originalskanningen (<strong>L0</strong>), radtrogen diplomatisk transkription (<strong>L1</strong>), latinsk lästranskription (<strong>L2</strong>) samt {q(n_notes)} dokumenterade läsnoter. Svensk textnära översättning, läsutgåva, begreppsdatabas och argumentregister publiceras i nästa steg.
 </div>

 <div class="ai latin-meta-box">
  <p><strong>Tryckuppgift:</strong> {q(meta.get("imprint_as_printed",""))} · <strong>Omfattning:</strong> {q(meta.get("extent",""))} · <strong>PDF-sidor:</strong> {q(meta.get("pdf_page_count",""))}</p>
  <p style="margin-top:.5rem"><strong>Granskning:</strong> {q(meta.get("review",""))}</p>
 </div>

 <div class="layer-tabs" role="tablist" aria-label="Välj transkriptionslager">
  <button class="layer-tab" role="tab" aria-selected="true" data-tab="l2">L2 · Latinsk lästranskription</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="l1">L1 · Radtrogen diplomatisk</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="noter">Läsnoter ({q(n_notes)})</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="sidkarta">Sidkarta</button>
  {kontroll_tab}
 </div>

 <section class="layer-panel" data-panel="l2">{md_to_html(las_md)}</section>
 <section class="layer-panel" data-panel="l1" hidden>
  <p class="panel-lead">Radtrogen diplomatisk transkription (L1) med originalets radbrytningar, förkortningsstreck och markerade osäkerheter <code>⟦ord?⟧</code>.</p>
  <pre class="latin-pre">{q(rad_txt)}</pre>
 </section>
 <section class="layer-panel" data-panel="noter" hidden>{noter_html}</section>
 <section class="layer-panel" data-panel="sidkarta" hidden>{sid_html}</section>
 {kontroll_panel}
</main>
{site_footer('../')}</body></html>'''
    (VERK_DIR / f"{v['slug']}.html").write_text(doc, encoding="utf-8")


def load_bilmark_terms(wdir: Path) -> list[dict]:
    csv_path = wdir / "deliverables" / "Bilmark_Wadell_1792_begreppsregister.csv"
    out = []
    with open(csv_path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            func = r.get("argumentfunktion", "").strip()
            risk = r.get("tolkningsrisk", "").strip()
            comment = f"{func} Risk: {risk}".strip() if risk else func
            out.append({
                "latin": r.get("originalterm", ""),
                "svenska": r.get("svensk_atergivning", ""),
                "alternatives": [],
                "locations": r.get("avsnitt", ""),
                "comment": comment,
            })
    return out


def build_bilmark_page(v: dict):
    wdir = LATIN_DIR / v["dir"]
    deliv = wdir / "deliverables"
    underlag = json.loads((deliv / "Bilmark_Wadell_1792_underlag.json").read_text(encoding="utf-8"))
    meta = underlag.get("metadata", {})
    units = underlag.get("units", [])
    las_md = (deliv / "Bilmark_Wadell_1792_lasutgava.md").read_text(encoding="utf-8")
    komm_md = (deliv / "Bilmark_Wadell_1792_kommenterad.md").read_text(encoding="utf-8")
    trans_md = (deliv / "Bilmark_Wadell_1792_transkription.md").read_text(encoding="utf-8")
    arg_md = (deliv / "Bilmark_Wadell_1792_begrepp_och_argument.md").read_text(encoding="utf-8")
    sak_md = (deliv / "Bilmark_Wadell_1792_sakkommentar.md").read_text(encoding="utf-8")
    rapp_md = (deliv / "Bilmark_Wadell_1792_granskningsrapport.md").read_text(encoding="utf-8")
    supp_md = (deliv / "Bilmark_Wadell_1792_supplement_preliminart.md").read_text(encoding="utf-8")
    terms = load_bilmark_terms(wdir)

    par_rows = []
    for u in units:
        chk = "bildkontrollerad" if u.get("image_checked") else "ej bildkontrollerad"
        par_rows.append(
            f'<div class="par-row"><div class="par-meta"><span>{q(u.get("id",""))}</span> · {q(u.get("heading",""))} · s. {q(u.get("pages",""))} · {chk}</div>'
            f'<div class="par-cols">'
            f'<div class="par-col par-la"><div class="par-col-label">Originaltext (L2)</div><p>{q(u.get("original","")).replace(chr(10), "<br>")}</p></div>'
            f'<div class="par-col par-sv"><div class="par-col-label">Svenska (L3/L4)</div><p>{q(u.get("svenska","")).replace(chr(10), "<br>")}</p></div>'
            f'</div></div>'
        )

    dl_links = "".join(
        f'<a href="../{q(path)}" download>{q(lbl)} ↓</a>' for lbl, path in v["downloads"]
    )

    doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{q(v["title_sv"])} ({q(v["year"])}) – {q(v["author"])} | Fria klassiker</title>
<meta name="description" content="{q(v['summary'])}">
<link rel="icon" type="image/svg+xml" href="../assets/brand-mark.svg">
<link rel="stylesheet" href="../stil.css"><link rel="stylesheet" href="../portal.css">
<script defer src="../portal.js"></script></head>
<body class="reader-page latin-reader-page">
{site_alert('<strong>Arbetsutgåva v0.1 (Q0 · Svensk filosofi på latin).</strong> Hela huvudtexten och paketexemplarets förtexter är bildkontrollerade. Två extra dedikationssidor i Doria-exemplaret ligger enbart som preliminärt, ej bildkollationerat supplement. Ingen extern mänsklig slutgranskning har utförts.')}
{site_header('../', active='latin')}
<main class="reader-main latin-wide-main">
 <a class="reader-crumb" href="../latin.html">← Till Svensk filosofi på latin (1650–1850)</a>
 <h1>{q(v["full_title_sv"])}</h1>
 <p class="noindent forf">{q(v["author"])} (preses) · Respondent: {q(v["respondent"])} · {q(v["institution"])}, {q(meta.get("defence_date", v["year"]))}</p>
 <p class="latin-subtitle"><em>{q(v["title_la"])}</em></p>

 <div class="reader-toolbar" role="group" aria-label="Läsverktyg och nedladdningar">
  <span>Läsläge &amp; öppna datafiler ({q(v["vol"])})</span>
  <div class="reader-tools">
   <button type="button" data-reader-action="smaller" aria-label="Minska textstorleken">A−</button>
   <button type="button" data-reader-action="larger" aria-label="Öka textstorleken">A+</button>
   <button type="button" data-reader-action="night" aria-pressed="false">Mörkt läsläge</button>
   {dl_links}
  </div>
 </div>

 <div class="ai latin-meta-box">
  <p><strong>Käll- och statusredovisning (v{q(meta.get("version","0.1"))}):</strong> {q(meta.get("status",""))} · Tryck: {q(meta.get("place","Åbo"))}, {q(meta.get("printer","Frenckell"))} · Individuellt författarskap till huvudtexten är inte fastställt genom titelbladet. Se även <a href="../filosofer/bilmark.html">personartikeln om Johan Bilmark och Lars Wadell</a>.</p>
  <p style="margin-top:.55rem"><strong>Utgåvans gräns:</strong> Hela huvudtexten har bildkontrollerats, men två extra dedikationssidor i Doria-exemplarets förtext finns enbart som <strong>preliminärt, ej bildkollationerat supplement</strong>.</p>
 </div>

 <div class="layer-tabs" role="tablist" aria-label="Välj textlager eller apparat">
  <button class="layer-tab" role="tab" aria-selected="true" data-tab="l4">L4 · Svensk läsutgåva</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="parallel">L2/L3 · Parallellvisning ({len(units)})</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="komm">Kommenterad utgåva</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="l2">L2 · Latinsk transkription</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="terms">Begrepp ({len(terms)})</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="args">Begrepp &amp; argument</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="sak">Sakkommentar</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="rapp">Granskningsrapport</button>
  <button class="layer-tab" role="tab" aria-selected="false" data-tab="supp">Supplement (preliminärt)</button>
 </div>

 <section class="layer-panel" data-panel="l4">{md_to_html(las_md)}</section>
 <section class="layer-panel" data-panel="parallel" hidden>
  <p class="panel-lead">Originaltext (L2) till vänster och svensk översättning (L3/L4) till höger, med stabila avsnitts-ID:n (<code>B1792-</code>).</p>
  <div class="par-list">{"".join(par_rows)}</div>
 </section>
 <section class="layer-panel" data-panel="komm" hidden>{md_to_html(komm_md)}</section>
 <section class="layer-panel" data-panel="l2" hidden>{md_to_html(trans_md)}</section>
 <section class="layer-panel" data-panel="terms" hidden>
  <div class="panel-search-row"><label class="search-box"><input type="search" class="table-filter" data-target="#terms-bilmark" placeholder="Filtrera latinska eller svenska begrepp…" aria-label="Filtrera begrepp"></label></div>
  <div id="terms-bilmark">{render_terminology_table(terms, show_work=False)}</div>
 </section>
 <section class="layer-panel" data-panel="args" hidden>{md_to_html(arg_md)}</section>
 <section class="layer-panel" data-panel="sak" hidden>{md_to_html(sak_md)}</section>
 <section class="layer-panel" data-panel="rapp" hidden>{md_to_html(rapp_md)}</section>
 <section class="layer-panel" data-panel="supp" hidden>
  <div class="coming-soon-banner"><strong>Preliminärt, ej bildkollationerat supplement.</strong> Nedanstående två extra dedikationssidor bygger på OCR-vittne ur Doria-exemplaret och har ännu inte bildkollationerats mot originaltrycket.</div>
  {md_to_html(supp_md)}
 </section>
</main>
{site_footer('../')}</body></html>'''
    (VERK_DIR / f"{v['slug']}.html").write_text(doc, encoding="utf-8")


def load_paket_terms(wdir: Path) -> list[dict]:
    qa_dir = wdir / "03_Kvalitetsgranskning_och_Underlag"
    if not qa_dir.exists():
        return []
    csvs = sorted(qa_dir.glob("*termer*.csv"))
    if not csvs:
        return []
    out = []
    with open(csvs[0], encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            latin = (r.get("latin") or r.get("Latin eller tyska") or r.get("Latinsk term") or "").strip()
            sv = (r.get("rekommenderad_svenska") or r.get("Rekommenderad svenska") or r.get("Svenskt förstahandsval") or "").strip()
            note = (r.get("avgransning_och_belagg") or r.get("Avgränsning och belägg") or r.get("Avgränsning och lokator") or "").strip()
            if not latin and not sv:
                continue
            out.append({
                "latin": latin,
                "svenska": sv,
                "alternatives": [],
                "locations": "",
                "comment": note,
            })
    return out


def build_paket_page(v: dict):
    wdir = LATIN_DIR / v["dir"]
    tr_dir = wdir / "04_Oversattning"
    ocr_dir = wdir / "02_Transkribering_OCR"
    qa_dir = wdir / "03_Kvalitetsgranskning_och_Underlag"

    las_md = (tr_dir / "svenska_lasutgava.md").read_text(encoding="utf-8")
    komm_md = (tr_dir / "svenska_kommenterad.md").read_text(encoding="utf-8")
    textnara_p = tr_dir / "svenska_textnara.md"
    textnara_md = textnara_p.read_text(encoding="utf-8") if textnara_p.exists() else ""
    gransk_p = tr_dir / "granskningslista.md"
    gransk_md = gransk_p.read_text(encoding="utf-8") if gransk_p.exists() else ""

    arb_files = sorted(qa_dir.glob("*arbetsbas*.txt")) if qa_dir.exists() else []
    if arb_files:
        l2_txt = arb_files[0].read_text(encoding="utf-8")
        l2_label = "L2 · Bildkontrollerad latinsk arbetsbas"
    elif (ocr_dir / "full_transcript_normalized.txt").exists():
        l2_txt = (ocr_dir / "full_transcript_normalized.txt").read_text(encoding="utf-8")
        l2_label = "L2 · Normaliserad latinsk OCR"
    else:
        l2_txt = (ocr_dir / "ppocrv6_normalized.txt").read_text(encoding="utf-8")
        l2_label = "L2 · Normaliserad latinsk OCR"

    dip_p = ocr_dir / "full_transcript_diplomatic.txt"
    if not dip_p.exists():
        dip_p = ocr_dir / "ppocrv6_diplomatic.txt"
    l1_txt = dip_p.read_text(encoding="utf-8") if dip_p.exists() else ""

    kval_files = sorted(qa_dir.glob("*Kvalitetsgranskning*.md")) if qa_dir.exists() else []
    kval_md = kval_files[0].read_text(encoding="utf-8") if kval_files else ""
    disagree_p = ocr_dir / "disagreement_report.md"
    disagree_md = disagree_p.read_text(encoding="utf-8") if disagree_p.exists() else ""

    terms = load_paket_terms(wdir)

    meta_parts = [f"<strong>Institution:</strong> {q(v['institution'])} ({q(v['year'])})"]
    rm_p = tr_dir / "run_metadata.json"
    if rm_p.exists():
        rm = json.loads(rm_p.read_text(encoding="utf-8"))
        if rm.get("model"):
            meta_parts.append(f"<strong>Modell:</strong> {q(rm['model'])}")
        if rm.get("completed_at_utc"):
            meta_parts.append(f"<strong>Skapad:</strong> {q(rm['completed_at_utc'][:10])}")
    lb_files = sorted(qa_dir.glob("*lasbeslut*.json")) if qa_dir.exists() else []
    if lb_files:
        lb = json.loads(lb_files[0].read_text(encoding="utf-8"))
        if isinstance(lb, dict):
            pages = lb.get("pages_total") or lb.get("source_pages")
            if pages:
                meta_parts.append(f"<strong>Sidor:</strong> {q(pages)}")
            n_res = len(lb.get("resolved_uncertainties") or lb.get("key_reading_decisions") or lb.get("page_level_revisions") or [])
            if n_res:
                meta_parts.append(f"<strong>Läsbeslut:</strong> {n_res}")

    dl_links = "".join(
        f'<a href="../{q(path)}" download>{q(lbl)} ↓</a>' for lbl, path in v["downloads"]
    )

    tabs = ['<button class="layer-tab" role="tab" aria-selected="true" data-tab="l4">L4 · Svensk läsutgåva</button>']
    panels = [f'<section class="layer-panel" data-panel="l4">{md_to_html(las_md)}</section>']

    if textnara_md:
        tabs.append('<button class="layer-tab" role="tab" aria-selected="false" data-tab="l3">L3 · Textnära översättning</button>')
        panels.append(f'<section class="layer-panel" data-panel="l3" hidden>{md_to_html(textnara_md)}</section>')

    tabs.append('<button class="layer-tab" role="tab" aria-selected="false" data-tab="komm">Kommenterad utgåva</button>')
    panels.append(f'<section class="layer-panel" data-panel="komm" hidden>{md_to_html(komm_md)}</section>')

    tabs.append(f'<button class="layer-tab" role="tab" aria-selected="false" data-tab="l2">{q(l2_label)}</button>')
    panels.append(
        f'<section class="layer-panel" data-panel="l2" hidden>'
        f'<p class="panel-lead">Normaliserad latinsk arbetsbas (L2) använd som underlag för den svenska översättningen.</p>'
        f'<pre class="latin-pre">{q(l2_txt)}</pre></section>'
    )

    if l1_txt:
        tabs.append('<button class="layer-tab" role="tab" aria-selected="false" data-tab="l1">L1 · Diplomatisk OCR</button>')
        panels.append(
            f'<section class="layer-panel" data-panel="l1" hidden>'
            f'<p class="panel-lead">Radtrogen diplomatisk OCR-transkription (L1) bevarad för källkontroll mot original-PDF.</p>'
            f'<pre class="latin-pre">{q(l1_txt)}</pre></section>'
        )

    if terms:
        tid = f"terms-{v['slug']}"
        tabs.append(f'<button class="layer-tab" role="tab" aria-selected="false" data-tab="terms">Begrepp ({len(terms)})</button>')
        panels.append(
            f'<section class="layer-panel" data-panel="terms" hidden>'
            f'<div class="panel-search-row"><label class="search-box"><input type="search" class="table-filter" data-target="#{q(tid)}" placeholder="Filtrera latinska eller svenska begrepp…" aria-label="Filtrera begrepp"></label></div>'
            f'<div id="{q(tid)}">{render_terminology_table(terms, show_work=False)}</div></section>'
        )

    qa_blocks = []
    if kval_md:
        qa_blocks.append(md_to_html(kval_md))
    if gransk_md:
        qa_blocks.append(md_to_html(gransk_md))
    if disagree_md:
        qa_blocks.append(md_to_html(disagree_md))
    if qa_blocks:
        tabs.append('<button class="layer-tab" role="tab" aria-selected="false" data-tab="qa">Kvalitetsgranskning &amp; OCR</button>')
        panels.append(f'<section class="layer-panel" data-panel="qa" hidden>{"<hr>".join(qa_blocks)}</section>')

    doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{q(v["title_sv"])} ({q(v["year"])}) – {q(v["author"])} | Fria klassiker</title>
<meta name="description" content="{q(v['summary'])}">
<link rel="icon" type="image/svg+xml" href="../assets/brand-mark.svg">
<link rel="stylesheet" href="../stil.css"><link rel="stylesheet" href="../portal.css">
<script defer src="../portal.js"></script></head>
<body class="reader-page latin-reader-page">
{site_alert(v.get("alert", ALERT_PAKET))}
{site_header('../', active='latin')}
<main class="reader-main latin-wide-main">
 <a class="reader-crumb" href="../latin.html">← Till Svensk filosofi på latin (1650–1850)</a>
 <h1>{q(v["full_title_sv"])}</h1>
 <p class="noindent forf">{q(v["author"])} (preses) · Respondent: {q(v["respondent"])} · {q(v["institution"])}, {q(v["year"])}</p>
 <p class="latin-subtitle"><em>{q(v["title_la"])}</em></p>

 <div class="reader-toolbar" role="group" aria-label="Läsverktyg och nedladdningar">
  <span>Läsläge &amp; öppna datafiler ({q(v["vol"])})</span>
  <div class="reader-tools">
   <button type="button" data-reader-action="smaller" aria-label="Minska textstorleken">A−</button>
   <button type="button" data-reader-action="larger" aria-label="Öka textstorleken">A+</button>
   <button type="button" data-reader-action="night" aria-pressed="false">Mörkt läsläge</button>
   {dl_links}
  </div>
 </div>

 <div class="ai latin-meta-box">
  <p>{" · ".join(meta_parts)}</p>
  <p style="margin-top:.55rem"><strong>Upphov &amp; källkontroll:</strong> Titelbladets roller (preses/respondent) avgör inte ensamma fördelningen av det intellektuella författarskapet. Kontrollera viktiga citat mot original-PDF (L0).</p>
 </div>

 <div class="layer-tabs" role="tablist" aria-label="Välj textlager eller apparat">
  {"".join(tabs)}
 </div>

 {"".join(panels)}
</main>
{site_footer('../')}</body></html>'''
    (VERK_DIR / f"{v['slug']}.html").write_text(doc, encoding="utf-8")


def count_latin_stats() -> tuple[int, int]:
    """Return (num_volumes, num_terms) for enhance_site.py."""
    n_terms = 0
    for v in VOLUMES:
        wdir = LATIN_DIR / v["dir"]
        if v["kind"] == "full":
            n_terms += len(json.loads((wdir / "terminology.json").read_text(encoding="utf-8")))
        elif v["kind"] == "bilmark":
            n_terms += len(load_bilmark_terms(wdir))
        elif v["kind"] == "paket":
            n_terms += len(load_paket_terms(wdir))
    return len(VOLUMES), n_terms


def build_latin_hub():
    all_terms = []
    all_args = []
    for v in VOLUMES:
        wdir = LATIN_DIR / v["dir"]
        lbl = f"{v['author']} ({v['year']})"
        if v["kind"] == "full":
            for t in json.loads((wdir / "terminology.json").read_text(encoding="utf-8")):
                all_terms.append({**t, "work": lbl})
            for a in json.loads((wdir / "philosophical_arguments.json").read_text(encoding="utf-8")):
                all_args.append(normalize_argument(a, lbl))
        elif v["kind"] == "bilmark":
            for t in load_bilmark_terms(wdir):
                all_terms.append({**t, "work": lbl})
        elif v["kind"] == "paket":
            for t in load_paket_terms(wdir):
                all_terms.append({**t, "work": lbl})

    cards = "\n".join(latin_card_html(v, base="") for v in VOLUMES)
    planned_rows = "".join(
        f'<tr><td><strong>{q(vol)}</strong></td><td>{q(yr)}</td><td>{q(auth)}</td><td>{q(tsv)}<br><small><em>{q(tla)}</em></small></td><td>{q(note)}</td></tr>'
        for vol, yr, auth, tsv, tla, note in PLANNED_VOLUMES
    )

    doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Svensk filosofi på latin (1650–1850) – Fria klassiker</title>
<meta name="description" content="Öppet femlagersbibliotek för svensk akademisk filosofi på nylatin 1650–1850: Miltopaeus, Haartman, Hasselbom, Mesterton, Bilmark, Hartman, Lagus och Kungliga Akademien i Åbo.">
<link rel="icon" type="image/svg+xml" href="assets/brand-mark.svg">
<link rel="stylesheet" href="stil.css"><link rel="stylesheet" href="portal.css">
<script defer src="portal.js"></script></head>
<body class="home-page latin-hub-page">
{site_alert(f'<strong>Svensk filosofi på latin (1650–1850) · Pilotserie v0.1.</strong> Samtliga {len(VOLUMES)} volymer publiceras som öppna arbetsutgåvor (Q0) med transparent redovisning av källor, parallella textlager (L0–L4) och öppna tolkningsfrågor.')}
{site_header('', active='latin')}
<main id="innehall">
 <section class="hero latin-hero"><div class="site-container" style="padding:72px 0 64px">
  <div class="eyebrow">Fria klassiker · Svenskt filosofiskt arkiv</div>
  <h1 style="max-width:780px">Svensk filosofi på latin.<br><em>1650–1850.</em></h1>
  <p class="hero-lead" style="max-width:680px">Under två sekler skrevs svensk akademisk filosofi på nylatin vid universiteten i Uppsala, Lund och Kungliga Akademien i Åbo. Här görs verken tillgängliga i fem parallella textlager (L0–L4) — med fokus på att <strong>bevara filosofiska begreppsdistinktioner och argument</strong>, inte släta ut dem.</p>
  <div class="hero-actions">
   <a class="btn btn-primary" href="#volymer">Utforska volymerna ↗</a>
   <a class="btn btn-quiet" href="filosofregister.html">Filosofregister</a>
   <a class="btn btn-quiet" href="#begrepp">Begreppsdatabas ({len(all_terms)})</a>
   <a class="btn btn-quiet" href="#argument">Argumentregister ({len(all_args)})</a>
   <a class="btn btn-quiet" href="#metod-lager">Femlager- &amp; Q0–Q5-modellen</a>
  </div>
 </div></section>

 <div class="stats-band"><div class="site-container stats-inner stats-4">
  <div class="stat"><b>{len(VOLUMES)}</b><span>kompletta arbetsutgåvor (1665–1808)</span></div>
  <div class="stat"><b>{len(all_terms)}</b><span>registrerade filosofiska begrepp</span></div>
  <div class="stat"><b>{len(all_args)}</b><span>rekonstruerade filosofiska argument</span></div>
  <div class="stat"><b>L0–L4</b><span>parallella textlager</span></div>
 </div></div>

 <section class="site-container section-pad" id="volymer">
  <div class="section-heading"><div><div class="eyebrow">Utgivningsserien</div><h2>Volym I–VI, VIII–XVI och XVIII–XXVII</h2></div>
  <p>Samtliga {len(VOLUMES)} volymer (20 från Kungliga Akademien i Åbo och 5 från Uppsala universitet) publiceras med komplett svensk översättning, latinsk källtext, original-PDF och begreppsapparat. Volymnumren följer den tidigare publicerade serien (Volym VII och XVII kvarstår som planerade).</p></div>
  <div class="book-grid latin-grid">{cards}</div>

  <div class="latin-upcoming" id="kommande" style="margin-top:42px">
   <h3>Kommande volymer i pilotserien (inom Volym VII–XXVII · {len(PLANNED_VOLUMES)} verk)</h3>
   <div class="latin-table-wrap"><table class="latin-table">
    <thead><tr><th>Volym</th><th>År</th><th>Preses / Respondent</th><th>Verk</th><th>Status</th></tr></thead>
    <tbody>{planned_rows}</tbody>
   </table></div>
  </div>
 </section>

 <section class="method-section" id="begrepp"><div class="site-container section-pad">
  <div class="section-heading"><div><div class="eyebrow">Historisk begreppsdatabas</div><h2>Latinska och svenska nyckelbegrepp</h2></div>
  <p>Samtliga {len(all_terms)} registrerade begrepp ur seriens utgåvor (1665–1808) — med vald översättning, alternativ och kontextuella kommentarer för att motverka lexikal och semantisk homogenisering.</p></div>
  <div class="panel-search-row"><label class="search-box"><input type="search" class="table-filter" data-target="#hub-terms" placeholder="Sök begrepp (t.ex. cognitio, notio, medvetande)…" aria-label="Sök i begreppsdatabasen"></label></div>
  <div id="hub-terms">{render_terminology_table(all_terms, show_work=True)}</div>
 </div></section>

 <section class="site-container section-pad" id="argument">
  <div class="section-heading"><div><div class="eyebrow">Filosofisk argumentgranskning</div><h2>Argumentregister ({len(all_args)} poster)</h2></div>
  <p>Strukturerade rekonstruktioner av premisser, slutledningar, slutsatser och bedömningar ur seriens utgåvor (1665–1808, redaktionell arbetsanalys).</p></div>
  <div class="panel-search-row"><label class="search-box"><input type="search" class="card-filter" data-target="#hub-args" placeholder="Sök i argumentregister (t.ex. kausalitet, tecken, Kant)…" aria-label="Sök i argumentregistret"></label></div>
  <div id="hub-args">{render_arguments_cards(all_args, show_work=True)}</div>
 </section>

 <section class="method-section" id="metod-lager"><div class="site-container section-pad">
  <div class="section-heading"><div><div class="eyebrow">Utgivningsprinciper</div><h2>Fem textlager &amp; granskningsnivåer</h2></div>
  <p>Inget lager skriver över ett tidigare lager. Läsaren kan alltid gå tillbaka till källtexten, se osäkra läsningar och granska granskningsstatus separat för transkription och översättning.</p></div>
  <div class="method-two-col">
   <div class="latin-table-wrap"><table class="latin-table">
    <thead><tr><th>Lager</th><th>Innehåll</th><th>Funktion</th></tr></thead>
    <tbody>
     <tr><td><strong>L0</strong></td><td>Faksimil (original-PDF)</td><td>Primärkälla</td></tr>
     <tr><td><strong>L1</strong></td><td>Diplomatisk / radtrogen transkription</td><td>Historisk autenticitet</td></tr>
     <tr><td><strong>L2</strong></td><td>Normaliserad latinsk lästext</td><td>Maskinell &amp; mänsklig läsbarhet</td></tr>
     <tr><td><strong>L3</strong></td><td>Textnära svensk översättning</td><td>Filosofisk forskning</td></tr>
     <tr><td><strong>L4</strong></td><td>Svensk läsutgåva</td><td>Allmän tillgänglighet</td></tr>
    </tbody>
   </table></div>
   <div class="latin-table-wrap"><table class="latin-table">
    <thead><tr><th>Nivå</th><th>Granskningsstatus (per passage / lager)</th></tr></thead>
    <tbody>
     <tr><td><strong>Q0</strong></td><td>Maskinellt framställd, ej externt kontrollerad</td></tr>
     <tr><td><strong>Q1</strong></td><td>Automatiska strukturella kontroller genomförda</td></tr>
     <tr><td><strong>Q2</strong></td><td>Granskad genom flera modeller</td></tr>
     <tr><td><strong>Q3</strong></td><td>Delvis mänskligt granskad</td></tr>
     <tr><td><strong>Q4</strong></td><td>Fullständigt mänskligt granskad</td></tr>
     <tr><td><strong>Q5</strong></td><td>Fackgranskad av relevant språklig och filosofisk expertis</td></tr>
    </tbody>
   </table></div>
  </div>
 </div></section>
</main>
{site_footer('')}</body></html>'''
    (SITE / "latin.html").write_text(doc, encoding="utf-8")


def build_filosofregister():
    reg_dir = LATIN_DIR / "filosofregister"
    if not reg_dir.exists():
        return
    out_dir = SITE / "filosofer"
    out_dir.mkdir(parents=True, exist_ok=True)

    profiles = [
        {
            "slug": "hartman",
            "name": "Gabriel Israel Hartman",
            "years": "1776–1809",
            "role": "Filosof, pedagog och akademibibliotekarie vid Kungliga Akademien i Åbo",
            "topics": "Kunskapsteori, logik, sanning, medvetande, begrepp och språk, Kantreception",
            "count": 3,
            "editions": [
                ("1801 – Meditationer över axiomens natur, ursprung och sanning", "verk/hartman-1801.html"),
                ("1804 – Om skillnaden mellan instrumentella och reala begrepp", "verk/hartman-1804.html"),
                ("1808 – Om försanthållandets tre grader: tro, antagande och vetande", "verk/hartman-1808.html"),
            ],
            "replacements": [
                (
                    "[Läs den svenska arbetsutgåvan i Fria Klassikers latinska samling](https://friaklassiker.github.io/fria-klassiker/latin.html)",
                    "[Läs den svenska arbetsutgåvan (Volym I)](../verk/hartman-1801.html)",
                ),
                (
                    "[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html) · Original och transkription:",
                    "[Läs den svenska arbetsutgåvan (Volym II)](../verk/hartman-1804.html) · Original och transkription:",
                ),
                (
                    "[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html) · [Original och latinsk transkription",
                    "[Läs den svenska arbetsutgåvan (Volym V)](../verk/hartman-1808.html) · [Original och latinsk transkription",
                ),
            ],
        },
        {
            "slug": "bilmark",
            "name": "Johan Bilmark",
            "years": "1728–1801",
            "role": "Historiker och professor i historia och praktisk filosofi vid Kungliga Akademien i Åbo",
            "topics": "Praktisk filosofi, historia, estetik, översättning, naturrätt och pedagogik",
            "count": 3,
            "editions": [
                ("1778 – Om medborgerlig frihet", "verk/bilmark-1778.html"),
                ("1792 – Om den goda smaken, särskilt nödvändig vid översättning av böcker", "verk/bilmark-1792.html"),
                ("1798 – Om konflikten mellan det moraliskt rätta och den allmänna nyttan", "verk/bilmark-1798.html"),
            ],
            "replacements": [
                ("**Svensk titel i arbetsutgåvan 1798:** *Akademisk avhandling om konflikten mellan det moraliskt rätta och den allmänna nyttan.*", "**Svensk titel i arbetsutgåvan:** *Akademisk avhandling om konflikten mellan det moraliskt rätta och den allmänna nyttan.* — [Läs den svenska arbetsutgåvan (Volym XVIII)](../verk/bilmark-1798.html)"),
                (
                    "**Svensk titel i arbetsutgåvan:** *Om den goda smaken, särskilt nödvändig vid översättning av böcker.*",
                    "**Svensk titel i arbetsutgåvan:** *Om den goda smaken, särskilt nödvändig vid översättning av böcker.* — [Läs den svenska arbetsutgåvan (Volym VI)](../verk/bilmark-1792.html)",
                ),
            ],
        },
        {
            "slug": "hasselbom",
            "name": "Nils Hasselbom (Hasselblom)",
            "years": "1690–1764",
            "role": "Matematikprofessor, akademisk lärare och senare lagman vid Kungliga Akademien i Åbo",
            "topics": "Kunskapsteori, matematisk metod, naturfilosofi, wolffianism",
            "count": 1,
            "editions": [
                ("1732 – Om den mänskliga kunskapens grader", "verk/hasselbom-1732.html"),
            ],
            "replacements": [
                (
                    "[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html)",
                    "[Läs den svenska arbetsutgåvan (Volym III)](../verk/hasselbom-1732.html)",
                ),
            ],
        },
        {
            "slug": "miltopaeus",
            "name": "Mårten Miltopaeus",
            "years": "1631–1679",
            "role": "Professor i vältalighet vid Kungliga Akademien i Åbo",
            "topics": "Abstraktion, begreppsbildning, förstånd, själslära, affekter och pedagogik",
            "count": 2,
            "editions": [
                ("1665 – Om abstraktion och begrepp samt deras användning", "verk/miltopaeus-1665.html"),
                ("1668 – Om affekterna i allmänhet", "verk/miltopaeus-1668.html"),
            ],
            "replacements": [
                ("[Läs den svenska arbetsutgåvan 1668](https://friaklassiker.github.io/fria-klassiker/latin.html)", "[Läs den svenska arbetsutgåvan (Volym XIII)](../verk/miltopaeus-1668.html)"),
                (
                    "[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html)",
                    "[Läs den svenska arbetsutgåvan (Volym IV)](../verk/miltopaeus-1665.html)",
                ),
            ],
        },
        {
            "slug": "haartman",
            "name": "Johan Haartman",
            "years": "1682–1737",
            "role": "Professor i teoretisk filosofi, senare i teologi, vid Kungliga Akademien i Åbo",
            "topics": "Fördomar, omdömeslära, tolkningslära och logik",
            "count": 1,
            "editions": [("1730 – Om fördomar", "verk/haartman-1730.html")],
            "replacements": [
                ("[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html)", "[Läs den svenska arbetsutgåvan (Volym XIV)](../verk/haartman-1730.html)"),
            ],
        },
        {
            "slug": "mesterton",
            "name": "Karl Mesterton",
            "years": "1715–1773",
            "role": "Professor i logik och metafysik, senare i teologi, vid Kungliga Akademien i Åbo",
            "topics": "Metafysik, logik, filosofihistoria, kunskapsteori, wolffianism",
            "count": 3,
            "editions": [
                ("1750 – Om filosofisk synkretism", "verk/mesterton-1750.html"),
                ("1751 – Om kunskap", "verk/mesterton-1751.html"),
                ("1752 – Om metafysikens nytta och nödvändighet I", "verk/mesterton-1752.html"),
            ],
            "replacements": [
                ("[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html)", "[Läs den svenska arbetsutgåvan (Volym XV)](../verk/mesterton-1750.html)"),
            ],
        },
        {
            "slug": "lagus",
            "name": "Anders Johan Lagus",
            "years": "1772–1831",
            "role": "Filosof och teolog vid Kungliga Akademien i Åbo",
            "topics": "Kantreception, tidsbegreppet, kunskapsteori, praktisk filosofi",
            "count": 1,
            "editions": [("1804 – Immanuel Kants lära om tiden, I", "verk/lagus-1804.html")],
            "replacements": [
                ("[Läs den svenska arbetsutgåvan](https://friaklassiker.github.io/fria-klassiker/latin.html)", "[Läs den svenska arbetsutgåvan (Volym XVI)](../verk/lagus-1804.html)"),
            ],
        },
    ]

    # Individual philosopher profile pages
    for prof in profiles:
        raw_md = (reg_dir / f"{prof['slug']}.md").read_text(encoding="utf-8")
        # Strip leading H1 since we render a styled H1 header
        lines = raw_md.splitlines()
        if lines and lines[0].startswith("# "):
            raw_md = "\n".join(lines[1:]).lstrip()
        for old, new in prof["replacements"]:
            raw_md = raw_md.replace(old, new)
        # Render Markdown footnotes [^n] cleanly as [n] and numbered list items
        raw_md = re.sub(r"^\[\^(\d+)\]:\s*", r"\1. ", raw_md, flags=re.MULTILINE)
        raw_md = re.sub(r"\[\^(\d+)\]", r"[\1]", raw_md)
        body_html = md_to_html(
            raw_md,
            link_map={
                "index.md": "../filosofregister.html",
                "https://friaklassiker.github.io/fria-klassiker/latin.html": "../latin.html",
            },
        )
        doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{q(prof["name"])} ({q(prof["years"])}) – Filosofregister | Fria klassiker</title>
<meta name="description" content="{q(prof['name'])} ({q(prof['years'])}): {q(prof['role'])}. {q(prof['topics'])}.">
<link rel="icon" type="image/svg+xml" href="../assets/brand-mark.svg">
<link rel="stylesheet" href="../stil.css"><link rel="stylesheet" href="../portal.css">
<script defer src="../portal.js"></script></head>
<body class="information-page">
{site_alert('<strong>Filosofregister · Fria klassiker.</strong> Presentationer av akademiska filosofer, direktlänkar till Fria klassikers svenska arbetsutgåvor (Q0) och externa digitaliserade original.')}
{site_header('../', active='filosofer')}
<main>
 <a class="reader-crumb" href="../filosofregister.html">← Till filosofregistret</a>
 <h1>{q(prof["name"])} <span style="font-weight:400;font-size:.65em;color:#7a6b5e">({q(prof["years"])})</span></h1>
 {body_html}
</main>
{site_footer('../')}</body></html>'''
        (out_dir / f"{prof['slug']}.html").write_text(doc, encoding="utf-8")

    # Hub page: site/filosofregister.html
    index_md = (reg_dir / "index.md").read_text(encoding="utf-8")
    # Split off the "Om avhandlingarna och deras upphov" editorial section
    om_idx = index_md.find("## Om avhandlingarna")
    om_md = index_md[om_idx:] if om_idx != -1 else ""
    om_html = md_to_html(
        om_md,
        link_map={"https://friaklassiker.github.io/fria-klassiker/latin.html": "latin.html"},
    )

    profile_cards = []
    for prof in profiles:
        ed_links = "".join(
            f'<li><a href="{q(href)}">{q(title)} ↗</a></li>' for title, href in prof["editions"]
        )
        search_txt = f"{prof['name']} {prof['years']} {prof['role']} {prof['topics']}".casefold()
        profile_cards.append(f'''<article class="arg-card" data-search="{q(search_txt)}">
 <div class="arg-head"><span class="arg-id">{q(prof["years"])}</span><span class="arg-work">{prof["count"]} {"utgåvor" if prof["count"] != 1 else "utgåva"} hos Fria klassiker</span></div>
 <h3 style="margin:6px 0 8px;font-size:1.55rem"><a href="filosofer/{q(prof['slug'])}.html" style="color:var(--wine)">{q(prof["name"])}</a></h3>
 <p style="margin:0 0 8px;color:#554b44"><strong>{q(prof["role"])}</strong></p>
 <p style="margin:0 0 12px;color:#6f6459;font-size:.92rem"><strong>Ämnen:</strong> {q(prof["topics"])}</p>
 <div style="margin:0 0 14px"><strong style="font-size:.82rem;text-transform:uppercase;letter-spacing:.08em;color:#7a6856">Utgåvor hos Fria klassiker:</strong>
  <ul style="margin:6px 0 0;padding-left:18px;font-size:.92rem">{ed_links}</ul>
 </div>
 <a class="btn btn-quiet" href="filosofer/{q(prof['slug'])}.html">Läs hela profilen, original &amp; källor ↗</a>
</article>''')

    table_rows = "".join(
        f'<tr><td><a href="filosofer/{q(p["slug"])}.html"><strong>{q(p["name"])}</strong></a></td>'
        f'<td>{q(p["years"])}</td><td>{q(p["topics"])}</td><td style="text-align:right"><strong>{p["count"]}</strong></td></tr>'
        for p in profiles
    )

    hub_doc = f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Filosofregister – Fria klassiker</title>
<meta name="description" content="Fria klassikers filosofregister över historiska svenska och finländska filosofer vid Kungliga Akademien i Åbo: Mårten Miltopaeus, Johan Haartman, Nils Hasselbom, Karl Mesterton, Johan Bilmark, Gabriel Israel Hartman och Anders Johan Lagus.">
<link rel="icon" type="image/svg+xml" href="assets/brand-mark.svg">
<link rel="stylesheet" href="stil.css"><link rel="stylesheet" href="portal.css">
<script defer src="portal.js"></script></head>
<body class="home-page">
{site_alert('<strong>Filosofregister · Fria klassiker.</strong> En växande ingång till filosofer och akademiska skribenter vid historiska svenska och finländska lärosäten.')}
{site_header('', active='filosofer')}
<main id="innehall">
 <section class="hero"><div class="site-container" style="padding:72px 0 60px">
  <div class="eyebrow">Fria klassiker · Svensk och finländsk filosofihistoria</div>
  <h1 style="max-width:760px">Filosofregister.<br><em>Kungliga Akademien i Åbo.</em></h1>
  <p class="hero-lead" style="max-width:680px">En ingång till den filosofiska litteratur som tillkom vid de historiska svenska och finländska lärosätena — med personpresentationer, direktlänkar till Fria klassikers svenska arbetsöversättningar, digitaliserade original och bibliografiska resurser.</p>
  <div class="hero-actions">
   <a class="btn btn-primary" href="#profiler">Bläddra i profilerna ↗</a>
   <a class="btn btn-quiet" href="latin.html">Alla latinska avhandlingar</a>
  </div>
 </div></section>

 <section class="site-container section-pad" id="profiler">
  <div class="section-heading"><div><div class="eyebrow">Personöversikt</div><h2>Sju filosofer vid Kungliga Akademien i Åbo</h2></div>
  <p>De första sju profilerna anknyter till Kungliga Akademien i Åbo (grundad 1640) från 1600-talets skolastik via 1700-talets wolffianism och praktiska filosofi till 1800-talets Kantreception. Registret utvidgas successivt.</p></div>

  <div class="latin-table-wrap" style="margin-bottom:32px"><table class="latin-table">
   <thead><tr><th>Person</th><th>Levnadsår</th><th>Ämnen</th><th style="text-align:right">Utgåvor hos Fria klassiker</th></tr></thead>
   <tbody>{table_rows}</tbody>
  </table></div>

  <div class="panel-search-row"><label class="search-box"><input type="search" class="card-filter" data-target="#filosof-kort" placeholder="Filtrera på namn, ämne eller årtal (t.ex. Hasselblom, Kant, abstraktion)…" aria-label="Filtrera filosofregistret"></label></div>
  <div id="filosof-kort">{"".join(profile_cards)}</div>
 </section>

 <section class="method-section"><div class="site-container section-pad">
  <div style="max-width:780px">{om_html}</div>
 </div></section>
</main>
{site_footer('')}</body></html>'''
    (SITE / "filosofregister.html").write_text(hub_doc, encoding="utf-8")


def build_all():
    generate_covers()
    sync_downloads()
    for v in VOLUMES:
        if v["kind"] == "full":
            build_hartman_page(v)
        elif v["kind"] == "bilmark":
            build_bilmark_page(v)
        elif v["kind"] == "paket":
            build_paket_page(v)
        else:
            build_transcription_page(v)
    build_latin_hub()
    build_filosofregister()
    print(f"Built Svensk filosofi på latin: {len(VOLUMES)} covers, site/latin.html, {len(VOLUMES)} edition pages, and filosofregister.")


if __name__ == "__main__":
    build_all()
