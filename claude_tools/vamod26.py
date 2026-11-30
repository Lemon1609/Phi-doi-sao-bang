# Vá nhanh mô-đun lên 1 bản ĐÃ DỰNG ĐẦY ĐỦ: python3 claude_tools/vamod26.py <vào> <ra> <ảnh chụp src lúc dựng> id=tệp ...
#  Chỉ thay khối khi nội dung khối == (hoặc kết thúc bằng) tệp trong ảnh chụp src lúc dựng (tránh đè chỗ build đã rep).
import sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h=open(sys.argv[1],encoding='utf-8').read();SNAP=sys.argv[3]
for a in sys.argv[4:]:
    id_,f=a.split('=');tag='style' if f.endswith('.css') else 'script'
    i=h.find('<%s id="%s"'%(tag,id_));assert i>=0,id_
    j=h.find('>',i)+1;k=h.find('</%s>'%tag,j);old=h[j:k]
    o=open(os.path.join(SNAP,os.path.basename(f)),encoding='utf-8').read();n=open(os.path.join(ROOT,f),encoding='utf-8').read()
    if old==o:nb=n
    elif old.endswith(o):nb=old[:len(old)-len(o)]+n
    else:sys.exit('KHỐI KHÁC (build có rep trong khối?): '+id_)
    h=h[:j]+nb+h[k:];print('thay',id_)
open(sys.argv[2],'w',encoding='utf-8').write(h)
