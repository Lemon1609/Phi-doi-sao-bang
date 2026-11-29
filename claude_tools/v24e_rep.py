#!/usr/bin/env python3
"""V2.4-E · vá nhanh bản HTML đã có V2.5-Rig: python3 claude_tools/v24e_rep.py <vào.html> <ra.html>
 thay khối rig25-js bằng src (móc V24EAPI), chèn v24e-img-js + v24e-css + v24e-js trước </body>."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v24_rep
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
h = open(sys.argv[1], encoding='utf-8').read()
a = '<script id="rig25-js">'; i = h.index(a) + len(a); j = h.index('</script>', i); h = h[:i] + rd('src/rig25.js') + h[j:]
for tag in ('<script id="v24e-img-js">', '<style id="v24e-css">', '<script id="v24e-js">'):
    while tag in h:
        i = h.index(tag); end = '</style>' if tag.startswith('<style') else '</script>'; j = h.index(end, i) + len(end); h = h[:i] + h[j:]
new = v24_rep.v24e_data() + '<style id="v24e-css">' + rd('src/v24e.css') + '</style><script id="v24e-js">' + rd('src/v24e.js') + '</script>'
i = h.rindex('</body>'); h = h[:i] + new + h[i:]
open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
