import sys, json
# usage: splice.py file edits.json ; edits=[[start,end,"text"],...] 1-based inclusive, original numbering
f, e = sys.argv[1], sys.argv[2]
raw = open(f, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in raw else '\n'
lines = raw.split(nl)
edits = sorted(json.load(open(e, encoding='utf-8')), key=lambda x: -x[0])
for s, en, t in edits:
    lines[s-1:en] = t.split('\n') if t else []
open(f, 'w', encoding='utf-8', newline='').write(nl.join(lines))
