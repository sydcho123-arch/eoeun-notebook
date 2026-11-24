exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e5b_q','초5 B반','2026-11-17','의문사','의문사 (서론)','3블록 6회차',[
 sc('① 의문형 문장이란?',['@S 와 @v 의 위치를 바꾸고','!? 를 추가하는 문장']),
 sc('② be @v 의문문',['Be @v + @S + @C + ?'],ex=[E('Are^V_V they^S_S hungry?','그들은 배고프니?',size=36)]),
 sc('③ 일반 @v 의문문',['Do / Does / Did + @S + @v + @O + ?'],ex=[E('Did Syd^S_S hate^V_V her?','Syd는 그녀를 미워했니?',size=34)]),
 sc('④ m.v 의문문',['m.v + @S + @v + @O + ?'],ex=[E('Can^V_V you^S_S read^V_V a+letter?','너는 편지를 읽을 수 있니?',size=34)]),
 Q('(   ) they hungry?','(그들은 배고프니?)',['Are','Do','Can'],0,'be V 의문문은 Be V + S + C'),
 sc('⑤ 의문사 ① @n 위치',['Who ⇒ 사람','Whom ⇒ 사람','Which ⇒ 사람 외','What ⇒ 사람 외','!@n 위치에 사용']),
 sc('⑥ 의문사 ② @ad 위치',['When ⇒ 시간','Where ⇒ 장소','Why ⇒ 이유','How ⇒ 상태 / 방법','!@ad 위치에 사용']),
 Q('"장소"를 묻는 의문사는?','',['When','Where','Why'],1,'Where ⇒ 장소 (ad)'),
 sc('핵심 정리',['의문형 문장 ⇒ @S 와 @v 의 위치를 바꾸고 ?','@n 위치: Who, Whom, Which, What','@ad 위치: When, Where, Why, How'],hold=2)],11)
