#!/usr/bin/env python3
# 12-31 선생님: 레벨 19 게이지는 100에서 고정 (크라운만 계속). 다른 자물쇠(Lv.9 등)는 전처럼 150까지.
# 쓰는 법: python3 patch.py <폴더>   (game.js · index.html ?v= 고침)
import sys,re,hashlib,os
d=sys.argv[1];f=d+'/game.js';s=open(f,encoding='utf-8',newline='').read()
if 'function gcap(l)' in s:print('이미 있음');sys.exit()
R=[("if(l.g>150&&n%10===0&&n<=90&&!(l.un||{})[n])l.g=150;return l}","if(l.g>gcap(l)&&n%10===0&&n<=90&&!(l.un||{})[n])l.g=gcap(l);return l}"),
("var GCAP=150;\n","var GCAP=150;\n/* 12-31 선생님: 레벨 19는 100에서 고정 — 문제를 더 풀어도 게이지는 그대로, 크라운만 오름 (다른 자물쇠는 150 그대로) */\nfunction gcap(l){return l.lv===19?100:150}\n"),
("if(lockedNext(l)&&l.g>GCAP){var lost=l.g>GCAP+.001,first=!l.capN;l.g=GCAP;","var cp=gcap(l);if(lockedNext(l)&&l.g>cp){var lost=l.g>cp+.001,first=!l.capN;l.g=cp;"),
("function capWin(l){var n=l.lv+1;if(!l.capW)","function capWin(l){var n=l.lv+1;if(l.lv===19){if(!l.capW19){l.capW19=1;X.sv();try{bigWin({icon:'<div style=\"font-size:84px;line-height:1\">💯</div>',title:'Lv.19 게이지가 가득 찼어요',sub:'게이지는 <b>100%</b>에서 멈춰요.<br>문제를 풀면 <b>크라운은 계속</b> 받을 수 있어요!'});return}catch(e){}}X.toast('💯 Lv.19 게이지는 100%에서 멈춰요. 크라운은 계속 받아요!',true);return}if(!l.capW)"),
(" 자물쇠가 잠겨 있어요. 아래 조건을 모두 달성하면 열쇠를 받아요.<br>📦 자물쇠가"," 자물쇠가 잠겨 있어요. '+(l.lv===19?'Lv.19 게이지는 <b>100%에서 멈춰요.</b> 문제를 풀면 크라운은 계속 받을 수 있어요.':'아래 조건을 모두 달성하면 열쇠를 받아요.<br>📦 자물쇠가"),
(" 자물쇠를 열면 다시 쌓여요.':'')+'</div>';"," 자물쇠를 열면 다시 쌓여요.':''))+'</div>';")]
for a,b in R:
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
open(f,'w',encoding='utf-8',newline='').write(s)
i=d+'/index.html';h=open(i,encoding='utf-8',newline='').read();v=hashlib.sha256(open(f,'rb').read()).hexdigest()[:10]
h,n=re.subn(r'game\.js\?v=\w+','game.js?v='+v,h);assert n==1;open(i,'w',encoding='utf-8',newline='').write(h);print('ok',d,v)
