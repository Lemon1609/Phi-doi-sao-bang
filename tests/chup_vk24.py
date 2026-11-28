# V2.4 · chụp màn VKTT 1 màn cho bảng T35: python3 tests/chup_vk24.py <html> <ra>
import sys,os
__file__='/home/claude/phi-doi-sao-bang/claude_tools/ui_audit/cap_ui.py'
HT=sys.argv[1];OUTD=sys.argv[2];os.makedirs(OUTD,exist_ok=True)
sys.argv=['x',HT,'/tmp/vk24cap']
exec(open(__file__).read().split("with sync_playwright() as p:")[0])
VK="()=>{try{Progress.setLocked(false);Progress.grantCredits(200000)}catch{};Ult72._set({gift:1,w:{world:{own:1,r:10,lv:62,sh:30},fortress:{own:1,r:6,lv:40,sh:12},hunter:{own:1,r:3,lv:20,sh:4},web:{own:0,r:0,lv:1,sh:18}},main:'world',sup:['fortress','hunter'],th:200,lk:{A:40,B:30,C:12,D:6}});}"
def shot(pg,n):pg.screenshot(path=OUTD+'/'+n+'.png')
def sel(pg,id):pg.evaluate("(id)=>{Ult72._set({});const b=document.querySelector('.u72 .vk24 .v4s[data-id=\"'+id+'\"]');if(b)b.click();else{for(let i=0;i<4&&Ult72.cur()!==id;i++)document.querySelector('.u72 .vk24 [data-v4=nav][data-d=\"1\"]').click()}}",id);pg.wait_for_timeout(900)
with sync_playwright() as p:
  br=p.chromium.launch();pg,errs=setup2(br,'S')
  pg.goto('file://'+f+'?nopop');pg.wait_for_timeout(4500);pg.evaluate(PREP);pg.add_style_tag(content='#q307,#tutorial392{display:none!important}')
  pg.evaluate(VK);pg.evaluate("()=>{Nav74.tab('home');Ult72.open()}");pg.wait_for_timeout(1800);shot(pg,'t35_1_nang_cap')
  pg.evaluate("()=>{document.querySelector('.u72 .vk24 [data-v4=guide]').click()}");pg.wait_for_timeout(500);shot(pg,'t35_2_huong_dan')
  pg.evaluate("()=>{document.querySelector('.u72 .vk24 .v4gh button').click()}");pg.wait_for_timeout(300)
  sel(pg,'fortress');pg.evaluate("()=>{Ult72._set({w:{fortress:{lv:Ult72.C.cap[6]}}});Ult72.render()}");pg.wait_for_timeout(900);shot(pg,'t35_3_dot_pha')
  for _ in range(4):
    if pg.evaluate("()=>Ult72.cur()")=='web':break
    pg.evaluate("()=>document.querySelector('.u72 .vk24 [data-v4=nav][data-d=\"1\"]').click()");pg.wait_for_timeout(700)
  shot(pg,'t35_4_chua_kich_hoat')
  sel(pg,'world');pg.evaluate("()=>{document.querySelector('.u72 .vk24 [data-v4=mod]').click()}");pg.wait_for_timeout(1200);shot(pg,'t35_5_mo_dun')
  pg.evaluate("()=>{try{U4V23S.close()}catch{}}");pg.wait_for_timeout(500)
  for n,(w,h) in (('t35_6_20x9',(393,873)),('t35_7_16x9',(360,640))):
    pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(700);shot(pg,n)
  pg.set_viewport_size({'width':390,'height':844});pg.evaluate("()=>{window.VK24=false;document.querySelectorAll('.u72').forEach(e=>e.hidden=true);Ult72.open()}");pg.wait_for_timeout(1500);shot(pg,'t35_8_man_cu_u4')
  print('errs',errs[:5])
