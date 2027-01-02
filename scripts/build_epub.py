"""Regenera blackmetalhans_es.epub, blackmetalhans_en.epub y blackmetalhans.epub desde los .md (sin dependencias externas)."""
import re, zipfile, html, uuid, pathlib, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = [
    "README.md",
    "V15_88_DIAS_2016.md",
    "MANIFIESTO_XVI_RESIDUOS_MHE.md",
    "MANIFIESTO_I_BIOMECHANICA.md",
    "MANIFIESTO_II_CODIGO.md",
    "MANIFIESTO_III_ORACULO.md",
    "MANIFIESTO_IV_BAUTISMO.md",
    "MANIFIESTO_V_KENOSIS.md",
    "MANIFIESTO_VI_MUSICA.md",
    "MANIFIESTO_VII_COSMOLOGIA.md",
    "MANIFIESTO_VIII_TRANSMISIONES.md",
    "MANIFIESTO_IX_CONFESION.md",
    "MANIFIESTO_X_APENDICE.md",
    "MANIFIESTO_XI_DESPERTAR.md",
    "MANIFIESTO_XII_BABILONIA.md",
    "MANIFIESTO_XIII_KENOSIS_INVERSA.md",
    "MANIFIESTO_XIV_OSARIO.md",
    "MANIFIESTO_XV_VIGILIA.md",
]
TITLES_BI = [
    "00. Cover / Portada",
    "01. The 88 Days (2016 // Letter to Nick)",
    "02. Interface Residues (6 Dossiers)",
    "I. Iron and Latency / Hierro y Latencia",
    "II. Dead Pointer / Puntero Muerto",
    "III. Oracle / Oráculo",
    "IV. Baptism / Bautismo",
    "V. Kenosis / Kénosis",
    "VI. Dead String / Cuerda Muerta",
    "VII. Lunar Cartography / Cartografía Lunar",
    "VIII. Thirteenth Floor / Piso Trece",
    "IX. Confession / Confesión",
    "X. Forensic Dossier / Expediente Forense",
    "XI. Cold Cut / Corte en Frío",
    "XII. Babylon / Babilonia",
    "XIII. Inverse Kenosis / Kénosis Inversa",
    "XIV. Ossuary / Osario",
    "XV. Vigil / Vigilia",
]
TITLES_ES = [
    "00. Portada",
    "01. Los 88 Días (2016 // Carta a Nick)",
    "02. Residuos de la Interfaz (6 Expedientes)",
    "I. Hierro y Latencia",
    "II. Puntero Muerto",
    "III. Oráculo",
    "IV. Bautismo",
    "V. Kénosis",
    "VI. Cuerda Muerta",
    "VII. Cartografía Lunar",
    "VIII. Piso Trece",
    "IX. Confesión",
    "X. Expediente Forense",
    "XI. Corte en Frío",
    "XII. Babilonia",
    "XIII. Kénosis Inversa",
    "XIV. Osario",
    "XV. Vigilia",
]
TITLES_EN = [
    "00. Cover",
    "01. The 88 Days (2016 // Letter to Nick)",
    "02. Interface Residues (6 Dossiers)",
    "I. Iron and Latency",
    "II. Dead Pointer",
    "III. Oracle",
    "IV. Baptism",
    "V. Kenosis",
    "VI. Dead String",
    "VII. Lunar Cartography",
    "VIII. Thirteenth Floor",
    "IX. Confession",
    "X. Forensic Dossier",
    "XI. Cold Cut",
    "XII. Babylon",
    "XIII. Inverse Kenosis",
    "XIV. Ossuary",
    "XV. Vigil",
]

MODIFIED_ISO = "2026-12-31T23:59:00Z"


def split_lang(raw, mode):
    """Extrae ES, EN o el texto completo según `<a id=\"en\"></a>`."""
    raw = re.sub(r"<!--[\s\S]*?-->", "", raw)
    if mode == "bi":
        chunk = re.sub(r'<a\s+id=["\'](?:es|en)["\']\s*>\s*</a>', "\n\n---\n\n", raw, flags=re.I)
        return chunk.strip()
    parts = re.split(r'<a\s+id=["\']en["\']\s*>\s*</a>', raw, maxsplit=1, flags=re.I)
    if len(parts) == 2:
        chunk = parts[0] if mode == "es" else parts[1]
    else:
        chunk = raw
    chunk = re.sub(r'<a\s+id=["\']es["\']\s*>\s*</a>', "", chunk, flags=re.I)
    return chunk.strip()


