exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-28 중1A <v-ing (n)> 동명사
add('m1a_1228','중1 A반','2026-12-28','동명사','v-ing (n) - 동명사','4블록 3회차',[
 sc('@v -ing ( @n )',['동명사 ⇒ 이름','① @S 위치','② @O 위치','③ @C 위치','④ @P + @v -ing 위치']),
 sc('① @S 위치',['@v -ing + @n + be @v + @C ( a )','!be @v 는 단수','@v -ing ( 행동 ) 은 셀 수 X'],ex=[E('Finding+Syd^S_S is^beV hard.^a','Syd를 찾는 것은 어렵다.',size=30)]),
 Q('Finding Syd ____ hard.','(Syd를 찾는 것은 어렵다.)',['are','is','am'],1,'@v -ing 가 @S ⇒ be @v 는 단수'),
 sc('② @O 위치',['@S + @v + @v -ing','enjoy, finish, mind, avoid, deny','postpone, put off, give up','keep, quit, suggest, stop …'],ex=[E('Syd^S_S finished^V_V eating^v-ing hotdogs.','Syd는 핫도그 먹는 것을 끝냈다.',size=28)]),
 Q('Syd finished ____ hotdogs.','(Syd는 핫도그 먹는 것을 끝냈다.)',['eating','to eat','eat'],0,'finish + @v -ing ( O 자리 )'),
 sc('③ @C 위치',['@S ( 추상 / 관념 ) + be @v + @v -ing','!@S = @C','vision, dream, schedule, hobby, fact','habit, plan, opinion, news, way, idea …'],ex=[E('My+hobby^S_S is^beV playing^v-ing games.','나의 취미는 게임을 하는 것이다.',size=28)]),
 Q('My hobby is ____ games.','(나의 취미는 게임을 하는 것이다.)',['play','plays','playing'],2,'@S = @C ⇒ @v -ing ( C 자리 )'),
 sc('④ @P + @v -ing ( @n )',['by / on / in / of + @v -ing','look forward + to ( @P ) + @v -ing','!여기서 to 는 @P 예요']),
 sc('핵심 정리',['@S 자리 ⇒ be @v 단수','@O 자리 ⇒ enjoy, finish … + @v -ing','@C 자리 ⇒ @S ( 추상 / 관념 ) = @C','@P + @v -ing ( look forward to 도 )'],hold=2)],4)
