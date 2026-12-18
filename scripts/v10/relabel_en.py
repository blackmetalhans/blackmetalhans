import re, glob
NOTE = "*Abridged edition: a condensed English rendering of the Spanish original, which remains the canonical text. Forensic artifacts are reproduced in the Spanish section.*"
for f in sorted(glob.glob('MANIFIESTO_*.md')):
    t = open(f, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in t else '\n'
    t = t.replace('English Literary Edition —', 'English Abridged Edition —')
    t = t.replace('# X. APPENDIX (English Edition)', '# X. APPENDIX (English Abridged Edition)')
    t = t.replace('edición literaria inglesa integrada', 'edición inglesa resumida (*Abridged*)')
    if f.endswith('X_APENDICE.md'):
        pass
    elif NOTE not in t:
        t = re.sub(r'(## English Abridged Edition — [^\r\n]+)(\r?\n)', lambda m: m.group(1)+nl+nl+NOTE+m.group(2), t, count=1)
    open(f, 'w', encoding='utf-8', newline='').write(t)
r = open('README.md', encoding='utf-8', newline='').read()
r = r.replace('# blackmetalhans (English Edition)', '# blackmetalhans (English Abridged Edition)')
r = r.replace('Every manifesto below contains the complete primary text in Chilean Spanish followed by a dedicated **English Literary Edition** (`#en`) built for international readers:',
  'Every manifesto below contains the complete canonical text in Chilean Spanish followed by an **English Abridged Edition** (`#en`): a condensed summary, not a full literary translation. The Spanish text prevails.')
open('README.md', 'w', encoding='utf-8', newline='').write(r)
