# T50 · vá nhanh bản HTML đã dựng: thay khối dòng src đã sửa so với HEAD + chèn/thay t49.js cuối trang. Dùng: python3 claude_tools/t50_va.py <vào> <ra> [tệp src...]
import sys,subprocess,difflib,os
R='/home/claude/phi-doi-sao-bang/src/'
inp,out=sys.argv[1],sys.argv[2];files=sys.argv[3:] or ['ui17.js','v2142.js','plume22.js','v24.js','dan307.js','pkc26.js','t49.js']
s=open(inp,encoding='utf-8').read()
for f in files:
  old=subprocess.run(['git','-C',R,'show','HEAD:src/'+f],capture_output=True,text=True).stdout.splitlines(True)
  new=open(R+f,encoding='utf-8').read().splitlines(True)
  sm=difflib.SequenceMatcher(None,old,new,autojunk=False)
  for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal':continue
    a=''.join(old[max(0,i1-1):i2]).rstrip('\n');b=''.join(new[max(0,j1-1):j2]).rstrip('\n')
    c=s.count(a)
    if c!=1:print('LỖI',f,op,i1,c,repr(a[:100]));sys.exit(1)
    s=s.replace(a,b);print('ok',f,op,i1)
t=open(R+'t50.js',encoding='utf-8').read()
if 'id="t50-js"' in s:
  i=s.find('<script id="t50-js">');j=s.find('</script>',i);s=s[:i]+'<script id="t50-js">'+t+s[j:]
else:
  k=s.rfind('</body>');s=s[:k]+'<script id="t50-js">'+t+'</script>'+s[k:]
open(out,'w',encoding='utf-8').write(s);print('xong',out,len(s))
