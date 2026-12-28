exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-28 중1B <F.ad> 빈도부사
add('m1b_1228','중1 B반','2026-12-28','빈도부사','F.ad - 빈도부사','5블록 3회차',[
 sc('F.ad ⇒ 빈도부사',['Frequency adverb ⇒ 빈도부사','@S 가 @v 의 행동을 주관적으로','얼마나 자주 하는지 말할 때 사용']),
 sc('Positive',['always - 항상','usually - 보통','often - 자주','frequently - 빈번히','sometimes - 가끔','occasionally - 아주 가끔']),
 sc('Negative ( + not 이 포함 )',['hardly / seldom / rarely / barely','⇒ 거의 @v 안 한다','never / not ever ⇒ 절대 안 함','!not 을 같이 사용 불가']),
 sc('① Be@v ⇒ @S + be@v + F.ad + C ( a )',ex=[E('Syd^S_S is^beV always^F.ad sick.','Syd는 항상 아프다.',size=34),E('I^S_S am^beV hardly^F.ad foolish.','나는 거의 어리석지 않다.',size=34),E('We^S_S are^beV sometimes^F.ad happy.','우리는 가끔 행복하다.',size=32)]),
 Q('Syd ____ sick.','(Syd는 항상 아프다.)',['always is','is always'],1,'@S + be@v + F.ad + C'),
 sc('② 일반@v ⇒ @S + F.ad + @v + O',['!@S 와 @v 수일치'],ex=[E('He^S_S seldom^F.ad studies^V_V math.','그는 수학을 거의 공부하지 않는다.',size=32),E('The+girl^S_S often^F.ad meets^V_V her friend.','그 소녀는 자주 그녀의 친구를 만난다.',size=28),E('My+friends^S_S never^F.ad learn^V_V science.','나의 친구들은 절대 과학을 배우지 않는다.',size=28)]),
 Q('He seldom ____ math.','(그는 수학을 거의 공부하지 않는다.)',['studies','study','studying'],0,'@S 와 @v 수일치 ⇒ He … studies'),
 sc('③ m.v ⇒ @S + m.v + F.ad + @v (원형)',ex=[E('I^S_S can^m.v occasionally^F.ad climb^V_V a tree.','나는 아주 가끔 나무에 올라갈 수 있다.',size=27),E('She^S_S should^m.v rarely^F.ad read^V_V comic books.','그녀는 만화책을 거의 읽지 않아야 한다.',size=25),E('Syd^S_S must^m.v always^F.ad teach^V_V students well.','Syd는 항상 학생들을 잘 가르쳐야 한다.',size=25)]),
 Q('She should rarely ____ comic books.','(그녀는 만화책을 거의 읽지 않아야 한다.)',['reads','to read','read'],2,'@S + m.v + F.ad + @v (원형)'),
 sc('핵심 정리',['be@v 뒤 · 일반@v 앞 · m.v 뒤','Negative ⇒ not 을 같이 사용 불가','일반@v ⇒ @S 와 수일치','!m.v 가 있으면 @v 는 원형'],hold=2)],8)
