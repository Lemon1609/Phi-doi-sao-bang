# Đếm lớp bọc (gán lại) các hàm lõi theo mô-đun — đọc tĩnh bản dựng (bỏ ảnh base64)
import re,sys,json,collections
h=open(sys.argv[1],encoding='utf-8').read()
F=['VisualFX.draw','Combat.factor','Combat.stats','Combat.reset','damageBoss','kill','Feedback31.damage','Equipment25.hit','Equipment25.draw','SuperGame.drawShip','SSSGame.draw','Fighters28.draw','EnemyFleet.drawEnemy','Bosses28.drawBoss','Bosses28.drawBeam','addEnemy','shot','damage','Threat30.draw','Arsenal30.fire','Pickup51.draw','NEN194.draw','Render27.projectile','Progress.art','Battle28.support']
res={f:collections.OrderedDict() for f in F}
for m in re.finditer(r'<script([^>]*)>(.*?)</script>',h,re.S):
    i=re.search(r'id="([^"]+)"',m.group(1));i=i.group(1) if i else '(không id)'
    b=m.group(2)
    if len(b)>2_500_000: continue
    for f in F:
        pat=r'(?<![\w.$])'+re.escape(f)+r'\s*=\s*(?:function|\(|async|[a-zA-Z_$][\w$]*\s*=>)'
        if '.' not in f: pat=r'(?<![\w.$])(?:window\.)?'+re.escape(f)+r'\s*=\s*(?:function|\()'
        c=len(re.findall(pat,b))
        if c: res[f][i]=c
out={f:{'n':sum(v.values()),'mods':v} for f,v in res.items()}
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for f,v in out.items(): print('%-22s %3d  %s'%(f,v['n'],', '.join(list(v['mods'])[:60])))
