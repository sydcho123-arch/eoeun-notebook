src=open('/home/claude/work/note8/build_m1a_vinga1228.py').read() if __import__('os').path.exists('/home/claude/work/note8/build_m1a_vinga1228.py') else open('/home/claude/eoeun-notebook/toolkit/note8/build_m1a_vinga1228.py').read()
exec(src[:src.index('# ①')])
# 2026-12-29 초6A 판서 <used to + ⓥ> (판서에 있는 것만)
T=f'used to + {V_}'
row=lambda *x,g=6:f'<span style="display:inline-flex;align-items:flex-start;gap:{g}px;white-space:nowrap">{"".join(x)}</span>'
pl='<span style="line-height:1.35">+</span>'
MVR='<span class="circ mvc" style="color:#C0392B;border-color:#C0392B !important">m.v</span>'
be=f'<span style="display:inline-flex;align-items:center">be{V_}</span>'
Sx=lambda w:stk(S_,RD(f'( {w} )'))
toP=lambda :stk('to',RCc('p'))
ving=lambda :stk(VG,RD('(')+RCc('n')+RD(')'))
wsp=lambda w:tg(f'<span style="{NW}">{w}</span>','be V')
UV=lambda w:tg(f'<span style="color:var(--verb);text-decoration:underline;text-decoration-color:var(--verb);text-underline-offset:6px">{w}</span>','V')
BX=lambda w:RBX(tg(w,f'V-ing (n)'))
MVW=lambda w:tg(f'<span style="{NW}">{w}</span>','m.v')
def W2(w,t): return tg(f'<span style="{NW}">{w}</span>',t)
def brk(rows,gap=12): return f'<div style="border-left:3px solid var(--ink-soft);padding:4px 0 4px 16px;display:flex;flex-direction:column;gap:{gap}px">{"".join(f"<div>{r}</div>" for r in rows)}</div>'
def rbrk(w): return f'<div style="border-left:3px solid #C0392B;align-self:stretch;display:flex;align-items:center;padding-left:14px;margin-left:10px;font-size:21px;line-height:1.9">{w}</div>'
def group(rows): return f'<div style="border-left:3px solid var(--ink-soft);padding-left:16px;margin:10px 0 0 10px">{"".join(rows)}</div>'
def E_(en,nat): return XX(en,nat,'',30)
MEAN=lambda t:f'<div style="margin:12px 0 10px 56px;font-size:24px">{RD(t)}</div>'
circ=lambda n:f'<span style="font-size:27px;font-weight:700">{C(n)}</span>'
RB='<div style="border:3px solid #C0392B;border-left:none;width:9px;align-self:stretch;flex:none"></div>'
# ①
p=f'<div style="display:flex;align-items:flex-start;gap:16px;margin:22px 0 10px;font-size:24px;font-weight:500;white-space:nowrap">{circ("1")}'+row(Sx('stuff'),pl,under(row(be,pl,'<span>used</span>'),RD('수동태')),pl,under(row('<span>to</span>',pl,V_),RD('to + ')+RCc('v')),g=9)+'</div>'+MEAN("⇒ "+RCc("s")+" 는 "+RCc("v")+" 로 사용된다.")
p+=note([RD(f'- {RCc("s")} 는 행동을 받는 대상'),RD(f'- to + {RCc("v")} ( 원형 )')])
p+='<div style="height:14px"></div>'
p+=group([E_(f'{S("The phone")} {W2("is used","V")} to {UV("play")} game.','그 전화기는 게임을 하는 데 사용된다.'),E_(f'{S("His bat")} {W2("is used","V")} to {UV("hit")} Syd.','그의 방망이는 Syd를 치는 데 사용된다.'),E_(f'{S("This pen")} {W2("is used","V")} to {UV("write")} a letter.','이 펜은 편지를 쓰는 데 사용된다.')])
# ②
q=f'<div style="display:flex;align-items:center;gap:14px;margin:22px 0 10px;font-size:23px;font-weight:500;white-space:nowrap">{circ("2")}{Sx("alive")}'+brk([row(be,pl,'<span>used</span>',pl,toP(),pl,ving(),g=9),row('<span>get</span>',pl,'<span>used</span>',pl,toP(),pl,ving(),g=9),row(be,pl,'<span>accustomed</span>',pl,toP(),pl,ving(),g=9)],16)+RB+'</div>'+MEAN(f'⇒ {RCc("s")} 는 {RCc("v")}-ing 를 하는데 익숙하다.')
q+='<div style="height:8px"></div>'
q+=group([E_(f'{S("I")} {W2("am used to","V")} {BX("driving")} a big truck.','나는 큰 트럭을 운전하는 데 익숙하다.'),E_(f'{S("Syd")} {W2("gets used to","V")} {BX("traveling")} to Japan.','Syd는 일본으로 여행하는 데 익숙하다.'),E_(f'{S("They")} {W2("are accustomed to","V")} {BX("taking")} a test.','그들은 시험을 보는 데 익숙하다.')])
# ③
ca=f'<span style="display:inline-flex;align-items:center;gap:5px">{be} + {C("c")} ( {n_} / {a_} )</span>'
r=f'<div style="display:flex;align-items:center;gap:14px;margin:22px 0 10px;font-size:23px;font-weight:500;white-space:nowrap">{circ("3")}{Sx("alive")}<span>+</span>'+brk([f'<div style="display:flex;align-items:center;gap:14px">{under("used to",MVR)}{brk([V_,ca],14)}</div>',f'<div style="display:flex;align-items:flex-start;gap:8px">{under("would",MVR)}<span>+</span>{V_}<div>{RD("( action "+RCc("v")+" )")}<div style="margin:12px 0 0 -72px;color:#C0392B;font-weight:700">↳<span style="{NW}">love / like / think / believe</span>(X)</div></div></div>'],22)+RB+'</div>'+MEAN(f'⇒ 과거에 {RCc("s")} 가 {RCc("v")} / {RCc("c")} 이곤 했다.')
r+='<div style="height:8px"></div>'
two=f'<span style="display:inline-block;vertical-align:top;border-left:3px solid var(--ink-soft);padding-left:12px;margin-left:8px;line-height:1.7">a doctor ({n_})<br>sick ({a_})</span>'
r+=group([E_(f'{S("I")} {W2("used to","m.v")} {UV("play")} the guitar.','나는 기타를 연주하곤 했다.'),E_(f'{S("Syd")} {W2("used to","m.v")} {UV("be")} {two}','Syd는 (과거에) 의사이곤 했다. / 아프곤 했다.'),E_(f'{S("She")} {W2("would","m.v")} {UV("study")} science.','그녀는 과학을 공부하곤 했다.')])
open('/home/claude/work/note8/e6a_1229.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r))+ARRJS+js)
