exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m2_pn2','중2','2026-11-19','대명사','@P.@n (some · any · no · every)','3블록 8회차',[
 sc('① @P.@n 만들기',['some / any / no / every','+ thing / body / one','!⇒ something, anyone, nothing, everybody …']),
 sc('② 뒤에서 수식',['@P.@n + @a + to + @v ( @a )','!@a 와 to + v 가 @P.@n 을 뒤에서 수식']),
 sc('③ 예문 1',['@P.@n ← @a ← to + v'],ex=[E('Syd^S_S brought^V_V something^P.n cold^a to+drink.^a','Syd는 마실 차가운 것을 가져왔다.',size=32),E("I^S_S don't+need^V_V anyone^P.n ugly^a to+play+with.^a",'나는 같이 놀 못생긴 사람이 필요하지 않다.',size=26)]),
 Q('Syd brought ____ to drink.','(Syd는 마실 차가운 것을 가져왔다.)',['cold something','something cold','something to cold'],1,'P.n + a + to + v 순서'),
 sc('④ 예문 2',['nothing / everything 도 같아요'],ex=[E('She^S_S made^V_V nothing^P.n hot^a to+throw.^a','그녀는 던질 뜨거운 것을 아무것도 만들지 않았다.',size=32),E('The+person^S_S saw^V_V everything^P.n dirty^a to+use.^a','그 사람은 쓰기에 더러운 모든 것을 보았다.',size=28)]),
 sc('⑤ P.n 의 규칙 ①',['he / she / it / they / we 같은 P.n 은','!@a 의 수식 불가','!a he ( ✗ )  /  cute he ( ✗ )']),
 sc('⑥ P.n 의 규칙 ② ③',['!R.P 의 수식 불가','!They whom ~ ( ✗ )  /  It which ~ ( ✗ )','!to + @v 의 수식 불가','!She to help ~ ( ✗ )  /  We to save ~ ( ✗ )']),
 Q('다음 중 알맞은 표현은?','',['a he','somebody kind','They whom ~'],1,'some + body 는 a 가 뒤에서 수식 / he 는 수식 불가'),
 sc('핵심 정리',['some / any / no / every + thing / body / one','@P.@n + @a + to + @v ( @a )','!he / she / it / they / we 는 a / R.P / to + v 의 수식 불가'],hold=2)],19)
