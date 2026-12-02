# khởi động trang + tài khoản quản trị (đủ Chiến Thần), dùng chung cho các bài đo V2.6-C
import os
def boot(pg,html,admin=True,wait=6500):
  pg.goto('file://'+html);pg.wait_for_timeout(wait)
  if admin:
    pg.evaluate("()=>{try{Admin66.tryCode('SAOBANG-ADMIN-2026',1);Admin66.tryCode('SAOBANG-ADMIN-2026',1);}catch(e){}}")
    pg.wait_for_timeout(1500)
    pg.reload();pg.wait_for_timeout(wait)
    pg.evaluate("()=>{try{Progress.setLocked(false);Campaign36.acquire('craft',13,'','story')}catch{}try{for(let i=0;i<NC14;i++){try{Workshop.grant({craft:i,fragments:999})}catch{}}}catch{}try{for(const R of SSS_RECIPES){try{Fusion.mergeSSS(...R)}catch(e){}}}catch{}}")
  return pg.evaluate("()=>{let f=null;try{f=Fusion.state?Fusion.state():null}catch{}let sup=[];try{sup=(JSON.parse(localStorage.getItem('saobang-robots-v1')||'{}').supers||[]).map(s=>s.model)}catch{}return {sup,keys:Object.keys(localStorage).filter(k=>/robot|fusion|sss/i.test(k))}}")
