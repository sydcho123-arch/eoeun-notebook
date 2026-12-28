src=open('/home/claude/work/note8/build_e6a_mv1222.py').read(); exec(src[:src.index('# 1쪽 : 뜻')])
# 2026-12-28 중1C 판서 <m.v> ① Can 허가 / 능력 (판서에 있는 것만)
W='(원형)'
_fr=frow
def frow(*a,**k): return _fr(*a,**k).replace('min-height:1.1em"','min-height:1.1em;align-self:start"')
sS='<span style="display:inline-flex;font-size:.95em">'+C("S")+'</span>'
MB=lambda w: RBX(tg(w,"m.v"))
def ar(a,mid,b): return f'<span class="ar" data-d="f"><span class="pt">{a}</span> {mid}<span class="nw">{b}</span></span>'
def item(n,w,extra=''): return f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0 6px 0;font-weight:700;white-space:nowrap"><span style="font-size:27px">{C(n)} {w}</span>{extra}</div>'
def g(lab,rows): return f'<div class="eg" style="margin-bottom:30px !important">{"".join(rows)}<span class="gl" style="width:auto;border-radius:17px;padding:0 9px;right:-74px;color:#C0392B;white-space:nowrap">{lab}</span></div>'
xx=lambda en,nat: exn(en,nat,64,10)
p=frm((f'{wv_("m")}odal {wv_("v")}erb &nbsp;⇒&nbsp; 조동사',25))
p+=f'<div class="frm"><div class="fr" style="font-size:25px;padding-bottom:62px !important">⇒ &nbsp;{S_} + <span class="ar" data-d="f"><span class="pt">{MV(".95em")}</span> + <span class="nw">{V_}<span class="lab">‘수식’</span></span></span> {sg("(원형)")}</div></div>'
p+=frm(('⇒ &nbsp;화자의 말투를 조절하기 위해서.',24))
p+=DIV+item('1','Can')
CN=("can + not","(⇒ can't / cannot)")
p+=branch('허가',[frow('평서',[('You',sS),(P,''),('can',''),(P,''),(V_,W)]),frow('의문',[('Can',''),(P,''),('I',sS),(P,''),(V_,W),(P,''),('?','')]),frow('부정',[('You',''),(P,''),CN,(P,''),(V_,W)])])
p+=branch('능력',[frow('평서',[(S_,''),(P,''),('can',''),(P,''),(V_,W)]),frow('의문',[('Can',''),(P,''),(S_,''),(P,''),(V_,W),(P,''),('?','')]),frow('부정',[(S_,''),(P,''),CN,(P,''),(V_,W)])])
q=item('1','Can')
q+=g('허가',[xx(f'{S("You")} {ar(MB("can"),"",V("play"))} {O("the game")}.','너는 그 게임을 해도 된다.'),
 xx(f'{ar(MB("Can"),"&nbsp;"+S("I")+"&nbsp; ",V("take"))} {O("a key")}?','제가 열쇠를 가져가도 되나요?'),
 xx(f'{S("You")} {ar(MB("can&#39;t"),"",V("climb"))} {O("a tree")}.','너는 나무에 올라가면 안 된다.')])
r=item('1','Can')
r+=g('능력',[xx(f'{S("Syd")} {ar(MB("can"),"",V("eat"))} {O("this food")}.','Syd는 이 음식을 먹을 수 있다.'),
 xx(f'{ar(MB("Can"),S("she")+" ",V("fly"))} to the sky?','그녀는 하늘로 날아갈 수 있니?'),
 xx(f'{S("He")} {ar(MB("can&#39;t"),"",V("solve"))} {O("a quiz")}.','그는 퀴즈를 풀 수 없다.')])
r+=f'<div class="frm" style="margin-top:34px !important"><div class="fr" style="font-size:27px;color:#C0392B;font-weight:700;display:flex;align-items:center;gap:8px">★ {RCc("v")}는 원형</div></div>'
open('/home/claude/work/note8/m1c_1228.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r))+ARRJS+js)
