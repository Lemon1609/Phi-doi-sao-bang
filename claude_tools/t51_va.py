# T51 · vá nhanh bản HTML đã dựng: thay khối dòng src đã sửa so với HEAD + chèn ảnh / t51.js. Dùng: python3 claude_tools/t51_va.py <vào> <ra> [tệp src...]
import sys,subprocess,difflib,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import t51_rep
R='/home/claude/phi-doi-sao-bang/src/'
inp,out=sys.argv[1],sys.argv[2];files=sys.argv[3:] or ['v30b.js','odw30.js','tran307.js','pkc26.js','dq309.js','v24c.js','set01.js','dan307.js','tb309.js','gear_fx_v3.js']
s=open(inp,encoding='utf-8').read()
for f in files:
  old=subprocess.run(['git','-C',R,'show','HEAD:src/'+f],capture_output=True,text=True).stdout.splitlines(True)
  new=open(R+f,encoding='utf-8').read().splitlines(True)
  sm=difflib.SequenceMatcher(None,old,new,autojunk=False)
  for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal':continue
    a=''.join(old[max(0,i1-1):i2]).rstrip('\n');b=''.join(new[max(0,j1-1):j2]).rstrip('\n')
    c=s.count(a)
    if c!=1:print('LỖI',f,op,i1,c,repr(a[:120]));sys.exit(1)
    s=s.replace(a,b);print('ok',f,op,i1)
if 'id="t51-js"' in s:
  i=s.find('<script id="t51-img-js">');j=s.find('</script>',i)+9;s=s[:i]+s[j:]
  i=s.find('<script id="t51-js">');j=s.find('</script>',i)+9;s=s[:i]+s[j:]
s=t51_rep.apply_html(s)
open(out,'w',encoding='utf-8').write(s);print('xong',out,len(s))
