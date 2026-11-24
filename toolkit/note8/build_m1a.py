exec(open('/home/claude/work/note8/gen2.py').read())
CCon=C("Con"); PF='기말고사 · '
def S(w): return tg(ms(w),"S")
def V(w,t="V"): return tg(mv(w),t)
def CN(w): return tg(f'<span style="border:2.5px solid #C0392B;border-radius:6px;padding:0 6px;display:inline-block">{w}</span>',"Con")
def ex(en,nat,z=1): return exn(en,nat,50,6) if z==1 else '<div style="zoom:%s">'%z+exn(en,nat,50,6)+'</div>'
TT=f'7과 본문 - {CCon}의 종류'
p=frm((f'{CCon} + {CSs} + {CVv} &nbsp;,&nbsp; {CSs} + {CVv}',22),(red(f'{CCon} 문장 &nbsp;+&nbsp; Main 문장 ( 형식 )'),19),(f'⇒ {CSs} + {CVv} + {CCon} + {CSs} + {CVv} .',22))
p+=DIV
p+=hd(f'① when &nbsp;⇒&nbsp; 시간 {CCon} &nbsp;<span class="sg">( 과거시제 )</span>')
p+=frm((f'when + {CSs} + {CVv}ed ( 과거 ) &nbsp;,&nbsp; {CSs} + {CVv}ed ( 과거 ) .',21))
p+=ex(f'{CN("When")} {S("Syd")} {V("got","V 과거")} up early, {S("his mom")} {V("cooked","V 과거")} food.','Syd가 일찍 일어났을 때, 그의 엄마는 음식을 요리했다.')
p+=ex(f'{CN("When")} {S("I")} {V("read","V 과거")} books, {S("she")} {V("cleaned","V 과거")} the car.','내가 책을 읽었을 때, 그녀는 차를 청소했다.')
p+=ex(f'{S("They")} {V("met","V 과거")} her {CN("when")} {S("I")} {V("slept","V 과거")} on the bed.','내가 침대에서 잤을 때 그들은 그녀를 만났다.')
q=hd(f'② while &nbsp;⇒&nbsp; 행동 ( 기간 ) &nbsp;<span class="sg">( 과거시제 / 과거진행시제 )</span>')
q+=frm((f'while + {CSs} + [ {CVv}ed ( 과거 ) / be{CVv} + {CVv}-ing ( 과거진행 ) ] &nbsp;,',19),(f'{CSs} + [ {CVv}ed ( 과거 ) / be{CVv} + {CVv}-ing ( 과거진행 ) ] .',19))
q+=ex(f'{CN("While")} {S("Syd")} {V("was drinking","V 과거진행")} tea, {S("his son")} {V("played","V 과거")} games.','Syd가 차를 마시고 있는 동안, 그의 아들은 게임을 했다.')
q+=ex(f'{CN("While")} {S("a man")} {V("was washing","V 과거진행")} the dishes, {S("she")} {V("was writing","V 과거진행")} a letter.','한 남자가 설거지를 하고 있는 동안, 그녀는 편지를 쓰고 있었다.',0.88)
q+=ex(f'{S("I")} {V("was studying","V 과거진행")} history {CN("while")} {S("my father")} {V("was watching","V 과거진행")} TV.','내 아버지가 TV를 보고 계신 동안, 나는 역사를 공부하고 있었다.',0.88)
q+=DIV
q+=frm((f'★ During + {CNn} , {CSs} + {CVv} . &nbsp;{red("( while ≠ during )")}',21),(f'{C("P")} &nbsp;( 상황의 시간 ) &nbsp;{red("→ while 변경 불가")} &nbsp;&nbsp;{CCon} {red("≠")} {C("P")}',19))
q+=ex(f'{tg("During","P")} the vacation, {S("Syd")} {V("traveled","V 과거")} to Japan.',f'휴가 동안, Syd는 일본으로 여행했다. &nbsp;{red("P → while 변경 불가")}')
q+=ex(f'{tg("During","P")} the party, {S("she")} {V("was driving","V 과거진행")} a car.',f'파티 동안, 그녀는 차를 운전하고 있었다. &nbsp;{red("P → while 변경 불가")}')
OUT['m1a_con']=''.join(pg1(PF+TT,x) for x in (p,'<div style="zoom:.86">'+q+'</div>')).replace('font-size:38px','font-size:29px')+ARRJS
open('/home/claude/work/note8/m1a_con.html','w').write(head+'<body>'+OUT['m1a_con']+js)
