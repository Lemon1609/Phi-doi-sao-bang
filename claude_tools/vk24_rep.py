#!/usr/bin/env python3
"""V2.4 VKTT 1 màn · vá nhanh một bản HTML đã dựng: python3 claude_tools/vk24_rep.py <vào.html> <ra.html>"""
import sys, os, json, base64
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
h = open(sys.argv[1], encoding='utf-8').read()
D = os.path.join(ROOT, 'src/vk24img')
IM = {k[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(D, k), 'rb').read()).decode() for k in sorted(os.listdir(D)) if k.endswith('.webp')}
for tag, new in (('<script id="vk24-img-js">', '<script id="vk24-img-js">window.VK24_IMG=' + json.dumps(IM, separators=(',', ':')) + ';</script>'),
                 ('<style id="vk24-css">', '<style id="vk24-css">' + rd('src/vk24.css') + '</style>'), ('<script id="vk24-js">', '<script id="vk24-js">' + rd('src/vk24.js') + '</script>')):
    st = tag.startswith('<style')
    if tag in h: i = h.index(tag); j = h.index('</style>' if st else '</script>', i) + (8 if st else 9); h = h[:i] + new + h[j:]
    else: i = h.rindex('</body>'); h = h[:i] + new + h[i:]
open(sys.argv[2], 'w', encoding='utf-8').write(h); print('ok', len(h))
