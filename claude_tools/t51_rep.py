# T51 · rà soát đồ họa & bố cục: ảnh Sảnh mới (T51_IMG, trước v30b) + mô-đun src/t51.js cuối trang (gọi sau t50_rep trong build74_mau.py).
#  Sửa thẳng trong src: v30b (Sảnh) · odw30 (cánh) · tran307 + pkc26 (nền) · dq309 + v24c (đạn địch) · set01 + dan307 + tb309 (cỡ đạn) · gear_fx_v3 (điểm phóng tên lửa).
#  Ảnh: python3 claude_tools/t51_cat.py → src/t51img/. Vá nhanh: python3 claude_tools/t51_va.py <vào> <ra>
import os,base64
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMGS=['be_nut51','ic_tienich','ic_hethong']
def img_tag():
    d=','.join('"%s":"data:image/webp;base64,%s"'%(k,base64.b64encode(open(ROOT+'/src/t51img/%s.webp'%k,'rb').read()).decode()) for k in IMGS)
    return '<script id="t51-img-js">window.T51_IMG={'+d+'};</script>'
def apply_html(h):
    assert h.count('id="t51-js"')==0 and h.count('<script id="v30b-img-js">')==1
    h=h.replace('<script id="v30b-img-js">',img_tag()+'<script id="v30b-img-js">')
    js=open(ROOT+'/src/t51.js',encoding='utf-8').read();assert '</script' not in js
    i=h.rfind('</body>');h=h[:i]+'<script id="t51-js">'+js+'</script>'+h[i:]
    print('t51_rep: ảnh Sảnh + mô-đun t51');return h
