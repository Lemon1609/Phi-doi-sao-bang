# V2.6-A · thay chuỗi gốc + chèn mô-đun Bộ 4 món (v26a) + dữ liệu sets_v26.json.
#  build74_mau.py gọi apply_build(rep) sau v24_rep; vá nhanh bản HTML đã dựng (cùng nguồn 7f34c37):
#    python3 claude_tools/v26_rep.py <vào.html> <ra.html>
#  Bản vá nhanh thay luôn các khối mô-đun đã sửa trong src/ (khẳng định khối trong HTML = bản gốc ở commit BASE).
import sys,os,json,re,subprocess,base64,glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE='7f34c37'
def rd(p):return open(os.path.join(ROOT,p),encoding='utf-8').read()
PAIRS=[
 # chữ ĐỢT x/y + vạch tiến độ vẽ trên canvas đỉnh màn → nhường chữ SÓNG nổi của HUD26B (tắt HUD26B thì vẽ lại)
 ("if(mode==='play'&&!boss&&gameMode!=='endless'){ctx.fillStyle='#ffffff10'","if(mode==='play'&&!boss&&gameMode!=='endless'&&(window.HUD26B===false||window.V26===false)){ctx.fillStyle='#ffffff10'",1),
 # tàu con ngang vai: +40 → +18 dưới tâm chiến cơ (lên 22 px). Tắt: window.POD26=false
 ("pods[i].y+=(player.y+((window.V22!==false&&window.FORM22!==false)?40:window.FORM122!==false?26:12)+",
  "pods[i].y+=(player.y+((window.V22!==false&&window.FORM22!==false)?(window.POD26===false?40:18):window.FORM122!==false?26:12)+",1),
  # sét xanh dài nối đạn ↔ quái / đạn ↔ đạn (evo-v55 bolt, chỉ hình; sát thương zap giữ nguyên). Tắt: window.BOLT26=false
 ("function bolt(x0,y0,x1,y1,t){const n=7,","function bolt(x0,y0,x1,y1,t){if(window.V26!==false&&window.BOLT26!==false)return;const n=7,",1),
]
# mô-đun đã sửa trong V2.6-A: (id thẻ script, tệp)
MODS=[('dan307-js','src/dan307.js'),('co309-js','src/co309.js'),('evo21-js','src/evo21.js'),('rig25-js','src/rig25.js'),('a10309-js','src/a10309.js'),
      ('v24e-js','src/v24e.js'),('ui309-js','src/ui309.js'),('vfx23c-js','src/vfx23c.js'),('l5309-js','src/l5309.js'),('pkb25-js','src/pkb25.js'),
      ('v24c-js','src/v24c.js'),('snd24-js','src/snd24.js'),('warn307-js','src/warn307.js'),('v24-js','src/v24.js'),('rw23-js','src/rw23.js'),('v118-js','src/v118.js'),('wing309-js','src/wing309.js')]
def css26():
    s=rd('src/v26a.css');n=':not(#_s26)'*70
    return re.sub(r'#set26p?(?=[ .\[:{])',lambda m:m.group(0)+n,s)
def modules():
    D=json.load(open(os.path.join(ROOT,'src/sets_v26.json'),encoding='utf-8'))
    I={os.path.basename(f)[:-5]:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(os.path.join(ROOT,'src/hud26img/*.webp')))}
    return ('<script id="hud26img-js">window.HUD26_IMG='+json.dumps(I,separators=(',',':'))+';</script>'
            '<script id="sets26-js">window.SETS26='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';</script>'
            '<style id="v26a-css">'+css26()+'</style><script id="v26a-js">'+rd('src/v26a.js')+'</script>'
            '<style id="hud26b-css">'+rd('src/hud26b.css').replace('@H ','html.hud26b body'+':not(#_h26)'*72+' ')+'</style><script id="hud26b-js">'+rd('src/hud26b.js')+'</script><script id="fx26b-js">'+rd('src/fx26b.js')+'</script>')
def apply_build(rep):
    for a,b,n in PAIRS:rep(a,b,n)
    rep('</body>',modules()+'</body>',1)
def old_src(p):
    return subprocess.run(['git','-C',ROOT,'show',BASE+':'+p],capture_output=True,text=True,check=True).stdout
if __name__=='__main__':
    h=open(sys.argv[1],encoding='utf-8').read()
    def rep(a,b,n=1):
        global h
        c=h.count(a);assert c==n,(a[:90],c);h=h.replace(a,b)
    for sid,p in MODS:
        m=re.search(r'(<script id="%s">)(.*?)(</script>)'%re.escape(sid),h,re.S)
        if not m:
            print('THIẾU khối',sid);continue
        body,o,nw=m.group(2),old_src(p),rd(p)
        if body==o:nb=nw
        elif body.endswith(o):nb=body[:len(body)-len(o)]+nw
        elif body==nw or body.endswith(nw):nb=body
        else:raise SystemExit('KHỐI KHÁC GỐC: '+sid)
        h=h[:m.start(2)]+nb+h[m.end(2):]
    if 'id="v26a-js"' not in h:apply_build(rep)
    open(sys.argv[2],'w',encoding='utf-8').write(h);print('ok',len(h))
