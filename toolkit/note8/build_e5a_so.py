exec(open('/home/claude/work/note8/gen2.py').read())
CCon=C("Con"); CSs=C("S"); CVv=C("v")
T=f'등위 {CCon} - so / 일반 {CCon} - because'
def con(w): return RBX(tg(w,"Con"))
def S(w): return tg(ms(w),"S")
def V(w): return tg(mv(w),"V")
cm=red("<span style='font-size:1.3em'>,</span>")
def dcl(inner,label,pb=34):
    return (f'<span style="position:relative;display:inline-block;border-bottom:3px solid #B03030;padding-bottom:{pb}px;margin-right:6px">{inner}'
            f'<span style="position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + 4px);white-space:nowrap;color:#B03030;font-weight:700;font-size:18px;font-family:\'Gaegu\',\'Noto Sans KR\',sans-serif">{label}</span></span>')
Z=lambda x:'<div style="zoom:.74">'+x+'</div>'
# page 1: 등위 Con - so
p=hd(f'등위 {CCon}')
p+=frm((f'{CSs} + {CVv} {cm} {CCon} + {CSs} + {CVv}',24))
p+=DIV
p+=hd(f'so &nbsp;⇒&nbsp; 결과 <span class="sg">( 그래서, 그러므로 )</span>')
p+=Z(exn(f'{S("Syd")} {V("hates")} an animal{cm} {con("so")} {S("he")} {V("doesn’t buy")} a dog.','Syd는 동물을 싫어해서, 그는 개를 사지 않는다.',46,8))
p+=Z(exn(f'{S("I")} {V("liked to play")} games{cm} {con("so")} {S("I")} {V("bought")} my own computer.','나는 게임하는 것을 좋아해서, 내 컴퓨터를 샀다.',46,8))
# page 2: 일반 Con - because
q=hd(f'일반 {CCon}')
q+=frm((f'{CSs} + {CVv} + {CCon} + {CSs} + {CVv}',24),('<span style="font-size:22px">=</span>',22),(f'{CCon} + {CSs} + {CVv} {cm} {CSs} + {CVv}',24))
q+=DIV
q+=hd(f'because &nbsp;⇒&nbsp; 이유 <span class="sg">( ~때문에 )</span>')
q+=Z(exn(f'{S("Syd")} {V("studied")} English hard {con("because")} {S("he")} {V("wanted to speak")} another language.','Syd는 다른 언어를 말하고 싶어서 영어를 열심히 공부했다.',46,8))
q+=Z(exn(f'{con("Because")} {S("I")} {V("hoped to win")} the contest{cm} {S("I")} {V("practiced")} for a long time.','나는 대회에서 이기기를 바랐기 때문에, 오랫동안 연습했다.',46,8))
q+=Z(exn(f'{con("Because")} {S("she")} {V("loved to travel")} to Jeju{cm} {S("she")} {V("worked")} very hard.','그녀는 제주도로 여행 가는 것을 좋아했기 때문에, 매우 열심히 일했다.',46,8))
OUT['e5a_so']=pg1(T,p)+pg1(T,q)+ARRJS
open('/home/claude/work/note8/e5a_so.html','w').write(head+'<body>'+OUT['e5a_so']+js)
