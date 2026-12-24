# 12-24 체력 0인데 유령이 아닌 상태 고침 : python3 hpfix.py <src dir> <dst dir>  (game.js + index.html ?v=)
import sys,re,hashlib
src,dst=sys.argv[1:3]
ONE=len(sys.argv)>3  # 고2A: index.html 하나
g=open(src+('/index.html' if ONE else '/game.js'),encoding='utf-8').read(); assert 'hpfx1224' not in g
def rep(a,b,n):
    global g
    assert g.count(a)==n,(a[:60],g.count(a),n); g=g.replace(a,b)
# 1) 쓰러진 순간 바로 유령으로 저장 (GAME OVER 창이 떠 있을 때 앱이 꺼져도 「체력 0으로 살아 있는」 상태가 안 됨)
rep("wearWeapon();var q=QS();q.hp=0;X.sv();","wearWeapon();var q=QS();q.hp=0;q.ghost=1;q.last=null;window.__dT=Date.now();X.sv();/* hpfx1224 */",1)
rep("CH.sfx('gameover');var q=QS();q.hp=0;X.sv();","CH.sfx('gameover');var q=QS();q.hp=0;q.ghost=1;q.last=null;window.__dT=Date.now();X.sv();",2)
# 2) 그 사이 부활했으면 늦게 끝나는 창이 다시 유령·체력 0으로 되돌리지 않게
rep("q2.ghost=1;q2.hp=0;q2.last=null;","if(!(window.__rvT>window.__dT)){q2.ghost=1;q2.hp=0}q2.last=null;",3)
rep("var q=QS();q.ghost=0;X.sv();q.hp=CH.stats().hp;q.sg=100;","CTX='hero';window.__rvT=Date.now();var q=QS();q.ghost=0;X.sv();q.hp=CH.stats().hp;q.sg=100;",1)
# 3) 이미 체력 0으로 저장된 학생: 처음 한 번은 가득, 그 뒤(전투 중 한 명이 쓰러진 채 앱이 꺼짐)는 원래 규칙대로 1
a="window.__bst=function(){return BT};"
rep(a,a+"""/* 12-24 선생님: 유령이 아닌데 체력이 0으로 남아 있는 것 고침 */(function(){function fx(){try{var s=ST();if(!s||!s.ch||BT||DROWN)return;var q=s.vg;if(!q||q.ghost||q.bLive)return;var a=q.arch&&q.arch.joined?q.arch:null,h0=q.hp!=null&&q.hp<=0,a0=!!(a&&a.hp!=null&&a.hp<=0);if(h0||a0){var full=!q.hpfx1224;if(full){q.hp=null;if(a)a.hp=null}else{if(h0)q.hp=1;if(a0)a.hp=1}q.hpfx1224=1;X.sv();try{zhpBar()}catch(_){}X.toast(full?'❤️ 체력이 0으로 남아 있던 오류를 고쳤어요 · 체력을 가득 채웠어요':'💫 쓰러졌던 캐릭터가 체력 1로 다시 일어났어요. 물약이나 잠으로 회복하세요!',true)}else if(!q.hpfx1224){q.hpfx1224=1;X.sv()}}catch(e){}}setTimeout(function(){fx();setInterval(fx,4000)},3200)})();""",1)
if ONE: open(dst+'/index.html','w',encoding='utf-8').write(g); print('ok h2a'); sys.exit()
hv=hashlib.sha256(g.encode()).hexdigest()[:10]
h=open(src+'/index.html',encoding='utf-8').read(); m=re.findall(r'game\.js\?v=[0-9a-f]+',h); assert len(m)==1,m
open(dst+'/game.js','w',encoding='utf-8').write(g); open(dst+'/index.html','w',encoding='utf-8').write(h.replace(m[0],'game.js?v='+hv)); print('ok',hv)
