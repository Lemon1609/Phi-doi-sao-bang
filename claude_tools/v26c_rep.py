# V2.6-C · dọn gốc trong bản gốc (base/…V42.html) — chỉ những chỗ không có tệp src riêng.
#  Build gọi: h = v26c_rep.apply_html(h)  (sau v26b_rep)
#  1) Bước thời gian: vòng lặp chính chạy bước cố định 1/60 s, trước cho dồn tối đa 4 bước/khung (0,067 s → máy rớt khung thì tàu/đạn nhảy cóc);
#     nay tối đa 2 bước = 0,033 s/khung (chủ dự án 02/12: dưới 30 FPS thì chạy chậm có kiểm soát). Tắt: window.DT26C=false
#  2) Thanh máu boss nhiều ống (lobby-v397): ghi width % mỗi 0,5 % máu + viết lại cả gradient mỗi lần → đổi sang transform:scaleX (không reflow),
#     bước 1 %, nền / màu ống chỉ ghi khi đổi ống. Vệt trắng trễ dùng transition transform.
import sys
PAIRS = [
 # nút kỹ năng robot: bản gốc ghi textContent rồi innerHTML MỖI KHUNG (2 lần ghi đè nhau) + --ready số thực → chỉ ghi khi đổi, --ready bước 2 %
 ("b.textContent=robotCooldown>0?'HỒI '+Math.ceil(robotCooldown)+'s':'✦ KÍCH HOẠT / E';b.innerHTML='✦<small style=\"display:block;font-size:7px\">'+(robotCooldown>0?Math.ceil(robotCooldown)+'s':'KỸ NĂNG')+'</small>';b.style.setProperty('--ready',((1-robotCooldown/(activeRobot.skill.cd/BALANCE.allyStats))*100)+'%');}",
  "{const h26='✦<small style=\"display:block;font-size:7px\">'+(robotCooldown>0?Math.ceil(robotCooldown)+'s':'KỸ NĂNG')+'</small>';if(b.__h26!==h26){b.__h26=h26;b.innerHTML=h26;}const rd26=Math.max(0,Math.round((1-robotCooldown/(activeRobot.skill.cd/BALANCE.allyStats))*50)*2)+'%';if(b.__r26!==rd26){b.__r26=rd26;b.style.setProperty('--ready',rd26);}}}", 1),
 ("if(mode==='play')accumulator393=Math.min(accumulator393+frameDtC,STEP393*4);",
  "if(mode==='play')accumulator393=Math.min(accumulator393+frameDtC,STEP393*(window.DT26C===false?4:2));", 1),
 ("while(mode==='play'&&steps<4&&accumulator393+1e-9>=STEP393){",
  "while(mode==='play'&&steps<(window.DT26C===false?4:2)&&accumulator393+1e-9>=STEP393){", 1),
 ("function bossBar(){if(!bb)return;const b=boss;if(!b){lastBoss=null;return;}",
  "function bossBar(){if(!bb)return;const b=boss;if(!b){lastBoss=null;return;}{const n26=performance.now();if(b===lastBoss&&n26-(bb.t26||0)<300)return;bb.t26=n26;}/* V2.6-C: ≤ 3,3 Hz (vệt trắng + transition làm mượt) */", 1),
 ("key=left+'|'+Math.round(inTube*200)+'|'+wings+'|'+b.phase;if(key===lastKey)return;lastKey=key;\n  bb.back.style.cssText='width:100%;background:'+nxt;bb.fill.style.cssText='width:'+(inTube*100).toFixed(1)+'%;background:linear-gradient(180deg,#ffffff66,'+col+' 45%,'+col+')';bb.trail.style.width=(inTube*100).toFixed(1)+'%';",
  "key=left+'|'+Math.round(inTube*100)+'|'+wings+'|'+b.phase;if(key===lastKey)return;lastKey=key;\n  {const css='--bb:'+(Math.round(inTube*100)/100)+';--bbc:'+col+';--bbn:'+nxt;const tb=bb.tb26||(bb.tb26=bb.el.querySelector('.bb-tube'));if(tb.__c26!==css){tb.__c26=css;tb.style.cssText=css;}}/* V2.6-C: 1 lần ghi cssText (tỉ lệ + màu ống hiện tại / ống kế) — fill + vệt trắng scaleX, nền / màu qua biến CSS */", 1),
 # #bossfill (ống cũ, đã display:none) bị ghi width mỗi khung → không ghi khi đang ẩn; nếu hiện thì bước 5 %
 ("if(boss)$('bossfill').style.width=Math.max(0,boss.hp/boss.max*100)+'%';}",
  "if(boss){const e=$('bossfill');if(e.__hid26===undefined)e.__hid26=getComputedStyle(e).display==='none';if(!e.__hid26){const v=Math.max(0,Math.round(boss.hp/boss.max*20)*5)+'%';if(e.__w26!==v){e.__w26=v;e.style.width=v;}}}}", 1),
 (".bb-trail{background:#fff;opacity:.75;transition:width .45s ease-out}",
  ".bb-trail{background:#fff;opacity:.75;transition:transform .45s ease-out}", 1),
 (".bb-tube i{position:absolute;inset:0 auto 0 0;display:block}",
  ".bb-tube i{position:absolute;inset:0 auto 0 0;display:block;width:100%;transform-origin:0 50%}.bb-tube>i:nth-child(1){background:var(--bbn,#0a0f1c)}.bb-tube>i:nth-child(2),.bb-tube>i:nth-child(3){transform:scaleX(var(--bb,1))}.bb-tube>i:nth-child(3){background:linear-gradient(180deg,#ffffff66,var(--bbc,#ff777c) 45%,var(--bbc,#ff777c))}", 1),
 # thanh thời gian Bạo Tẩu cũ (#super-buff-fill, đã ẩn): ghi width mỗi khung → bước 10 %
 ("$('super-buff-fill').style.width=Math.min(100,superTime/(Rank36.grade()==='SS'?9:6)*100)+'%'",
  "(()=>{const e=$('super-buff-fill'),bx=$('super-buff'),n26=performance.now();if(n26-(e.__vt26||0)>1000){e.__vt26=n26;e.__vis26=!!(bx&&(!bx.checkVisibility||bx.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})));}if(!e.__vis26)return;const v=Math.round(Math.min(100,superTime/(Rank36.grade()==='SS'?9:6)*100)/10)*10+'%';if(e.__w26!==v){e.__w26=v;e.style.width=v;}})()", 1),
]
def apply_html(h):
    for a, b, n in PAIRS:
        c = h.count(a)
        assert (c == n) if n else c >= 1, ('v26c_rep', a[:80], c)
        h = h.replace(a, b)
    print('v26c_rep:', len(PAIRS), 'cho')
    return h
if __name__ == '__main__':
    h = open(sys.argv[1], encoding='utf-8').read()
    h = apply_html(h)
    open(sys.argv[2] if len(sys.argv) > 2 else sys.argv[1], 'w', encoding='utf-8').write(h)
