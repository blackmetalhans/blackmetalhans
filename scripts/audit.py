import pathlib, re, sys, xml.etree.ElementTree as ET, zipfile

R = pathlib.Path(__file__).resolve().parent.parent
bad = [
    r"\b\d{1,2}\.\d{3}\.\d{3}-[\dkK]\b",
    r"[\w.+-]+@[\w-]+\.[\w.]+",
    r"\b(?!127\.0\.0\.1)\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b",
    r"[A-Za-z]:\\Users",
    r"/home/\w+",
    r"-?\d{2}\.\d{4,},\s*-?\d{2}\.\d{4,}",
    r"\x43leo",
    r"\x47uido",
    r"\x53oriano",
    r"\x4eumpay",
]
ignored_local = {
    "DOSSIER_COMPLETO_REPOSITORIO_GEMINI.md",
    "HANDOFF_V11_HYDROGEN.md",
    "PACK_PLAYGROUND_V11.md",
    "MINERIA_INDUSTRIAL_V11.md",
    "MINERIA_SUPLEMENTO_SHAUN_MHE_V11.md",
    "corpus_mhe.md",
    "REFACTORIZACIONURGENTE.txt",
}

files = list(R.glob("*.md")) + list(R.glob("*.html")) + list(R.glob("assets/*.svg")) + [p for p in R.glob("scripts/**/*.py") if p.name != "audit.py"]
issues = 0
for f in files:
    if f.name in ignored_local:
        continue
    t = f.read_text(encoding="utf-8", errors="replace")
    for p in bad:
        for m in re.finditer(p, t):
            print("PRIV", f.name, p, m.group(0)[:40])
            issues += 1
    if f.suffix == ".md":
        for m in re.finditer(r"\]\((\./[^)#]+)(#[^)]*)?\)|(?:href|src)=\"(\./[^\"#]+)", t):
            tgt = m.group(1) or m.group(3)
            if not (R / tgt[2:]).exists():
                print("LINK", f.name, tgt)
                issues += 1
        if t.count("```") % 2:
            print("FENCE", f.name)
            issues += 1
    elif f.suffix == ".svg":
        try:
            ET.fromstring(t)
        except ET.ParseError as ex:
            print("SVG_XML", f.name, ex)
            issues += 1
    elif f.suffix == ".html":
        for m in re.finditer(r'["\'](\./assets/[^"\']+|./blackmetalhans\.epub|./MANIFIESTO_[^"\']+|./README\.md)["\']', t):
            tgt = m.group(1)
            if not (R / tgt[2:]).exists():
                print("HTML_LINK", f.name, tgt)
                issues += 1

z = zipfile.ZipFile(R / "blackmetalhans.epub")
for n in z.namelist():
    s = z.read(n).decode("utf-8", "replace")
    for p in bad:
        for m in re.finditer(p, s):
            print("PRIV epub", n, m.group(0)[:40])
            issues += 1

print("issues", issues)
for f in sorted(R.glob("MANIFIESTO_*.md")):
    t = f.read_text(encoding="utf-8").split('<a id="en"></a>')
    print(f.name, "ES", len(t[0].split()), "EN", len(t[1].split()) if len(t) > 1 else 0)
sys.exit(1 if issues else 0)
