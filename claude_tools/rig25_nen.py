"""Thu nhỏ bộ rig25 (ảnh + toạ độ JSON) cho nhẹ: CT ×kc, boss ×kb, WebP q.
python3 claude_tools/rig25_nen.py src/rig25 [kc=0.78] [kb=0.8] [q=84]"""
import sys, json, os
from PIL import Image
d=sys.argv[1]; kc=float(sys.argv[2]) if len(sys.argv)>2 else .78
kb=float(sys.argv[3]) if len(sys.argv)>3 else .8; q=int(sys.argv[4]) if len(sys.argv)>4 else 84
J=json.load(open(f'{d}/mecha_rigs.json'))
if J.get('nen'): print('đã thu rồi'); sys.exit()
done=set()
def rs(name,k):
    if name in done: return
    done.add(name); p=f'{d}/{name}.webp'; im=Image.open(p).convert('RGBA')
    w,h=im.size; im=im.resize((max(1,round(w*k)),max(1,round(h*k))),Image.LANCZOS)
    im.save(p,'WEBP',quality=q,method=6)
def sc(o,k):
    for key in ('w','h'):
        if key in o: o[key]=round(o[key]*k)
    for key in ('pivot','anchor'):
        if key in o: o[key]=[round(v*k,2) for v in o[key]]
for i,c in J['ct'].items():
    for part in ('core','wing','arm'):
        rs(c[part]['img'],kc); sc(c[part],kc)
    for dr in c.get('drones',[]):
        rs(dr['img'],kc); sc(dr,kc)
for b,c in J['boss'].items():
    for im in set(c['core']['img']): rs(im,kb)
    sc(c['core'],kb); rs(c['wing']['img'],kb); sc(c['wing'],kb)
    if 'slide' in c: c['slide']=c['slide']  # px trên màn, không đổi
J['nen']={'kc':kc,'kb':kb,'q':q}
json.dump(J,open(f'{d}/mecha_rigs.json','w'),ensure_ascii=False,indent=1)
t=sum(os.path.getsize(f'{d}/{f}') for f in os.listdir(d)); print('tổng',round(t/1024,1),'KB')
