#!/usr/bin/env python3
"""V2.4-D Gói P0 (V25) · vá nhanh bản HTML đã có V2.4-D + VKTT 1 màn: python3 claude_tools/p25_rep.py <vào.html> <ra.html>
 thay khối boss82-js / v24c-js / v24-js / rob309-js bằng src (các khối này build không sửa chuỗi) + chèn p25-css/js."""
import sys, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
h = open(sys.argv[1], encoding='utf-8').read()
def block(id, src):
    global h
    a = '<script id="%s">' % id; i = h.index(a) + len(a); j = h.index('</script>', i); h = h[:i] + src + h[j:]
for id, f in (('boss82-js', 'src/boss82.js'), ('v24c-js', 'src/v24c.js'), ('v24-js', 'src/v24.js'), ('rob309-js', 'src/rob309.js')): block(id, rd(f))
for tag, new in (('<style id="p25-css">', '<style id="p25-css">' + rd('src/p25.css') + '</style>'), ('<script id="p25-js">', '<script id="p25-js">' + rd('src/p25.js') + '</script>')):
    st = tag.startswith('<style')
    if tag in h: i = h.index(tag); j = h.index('</style>' if st else '</script>', i) + (8 if st else 9); h = h[:i] + new + h[j:]
    else: i = h.rindex('</body>'); h = h[:i] + new + h[i:]
open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
