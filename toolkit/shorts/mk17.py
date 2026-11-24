exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e6b_c1','초6 B반','2026-11-16','보어','(C)','3블록 4회차',[
 sc('① V2 형식',['V2 : @S + @be + @C  ( @n / @a )','!S = C  (같은 대상)']),
 sc('② C 자리에 오는 것',['@n ⇒ 이름 / 직업 / 수 관련 표현','@a ⇒ 감정 / 상태 / 상황']),
 sc('③ C ( n )',None,ex=[E('Syd^S_S is^be_V a+tutor^n.','Syd는 과외 선생님이다.  (Syd = tutor)',size=40),E('I^S_S am^be_V Jane^n.','나는 Jane이다.  (I = Jane)',size=40)]),
 sc('④ C ( a )',None,ex=[E('Syd^S_S is^be_V bored^a.','Syd는 지루하다.  (Syd = bored)',size=40),E('They^S_S were^be_V unhappy^a.','그들은 불행했다.  (They = unhappy)',size=40)]),
 Q('Syd is bored. (bored = ?)','(bored는 문장에서 무엇일까요?)',['S','C','O'],1,'S = C → bored는 C ( a )'),
 sc('핵심 정리',['S + be v + C','C ( n ) = 이름 · 직업 · 수 관련 표현','C ( a ) = 감정 · 상태 · 상황','!S = C'],hold=2)],18)
add('e6b_c2','초6 B반','2026-11-16','to부정사','to+v (n)','3블록 4회차',[
 sc('① C 자리 to + v',['C 자리 ⇒ S + be v + to + v','S ( 추상 / 관념 n ) = C ( n )']),
 sc('② 추상 / 관념 n',['vision, dream, hobby, habit, idea, opinion, news, way, thing, plan, schedule …','!설명이 필요해요','!S = to + v']),
 sc('③ 예문 1',None,ex=[E('My+vision^S_S is^be_V to+travel+to+Japan.^n','나의 비전은 일본으로 여행을 가는 것이다.',size=32),E('Her+hobby^S_S is^be_V to+play+the+piano.^n','그녀의 취미는 피아노를 치는 것이다.',size=32)]),
 sc('④ 예문 2',None,ex=[E("Syd's+idea^S_S was^be_V to+study+English+very+hard.^n",'Syd의 생각은 영어를 매우 열심히 공부하는 것이었다.',size=27),E("Jack's+way^S_S was^be_V to+climb+a+big+tree.^n",'Jack의 방법은 큰 나무에 오르는 것이었다.',size=30)]),
 Q('Her hobby is ____ the piano.','(그녀의 취미는 피아노를 치는 것이다.)',['playing','to play','played'],1,'C 자리 → to + v'),
 sc('핵심 정리',['S + be v + to + v  ( C 자리 )','S = 추상 / 관념 n  (vision, hobby, idea …)','!S = to + v'],hold=2)],20)
