#!/usr/bin/env python3
"""V2.5-Rig · vá nhanh bản HTML đã có Gói P0: python3 claude_tools/rig25_rep.py <vào.html> <ra.html>
 thay khối boss82-js / rob309-js bằng src, thay 1 chuỗi trong tb309-js, chèn rig25-img-js + rig25-js trước </body>."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v24_rep
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
h = open(sys.argv[1], encoding='utf-8').read()
def block(id, src):
    global h
    a = '<script id="%s">' % id; i = h.index(a) + len(a); j = h.index('</script>', i); h = h[:i] + src + h[j:]
for id, f in (('boss82-js', 'src/boss82.js'), ('rob309-js', 'src/rob309.js')): block(id, rd(f))
A = "c.globalCompositeOperation='source-over';c.globalAlpha=1;{const iw=im.naturalWidth||im.width,ih=im.naturalHeight||im.height,k=w/Math.max(iw,ih);c.drawImage(im,p.x-iw*k/2,p.y-ih*k/2,iw*k,ih*k);}"
t = rd('src/tb309.js'); i0 = t.index("c.globalCompositeOperation='source-over';c.globalAlpha=1;{const iw=im.naturalWidth"); B = t[i0:t.index('}', t.index('else c.drawImage', i0)) + 1]
if A in h: assert h.count(A) == 1; h = h.replace(A, B)
for id in ('rig25-img-js', 'rig25-js'):
    tag = '<script id="%s">' % id
    if tag in h: i = h.index(tag); j = h.index('</script>', i) + 9; h = h[:i] + h[j:]
new = v24_rep.rig25_data() + '<script id="rig25-js">' + rd('src/rig25.js') + '</script>'
i = h.rindex('</body>'); h = h[:i] + new + h[i:]
open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
