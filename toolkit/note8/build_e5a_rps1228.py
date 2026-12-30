src=open('/home/claude/work/note8/build_m1a_vinga1228.py').read() if __import__('os').path.exists('/home/claude/work/note8/build_m1a_vinga1228.py') else open('/home/claude/eoeun-notebook/toolkit/note8/build_m1a_vinga1228.py').read()
exec(src[:src.index('# ①')])
# 2026-12-28 초5A 공책(21·22쪽) — 12/23 <R.P ⓢ - 앞쪽>에 이어지는 주격 R.P, 선행 ⓝ이 뒤쪽. 예문 4개 그대로
T=f'R.P {C("S")} - 뒤쪽'
W=lambda w:wavy(w)
_ae=ae
ae=lambda *a:_ae(*a).replace('data-d="f"','data-d="b"')
LB=lambda w:RD(f'<span style="font-size:1.3em;font-weight:500;line-height:1">{w}</span>')
line=lambda x,mb=20:f'<div style="white-space:nowrap;font-size:25px;font-weight:500;line-height:1.5;margin:0 0 {mb}px">{x}</div>'
A='<span style="color:#8A6A2F;font-weight:700;margin-right:16px;font-size:1.15em">⇒</span>'
def EX(m,r,step,rp,fin,nat,fs=25,ml=0):
    h='<div style="margin:16px 0 0 38px">'
    h+=f'<div style="display:inline-block;border-left:3px solid var(--ink-soft);padding:4px 0 2px 18px;margin-bottom:18px">'+line(f'{m}<span style="display:inline-block;width:26px"></span>{RD("– main")}',16)+line(f'{LB("[")}{r}{LB("]")}<span style="display:inline-block;width:22px"></span>{RD("– R.P")}',6)+'</div>'
    h+=f'<div style="margin-left:{-ml}px"><div class="fit" style="white-space:nowrap;font-size:{fs}px;font-weight:500;line-height:1.5;margin:0 0 62px">'+(A+step[0]+LB('[')+f'<span style="position:relative;display:inline-block">{W(step[1])}<span style="position:absolute;left:-4px;top:40px;color:#C0392B;font-weight:700;white-space:nowrap">↳ {rp}</span></span> '+step[2]+LB(']')+'.')+'</div>'
    h+=f'<div style="white-space:nowrap;font-size:{fs}px;font-weight:500;line-height:1.5">{A}{fin}</div></div>'
    h+=f'<div style="margin:98px 0 0 {46-ml}px;white-space:nowrap;color:var(--ink-soft);font-weight:700;font-size:20px"><span style="color:#8A6A2F">⇒</span> {nat}</div></div>'
    return h
def fin(pre,n,rp,rest): return pre+' '+ae(tg(W(n),'선행 n'),LB('['),RBX(tg(rp,'R.P-S')),'수식')+' '+rest+LB(']')+'.'
HR='<div style="border-top:4px solid var(--ink-soft);margin:24px 0 4px 10px"></div>'
MVB=lambda w:RBX(tg(w,'m.v'))
e1=EX(f'{ms("Syd")} {mv("bought")} {W("a box")}.',f'{ms("A box")} {mv("was")} so dirty.',(f'{ms("Syd")} {mv("bought")} a box ','a box',f'{mv("was")} so dirty'),'which',fin(f'{S("Syd")} {V("bought")}','a box','which',f'{mv("was")} so dirty'),'Syd는 매우 더러웠던 상자를 샀다.')
e2=EX(f'{ms("The man")} {mv("hired")} {W("a worker")}.',f'{ms("A worker")} {mv("needed")} a lot of money.',(f'{ms("The man")} {mv("hired")} a worker ','a worker',f'{mv("needed")} a lot of money'),'who',fin(f'{S("The man")} {V("hired")}','a worker','who',f'{mv("needed")} a lot of money'),'그 남자는 많은 돈이 필요했던 일꾼을 고용했다.',21.5,30)
e3=EX(f'{ms("She")} {mv("found")} {W("a key")}.',f'{ms("A key")} {mv("could open")} the house.',(f'{ms("She")} {mv("found")} a key ','a key',f'{mv("could open")} the house'),'which',fin(f'{S("She")} {V("found")}','a key','which',f'{mv("could open")} the house'),'그녀는 그 집을 열 수 있었던 열쇠를 찾았다.',24.5,34)
e4=EX(f'{ms("Syd")} {mv("loved")} to teach {W("students")}.',f'{ms("Students")} {mv("studied")} English hard.',(f'{ms("Syd")} {mv("loved")} to teach students ','students',f'{mv("studied")} English hard'),'who',fin(f'{S("Syd")} {V("loved")} to teach','students','who',ae(V("studied"),'English&nbsp;',tg("hard","ad"))),'Syd는 영어를 열심히 공부한 학생들을 가르치는 것을 매우 좋아했다.',20.8,34)
open('/home/claude/work/note8/e5a_1228.html','w').write(head+'<body>'+pg1(T,e1+HR+e2)+pg1(T,e3+HR+e4)+ARRJS+js)
