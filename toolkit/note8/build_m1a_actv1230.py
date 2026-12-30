s0=open('/home/claude/work/note8/build_m1a_nmod1230.py').read(); exec(s0[:s0.index("P=54")])
# 2026-12-30 중1A 두 번째 판서 <행동을 기반으로 사용하는 ⓥ> (crashed the house → crashed into the house · A cooked food → The cooked food)
T=f'행동을 기반으로 사용하는 {V_}'; P=54
an=lambda a,n,red=1:ae(tg((ms if red else str)(wavy(a)),'a'),'',tg(ms(n) if red else n,'n'))
def FM(pp):
    up=f'<span style="display:inline-flex;align-items:center">{V_}ed</span>' if pp else VG
    return f'<div style="border-left:3px solid var(--ink-soft);margin:16px 0 20px 38px;padding:4px 0 6px 18px;font-size:25px;font-weight:500;white-space:nowrap;display:flex;align-items:flex-start;gap:10px">{tx("A / the")}{pl}{dn(up,RD("( 과거분사 )" if pp else "( 현재분사 )"))}{pl}{dn(n_,"( stuff / alive )")}</div><div style="border-left:3px solid var(--ink-soft);margin:-20px 0 20px 38px;padding:6px 0 4px 18px;font-size:25px;font-weight:500;white-space:nowrap;display:flex;align-items:center;gap:10px">{RD("⇒")} {"행동을 받음." if pp else "직접하는 행동."} &nbsp;<span style="display:inline-flex;align-items:center">( {n_}가 {"받음" if pp else "함"} ).</span></div>'
A_=ms
kind=f'<div style="margin:12px 0 0 38px;font-size:24px;font-weight:500;line-height:1.9"><div style="display:flex;align-items:center">{V_}의 종류 &nbsp;⇒</div><div style="padding-left:22px">cook, dance, fly, work, cry, move, stand,<br>bark, sleep, sink, roll, ring, burn, hide,<br>push, paint, fix …</div></div>'
p=kind+FM(0)
p+=X(f'{ms("A")} {an("working","man")} {V("helped")} {tg("me","O")}.','일하고 있는 남자가 나를 도왔다.',P)
p+=X(f'{ms("The")} {an("moving","car")} {V("crashed")} into the house.','움직이고 있는 그 차는 그 집을 들이받았다.',P)
p+=X(f'{ms("The")} {an("standing","woman")} {V("is","be V")} cute.','서 있는 그 여자는 귀엽다.',P)
q=X(f'{ms("A")} {an("sleeping","dog")} {V("was","be V")} stupid.','자고 있는 개는 어리석었다.',P)
q+=X(f'{ms("The")} {an("ringing","phone")} {V("is","be V")} black.','울리고 있는 그 전화기는 검은색이다.',P)
q+=X(f'{ms("A")} {an("rolling","stone")} {V("hit")} {tg("me","O")}.','굴러가고 있는 돌이 나를 쳤다.',P)
r=FM(1)
r+=X(f'{ms("The")} {an("broken","car")} {V("is","be V")} there.','고장 난 그 차는 거기에 있다.',P)
r+=X(f'{ms("The")} {an("cooked","food")} {V("is","be V")} served.','요리된 그 음식이 제공된다.',P)
r+=X(f'{S("Syd")} {V("knows")} the {an("moved","box",0)}.','Syd는 옮겨진 그 상자를 안다.',P)
t=X(f'{S("The man")} {V("has")} a {an("fixed","machine",0)}.','그 남자는 고쳐진 기계를 가지고 있다.',P)
t+=X(f'{S("She")} {V("made")} the {an("burned","bread",0)}.','그녀는 그 탄 빵을 만들었다.',P)
t+=X(f'{ms("The")} {an("loved","guy")} {V("has")} a girlfriend.','사랑받는 그 남자는 여자친구가 있다.',P)
open('/home/claude/work/note8/m1a_1230b.html','w').write(head+'<style>.sheet>*:first-child,.sheet>*:first-child *{white-space:nowrap}.ttlx{zoom:.86}</style><body>'+''.join(pg1(T,x).replace(title(T),'<div class="ttlx">'+title(T)+'</div>') for x in (p,q,r,t))+ARRJS+js)
