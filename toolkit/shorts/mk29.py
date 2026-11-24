exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e5b_who','초5 B반','2026-11-19','의문사','의문사 사용법 · Who','3블록 7회차',[
 sc('① @n 을 포함하는 의문사',['Who / Whom / Which / What','!⇒ 뒤에 @n 이 하나 빠진다','^@S / @O 역할이 가능']),
 sc('② 예문 1',['Who ⇒ @S 역할','Whom ⇒ @O 역할'],ex=[E('Who^S_S helps^V_V her?^O','누가 그녀를 도와주니?',size=40),E('Whom^O does Syd^S_S love^V_V?','Syd는 누구를 사랑하니?',size=38)]),
 Q('(   ) helps her? (누가 그녀를 도와주니?)','',['Who','Where','When'],0,'S 역할(주어) → Who'),
 sc('③ 의문사 @ad',['Where / When 은 @ad 의 역할','!뒤에 @S @v @O 가 모두 있어요'],ex=[E('Where does Syd^S_S help^V_V her?^O','Syd는 어디에서 그녀를 도와주니?',size=34),E('When did he^S_S study^V_V English?^O','그는 언제 영어를 공부했니?',size=34)]),
 sc('④ 의문사 Who ① be @v',['Who + be @v + @S','!be v 가 S 에 수일치'],ex=[E('Who is^be_V Syd^S_S?','Syd는 누구니?',size=40),E('Who are^be_V you^S_S?','너는 누구니?',size=40),E('Who was^be_V she^S_S?','그녀는 누구였니?',size=40)]),
 sc('⑤ 의문사 Who ② 일반 @v',['Who + @v + @O','!Who 가 @S ⇒ @v 가 Who 에 수일치'],ex=[E('Who^S_S made^V_V this+table?^O','누가 이 탁자를 만들었니?',size=36),E('Who^S_S cared^V_V for+this+dog?','누가 이 개를 돌봤니?',size=34),E('Who^S_S saves^V_V the+money?^O','누가 그 돈을 모으니?',size=36)]),
 Q('Who ____ the money? (누가 그 돈을 모으니?)','',['save','saves','saving'],1,'Who 는 단수 취급 → saves'),
 sc('⑥ 의문사 Who ③ m.v',['Who + m.v + @v + @O','^should, can, must, have to, will …'],ex=[E('Who^S_S should^m.v be^V_V here?^ad','누가 여기에 있어야 하니?',size=36),E('Who^S_S can^m.v cook^V_V pizza?^O','누가 피자를 요리할 수 있니?',size=36),E('Who^S_S will^m.v open^V_V the+door?^O','누가 문을 열 거니?',size=36)]),
 sc('핵심 정리',['① be v ⇒ Who + be v + S','② 일반 v ⇒ Who + v + O','③ m.v ⇒ Who + m.v + v + O','!Who 의 뒤 v 는 Who 에 수일치'],hold=2)],13)
