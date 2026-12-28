exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-28 중1A 두 번째 <v-ing (a)> 현재분사
add('m1a_1228b','중1 A반','2026-12-28','현재분사','v-ing (a) - 현재분사','4블록 3회차',[
 sc('@v -ing ( @a )',['현재분사 ⇒ @n 수식','① 진행형','② R.P @S 의 생략','③ 지각 @v','④ 분사구문의 생략']),
 sc('① 진행형',['@S + be @v + @v -ing + @O','be @v ⇒ 수일치, 시제 결정','지금 하는 행동 ( 현재진행형 )'],ex=[E('They^S_S are^beV driving^a a+car.','그들은 차를 운전하고 있다.',size=30)]),
 Q('I am ____ history.','(나는 역사를 공부하고 있다.)',['study','studies','studying'],2,'be @v + @v -ing ( a )'),
 sc('② R.P @S 의 생략',['@n + ( R.P @S + be @v ) + @v -ing','!R.P + be @v 는 동시 생략','@n 는 @v -ing 의 행동을 한다'],ex=[E('Syd^S_S has^V_V a+friend^O (who+is)^R.P+beV working^a at+LG.','Syd는 LG에서 일하고 있는 친구가 있다.',size=22)]),
 Q('The man ____ a tree is so kind.','(나무에 올라가고 있는 그 남자는 매우 친절하다.)',['is climbing','climbing','who climbing'],1,'who is 를 동시 생략 ⇒ climbing'),
 sc('③ 지각 @v',['@S + @v + @O ( alive ) + @v -ing','see, watch, hear, observe, notice …','main @v 를 과거를 기준으로 사용'],ex=[E('Syd^S_S saw^V_V Jane^O running^a to+school.','Syd는 Jane이 학교로 달려가고 있는 것을 보았다.',size=26)]),
 Q('I watched my friend ____ some boxes.','(나는 친구가 상자를 만들고 있는 것을 보았다.)',['making','to make','to making'],0,'지각 @v + @O + @v -ing'),
 sc('④ 분사구문의 생략',['@S = @S ( 같은 대상 )','@v = @v ( 같은 시제 )','Con 는 생략','!@S 가 @v 의 행동을 직접 한다 ⇒ @v -ing'],ex=[E('Liking^a an+animal, he^S_S bought^V_V a+dog.','동물을 좋아했기 때문에, 그는 개를 샀다.',size=26)]),
 sc('핵심 정리',['be @v + @v -ing ⇒ 진행형','R.P + be @v 는 동시 생략','지각 @v + @O + @v -ing','같은 @S , 같은 시제 ⇒ @v -ing'],hold=2)],2)
