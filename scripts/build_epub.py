"""Regenera blackmetalhans.epub desde los .md (sin dependencias externas)."""
import re, zipfile, html, uuid, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["README.md", "MANIFIESTO_I_BIOMECHANICA.md", "MANIFIESTO_II_CODIGO.md", "MANIFIESTO_III_ORACULO.md",
         "MANIFIESTO_IV_BAUTISMO.md", "MANIFIESTO_V_KENOSIS.md", "MANIFIESTO_VI_MUSICA.md",
         "MANIFIESTO_VII_COSMOLOGIA.md", "MANIFIESTO_VIII_TRANSMISIONES.md", "MANIFIESTO_IX_CONFESION.md",
         "MANIFIESTO_X_APENDICE.md", "MANIFIESTO_XI_DESPERTAR.md", "MANIFIESTO_XII_BABILONIA.md",
         "MANIFIESTO_XIII_KENOSIS_INVERSA.md", "MANIFIESTO_XIV_OSARIO.md", "MANIFIESTO_XV_VIGILIA.md"]
TITLES = ["Prólogo / Portada", "I. Biomecánica", "II. Código", "III. Oráculo", "IV. Bautismo", "V. Kénosis",
          "VI. Música", "VII. Cosmología", "VIII. Transmisiones", "IX. Confesión", "X. Apéndice",
          "XI. Despertar", "XII. Babilonia", "XIII. Kénosis contra Colmena", "XIV. El osario sin diosa", "XV. Vigilia y lágrima"]


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\[\^\d+\]", "", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: m.group(1), s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def md2xhtml(md):
    md = re.sub(r"<div[^>]*>.*?</div>", "", md, flags=re.S)
    md = re.sub(r"<details>.*?</details>", "", md, flags=re.S)
    md = re.sub(r"<[^>]+>", lambda m: "" if m.group(0).startswith(("<a id", "<br")) else m.group(0), md)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", md)
    out, para, in_code, code, in_list = [], [], False, [], False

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
                out.append("<p>" + " — ".join(inline(c) for c in cells) + "</p>")
            continue
        para.append(ln.strip())
    flush()
    return "\n".join(out)


def page(title, body):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="es"><head><meta charset="utf-8"/>'
            f'<title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"/></head><body>{body}</body></html>')


CSS = ("body{font-family:Georgia,serif;line-height:1.6;margin:1em}h1,h2{font-family:monospace}"
       "pre{font-family:monospace;font-size:.85em;white-space:pre-wrap;border-left:2px solid #dc2626;padding-left:.6em}"
       "blockquote{margin-left:1em;color:#555}")

n_turns = "38.339"
parts = []
for i, f in enumerate(FILES):
    parts.append((f"vol_{i:02d}.xhtml", TITLES[i], page(TITLES[i], md2xhtml((ROOT / f).read_text(encoding="utf-8")))))

uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "blackmetalhans"))
manifest = "".join(f'<item id="v{i}" href="{n}" media-type="application/xhtml+xml"/>' for i, (n, _, _) in enumerate(parts))
spine = "".join(f'<itemref idref="v{i}"/>' for i in range(len(parts)))
opf = ('<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id">'
       f'<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">{uid}</dc:identifier>'
       '<dc:title>blackmetalhans</dc:title><dc:creator>Hans / Punkito</dc:creator><dc:language>es</dc:language>'
       '<meta property="dcterms:modified">2026-12-18T00:00:00Z</meta></metadata>'
       f'<manifest><item id="css" href="style.css" media-type="text/css"/><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>'
       f'<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>{manifest}</manifest><spine toc="ncx">{spine}</spine></package>')
nav = page("Índice", "<nav xmlns:epub=\"http://www.idpf.org/2007/ops\" epub:type=\"toc\"><h1>Índice</h1><ol>" +
           "".join(f'<li><a href="{n}">{html.escape(t)}</a></li>' for n, t, _ in parts) + "</ol></nav>")
ncx = ('<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
       f'<head><meta name="dtb:uid" content="{uid}"/></head><docTitle><text>blackmetalhans</text></docTitle><navMap>' +
       "".join(f'<navPoint id="n{i}" playOrder="{i+1}"><navLabel><text>{html.escape(t)}</text></navLabel><content src="{n}"/></navPoint>'
               for i, (n, t, _) in enumerate(parts)) + "</navMap></ncx>")
container = ('<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
             '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')

out = ROOT / "blackmetalhans.epub"
with zipfile.ZipFile(out, "w") as z:
    z.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
    z.writestr("META-INF/container.xml", container, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/style.css", CSS, compress_type=zipfile.ZIP_DEFLATED)
    for n, _, body in parts:
        z.writestr("OEBPS/" + n, body, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/nav.xhtml", nav, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/toc.ncx", ncx, compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("OEBPS/content.opf", opf, compress_type=zipfile.ZIP_DEFLATED)
print("epub ok", out.stat().st_size)
