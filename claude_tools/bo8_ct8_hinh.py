# V2.6-B · ghép ảnh tĩnh Chiến Thần CT8 từ 3 mảnh rig (src/rig25/ct8_*) theo mecha_rigs.json "8" → ô 512
#  ra: src/evo21img/ct8_r{1,2,3}.webp (hàng robot atlas hop309 theo mốc) + src/hop4309/hop8_{tau,chandung,bay}.png (atlas gốc lúc dựng)
#  mốc: +0 cánh ×.78 tay ×.88 · +3 ×.90/.94 · +10 ×1 (giống WT/AT rig25)
import json,os,math
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));J=json.load(open(R+'/src/rig25/mecha_rigs.json'))['ct']['8']
L=lambda k:Image.open(R+'/src/rig25/%s.webp'%k).convert('RGBA')
cI,wI,aI=L(J['core']['img']),L(J['wing']['img']),L(J['arm']['img'])
def piece(dst,img,P,ax,ay,side,ang,f,s,ox,oy):
    k=P['sc']*f*s;ky=k*P.get('sy',1)
    im=img.resize((max(1,round(img.width*k)),max(1,round(img.height*ky))),Image.LANCZOS)
    if side<0:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    px=P['pivot'][0]*k if side>0 else im.width-P['pivot'][0]*k;py=P['pivot'][1]*ky
    big=Image.new('RGBA',(im.width*3,im.height*3));cx,cy=im.width*1.5,im.height*1.5;big.alpha_composite(im,(round(cx-px),round(cy-py)))
    big=big.rotate(ang*side,resample=Image.BICUBIC,center=(cx,cy))
    dst.alpha_composite(big,(round(ox+ax*s-cx),round(oy+ay*s-cy)))
def build(WT,AT,N=512):
    C=J['core'];F=C['fit2'];s=N*F['k'];ox=N*F['ox'];oy=N*F['oy']
    can=Image.new('RGBA',(N,N))
    for z in J['z']:
        if z=='wing_r':
            for sd in (1,-1):piece(can,wI,J['wing'],J['wing']['anchor'][0] if sd>0 else C['w']-J['wing']['anchor'][0],J['wing']['anchor'][1],sd,J['wing'].get('rest',0),WT,s,ox,oy)
        elif z=='arm_r':
            for sd in (1,-1):piece(can,aI,J['arm'],J['arm']['anchor'][0] if sd>0 else C['w']-J['arm']['anchor'][0],J['arm']['anchor'][1],sd,J['arm'].get('rest',0),AT,s,ox,oy)
        elif z=='core':
            can.alpha_composite(cI.resize((round(C['w']*s),round(C['h']*s)),Image.LANCZOS),(round(ox),round(oy)))
    return can
for t,(w,a) in enumerate([(.78,.88),(.90,.94),(1,1)],1):
    im=build(w,a);im.save(R+'/src/evo21img/ct8_r%d.webp'%t,'WEBP',quality=90)
    if t==3:im.save(R+'/src/hop4309/hop8_chandung.png');im.save(R+'/src/hop4309/hop8_bay.png')
f=Image.open(R+'/src/evo21img/ct8_f1.webp').convert('RGBA').resize((512,512),Image.LANCZOS);f.save(R+'/src/hop4309/hop8_tau.png')
print('ct8 ok')
