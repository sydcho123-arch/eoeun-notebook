src=open('/home/claude/work/note8/build_e6a_mv1222.py').read(); exec(src[:src.index('# 1쪽 : 뜻')])
# 2026-12-28 초6B 판서 <to+ⓥ(ⓐ)> ③ 추상/관념 ⓝ (판서에 있는 것만)
n_=C("n"); a_=C("a"); rn=RCc("n")
NW='text-decoration-line:underline;text-decoration-style:wavy;text-decoration-color:#C0392B;text-decoration-thickness:2px;text-underline-offset:7px'
N=lambda w: tg(f'<span style="{NW}">{w}</span>','n')
TV=lambda w: tg(f'<span style="border-bottom:2.5px solid #C0392B;padding-bottom:1px">{w}</span>','a')
BX=lambda w: RBX(tg(w,"n"))
def back(a,b,lab='수식'): return f'<span class="ar" data-d="b"><span class="pt">{a}</span> <span class="nw">{b}<span class="lab">{lab}</span></span></span>'
xx=lambda en,nat: exn(en,nat,72,10)
T=f'to + {V_} ({a_})'
item=lambda n,w: f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0 6px 0;font-weight:700;white-space:nowrap"><span style="font-size:25px;display:inline-flex;align-items:center;gap:8px">{C(n)} {w}</span></div>'
p=item('3',f'추상/관념 {n_} &nbsp;⇒&nbsp; {n_}에 대한 설명이 필요.')
st=lambda up,dn: f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1.35"><span>{up}</span><span style="font-size:.86em">{dn}</span></span>'
curve='<svg width="86" height="62" style="position:absolute;right:50%;top:calc(100% + 34px);overflow:visible"><path d="M-6 6 C4 52 74 58 85 -28" fill="none" stroke="#C0392B" stroke-width="2.3" stroke-linecap="round"/><path d="M75 -18 L85 -28 L92 -16" fill="none" stroke="#C0392B" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
star=f'<span style="position:relative;display:inline-block;vertical-align:top;line-height:1.35">{n_}<span style="position:absolute;left:50%;top:-1.25em;transform:translateX(-50%);color:#C0392B;font-size:.95em">★</span>{curve}</span>'
p+=f'<div class="frm" style="margin-top:34px !important"><div class="fr" style="font-size:24px;white-space:nowrap;padding-top:14px !important;padding-bottom:78px !important">{S_} + {V_} + <span class="ar" data-d="b" style="vertical-align:top"><span class="pt" style="display:inline-block;vertical-align:top">{st(C("O"),"("+n_+")")}</span> + <span class="nw" style="display:inline-block;vertical-align:top">{st("to + "+V_,"("+a_+")")}<span class="lab">수식</span></span></span> + {star} {sg("(설명)")}</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20.5px;line-height:2">{RD(RCc("O")+" → 추상/관념 "+rn)} &nbsp;⇒&nbsp; vision, dream, time, way, hope,<br>wish, decision, plan, idea, opinion, habit, hobby …</div></div>'
q=f'<div class="eg" style="margin-right:0px !important;margin-bottom:26px !important">'+''.join([
 xx(f'{S("Syd")} {V("found")} {back(N("a dream"),TV("to invent"))} {BX("a new phone")}.','Syd는 새 전화기를 발명할 꿈을 찾았다.'),
 xx(f'{S("I")}&nbsp; {V("want")} {back(N("a way"),TV("to solve"))} {BX("a problem")}.','나는 문제를 해결할 방법을 원한다.'),
 xx(f'<span style="font-size:.83em">{S("The man")} {V("doesn&#39;t know")} {back(N("an opinion"),TV("to meet"))} {BX("a president")}.</span>','그 남자는 대통령을 만날 의견을 알지 못한다.'),
 xx(f'{S("They")} {V("need")} {back(N("a habit"),TV("to play"))} {BX("games")}.','그들은 게임을 할 습관이 필요하다.'),
 xx(f'{S("Two boys")} {V("have")} {back(N("time"),TV("to study"))} {BX("history")}.','두 소년은 역사를 공부할 시간이 있다.')])+'</div>'
open('/home/claude/work/note8/e6b_1228.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q))+ARRJS+js)
