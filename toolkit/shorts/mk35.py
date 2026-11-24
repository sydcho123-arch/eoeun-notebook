exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e5a_so','초5 A반','2026-11-23','접속사','등위 (Con) - so / 일반 (Con) - because','4블록 2회차',[
 sc('① 등위 Con - so',['@S + @v , Con + @S + @v','so ⇒ 결과 ( 그래서, 그러므로 )','!Con 뒤에 S + v ⇒ 콤마 ( , )']),
 sc('② so 예문',['so ⇒ 결과'],ex=[E('Syd^S_S hates^V_V an+animal, so^Con he^S_S doesn’t+buy^V_V a+dog.','Syd는 동물을 싫어해서, 개를 사지 않는다.',size=26),E('I^S_S liked^V_V to+play+games, so^Con I^S_S bought^V_V my+own+computer.','나는 게임을 좋아해서, 내 컴퓨터를 샀다.',size=22)]),
 Q('I liked to play games, ____ I bought my own computer.','(나는 게임을 좋아해서, 내 컴퓨터를 샀다.)',['so','because','but'],0,'앞 문장이 원인, 뒤 문장이 결과 → so'),
 sc('③ 일반 Con - because',['@S + @v + Con + @S + @v','= Con + @S + @v , @S + @v','because ⇒ 이유 ( ~때문에 )']),
 sc('④ because 예문',['because ⇒ 이유'],ex=E('Syd^S_S studied^V_V English+hard because^Con he^S_S wanted^V_V to+speak+another+language.','Syd는 다른 언어를 말하고 싶었기 때문에 영어를 열심히 공부했다.',size=20)),
 sc('⑤ Con이 앞으로 가면 콤마',['Con + S + v , S + v','!앞 문장 끝에 콤마 ( , )'],ex=[E('Because^Con I^S_S hoped^V_V to+win+the+contest, I^S_S practiced^V_V for+a+long+time.','대회에서 이기기를 바랐기 때문에, 나는 오랫동안 연습했다.',size=20),E('Because^Con she^S_S loved^V_V to+travel+to+Jeju, she^S_S worked^V_V very+hard.','그녀는 제주 여행을 사랑했기 때문에, 매우 열심히 일했다.',size=20)]),
 Q('____ she loved to travel to Jeju, she worked very hard.','(제주 여행을 사랑했기 때문에, 매우 열심히 일했다.)',['So','Because','But'],1,'앞 문장이 이유 → Because'),
 sc('핵심 정리',['등위 Con : S + v , so + S + v  ( 결과 )','일반 Con : S + v + because + S + v  ( 이유 )','Because + S + v , S + v  ( 앞이면 콤마 )'],hold=2)],13)
