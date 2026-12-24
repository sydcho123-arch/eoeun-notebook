src=open('/home/claude/work/note8/build_e6a_mv1222.py').read(); exec(src[:src.index('# 1쪽 : 뜻')])
# 2026-12-24 초6A 판서 <m.v> ③ May ④ will ⑤ be going to (판서에 있는 것만)
W='(원형)'
_fr=frow
def frow(*a,**k): return _fr(*a,**k).replace('min-height:1.1em"','min-height:1.1em;align-self:start"')
def g(lab,rows): return f'<div class="eg" style="margin-bottom:22px !important">{"".join(rows)}<span class="gl" style="width:auto;border-radius:17px;padding:0 9px;right:-74px;color:#C0392B;white-space:nowrap">{lab}</span></div>'
def item(n,w,extra=''): return f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0 6px 0;font-weight:700;white-space:nowrap"><span style="font-size:27px">{C(n)} {w}</span>{extra}</div>'
note=lambda t:f'<span style="font-size:21px;font-weight:600;color:var(--ink-soft)">⇒ {t}</span>'
MB=lambda w: RBX(tg(w,"m.v")); BB=lambda w: RBX(tg(w,"be V"))
WS=lambda w: tg(f'<span class="msubj" style="text-decoration-line:underline;text-decoration-style:wavy;text-decoration-color:#C0392B">{w}</span>',"S")
xx=lambda en,nat: exn(en,nat,42,8)
rows=lambda s1,s2,s3,q=True:[frow('평서',[(s1,''),(P,''),('may',''),(P,''),(V_,W)])]+([frow('의문',[('May',''),(P,''),(s2,''),(P,''),(V_,W),(P,''),('?','')])] if q else [])+[frow('부정',[(s3,''),(P,''),('may',''),(P,''),('not',''),(P,''),(V_,W)])]
p=item('3','May')
p+=branch('허가',rows('You','I','You'))
p+=branch('<span style="position:relative">추측<span style="position:absolute;left:-6px;top:115%;font-size:.85em;color:var(--ink-soft)">‘아마도’</span></span>',rows(S_,'',S_,False))
q=item('3','May')
q+=g('허가',[xx(f'{WS("You")} {MB("may")} {V("open")} {O("the door")}.','너는 그 문을 열어도 된다.'),xx(f'{MB("May")}&nbsp; {WS("I")}&nbsp; {V("use")} {O("this card")}?','제가 이 카드를 사용해도 되나요?'),xx(f'{WS("You")} {MB("may")} not {V("enter")} {O("the house")}.','너는 그 집에 들어가면 안 된다.')])
r=item('3','May')
r+=g('추측',[xx(f'{S("He")} {MB("may")} {V("study")} {O("science")} hard.','그는 아마도 과학을 열심히 공부할 것이다.'),xx(f'{S("Jack")} {MB("may")} {V("set")} {O("the table")}.','Jack은 아마도 상을 차릴 것이다.'),xx(f'{S("Syd")} {MB("may")} not {V("teach")} {O("his daughter")}.','Syd는 아마도 그의 딸을 가르치지 않을 것이다.'),xx(f'{S("Her mom")} {MB("may")} not {V("cook")} {O("food")} well.','그녀의 엄마는 아마도 음식을 잘 요리하지 않을 것이다.')])
s=item('4','will',note('no plan &nbsp;( 즉흥적 ) &nbsp;( 의지 ↑ )'))
s+=branch('미래',[frow('평서',[(S_,''),(P,''),('will',''),(P,''),(V_,W)]),frow('의문',[('Will',''),(P,''),(S_,''),(P,''),(V_,W),(P,''),('?','')]),frow('부정',[(S_,''),(P,''),('will + not',RD("( ⇒ won't )")),(P,''),(V_,W)])])
s+=DIV
s+=xx(f'{S("Syd")} {MB("will")} {V("help")} {O("her friend")}.','Syd는 그녀의 친구를 도울 것이다.')
s+=xx(f'{MB("Will")} {S("you")} {V("attend")} {O("the class")}?','너는 그 수업에 참석할 거니?')
s+=xx(f'{S("He")} {MB("will not")} {V("touch")} {O("a cat")}. &nbsp;{RD("( ⇒ won&#39;t )")}','그는 고양이를 만지지 않을 것이다.')
B_=lambda t: f'<span style="display:inline-flex;align-items:center">{t}{V_}</span>'; be=B_('be'); Be=B_('Be')
ST=lambda *w:'<span style="display:inline-block;border-left:3px solid #C0392B;padding-left:7px;text-align:left;color:#C0392B;font-weight:700;line-height:1.35">'+'<br>'.join(w)+'</span>'
A3=ST('Am','Are','Is'); G=[('going',''),(P,''),('to',''),(P,''),(V_,W)]
t=item('5',f'<span style="display:inline-flex;align-items:center">Be{V_}&nbsp;going to + {V_}</span>',note('planned &nbsp;( 계획적 )'))
t+=branch('미래',[frow('평서',[(S_,''),(P,''),(be,A3),(P,'')]+G,58,6),frow('의문',[(Be,A3),(P,''),(S_,''),(P,'')]+G+[(P,''),('?','')],58,6),frow('부정',[(S_,''),(P,''),(be,''),(P,''),('not',''),(P,'')]+G,58,6)],6,100)
t+=f'<div style="display:flex;align-items:center;gap:14px;margin:4px 0 0 190px;font-size:21px">{A3}{RD("+ not &nbsp;⇒")}{ST("Am not","Aren&#39;t","Isn&#39;t")}</div>'
v=item('5',f'<span style="display:inline-flex;align-items:center">Be{V_}&nbsp;going to + {V_}</span>',note('planned &nbsp;( 계획적 )'))
v+=xx(f'{S("I")}&nbsp; {BB("am")} going to {V("fix")} {O("a truck")}.','나는 트럭을 고칠 것이다.')
v+=xx(f'{BB("Are")} {S("you")} going to {V("meet")} {O("her")}?','너는 그녀를 만날 거니?')
v+=xx(f'{S("She")} {BB("is not")} going to {V("sit")} here. &nbsp;{RD("( ⇒ isn&#39;t )")}','그녀는 여기에 앉지 않을 것이다.')
open('/home/claude/work/note8/e6a_1224.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r,s,t,v))+ARRJS+js)