def render_latex(tex):
    s = html.escape(tex.strip(), quote=False)
    s = re.sub(r"\\text\{([^}]+)\}", r"\1", s)
    s = re.sub(r"\\mathbf\{([^}]+)\}", r"<strong>\1</strong>", s)
    s = s.replace(r"\boldsymbol{\mu}", "<strong>\u03bc</strong>")
    s = re.sub(r"\\boldsymbol\{([^}]+)\}", r"<strong>\1</strong>", s)
    s = re.sub(r"\^\{\\top\}|\^\\top", "<sup>\u22a4</sup>", s)
    for k, v in (
        (r"\Sigma", "\u03a3"), (r"\Delta", "\u0394"), (r"\rho", "\u03c1"),
        (r"\mu", "\u03bc"), (r"\sigma", "\u03c3"), (r"\top", "\u22a4"),
        (r"\times", "\u00d7"), (r"\cdot", "\u00b7"), (r"\approx", "\u2248"),
        (r"\to", "\u2192"), (r"\mid", " \u2223 "), (r"\ln", "ln"),
        (r"\min", "min"), (r"\sum", "\u2211"), (r"\alpha", "\u03b1"),
        (r"\beta", "\u03b2"), (r"\delta", "\u03b4"), (r"\log", "log"),
        (r"\|", "\u2016"), ("\\ ", " "),
    ):
        s = s.replace(k, v)
    s = re.sub(r"\^\{([^}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"\^([A-Za-z0-9+\-]+)", r"<sup>\1</sup>", s)
    s = re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_([A-Za-z0-9+\-]+)", r"<sub>\1</sub>", s)
    return s


def inline(s):
    codes, maths = [], []

    def _c(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return f"@@C{len(codes)-1}@@"

    def _m(m):
        tex = m.group(1)
        if re.match(r"^\d", tex.strip()) and not re.search(r"[\\^_=]", tex):
            return m.group(0)
        maths.append('<span class="math">' + render_latex(tex) + "</span>")
        return f"@@M{len(maths)-1}@@"

    s = re.sub(r"`([^`]+)`", _c, s)
    s = re.sub(r"\$([^\$\n]+?)\$", _m, s)
    s = html.escape(s, quote=False)
    s = re.sub(r"\[\^\d+\]", "", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: m.group(1), s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"@@M(\d+)@@", lambda m: maths[int(m.group(1))], s)
    s = re.sub(r"@@C(\d+)@@", lambda m: codes[int(m.group(1))], s)
    return s


def md2xhtml(md):
    md = re.sub(r"<!--[\s\S]*?-->", "", md)
    md = re.sub(r"<div[^>]*>.*?</div>", "", md, flags=re.S)
    md = re.sub(r"<details>.*?</details>", "", md, flags=re.S)
    md = re.sub(r"</?(?:a|br|sub|sup|img|hr|span|p|div)[^>]*>", "", md, flags=re.I)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
    mblocks = []

    def _mb(m):
        mblocks.append('<p class="math-block">' + render_latex(m.group(1)) + "</p>")
        return f"\n\n@@MB{len(mblocks)-1}@@\n\n"

    md = re.sub(r"\$\$([\s\S]+?)\$\$", _mb, md)
    out, para, in_code, code = [], [], False, []

    def flush():
        nonlocal para
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []

    for ln in md.replace("\r\n", "\n").split("\n"):
        if ln.startswith("```"):
            if in_code:
                out.append("<pre>" + html.escape("\n".join(code)) + "</pre>")
                code, in_code = [], False
            else:
                flush(); in_code = True
            continue
        if in_code:
            code.append(ln); continue
        if re.match(r"^\[\^\d+\]:", ln):
            continue
        if not ln.strip():
            flush(); continue
        if ln.strip() == "---":
            flush(); out.append("<hr/>"); continue
        mb = re.fullmatch(r"@@MB(\d+)@@", ln.strip())
        if mb:
            flush(); out.append(mblocks[int(mb.group(1))]); continue
        m = re.match(r"^(#{1,3}) (.+)$", ln)
        if m:
            flush(); n = len(m.group(1)); out.append(f"<h{n}>{inline(m.group(2))}</h{n}>"); continue
        if ln.startswith(">"):
            flush(); out.append("<blockquote><p>" + inline(ln.lstrip("> ")) + "</p></blockquote>"); continue
        m = re.match(r"^(\d+\.|-) (.+)$", ln)
        if m:
            flush(); out.append("<p>" + inline(ln) + "</p>"); continue
        if ln.startswith("|"):
            flush(); cells = [c.strip() for c in ln.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                out.append("<p>" + " \u00b7 ".join(inline(c) for c in cells) + "</p>")
            continue
        para.append(ln.strip())
    flush()
    return "\n".join(out)


def page(title, body, xml_lang="en"):
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        f'<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="{xml_lang}" lang="{xml_lang}"><head><meta charset="utf-8"/>'
        f'<title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body>{body}</body></html>'
    )


CSS = (
    "body{font-family:Georgia,serif;line-height:1.6;margin:1em}h1,h2{font-family:monospace}"
    "pre{font-family:monospace;font-size:.85em;white-space:pre-wrap;border-left:2px solid #dc2626;padding-left:.6em}"
    "blockquote{margin-left:1em;color:#555}"
    ".math-block{text-align:center;margin:1em 0;padding:.5em;border-left:2px solid #dc2626}"
)


def build_edition(out_name, mode, titles, book_title, langs, nav_title, xml_lang):
    parts = []
    for i, f in enumerate(FILES):
        raw = (ROOT / f).read_text(encoding="utf-8")
        chunk = split_lang(raw, mode)
        xhtml = page(titles[i], md2xhtml(chunk), xml_lang=xml_lang)
        # Validate XML well-formedness immediately
        ET.fromstring(xhtml.encode("utf-8"))
        parts.append((f"vol_{i:02d}.xhtml", titles[i], xhtml))

    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"blackmetalhans:{mode}"))
    manifest = "".join(f'<item id="v{i}" href="{n}" media-type="application/xhtml+xml"/>' for i, (n, _, _) in enumerate(parts))
    spine = "".join(f'<itemref idref="v{i}"/>' for i in range(len(parts)))
    lang_tags = "".join(f"<dc:language>{lg}</dc:language>" for lg in langs)
    opf = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="BookId" xml:lang="' + xml_lang + '">'
        f'<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:identifier id="BookId">{uid}</dc:identifier>'
        f'<dc:title>{html.escape(book_title)}</dc:title>'
        f'<dc:creator>Hans (blackmetalhans)</dc:creator>'
        f'{lang_tags}'
        f'<meta property="dcterms:modified">{MODIFIED_ISO}</meta>'
        f'</metadata>'
        f'<manifest>'
        f'<item id="css" href="style.css" media-type="text/css"/>'
        f'<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>'
        f'<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>'
        f'{manifest}'
        f'</manifest>'
        f'<spine toc="ncx">{spine}</spine>'
        f'<guide><reference type="toc" title="{html.escape(nav_title)}" href="nav.xhtml"/>'
        f'<reference type="text" title="{html.escape(titles[1])}" href="vol_01.xhtml"/></guide>'
        f'</package>'
    )
    nav = page(
        nav_title,
        f'<nav xmlns:epub="http://www.idpf.org/2007/ops" epub:type="toc"><h1>{html.escape(nav_title)}</h1><ol>'
        + "".join(f'<li><a href="{n}">{html.escape(t)}</a></li>' for n, t, _ in parts)
        + "</ol></nav>",
        xml_lang=xml_lang,
    )
    ncx = (
        '<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        f'<head><meta name="dtb:uid" content="{uid}"/></head><docTitle><text>{html.escape(book_title)}</text></docTitle><navMap>'
        + "".join(
            f'<navPoint id="n{i}" playOrder="{i+1}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{n}"/></navPoint>'
            for i, (n, t, _) in enumerate(parts)
        )
        + "</navMap></ncx>"
    )
    container = (
        '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'
    )

    out = ROOT / out_name
    with zipfile.ZipFile(out, "w") as z:
        z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/style.css", CSS, compress_type=zipfile.ZIP_DEFLATED)
        for n, _, body in parts:
            z.writestr("OEBPS/" + n, body, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/toc.ncx", ncx, compress_type=zipfile.ZIP_DEFLATED)
        z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(out, "r") as zc:
        bad = zc.testzip()
        if bad is not None:
            raise RuntimeError(f"Corrupt zip entry in {out_name}: {bad}")
    print(f"epub ok {out_name} {out.stat().st_size}")


if __name__ == "__main__":
    build_edition(
        "blackmetalhans_es.epub",
        "es",
        TITLES_ES,
        "La Segunda Cámara Vacía",
        ["es"],
        "Índice",
        "es",
    )
    build_edition(
        "blackmetalhans_en.epub",
        "en",
        TITLES_EN,
        "The Second Empty Chamber",
        ["en"],
        "Contents",
        "en",
    )
    build_edition(
        "blackmetalhans.epub",
        "bi",
        TITLES_BI,
        "La Segunda Cámara Vacía / The Second Empty Chamber",
        ["es", "en"],
        "Índice / Contents",
        "es",
    )
