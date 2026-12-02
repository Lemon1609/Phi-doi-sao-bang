# Đếm lệnh vẽ hình học (arc/stroke/gradient/shadowBlur/filter) vs drawImage theo mô-đun — đọc tĩnh bản dựng
import re,sys,json
h=open(sys.argv[1],encoding='utf-8').read()
P={'arc':r'\.arc\(|safeArc\(','ellipse':r'\.ellipse\(|safeEllipse\(','stroke':r'\.stroke\(\)','fill':r'\.fill\(\)','radial':r'createRadialGradient\(|safeGrad\(','linear':r'createLinearGradient\(','drawImage':r'\.drawImage\(','lighter':r"['\"]lighter['\"]",'shadowBlur>0':r'shadowBlur\s*=\s*(?!0[;,)\s])[^;,)]+','filter':r'\.filter\s*=\s*[\'"`](?!none)','fillText':r'\.fillText\('}
out=[]
for m in re.finditer(r'<script([^>]*)>(.*?)</script>',h,re.S):
    i=re.search(r'id="([^"]+)"',m.group(1));i=i.group(1) if i else '(không id)'
    b=re.sub(r'data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+','D',m.group(2))
    c={k:len(re.findall(p,b)) for k,p in P.items()};c['id']=i;c['kb']=round(len(b)/1024,1)
    if sum(v for k,v in c.items() if k not in('id','kb')):out.append(c)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
T={k:sum(o[k] for o in out) for k in P};print('TỔNG',T)
geo=lambda o:o['arc']+o['ellipse']+o['stroke']+o['radial']+o['linear']
for o in sorted(out,key=geo,reverse=True)[:30]:print('%-18s geo %4d  img %4d  grad %3d lighter %3d sb %2d flt %2d'%(o['id'],geo(o),o['drawImage'],o['radial']+o['linear'],o['lighter'],o['shadowBlur>0'],o['filter']))
