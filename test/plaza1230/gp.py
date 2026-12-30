import sys,re,hashlib
# 사용: gp.py <폴더>  (game.js · index.html)
d=sys.argv[1]
A="window.__vgW=function(){return WORLD};"
B='''/* 12-30 17:33 선생님: 병사 얘기(석상 소문)를 들은 뒤에는 축제 광장으로 다시 못 감 — 무조건 조사가 먼저 · 광장에 있던 채로 앱을 다시 열면 마을에서 이어짐 */
(function(){function lock(){var q=QS();return !!(q.stRumor&&!q.uIn&&!q.u5done&&!q.ruin)}window.__pzNo=lock;
 function isPz(z){return !!z&&(z==='pz'||/^pz/.test(z)||!!(ZONES[z]&&ZONES[z].plaza))}
 function deny(){var q=QS(),n=Date.now();if(document.querySelector('.vgdlg.on')||n-(deny.t||0)<1200)return;deny.t=n;try{CH.sfx('deny')}catch(e){}var an=esc(archName());
  dlg([{n:an,t:q.danHome?'잠깐, 축제는 나중이다. 낭떠러지 석상 조사가 무조건 먼저야!':'잠깐, 축제는 나중이다. 단비부터 집에 데려다주고, 석상 조사가 무조건 먼저야!'},{n:'',t:q.danHome?'(숲 1-4 동굴 뒤편 낭떠러지로 가자)':'(단비네 집 앞에서 단비를 데려다주자)'}])}
 var go=CH.fest.go;CH.fest.go=function(){if(lock()){if(WORLD&&WORLD.map==='v'&&document.querySelector('#vgv.on'))deny();else openVillage(false,[8.2,-36.5]);return}return go.apply(this,arguments)};
 var of=openForest;openForest=function(sp,zone){if(lock()&&isPz(zone||FZ)){if(!(WORLD&&WORLD.map==='v'&&document.querySelector('#vgv.on'))){openVillage(true,[8.2,-36.5]);return}deny();return}return of.apply(this,arguments)}})();
'''
p=d+'/game.js';s=open(p).read()
if '__pzNo' in s: sys.exit('이미 있음 '+d)
assert s.count(A)==1,s.count(A);s=s.replace(A,B+A);open(p,'w').write(s)
h=hashlib.sha256(s.encode()).hexdigest()[:10];q=d+'/index.html';i=open(q).read();i,n=re.subn(r'game\.js\?v=[0-9a-f]{10}','game.js?v='+h,i);assert n>=1,n;open(q,'w').write(i);print('넣음',d,h,n)
