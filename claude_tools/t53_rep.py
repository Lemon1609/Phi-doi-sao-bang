# T53 · ảnh 3 sprite VFX (src/t53img → window.T53_IMG, đặt trước t51-js) — các sửa khác nằm thẳng trong src (pkc26 nền · t49 tinh thể/báo laser/Sảnh · fx18 bệ · dq309 đạn địch · vfx23c khiên · v24d chữ · v24e SIÊU BẠO TẨU · l7309 số lẻ)
#  Quái sáng ×1,14: build74_mau.py (atlas foes309). Tắt: window.T53=false · riêng T53BG · T53LOB · T53DQ · T53SH · T53GEM · T53LAS · T53TXT. Cắt ảnh: python3 claude_tools/t53_cat.py <135744> <135745> <135746>
import os,base64
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMGS=['shield','eb_r','eb_d','eb_k','eb_w','gem_b','gem_g','gem_y']
def apply_html(h):
    assert h.count('id="t53-img-js"')==0 and h.count('<script id="t51-img-js">')==1
    d=','.join('"%s":"data:image/webp;base64,%s"'%(k,base64.b64encode(open(ROOT+'/src/t53img/%s.webp'%k,'rb').read()).decode()) for k in IMGS)
    h=h.replace('<script id="t51-img-js">','<script id="t53-img-js">window.T53_IMG={'+d+'};</script><script id="t51-img-js">')
    print('t53_rep: 8 ảnh VFX');return h
