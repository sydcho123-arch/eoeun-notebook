exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-31 초6A <의무의 m.v - must>
add('e6a_1231','초6 A반','2026-12-31','조동사(m.v)','의무의 m.v - must','4블록 8회차',[
 sc('의무의 m.v - must',['① must','- be @v + C ⇒ 확신','- 일반 @v ⇒ 의무','!같은 must 인데 뜻이 달라요']),
 sc('must + be @v + C ⇒ 확신',['@S + must + be @v + C ( @n / @a )','!~임에 틀림없다'],ex=[E('He^S_S must^m.v be^V a+student.^n','그는 학생임에 틀림없다.',size=32),E('Syd^S_S must^m.v be^V stupid.^a','Syd는 어리석음에 틀림없다.',size=32)]),
 Q('Syd must ____ a teacher.','(Syd는 선생님임에 틀림없다.)',['is','be','being'],1,'must + be @v + C'),
 sc('be @v + C 부정 ⇒ 의무',['@S + must + not + be @v + C ( @a )','!~하면 안 된다'],ex=[E('Syd^S_S must^m.v not+be^V rude.^a','Syd는 무례하면 안 된다.',size=32)]),
 Q('She must ____ dirty.','(그녀는 더러우면 안 된다.)',['not is','be','not be'],2,'must + not + be @v + C ( @a )'),
 sc('must + 일반 @v ⇒ 의무',['@S + must + @v ( 원형 )','!~해야 한다'],ex=[E('Syd^S_S must^m.v raise^V a+dog.','Syd는 개를 키워야 한다.',size=32),E('I^S_S must^m.v keep^V the+rule.','나는 그 규칙을 지켜야 한다.',size=32)]),
 sc('일반 @v 의문',['must + @S + @v ( 원형 ) + ?'],ex=[E('Must^m.v he^S_S break^V a+car?','그는 차를 부숴야 하니?',size=32),E('Must^m.v Jane^S_S study^V English?','Jane은 영어를 공부해야 하니?',size=32)]),
 Q('Must Jane ____ English?','(Jane은 영어를 공부해야 하니?)',['studies','study','studying'],1,'must + @S + @v ( 원형 ) + ?'),
 sc('일반 @v 부정',['@S + must + not + @v ( 원형 )','!~하면 안 된다'],ex=[E('The+man^S_S must^m.v not touch^V a+tiger.','그 남자는 호랑이를 만지면 안 된다.',size=28)]),
 Q('They ____ push a button.','(그들은 버튼을 누르면 안 된다.)',['not must','must not','must'],1,'must + not + @v ( 원형 )'),
 sc('핵심 정리',['must + be @v + C ⇒ 확신','must + not + be @v + C ⇒ 의무','must + 일반 @v ⇒ 의무','!must 뒤의 @v 는 원형'],hold=2)],9)
