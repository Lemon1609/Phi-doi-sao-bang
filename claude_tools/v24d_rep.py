#!/usr/bin/env python3
"""V2.4-D · vá nhanh một bản HTML đã có V2.4-C (vd /home/claude/work/b1.html):
python3 claude_tools/v24d_rep.py <vào.html> <ra.html>   (bản dựng đầy đủ: build74_mau.py qua v24_rep.apply_build)"""
import sys, os, json, base64
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v24_rep import D_PAIRS
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
h = open(sys.argv[1], encoding='utf-8').read()
def rep(a, b, n=1):
    global h
    if h.count(b) and not h.count(a): return
    c = h.count(a); assert c == n, (a[:80], c); h = h.replace(a, b)
for a, b, n in D_PAIRS: rep(a, b, n)
rep("const W=L*ar,ang=Math.atan2(o.vy||-1,o.vx||0)+Math.PI/2,spin=SPIN[key]||0;",
    "const W=L*ar*(!mis&&sup&&window.V24D!==false&&window.V24DW!==false?1.3:1)/* V2.4-D: đạn tàu con Bạo Tẩu dày +30 % (chỉ hình) */,ang=Math.atan2(o.vy||-1,o.vx||0)+Math.PI/2,spin=SPIN[key]||0;")
D = os.path.join(ROOT, 'src/v24dimg')
IM = {k[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, k), 'rb').read()).decode() for k in sorted(os.listdir(D)) if k.endswith('.webp')}
img = '<script id="v24d-img-js">window.V24D_IMG=' + json.dumps(IM, separators=(',', ':')) + ';</script>'
css = '<style id="v24d-css">' + rd('src/v24d.css') + '</style>'
js = '<script id="v24d-js">' + rd('src/v24d.js') + '</script>'
for tag, new in (('<script id="v24d-img-js">', img), ('<style id="v24d-css">', css), ('<script id="v24d-js">', js)):
    if tag in h:
        i = h.index(tag); j = h.index('</style>' if tag.startswith('<style') else '</script>', i) + (8 if tag.startswith('<style') else 9); h = h[:i] + new + h[j:]
    else:
        i = h.rindex('</body>'); h = h[:i] + new + h[i:]
open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
