exec(open('/home/claude/work/note8/gen2.py').read())
CCon=C("Con"); CSs=C("S"); CVv=C("v"); CMv=C("m.v")
Td=f'<span style="font-size:.8em">기말고사 · 등위 {CCon}</span>'
def con(w): return RBX(tg(w,"Con"))
def S(w): return tg(ms(w),"S")
def V(w): return tg(mv(w),"V")
cm=red("<span style='font-size:1.3em'>,</span>")
def omit(t): return f'<span style="color:#B03030;font-weight:700;border:2px solid #B03030;border-radius:14px;padding:0 6px;margin:0 2px">{t}</span>'
Z=lambda x,z=.85:f'<div style="zoom:{z}">'+x+'</div>'
def rf(html,note,pb=70,fs=22):
    return f'<div class="frm"><div class="fr" style="font-size:{fs}px;padding-bottom:{pb}px !important">{html}</div><div class="fr" style="font-size:20px;margin:-6px 0 10px 0">{note}</div></div><div style="height:34px"></div>'
# page 1
a=hd(f'등위 {CCon} 종류')
a+=f'<div class="frm"><div class="fr" style="font-size:24px">And, or, but, so. &nbsp;{red("( 추가 · 선택 · 반전 · 결과 )")}</div></div>'
a+=DIV
a+=hd('① 같은 단어 앞에서부터 생략')
a+=Z(exn(f'{S("Syd")} {V("likes to eat")} pizza {con("and")} {omit("he")} {omit("likes")} {omit("to")} {omit("eat")} bread.','Syd는 피자를 먹는 것을 좋아하고 (그는) (좋아한다) (먹는 것을) 빵을.',46,8))
a+=hd('② 양쪽 문장의 시제는 동일')
a+=Z(exn(f'{S("Syd")} {V("wanted")} to drive a car {con("or")} {V("slept")} on the bed. &nbsp;{red("( sleep ✗ )")}','Syd는 차를 운전하고 싶었거나 침대에서 잤다. &nbsp;(과거 = 과거 · 시제 일치)',46,8))
a+=hd(f'③ {CCon} 의 뒤에 {CSs} + {CVv} 가 다 나오면 콤마 필수')
a+=Z(exn(f'{S("My father")} {V("bought")} a dog{cm} {con("but")} {S("I")} {V("hated")} it.','아버지는 개를 샀지만, 나는 그것을 싫어했다. &nbsp;(콤마 필수)',46,8))
# page 2
wv=lambda t,l:tg(f'<span class="wave">{t}</span>',l)
def rf(html,en,nat,fs=20):
    return f'<div class="frm"><div class="fr" style="font-size:{fs}px;padding-bottom:58px !important">{html}</div></div>'+Z(exn(en,nat,46,8))
b=hd(f'④ 같은 문법은 연결한다')
b+=rf(f'(1) 수일치 ⇒ {CSs} + <span class="ar" data-d="b"><span class="pt">{CVv}</span> + {CCon} + <span class="nw">{CVv}<span class="lab">수일치</span></span></span>',
      f'{S("Syd")} {V("draws")} a picture {con("and")} {V("drinks")} water.','Syd는 그림을 그리고 물을 마신다. (draws = drinks)')
b+=rf(f'(2) {CMv}(원형) ⇒ {CSs} + <span class="ar" data-d="b"><span class="pt">{CMv}</span> + {CVv} + {CCon} + <span class="nw">{CVv}<span class="lab">원형</span></span></span>',
      f'{S("Syd")} {tg(mv("should"),"m.v")} {V("open")} the door {con("and")} {V("clean")} the room.','Syd는 문을 열고 방을 청소해야 한다. (open = clean 원형)')
b+=rf(f'(3) {CVv}-ing(n) ⇒ {CSs} + {CVv} + <span class="ar" data-d="b"><span class="pt"><span style="border-bottom:3px solid #B03030">{CVv}-ing</span></span> + {CCon} + <span class="nw"><span style="border-bottom:3px solid #B03030">{CVv}-ing</span><span class="lab">같은 형태 (=)</span></span></span>',
      f'{S("Syd")} {V("enjoys")} {wv("raising a dog","O (n)")} {con("and")} {wv("writing a letter","O (n)")}.','Syd는 개를 키우는 것과 편지를 쓰는 것을 즐긴다.')
b+=rf(f'(4) to + {CVv} ⇒ {CSs} + {CVv} + <span class="ar" data-d="b"><span class="pt">to + {CVv}</span> + {CCon} + <span class="nw">(to) + {CVv}<span class="lab">원형</span></span></span>',
      f'{S("Syd")} {V("loves")} {wv("to study","O (n)")} {con("and")} {wv("play games","O (n)")}. &nbsp;{red("( plays ✗ )")}','Syd는 공부하는 것과 게임하는 것을 좋아한다.')
OUT['m1b_dcon']=pg1(Td,a)+pg1(Td,'<div style="zoom:.88">'+b+'</div>')+ARRJS
open('/home/claude/work/note8/m1b_dcon.html','w').write(head+'<body>'+OUT['m1b_dcon']+js)
