import re,sys,hashlib,os,shutil
BLK='''/* ===== 12-28 22:16 선생님 (중1A 학생이 찾은 버그): 물·벼랑에 떨어지는 동안(GAME OVER 창이 뜨기 전) 나가면 안 죽던 것 고침 =====
   규칙: 쓰러짐은 「연출이 끝난 뒤」가 아니라 「쓰러지는 순간」에 먼저 저장한다 (dieMark). 새로 죽는 장면을 만들 때도 반드시 이렇게.
   · dieMark: 떨어지는 순간 유령·체력 0 저장 · dieOut: 연출 도중 뒤로가기/나가기로 화면을 닫아도 유령 마무리 · dieLoad: 앱을 껐다 켰을 때 */
var DPEND=null;
function dieMark(sp0,why){DPEND={sp:sp0};var q=QS();q.hp=0;q.ghost=1;q.last=null;q.dieW=why;window.__dT=Date.now();X.sv()}
function dieDone(){DPEND=null;try{delete QS().dieW}catch(e){}}
function dieOut(){var d=DPEND;if(!d)return;DPEND=null;setTimeout(function(){DROWN=0;FALL=0;FALLSPD=null;CH.spd=d.sp;var q=QS();delete q.dieW;if(!(window.__rvT>window.__dT)){q.ghost=1;q.hp=0}q.last=null;X.sv();try{clearDrops()}catch(e){}
  try{var k=0;for(var i=LY.length-1;i>=0;i--){if(/^vg/.test(LY[i].n)){if(LY[i].h)k++;LY.splice(i,1)}}if(k){LSKIP++;history.go(-k)}}catch(e){}
  try{CH.fount&&CH.fount(0)}catch(e){}try{CH.bgm&&CH.bgm('none')}catch(e){}hideAll();X.upd();setTimeout(function(){X.toast('👻 캐릭터가 유령이 되었어요… 칠판의 유령 캐릭터를 눌러 부활해요 (⭐200)')},400)},250)}
var _swDie=stopWorld;stopWorld=function(){var r=_swDie.apply(this,arguments);if(DPEND)dieOut();return r};
function dieLoad(){var q=QS();if(BT)return;var w=q.dieW,ch=0;if(w){delete q.dieW;ch=1;if(!q.ghost)w=''}
 if(q.nLive){delete q.nLive;ch=1;var a=q.arch&&q.arch.joined?q.arch:null;if(!q.ghost&&q.hp!=null&&q.hp<=0&&(!a||(a.hp!=null&&a.hp<=0))){q.ghost=1;q.hp=0;q.last=null;if(a)a.hp=1;w='전투에서 쓰러졌어요'}}
 if(!ch)return;X.sv();if(!w)return;try{X.upd()}catch(e){}setTimeout(function(){try{X.ask('👻 '+w,'쓰러지는 도중에 앱을 나갔어도 쓰러진 것으로 처리돼요. 캐릭터가 유령이 되었어요… 칠판의 유령 캐릭터를 눌러 부활해요.','확인','닫기',function(){})}catch(e){}},1200)}
setTimeout(function(){try{dieLoad()}catch(e){}},2500);
'''
def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
def game(s):
    s=one(s,"var DROWN=0;\n",BLK+"var DROWN=0;\n")
    s=one(s,"CH.spd=function(){return 0};CH.sfx('splash');","CH.spd=function(){return 0};dieMark(sp0,'강물에 휩쓸려 가고 말았어요');CH.sfx('splash');")
    s=one(s,"CH.spd=function(){return 0};CH.sfx('fall');","CH.spd=function(){return 0};dieMark(sp0,'깊은 벼랑 아래로 떨어지고 말았어요');CH.sfx('fall');")
    s=one(s,"function drownOver(sp0){","function drownOver(sp0){dieDone();")
    s=one(s,"function worldDeath(t,sub){if(DROWN)return;","function worldDeath(t,sub){if(DROWN)return;dieDone();")
    m=re.findall(r"if\(\(B\.units\|\|\[\]\)\.some\(function\(u\)\{return u\.boss\}\)&&(!window\.WAR_ON&&!opt\.faint(?:&&!window\.__tsT)?)\)\{(qbl\.bLive=\{t:Date\.now\(\),k:opt\.kind\|\|''\});X\.sv\(\)\}",s); assert len(m)==1,m
    c,x=m[0]; full="if((B.units||[]).some(function(u){return u.boss})&&"+c+"){"+x+";X.sv()}"
    s=one(s,full,"if("+c+"){if((B.units||[]).some(function(u){return u.boss}))"+x+";else qbl.nLive=Date.now();/* 12-28: 일반 전투에서 쓰러지는 순간 앱을 꺼도 쓰러진 것으로 */X.sv()}")
    s=one(s,"if(qcl.bLive){delete qcl.bLive;X.sv()}","if(qcl.bLive||qcl.nLive){delete qcl.bLive;delete qcl.nLive;X.sv()}")
    return s
