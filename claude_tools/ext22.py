# V2.2.1 · ĐƯA ẢNH RA TỆP NGOÀI cho bản APK (www/): chạy SAU split.py.
#   python3 claude_tools/ext22.py <www> [--min 2048]
# Mọi chuỗi data:image/(webp|png|jpeg|gif|svg+xml);base64,… dài ≥ --min ký tự trong index.html và a/*.js|css
#   → ghi www/assets/<sha1 12>.<đuôi> (gộp ảnh trùng), thay bằng đường dẫn tương đối:
#      index.html / a/*.js  → "assets/<băm>.<đuôi>"  (JS phân giải theo địa chỉ trang)
#      *.css (dời từ a/ lên gốc) → "assets/<băm>.<đuôi>"
# Ảnh nhỏ (< --min) giữ nội tuyến (tránh hàng nghìn yêu cầu tệp nhỏ). Âm thanh base64 thô không bị đụng.
# Ghi báo cáo www/ext22.json. Lưu ý: kiểm bằng máy chủ http (file:// làm canvas getImageData bị "bẩn").
import os,re,sys,base64,hashlib,json,glob
W=sys.argv[1];MIN=2048
if '--min' in sys.argv:MIN=int(sys.argv[sys.argv.index('--min')+1])
os.makedirs(os.path.join(W,'assets'),exist_ok=True)
RX=re.compile(r'data:image/(webp|png|jpeg|jpg|gif|svg\+xml);base64,([A-Za-z0-9+/]+={0,2})')
EXT={'webp':'webp','png':'png','jpeg':'jpg','jpg':'jpg','gif':'gif','svg+xml':'svg'}
# V2.3 U1c: 7 tấm nút / thanh tiêu đề (src/u1img) ghi đúng tên vào www/assets/ui/
NAMED={}
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','u1img','*.webp'))+glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','u3img','*.webp'))+glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','u4img','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='ui/'+os.path.basename(_f)
# V2.4-B: 4 nền parallax 2 lớp (src/nen24img) → www/assets/bg/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','nen24img','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='bg/'+os.path.basename(_f)
# V2.4-C: 3 VFX Xung Kích → www/assets/fx/, huy hiệu + 2 rương → www/assets/ui/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','v24cimg','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]=('fx/' if os.path.basename(_f).startswith('fx_') else 'ui/')+os.path.basename(_f)
# V2.4-D: 8 sprite trang bị & hiệu ứng (src/v24dimg) → www/assets/fx/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','v24dimg','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='fx/'+os.path.basename(_f)
# V2.4-E: 4 sprite Hợp Thể / tiến hóa (src/v24eimg) → www/assets/fx/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','v24eimg','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='fx/'+os.path.basename(_f)
# V2.5-Rig: mảnh khớp MechaRig2D (src/rig25) → www/assets/rig/ (+ www/data/mecha_rigs.json ghi ở cuối)
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','rig25','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='rig/'+os.path.basename(_f)
# V2.6-A HUD kim loại (src/hud26img) → www/assets/ui/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','hud26img','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='ui/'+os.path.basename(_f)
# V2.6-B Bộ #8: Lôi Cầu (src/v26img) → www/assets/fx/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','v26img','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='fx/'+os.path.basename(_f)
# V2.4 VKTT 1 màn: nền hangar (src/vk24img) → www/assets/ui/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','vk24img','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='ui/'+os.path.basename(_f)
# V2.3 U4: 8 hiệu ứng trận VKTT (src/u4fx) → www/assets/fx/
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','u4fx','*.webp'))):NAMED[base64.b64encode(open(_f,'rb').read()).decode()]='fx/'+os.path.basename(_f)
seen={};st={'files':0,'refs':0,'uniq':0,'bytes_b64':0,'bytes_bin':0,'kept_small':0}
def proc(path,prefix):
  s=open(path,encoding='utf-8').read();b0=len(s.encode('utf-8'))
  def sub(m):
    b=m.group(2)
    if len(b)<MIN and b not in NAMED:st['kept_small']+=1;return m.group(0)
    if b in NAMED:
      fn=NAMED[b];os.makedirs(os.path.join(W,'assets',os.path.dirname(fn)),exist_ok=True)
      if fn not in seen:raw=base64.b64decode(b);open(os.path.join(W,'assets',fn),'wb').write(raw);seen[fn]=len(raw);st['uniq']+=1;st['bytes_bin']+=len(raw)
      st['refs']+=1;st['bytes_b64']+=len(b);return prefix+'assets/'+fn
    h=hashlib.sha1(b.encode()).hexdigest()[:12];e=EXT[m.group(1)];fn=h+'.'+e
    if fn not in seen:
      raw=base64.b64decode(b);open(os.path.join(W,'assets',fn),'wb').write(raw);seen[fn]=len(raw);st['uniq']+=1;st['bytes_bin']+=len(raw)
    st['refs']+=1;st['bytes_b64']+=len(b);return prefix+'assets/'+fn
  s2=RX.sub(sub,s)
  if s2!=s:open(path,'w',encoding='utf-8').write(s2);st['files']+=1
  return b0,len(s2.encode('utf-8'))
sz={}
for p in [os.path.join(W,'index.html')]+sorted(glob.glob(os.path.join(W,'a','*.js'))):sz[os.path.relpath(p,W)]=proc(p,'')
# CSS ở a/ dời lên gốc www/: biến CSS chứa url(assets/…) (khai báo trong index hoặc gán bằng JS) được Chrome phân giải theo VỊ TRÍ TỆP CSS DÙNG BIẾN
#  → để mọi tệp CSS ngang hàng index.html thì 'assets/…' luôn đúng.
ix=os.path.join(W,'index.html');H=open(ix,encoding='utf-8').read()
for p in sorted(glob.glob(os.path.join(W,'a','*.css'))):
  fn=os.path.basename(p);assert H.count('href="a/'+fn+'"')==1,fn;H=H.replace('href="a/'+fn+'"','href="'+fn+'"');os.replace(p,os.path.join(W,fn))
if 'charset' not in H[:1024]:H='<meta charset="UTF-8">'+H   # split.py bỏ <head> gốc → máy chủ không ghi charset sẽ đọc latin1 (WebView APK vẫn đúng, nhưng thêm cho chắc)
open(ix,'w',encoding='utf-8').write(H)
for p in sorted(glob.glob(os.path.join(W,'*.css'))):sz[os.path.relpath(p,W)]=proc(p,'')
_rj=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','rig25','mecha_rigs.json')
if os.path.exists(_rj):os.makedirs(os.path.join(W,'data'),exist_ok=True);open(os.path.join(W,'data','mecha_rigs.json'),'w',encoding='utf-8').write(open(_rj,encoding='utf-8').read())
_sj=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src','sets_v26.json')
if os.path.exists(_sj):os.makedirs(os.path.join(W,'data'),exist_ok=True);open(os.path.join(W,'data','sets_v26.json'),'w',encoding='utf-8').write(open(_sj,encoding='utf-8').read())
st['code_before']=sum(a for a,b in sz.values());st['code_after']=sum(b for a,b in sz.values())
json.dump(st,open(os.path.join(W,'ext22.json'),'w'),indent=1)
print(json.dumps(st))
