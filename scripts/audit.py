import pathlib
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

R = pathlib.Path(__file__).resolve().parent.parent

NARRATIVE_VOLS = [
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

VOLS_I_TO_XV = NARRATIVE_VOLS[2:]
VOLS_XI_TO_XIV = set(NARRATIVE_VOLS[12:16])  # MANIFIESTO_XI through MANIFIESTO_XIV
FERMIN_FORBIDDEN_VOLS = set(VOLS_I_TO_XV[4:])  # MANIFIESTO_V through MANIFIESTO_XV

# Official V17_RELEASE byte baseline (Martillazo floor: >= 92.0%, i.e. max 8% loss)
V17_RELEASE_BYTES = {
    "V15_88_DIAS_2016.md": 118408,
    "MANIFIESTO_XVI_RESIDUOS_MHE.md": 72666,
    "MANIFIESTO_I_BIOMECHANICA.md": 72045,
    "MANIFIESTO_II_CODIGO.md": 66949,
    "MANIFIESTO_III_ORACULO.md": 65237,
    "MANIFIESTO_IV_BAUTISMO.md": 64123,
    "MANIFIESTO_V_KENOSIS.md": 61071,
    "MANIFIESTO_VI_MUSICA.md": 96283,
    "MANIFIESTO_VII_COSMOLOGIA.md": 84466,
    "MANIFIESTO_VIII_TRANSMISIONES.md": 84035,
    "MANIFIESTO_IX_CONFESION.md": 61667,
    "MANIFIESTO_X_APENDICE.md": 77015,
    "MANIFIESTO_XI_DESPERTAR.md": 61768,
    "MANIFIESTO_XII_BABILONIA.md": 67284,
    "MANIFIESTO_XIII_KENOSIS_INVERSA.md": 89363,
    "MANIFIESTO_XIV_OSARIO.md": 88639,
    "MANIFIESTO_XV_VIGILIA.md": 92665,
}

CREED_SERMON_RE = re.compile(
    r"para\s+el\s+esc[ée]ptico|para\s+el\s+creyente|for\s+the\s+skeptic|for\s+the\s+believer",
    re.I,
)

INHERITED_GARMENT_RE = re.compile(
    r"(?:cotona|gab[aá]n|chaquet[oó]n|chaqueta|bata|abrigo|uniforme|overcoat|smock|coat|jacket|uniform)[^.\n]{0,60}(?:heredad|inherited|sudor\s+ajeno|another\s+man's\s+sweat|previous\s+watch|turno\s+anterior)"
    r"|(?:heredad|inherited|sudor\s+ajeno)[^.\n]{0,60}(?:cotona|gab[aá]n|chaquet[oó]n|chaqueta|bata|abrigo|uniforme|overcoat|smock|coat|jacket|uniform)",
    re.I,
)

bad = [
    ("RUT", r"\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b"),
    ("EMAIL", r"[\w.+-]+@[\w-]+\.[\w.]+"),
    ("NON_LOCAL_IP", r"\b(?!127\.0\.0\.1)\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"),
    ("WIN_USERS_PATH", r"[A-Za-z]:\\Users"),
    ("UNIX_HOME_PATH", r"/home/\w+"),
    ("GPS_COORDS", r"-?\d{2}\.\d{4,},\s*-?\d{2}\.\d{4,}"),
    ("FORBIDDEN_CLEO", r"\x43leo"),
    ("FORBIDDEN_GUIDO_DATE", r"(?:Don\s+\x47uido|\x47uido\s+\x53oriano|30/05/1953|1953-05-30)"),
    ("FORBIDDEN_SORIANO", r"\x53oriano"),
    ("FORBIDDEN_NUMPAY", r"\x4eumpay"),
]

ignored_local = {
    "DOSSIER_COMPLETO_REPOSITORIO_GEMINI.md",
    "PACK_PLAYGROUND_V11.md",
    "MINERIA_INDUSTRIAL_V11.md",
    "MINERIA_SUPLEMENTO_SHAUN_MHE_V11.md",
    "corpus_mhe.md",
    "REFACTORIZACIONURGENTE.txt",
}

BINARY_PATTERNS = [
    ("ES_NO_SINO", re.compile(r"\bno\s+(?:es|era|fue|son|eran|fueron|est[áa]|estaba|se\s+trata\s+de|solo|solamente|[úu]nicamente|consider[óo]|razona|viene|busca|nace|vive|opera|funciona|habla|pide|exige|mide|pesa|basta)\b[^.\n!?]{1,140},\s*sino(?:\s+que)?\b", re.I)),
    ("ES_NO_SOLO_SINO", re.compile(r"\bno\s+s[oó]lo\b[^.\n!?]{1,140}\bsino\b", re.I)),
    ("ES_LEJOS_DE_SER", re.compile(r"\blejos\s+de\s+ser\b", re.I)),
    ("EN_NOT_BUT", re.compile(r"\b(?:not|did\s+not|was\s+not|were\s+not|is\s+not|are\s+not|do\s+not|does\s+not|never)\s+(?:a|an|the|just|merely|only|count|reason|simply|about|because|meant|built|made)\b[^.\n!?]{1,140},\s*but\b", re.I)),
    ("EN_NOT_ONLY_BUT", re.compile(r"\bnot\s+only\b[^.\n!?]{1,140}\bbut\s+also\b", re.I)),
    ("EN_FAR_FROM", re.compile(r"\bfar\s+from\s+(?:being|an?)\b", re.I)),
    ("EN_RATHER_THAN", re.compile(r"\brather\s+than\b", re.I)),
]

AI_SLOP_PATTERNS = [
    re.compile(p, re.I)
    for p in [
        r"\btestament\s+to\b",
        r"\btapestry\s+of\b",
        r"\bsymphony\s+of\b",
        r"\barchitecture\s+of\s+silence\b",
        r"\barquitectura\s+del\s+silencio\b",
        r"\bsinfon[íi]a\s+de\b",
        r"\btapiz\s+de\b",
        r"\bteaches\s+us\s+that\b",
        r"\breminds\s+us\s+that\b",
        r"\bnos\s+ense[ñn]a\s+que\b",
        r"\bnos\s+recuerda\s+que\b",
        r"\bin\s+conclusion,",
        r"\ben\s+conclusi[óo]n,",
    ]
]

CANON_PATTERNS = [
    ("IQ_152", re.compile(r"\b(?:CI|IQ)\s*152\b", re.I)),
    ("SURGICAL_HAND", re.compile(r"mano\s+izquierda\s+quir[úu]rgic\w*|pulso\s+quir[úu]rgico|surgical\s+(?:work|left\s+hand)", re.I)),
    ("HERMIT_LABEL", re.compile(r"\b(?:ermita[ñn]o|hermit)\b", re.I)),
    ("BAND_DRIFT", re.compile(r"Recuerdos\s+al\s+Fuego", re.I)),
    ("BASS_DRIFT", re.compile(r"Cort\s+Action", re.I)),
    ("BIBLE_DRIFT", re.compile(r"Sch[üu]rmann", re.I)),
    ("GAME_DRIFT", re.compile(r"\b(?:Teemo|Shaco|Berserk)\b")),
    ("LINUX_ON_WIN", re.compile(r"\b(?:systemctl|eth0|uptime\s+-p)\b|~/\.local/")),
    ("MATE_DRIFT", re.compile(r"\b(?:tomar|tomando|ceb[oa]\w*|bombilla\s+de|yerba)\s+mate\b|\bmate\s+(?:amargo|dulce|cebado)\b", re.I)),
]

MHE_NAMES_RE = re.compile(r"\b(?:Karen|Shawn|Shaun|Nick)\b|(?<!Yehohanan\s)\bBen\b(?!\s+Hagkol)")
FERMIN_RE = re.compile(r"\bFerm[ií]n\b", re.I)

PROP_FAMILIES = [
    ("TAPE_MEASURE", re.compile(r"\bcinta\s+m[ée]trica\b|\btape\s+measure\b", re.I)),
    ("DRY_PLASTER", re.compile(r"\byeso\s+seco\b|\bdry\s+plaster\b", re.I)),
    ("ANGULAR_STONE", re.compile(r"\bpiedra\s+angulosa\b|\bangular\s+stone\b", re.I)),
    ("CARPENTER_PENCIL", re.compile(r"\bl[áa]piz(?:\s+\w+){0,2}\s+carpintero\b|\bcarpenter(?:'s)?\s+(?:\w+\s+)?pencil\b", re.I)),
    ("PLASTER_DUST", re.compile(r"\bpolvo\s+de\s+yeso\b|\bplaster\s+dust\b", re.I)),
    ("GREY_WOOL", re.compile(r"\blana\s+gris\b|\bgr[ae]y\s+wool\b", re.I)),
    ("AMBER_LIGHT", re.compile(r"\bluz\s+[áa]mbar\b|\bamber\s+light\b", re.I)),
]

VERSION_TAG_RE = re.compile(r"\b[Vv]1[2-7](?:\.\d+)?\b")
VERSION_MASK_RE = re.compile(
    r"V15_88_DIAS_2016\.md|SVG_V15_88DIAS\.svg|README_MATRIX_V11\.svg|OXD1\|127\.0\.0\.1:8765\|V12|EMBER\|CRISOL\|V15"
)
FERMIN_FORBIDDEN_SVGS = {f"SVG_VOL_{n:02d}.svg" for n in range(5, 16)}


def mask_allowed_version_tokens(text: str) -> str:
    return VERSION_MASK_RE.sub("", text)


def extract_js_visible_strings(js_text: str) -> list:
    out = []
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|`((?:[^`\\]|\\.)*)`', js_text):
        s = m.group(1) if m.group(1) is not None else m.group(2)
        if not s:
            continue
        out.append(s.replace('\\"', '"').replace("\\n", " "))
    return out


def strip_non_prose(text: str, strip_quotes: bool = False) -> str:
    text = re.sub(r"<!--[\s\S]*?-->", "", text)
    text = re.sub(r"<div[\s\S]*?</div>", "", text, flags=re.I)
    text = re.sub(r"<details[\s\S]*?</details>", "", text, flags=re.I)
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"^\[\^\d+\]:.*$", "", text, flags=re.M)
    text = re.sub(r"^#{1,6}\s.*$", "", text, flags=re.M)
    text = re.sub(r"^\|.*$", "", text, flags=re.M)
    text = re.sub(r"^>.*$", "", text, flags=re.M)
    text = re.sub(r"^\s*---\s*$", "", text, flags=re.M)
    text = re.sub(r"<[a-zA-Z!/][^>\n]*>", "", text)
    if strip_quotes:
        text = re.sub(r'"[^"\n]{1,260}"', "", text)
        text = re.sub(r"«[^»\n]{1,260}»", "", text)
    return text


def count_words(text: str) -> int:
    return len(re.findall(r"\b[\wÁÉÍÓÚÜÑáéíóúüñ]+\b", text))


def compute_rhythm(text: str) -> dict:
    t = strip_non_prose(text, strip_quotes=False)
    t = re.sub(r"\[\^\d+\]", "", t)
    t = re.sub(r"(?<=\d)\.(?=\d)", "<DOT>", t)
    t = re.sub(
        r"\b(P\.Oxy|Vol|Stg|Ap|Dr|Sr|Mr|Mrs|Ms|St|vs|etc|p\.ej|i\.e|e\.g)\.",
        lambda m: m.group(1).replace(".", "<DOT>") + "<DOT>",
        t,
        flags=re.I,
    )
    sents = [
        s.strip()
        for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ«"\(\[])|\n{2,}', t)
        if s.strip()
    ]
    ws = [count_words(s) for s in sents]
    ws = [w for w in ws if w > 0]
    if not ws:
        return {"sentences": 0, "words": 0, "w_per_s": 0.0, "short_pct": 0.0, "long_pct": 0.0}
    n = len(ws)
    total_w = sum(ws)
    short_cnt = sum(1 for w in ws if w <= 8)
    long_cnt = sum(1 for w in ws if w >= 35)
    return {
        "sentences": n,
        "words": total_w,
        "w_per_s": round(total_w / n, 2),
        "short_pct": round(100.0 * short_cnt / n, 2),
        "long_pct": round(100.0 * long_cnt / n, 2),
    }


def split_sections_h2(text: str) -> list:
    lines = text.splitlines()
    sections = []
    cur_title = "__PREAMBLE__"
    cur_lines = []
    for ln in lines:
        if re.match(r"^##\s+", ln):
            if cur_lines or cur_title != "__PREAMBLE__":
                sections.append((cur_title, cur_lines))
            cur_title = ln.strip()
            cur_lines = []
        else:
            cur_lines.append(ln)
    if cur_lines or cur_title != "__PREAMBLE__":
        sections.append((cur_title, cur_lines))
    return [(t, "\n".join(ls)) for t, ls in sections if t != "__PREAMBLE__"]


def extract_js_prose_strings(js_text: str) -> list:
    """Extract double-quoted human prose string literals from JS modules without false positives on JS syntax."""
    out = []
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"', js_text):
        s = m.group(1)
        if len(s) < 20 or " " not in s:
            continue
        if re.search(r"(?:^[.#/]|^\s*<|box-shadow|display:|rgba\(|function\s)", s):
            continue
        s = s.replace('\\"', '"').replace("\\n", " ")
        out.append(s)
    return out


def main() -> None:
    tracked = set(subprocess.check_output(["git", "-C", str(R), "ls-files"], text=True).splitlines())

    md_files = sorted(
        p for p in (list(R.glob("*.md")) + list(R.glob(".audit/*.md")))
        if p.relative_to(R).as_posix() in tracked and p.name not in ignored_local
    )
    html_files = sorted(
        p for p in R.glob("*.html") if p.relative_to(R).as_posix() in tracked
    )
    svg_files = sorted(
        p for p in R.glob("assets/*.svg") if p.relative_to(R).as_posix() in tracked
    )
    js_files = sorted(
        p for p in R.glob("assets/core/*.js") if p.relative_to(R).as_posix() in tracked
    )
    py_files = sorted(
        p for p in R.glob("scripts/**/*.py")
        if p.relative_to(R).as_posix() in tracked and p.name not in {"audit.py", "seal_oxide.py"}
    )

    issues = 0

    def report(code: str, target: str, detail: str = "") -> None:
        nonlocal issues
        if detail:
            print(code, target, detail)
        else:
            print(code, target)
        issues += 1

    # 1. Privacy + existing baseline checks across .md, .audit/*.md, .html, .svg, scripts/*.py, assets/core/*.js
    for f in md_files + html_files + svg_files + py_files + js_files:
        rel = f.relative_to(R).as_posix()
        t = f.read_text(encoding="utf-8", errors="replace")
        for pname, p in bad:
            for m in re.finditer(p, t):
                report("PRIV", rel, f"{pname}: {m.group(0)[:40]}")

        if f.suffix == ".md":
            for m in re.finditer(r"\]\((\./[^)#]+)(#[^)]*)?\)|(?:href|src)=\"(\./[^\"#]+)", t):
                tgt = (m.group(1) or m.group(3)).split("?")[0].split("#")[0]
                if not ((f.parent / tgt[2:]).exists() or (R / tgt[2:]).exists()):
                    report("LINK", rel, tgt)
            if t.count("```") % 2:
                report("FENCE", rel)
            if re.search(r"purgados del canon|purged from canon", t, re.I):
                report("DRAFT_LEAK", rel)
            if any(
                re.search(r"Freeman.*863\.6|863\.6.*Freeman", ln, re.I)
                and ("812.80" not in ln and "32.0" not in ln)
                for ln in t.splitlines()
            ):
                report("SCALE_REGRESSION", rel)
            if re.search(r"\bMir[á]\b", t):
                report("RIOPLATENSE_MIRA", rel)
        elif f.suffix == ".svg":
            try:
                ET.fromstring(t)
            except ET.ParseError as ex:
                report("SVG_XML", rel, str(ex))
        elif f.suffix == ".html":
            for m in re.finditer(
                r'["\'](\./assets/[^"\']+|./blackmetalhans(?:_es|_en)?\.epub|./MANIFIESTO_[^"\']+|./README\.md)["\']',
                t,
            ):
                tgt = m.group(1).split("?")[0].split("#")[0]
                if not ((f.parent / tgt[2:]).exists() or (R / tgt[2:]).exists()):
                    report("HTML_LINK", rel, tgt)

    # 2. EPUB validation + PRIV + EM_DASH (\u2014) on XHTML
    for epub_name in ("blackmetalhans.epub", "blackmetalhans_es.epub", "blackmetalhans_en.epub"):
        ep = R / epub_name
        if not ep.exists():
            report("MISSING_EPUB", epub_name)
            continue
        with zipfile.ZipFile(ep) as z:
            if z.testzip() is not None:
                report("CORRUPT_EPUB", epub_name)
            for n in z.namelist():
                s = z.read(n).decode("utf-8", "replace")
                for pname, p in bad:
                    for m in re.finditer(p, s):
                        report("PRIV epub", f"{epub_name}:{n}", f"{pname}: {m.group(0)[:40]}")
                if n.endswith(".xhtml"):
                    try:
                        ET.fromstring(s.encode("utf-8"))
                    except ET.ParseError as ex:
                        report("EPUB_XML", f"{epub_name}:{n}", str(ex))
                    if "\u2014" in s:
                        report("EM_DASH_EPUB", f"{epub_name}:{n}", f"{s.count(chr(0x2014))} em-dash(es)")
                    for m in VERSION_TAG_RE.finditer(mask_allowed_version_tokens(s)):
                        report("VERSION_TAG_LEAK", f"{epub_name}:{n}", m.group(0))

    # 3. EM_DASH (\u2014) zero-tolerance on deliverables (never scanning audit.py or seal_oxide.py)
    for f in md_files + html_files + svg_files + js_files:
        rel = f.relative_to(R).as_posix()
        t = f.read_text(encoding="utf-8", errors="replace")
        for ln_no, ln in enumerate(t.splitlines(), 1):
            if "\u2014" in ln:
                report("EM_DASH", f"{rel}:{ln_no}", ln.strip()[:100])

    # 4. RHETORICAL_BINARY & AI_SLOP (prose-scoped with strip_quotes=True for binaries)
    prose_check_files = [R / v for v in NARRATIVE_VOLS] + [R / "MANIFESTO.md", R / "README.md"]
    for f in prose_check_files:
        if not f.exists():
            continue
        rel = f.relative_to(R).as_posix()
        raw = f.read_text(encoding="utf-8", errors="replace")
        prose_q = strip_non_prose(raw, strip_quotes=True)
        for ln in prose_q.splitlines():
            for chunk in re.split(r"(?<=[.!?])\s+", ln):
                for bname, bre in BINARY_PATTERNS:
                    for m in bre.finditer(chunk):
                        report("RHETORICAL_BINARY", rel, f"{bname}: {m.group(0)[:100]}")
        prose_nq = strip_non_prose(raw, strip_quotes=False)
        for sre in AI_SLOP_PATTERNS:
            for m in sre.finditer(prose_nq):
                report("AI_SLOP", rel, m.group(0))

    for f in js_files:
        rel = f.relative_to(R).as_posix()
        t = f.read_text(encoding="utf-8", errors="replace")
        for sre in AI_SLOP_PATTERNS:
            for m in sre.finditer(t):
                report("AI_SLOP", rel, m.group(0))
        for js_str in extract_js_prose_strings(t):
            # Strip inner quoted spans before binary check
            js_q = re.sub(r"'[^'\n]{1,200}'", "", js_str)
            for chunk in re.split(r"(?<=[.!?])\s+", js_q):
                for bname, bre in BINARY_PATTERNS:
                    for m in bre.finditer(chunk):
                        report("RHETORICAL_BINARY", rel, f"{bname}: {m.group(0)[:100]}")

    # 5. Bilingual Parity, Section Drift, Heading Symmetry & Prose Rhythm
    for fname in NARRATIVE_VOLS + ["README.md"]:
        p = R / fname
        raw = p.read_text(encoding="utf-8", errors="replace")
        parts = re.split(r'<a\s+id=["\']en["\']\s*>\s*</a>', raw, maxsplit=1, flags=re.I)
        if len(parts) != 2:
            report("HEADING_PARITY_FAIL", fname, 'Missing <a id="en"></a>')
            continue
        es_raw, en_raw = parts[0], parts[1]
        h_es = len(re.findall(r"^##\s+", es_raw, re.M))
        h_en = len(re.findall(r"^##\s+", en_raw, re.M))
        if h_es != h_en:
            report("HEADING_PARITY_FAIL", fname, f"H_es={h_es} != H_en={h_en}")

        if fname == "README.md":
            continue

        es_prose = strip_non_prose(es_raw, strip_quotes=False)
        en_prose = strip_non_prose(en_raw, strip_quotes=False)
        w_es = count_words(es_prose)
        w_en = count_words(en_prose)
        ratio = (w_en / w_es) if w_es else 0.0
        if not (0.84 <= ratio <= 1.15):
            report("PARITY_FAIL", fname, f"EN/ES={ratio:.3f} ({w_en}/{w_es})")

        secs_es = split_sections_h2(es_raw)
        secs_en = split_sections_h2(en_raw)
        if len(secs_es) == len(secs_en):
            for idx, ((t_es, b_es), (_, b_en)) in enumerate(zip(secs_es, secs_en), 1):
                sw_es = count_words(strip_non_prose(b_es, strip_quotes=False))
                sw_en = count_words(strip_non_prose(b_en, strip_quotes=False))
                if sw_es >= 80:
                    sr = sw_en / sw_es
                    if not (0.72 <= sr <= 1.22):
                        report("SECTION_DRIFT", fname, f"sec {idx} ({t_es[:30]}): {sr:.3f} ({sw_en}/{sw_es})")

        if fname in V17_RELEASE_BYTES:
            cur_b = p.stat().st_size
            base_b = V17_RELEASE_BYTES[fname]
            ret_pct = (cur_b / base_b) * 100.0
            if ret_pct < 92.0:
                report("V17_SIZE_FLOOR", fname, f"{cur_b}/{base_b} bytes ({ret_pct:.2f}% < 92.0%)")

    man_txt = (R / "MANIFESTO.md").read_text(encoding="utf-8")
    if re.search(r'<a\s+id=["\']en["\']\s*>\s*</a>', man_txt, re.I):
        report("MANIFESTO_LANG_DRIFT", "MANIFESTO.md", "Expected EN-only, found <a id='en'></a>")

    # 6. CANON_DRIFT, MHE_NAME_IN_XI_XV, FERMIN_ROLE_DRIFT, CLIMAX_OPTION_A_DRIFT
    canon_targets = (
        [R / v for v in NARRATIVE_VOLS]
        + [R / "MANIFESTO.md", R / "README.md"]
        + html_files
        + js_files
    )
    for f in canon_targets:
        rel = f.relative_to(R).as_posix()
        t = f.read_text(encoding="utf-8", errors="replace")
        for cname, cre in CANON_PATTERNS:
            for m in cre.finditer(t):
                report("CANON_DRIFT", rel, f"{cname}: {m.group(0)}")
        for m in CREED_SERMON_RE.finditer(t):
            report("CREED_SERMON_LEAK", rel, m.group(0))
        if f.name in VOLS_XI_TO_XIV:
            for m in MHE_NAMES_RE.finditer(t):
                report("MHE_NAME_IN_XI_XIV", rel, m.group(0))
        if f.name in FERMIN_FORBIDDEN_VOLS:
            for m in FERMIN_RE.finditer(t):
                report("FERMIN_ROLE_DRIFT", rel, m.group(0))

    # Martillazo Pass 2.1: <= 2 inherited-garment occurrences per language across the entire book
    garment_es, garment_en = [], []
    for fname in NARRATIVE_VOLS:
        raw_g = (R / fname).read_text(encoding="utf-8", errors="replace")
        parts_g = re.split(r'<a\s+id=["\']en["\']\s*>\s*</a>', raw_g, maxsplit=1, flags=re.I)
        for m in INHERITED_GARMENT_RE.finditer(parts_g[0]):
            garment_es.append(f"{fname}:{m.group(0)}")
        if len(parts_g) > 1:
            for m in INHERITED_GARMENT_RE.finditer(parts_g[1]):
                garment_en.append(f"{fname}:{m.group(0)}")
    if len(garment_es) > 2:
        report("INHERITED_GARMENT_CAP", "ES", f"count={len(garment_es)}: {garment_es}")
    if len(garment_en) > 2:
        report("INHERITED_GARMENT_CAP", "EN", f"count={len(garment_en)}: {garment_en}")

    # Martillazo Pass 3 Forensic Seams
    xiv_txt = (R / "MANIFIESTO_XIV_OSARIO.md").read_text(encoding="utf-8", errors="replace")
    if "En el *Cruelty Squad*" in xiv_txt or "En *Cruelty Squad*" not in xiv_txt:
        report("PASS3_FORENSIC_SEAM", "MANIFIESTO_XIV_OSARIO.md", "Expected 'En *Cruelty Squad*'")

    xv_path = R / "MANIFIESTO_XV_VIGILIA.md"
    if xv_path.exists():
        xv_raw = xv_path.read_text(encoding="utf-8", errors="replace")
        if (
            "cinco años" not in xv_raw
            or "five-year-old" not in xv_raw
            or re.search(r"(?:hija|niña)\s+de\s+cuatro\s+a[ñn]os|\bfour-year-old\b", xv_raw, re.I)
        ):
            report("PASS3_FORENSIC_SEAM", "MANIFIESTO_XV_VIGILIA.md", "Daughter age seam (expected cinco años / five-year-old)")
        for req_tok in ("Residuo IV", "Residuo III", "Residue IV", "Residue III"):
            if req_tok not in xv_raw:
                report("PASS3_FORENSIC_SEAM", "MANIFIESTO_XV_VIGILIA.md", f"Missing {req_tok}")
        xv_parts = re.split(r'<a\s+id=["\']en["\']\s*>\s*</a>', xv_raw, maxsplit=1, flags=re.I)
        for lang_tag, half in (("ES", xv_parts[0]), ("EN", xv_parts[1] if len(xv_parts) > 1 else "")):
            secs = split_sections_h2(half)
            xi_secs = [(t_h, b_h) for t_h, b_h in secs if re.match(r"^##\s+XI\b", t_h)]
            target_sec = xi_secs[-1] if xi_secs else (secs[-1] if secs else ("", half))
            cnt_umbra = len(re.findall(r"umbra\.html", target_sec[1], re.I))
            if cnt_umbra > 0:
                report("CLIMAX_OPTION_A_DRIFT", f"MANIFIESTO_XV_VIGILIA.md[{lang_tag}]", f"§XI contains {cnt_umbra} 'umbra.html' ref(s)")

    # 6b. Extend FERMIN_ROLE_DRIFT and CLIMAX_OPTION_A_DRIFT to render_svgs.py & assets/SVG_VOL_05..15.svg
    render_svgs_p = R / "scripts/render_svgs.py"
    if render_svgs_p.exists():
        for ln in render_svgs_p.read_text(encoding="utf-8", errors="replace").splitlines():
            m_spec = re.match(r'\s*"(SVG_VOL_(\d{2})\.svg)"\s*:\s*\((.*)\)', ln)
            if not m_spec:
                continue
            svg_name, vol_num, spec_body = m_spec.group(1), int(m_spec.group(2)), m_spec.group(3)
            if 5 <= vol_num <= 15 and FERMIN_RE.search(spec_body):
                report("FERMIN_ROLE_DRIFT", f"scripts/render_svgs.py:{svg_name}", FERMIN_RE.search(spec_body).group(0))
            if vol_num == 15 and re.search(r"umbra\.html", spec_body, re.I):
                report("CLIMAX_OPTION_A_DRIFT", f"scripts/render_svgs.py:{svg_name}", "Contains 'umbra.html' ref")

    for f in svg_files:
        if f.name in FERMIN_FORBIDDEN_SVGS:
            t_svg = f.read_text(encoding="utf-8", errors="replace")
            rel_svg = f.relative_to(R).as_posix()
            for m in FERMIN_RE.finditer(t_svg):
                report("FERMIN_ROLE_DRIFT", rel_svg, m.group(0))
            if f.name == "SVG_VOL_15.svg" and re.search(r"umbra\.html", t_svg, re.I):
                report("CLIMAX_OPTION_A_DRIFT", rel_svg, "Contains 'umbra.html' ref")

    # 6c. VERSION_TAG_LEAK across narrative .md, .html, assets/*.svg, and oxide_vault.js / archive_cuts.js visible strings
    for f in [R / v for v in NARRATIVE_VOLS] + [R / "MANIFESTO.md", R / "README.md"] + html_files + svg_files:
        if not f.exists():
            continue
        rel = f.relative_to(R).as_posix()
        t_masked = mask_allowed_version_tokens(f.read_text(encoding="utf-8", errors="replace"))
        for m in VERSION_TAG_RE.finditer(t_masked):
            report("VERSION_TAG_LEAK", rel, m.group(0))

    for js_name in ("oxide_vault.js", "archive_cuts.js"):
        jf = R / "assets/core" / js_name
        if not jf.exists():
            continue
        rel = jf.relative_to(R).as_posix()
        for js_s in extract_js_visible_strings(jf.read_text(encoding="utf-8", errors="replace")):
            for m in VERSION_TAG_RE.finditer(mask_allowed_version_tokens(js_s)):
                report("VERSION_TAG_LEAK", rel, m.group(0))

    # 7. PROP_RECYCLE across I..XV (<=1 per language)
    prop_counts = {name: {"ES": [], "EN": []} for name, _ in PROP_FAMILIES}
    for fname in VOLS_I_TO_XV:
        raw = (R / fname).read_text(encoding="utf-8", errors="replace")
        parts = re.split(r'<a\s+id=["\']en["\']\s*>\s*</a>', raw, maxsplit=1, flags=re.I)
        es_part = parts[0]
        en_part = parts[1] if len(parts) > 1 else ""
        for pname, pre in PROP_FAMILIES:
            for m in pre.finditer(es_part):
                prop_counts[pname]["ES"].append(f"{fname}:{m.group(0)}")
            for m in pre.finditer(en_part):
                prop_counts[pname]["EN"].append(f"{fname}:{m.group(0)}")

    for pname, langs in prop_counts.items():
        for lg, hits in langs.items():
            if len(hits) > 1:
                report("PROP_RECYCLE", pname, f"{lg} count={len(hits)}: {hits}")

    # 8. MATH_ANCHOR_DRIFT
    calc_txt = (R / "CALCULATIONS.md").read_text(encoding="utf-8")
    for tok in ("30.8677", "11.1119", "11.1111", "812.80", "863.60", "17072000", "8.12", "343.0", "107.95", "101.60", "2.119", "39,390"):
        if tok not in calc_txt:
            report("MATH_ANCHOR_DRIFT", "CALCULATIONS.md", f"Missing constant {tok}")

    h888_txt = (R / "888.html").read_text(encoding="utf-8")
    for tok in ("851", "855", "888", "214", "109", "-10", "-1", "-8", "+2"):
        if tok not in h888_txt:
            report("MATH_ANCHOR_DRIFT", "888.html", f"Missing token {tok}")

    umbra_txt = (R / "umbra.html").read_text(encoding="utf-8")
    for tok in ("280-850", "851", "855", "EMBER_HASH", "SEAL_DEFS", "dawnVeil", "PURGAR RAM"):
        if tok not in umbra_txt:
            report("MATH_ANCHOR_DRIFT", "umbra.html", f"Missing token {tok}")

    vault_txt = (R / "assets/core/oxide_vault.js").read_text(encoding="utf-8")
    for tok in ("CRISOL_BLOB", "EMBER_HASH", "RIDDLES", "EMBER|CRISOL|V15"):
        if tok not in vault_txt:
            report("MATH_ANCHOR_DRIFT", "assets/core/oxide_vault.js", f"Missing token {tok}")

    pseph_txt = (R / "assets/core/psephizo.js").read_text(encoding="utf-8")
    for tok in ("888", "616", "863.6"):
        if tok not in pseph_txt:
            report("MATH_ANCHOR_DRIFT", "assets/core/psephizo.js", f"Missing token {tok}")

    oxide_bin = R / "assets/core/oxide.bin"
    if not oxide_bin.exists() or not oxide_bin.read_bytes().startswith(b"OXD1"):
        report("MATH_ANCHOR_DRIFT", "assets/core/oxide.bin", "Missing or invalid OXD1 header")

    print("issues", issues)
    for f in sorted(R.glob("MANIFIESTO_*.md")):
        t = f.read_text(encoding="utf-8").split('<a id="en"></a>')
        print(f.name, "ES", len(t[0].split()), "EN", len(t[1].split()) if len(t) > 1 else 0)
    sys.exit(1 if issues else 0)


if __name__ == "__main__":
    main()