GIFT='''/* 12-28 22:16 선생님: 중1 A반 정시윤 — 물에 빠질 때 나가면 안 죽는 버그를 찾아 줌 → 크라운 400개 (한 번만, 이름 불러와질 때까지 기다림) */
(function(){var n=0;function go(){n++;try{var X=window.__CHX,C=window.CH,st=X&&X.st&&X.st();var nm=st?String(st.nm||'').replace(/\\s/g,''):'';if(!st||!nm||!st.ch||!C||!C.gainFx){if(n<80)setTimeout(go,1500);return}if(nm!=='정시윤')return;var K='gift1228bug';if(localStorage.getItem(K)||st[K])return;
 st.pt=(st.pt||0)+400;st[K]=Date.now();X.sv();localStorage.setItem(K,String(Date.now()));try{X.upd()}catch(e){}
 setTimeout(function(){try{C.gainFx({head:'🎁 선생님 선물',icon:'<span style="font-size:90px">🔍</span>',title:'크라운 400개',sub:'버그를 찾아 줘서 고마워요! · 👑 크라운 400개를 받았어요'})}catch(e){}},600)}catch(e){if(n<80)setTimeout(go,1500)}}setTimeout(go,4000)})();
'''
def go(cl,src,dst):
    os.makedirs(dst,exist_ok=True); rd=lambda f:open(f'{src}/{f}',encoding='utf-8').read(); h=rd('index.html')
    def wr(f,t): open(f'{dst}/{f}','w',encoding='utf-8').write(t)
    def ver(h,f,t):
        m=re.findall(re.escape(f)+r'\?v=[0-9a-f]+',h); assert len(m)==1,(f,m); return h.replace(m[0],f+'?v='+hashlib.sha256(t.encode()).hexdigest()[:10])
    if cl=='h2a': wr('index.html',game(h)); return
    g=game(rd('game.js')); wr('game.js',g); h=ver(h,'game.js',g)
    if cl=='m1a':
        s=rd('sets.js'); k='/* 12-24 16:12 선생님: 중1 A반 정시윤'; s=one(s,k,GIFT+k); wr('sets.js',s); h=ver(h,'sets.js',s)
    wr('index.html',h)
if __name__=='__main__':
    for c in 'e5a e5b e6a e6b m1a m1b m1c m2 h2a'.split():
        src=f'/home/claude/d1228/src/{c}'; os.makedirs(src,exist_ok=True)
        for f in os.listdir(f'/home/claude/ap1228/out3/{c}'): shutil.copy(f'/home/claude/ap1228/out3/{c}/{f}',src)
        if c=='m1a':
            for f in ('index.html','sets.js','data.js'): shutil.copy('/home/claude/a1228/out/'+f,src)
        go(c,src,f'new/{c}')
    for c in 'e6a e6b m1a m1c m2'.split(): go(c,f'/home/claude/eoeun-{c}',f'git/{c}')
    print('ok')
