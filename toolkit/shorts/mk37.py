exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e6b_q1','초6 B반','2026-11-23','의문사','의문사의 종류','3블록 6회차',[
 sc('① 의문사 종류',['When ⇒ 언제','Where ⇒ 어디서','What ⇒ 무엇 / 무엇을','How ⇒ 어떻게 / 얼마나']),
 sc('② be v 가 있는 의문문',['의문사 + @be @v + S ?'],ex=[E('When is^be_V your+birthday?','네 생일은 언제니?',size=40),E('Where are^be_V you?','너는 어디에 있니?',size=40)]),
 Q('____ is your birthday?','(네 생일은 언제니?)',['When','What','How'],0,'생일이 "언제"인지 묻는 말 → When'),
 sc('③ 일반 v 가 있는 의문문',['의문사 + do / does / did + S + v ( 원형 ) ?'],ex=[E('What do you want?','너는 무엇을 원하니?',size=40),E('How does he go to school?','그는 학교에 어떻게 가니?',size=34)]),
 Q('Where ____ you live?','(너는 어디에 사니?)',['do','are','lives'],0,'일반 v 의문문 → do + S + v ( 원형 )'),
 sc('핵심 정리',['When 언제 · Where 어디서 · What 무엇 · How 어떻게','be v ⇒ 의문사 + be v + S ?','일반 v ⇒ 의문사 + do / does / did + S + v ( 원형 ) ?'],hold=2)],6)
add('e6b_q2','초6 B반','2026-11-23','to부정사','의문사 + to + v ⇒ n 용법','3블록 6회차',[
 sc('① 의문사 + to + v',['의문사 + to + v ⇒ @n 용법','S 자리 / O 자리 / C 자리에 사용']),
 sc('② When to + v : S 자리',['S 자리 ⇒ ~할지는','!뒤에 be v 가 와요'],ex=E('When+to+start^S_S is^be_V important^a.','언제 시작할지는 중요하다.',size=36)),
 Q('____ to start is important.','(언제 시작할지는 중요하다.)',['When','Why','Do'],0,'S 자리에 오는 "언제 ~할지" → When to + v'),
 sc('③ When to + v : O 자리',['O 자리 ⇒ ~할지를','know / want to know / ask / wonder 뒤'],ex=E('I^S_S know^V_V when+to+start.','나는 언제 시작할지를 안다.',size=36)),
 Q("'I want to know ____ to go.' 빈칸에 알맞은 것은?",'(나는 어디로 갈지를 알고 싶다.)',['where','go','does'],0,'O 자리 → 의문사 + to + v ( where to go )'),
 sc('핵심 정리',['의문사 + to + v ⇒ n 용법','S 자리 ⇒ ~할지는 (뒤에 be v)','O 자리 ⇒ ~할지를 (know · ask · wonder 뒤)'],hold=2)],9)
