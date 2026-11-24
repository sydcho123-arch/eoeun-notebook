exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1c_oc','중1 C반','2026-11-17','보어','O / C의 사용','1블록 3회차',[
 sc('① V3 ⇒ S + v + O',['V3 : @S + @v + @O ( @n   @n )','!@S ≠ @O  (다른 대상)']),
 sc('② S와 O의 뜻',['@S : v의 행동을 하는 대상','@O : v의 행동을 받는 대상','@S ──v──▶ @O']),
 sc('③ V2 ⇒ S + be v + C',['V2 : @S + be @v + @C ( @n / @a )','!@S = @C  (같은 대상)']),
 sc('④ C ( n ) / C ( a )',['@n : 이름 / 직업 / 수 관련 표현','@a : 감정 / 상태 / 상황']),
 sc('⑤ C ( n ) 예문',['S = C (같은 대상)'],ex=[E('Syd^S_S is^be_V a+teacher^n.','Syd는 선생님이다.  (Syd = a teacher)',size=38),E('Syd^S_S is^be_V a+boy^n.','Syd는 소년이다.  (Syd = a boy)',size=38)]),
 sc('⑥ C ( a ) 예문',['S = C (같은 대상)'],ex=[E('Syd^S_S is^be_V unhappy^a.','Syd는 불행하다.  (Syd = unhappy)',size=38),E('Syd^S_S is^be_V tired^a.','Syd는 피곤하다.  (Syd = tired)',size=38)]),
 Q('Syd is a boy. 에서 a boy는?','',['S','O','C'],2,'S = C (같은 대상) → 보어 C ( n )'),
 sc('핵심 정리',['V3 : S + v + O ⇒ S ≠ O','V2 : S + be v + C ⇒ S = C','C ( n ) : 이름 / 직업 / 수 관련 표현','C ( a ) : 감정 / 상태 / 상황'],hold=2)],18)
add('m1c_tovo','중1 C반','2026-11-17','to부정사','to + v (n) - O 자리','1블록 3회차',[
 sc('① O 자리 규칙',['@O 위치 ⇒ @S + @v + to + @v  @O ( @n )','!@S ≠ @O  (다른 대상)']),
 sc('② to + v만 가능한 v',['want, need, plan, decide, agree,','order, force, ask, hope, wish, promise …','!O 자리에 to + v만 써요']),
 sc('③ 예문 ①②',['v-ing는 안 돼요'],ex=[E('Syd^S_S needs^V_V to+make^O a+robot.','Syd는 로봇을 만들 필요가 있다.  (making ✗)',size=34),E('They^S_S agreed^V_V to+run^O so+fast.','그들은 아주 빠르게 달리기로 동의했다.  (running ✗)',size=32)]),
 sc('④ 예문 ③',['promise ⇒ to + v만 가능'],ex=E('The+people^S_S promised^V_V to+donate^O some+money.','사람들은 약간의 돈을 기부하기로 약속했다.',size=28)),
 sc('⑤ 둘 다 가능한 v',['like, love, hate, start, begin, continue','!to + v = v-ing  (뜻이 같음)'],ex=E('She^S_S loved^V_V to+write+/+writing^O a+letter.','그녀는 편지 쓰는 것을 아주 좋아했다.',size=30)),
 Q('They agreed ____ so fast.','(그들은 아주 빠르게 달리기로 동의했다.)',['running','to run','run'],1,'agree는 to + v만 가능한 v'),
 sc('핵심 정리',['@O 위치 : @S + @v + to + @v','to + v만: want · need · plan · decide · agree · promise …','둘 다: like · love · hate · start · begin · continue','!S ≠ O'],hold=2)],19)
