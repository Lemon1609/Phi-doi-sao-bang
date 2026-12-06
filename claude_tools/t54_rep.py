# T54 · ảnh chớp biến hình + bảng cầu nổ (src/t54img → window.T54_IMG) + mô-đun src/t54.js cuối trang (sau t53_rep). Cắt ảnh: python3 claude_tools/t54_cat.py <135759> <135760>. Tắt: window.T54=false · T54FLASH · T54NO
import os,base64
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def apply_html(h):
    assert h.count('id="t54-js"')==0 and h.count('<script id="t53-img-js">')==1
    d=','.join('"%s":"data:image/webp;base64,%s"'%(k,base64.b64encode(open(ROOT+'/src/t54img/%s.webp'%k,'rb').read()).decode()) for k in ['flash','fire'])
    js=open(ROOT+'/src/t54.js',encoding='utf-8').read();assert '</script' not in js
    i=h.rfind('</body>');h=h[:i]+'<script id="t54-img-js">window.T54_IMG={'+d+'};</script><script id="t54-js">'+js+'</script>'+h[i:]
    print('t54_rep: 2 ảnh + mô-đun t54');return h
