# 🎄 크리스마스 이벤트 (2026-12-25 하루) : python3 ev1225_xmas.py <src dir> <dst dir> [one = 고2A index.html 하나]
import sys,re,hashlib
src,dst=sys.argv[1:3]; ONE=len(sys.argv)>3
g=open(src+('/index.html' if ONE else '/game.js'),encoding='utf-8').read(); assert 'ev1225' not in g
def rep(a,b,n=1):
    global g
    assert g.count(a)==n,(a[:70],g.count(a)); g=g.replace(a,b)
if ONE:  # 고2A에는 12/17 이벤트가 없어서 받는 자리도 넣음
    rep("gain(ZT?500:100,'👑 UNBELIEVABLE 달성!'","window.__evNo=ZT;gain(ZT?(window.__evOn&&window.__evOn()?700:500):100,'👑 UNBELIEVABLE 달성!'")
    a="gain(add,'퀴즈 '+({1:'GOOD',2:'BETTER',3:'PERFECT'}[nw])"; rep(a,"window.__evNo=ZT;"+a)
assert g.count("window.__evOn()?700:500")==1 and g.count("window.__evNo=ZT;")==2
# UNBELIEVABLE 창 글자도 실제 받는 값으로
m=re.findall(r"lines=\['⭐ 별 '\+(\([^']*(?:'zg'[^']*)?\))\+'개를 얻었습니다!'\]",g); assert len(m)==1,m
rep("lines=['⭐ 별 '+"+m[0],"lines=['⭐ 별 '+(window.__evOn&&window.__evOn()?(zt==='zg'?340:zt?700:200):"+m[0]+")")
ev=r"""/* ===== 🎄 크리스마스 이벤트 (2026-12-25 하루만 · 12-24 20:11 선생님 지시 · 12-17 이벤트와 같은 방식) ===== ev1225
   - 출석체크 · 10일 연속 출석 보너스 · 필기장 보기 · 숏츠 보기 · 문제 풀기로 받는 별(Lv.10부터 크라운) 2배
   - 블록 종합테스트 GOOD·BETTER·PERFECT 2배(60·100·140), UNBELIEVABLE은 500 → 700 · 문법별 종합테스트는 모두 2배
   - 레벨 게이지·행동력은 그대로 · 2026-12-26 0시(한국 시간)가 되면 저절로 끝 */
(function(){var T0=Date.parse('2026-12-25T00:00:00+09:00'),T1=Date.parse('2026-12-26T00:00:00+09:00');
 function on(){var t=Date.now();return t>=T0&&t<T1}var o0=window.__evOn;window.__evOn=function(){return on()||!!(o0&&o0())};
 function nm(){try{var l=X.st().lv;return l&&l.lv>=10?'크라운':'별'}catch(e){return '별'}}
 var old=window.__ptMul;
 window.__ptMul=function(why){if(!on())return old?old(why):1;var no=window.__evNo;window.__evNo=0;window.__evIc='🎄';if(no)return /^퀴즈 /.test(why||'')?2:1;/* 12-24 20:27 선생님: 블록 종합테스트 등급도 2배, UNBELIEVABLE은 700 */return /^(📅 출석체크|🔥 10일 연속 출석 보너스|필기장 보기|숏츠 끝까지 보기|퀴즈 |👑 UNBELIEVABLE)/.test(why||'')?2:1};
 var st=document.createElement('style');st.textContent='.evchip.ev1225{background:linear-gradient(#d8404a,#a81e2c);color:#fff;border-color:#fff3d0}';document.head.appendChild(st);
 var chip=null;function hello(){try{var s=X.st();if(!s.ev1225){s.ev1225=1;X.sv();X.toast('🎄 메리 크리스마스! 오늘 밤 11시 59분까지 문제·출석·필기장·숏츠 '+nm()+' 2배',true)}}catch(e){console.error(e)}}
 function tick(){if(on()){if(!chip){chip=document.createElement('div');chip.className='evchip ev1225';document.body.appendChild(chip);setTimeout(hello,300)}chip.textContent='🎄 크리스마스 이벤트 · '+nm()+' ×2 · 오늘 밤 11:59까지';chip.style.display=document.querySelector('.vgscr.on,#vgb.on')?'none':''}else if(chip){chip.remove();chip=null}}
 setInterval(tick,5000);setTimeout(tick,2300)})();

"""
a="/* 마을에서 폰 뒤로가기 → 바로 칠판"; rep(a,ev+a)
if ONE: open(dst+'/index.html','w',encoding='utf-8').write(g); print('ok h2a'); sys.exit()
hv=hashlib.sha256(g.encode()).hexdigest()[:10]
h=open(src+'/index.html',encoding='utf-8').read(); m=re.findall(r'game\.js\?v=[0-9a-f]+',h); assert len(m)==1
open(dst+'/game.js','w',encoding='utf-8').write(g); open(dst+'/index.html','w',encoding='utf-8').write(h.replace(m[0],'game.js?v='+hv)); print('ok',hv)
