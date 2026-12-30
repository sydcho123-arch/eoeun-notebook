exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-30 중1A <n을 수식할 때>
add('m1a_1230','중1 A반','2026-12-30','분사 · 동명사','n을 수식할 때','4블록 4회차',[
 sc('① A / the + @v -ing ( @a ) + @n + @v (s)',['@v -ing ( @a ) ⇒ 현재분사, @n 수식','!수일치는 @n 가 함','@n s ⇒ @v   /   @n ⇒ @v s'],ex=[E('The+cooking^a_S boy^n_S is^beV_V smart.','요리하고 있는 그 소년은 똑똑하다.',size=30)]),
 sc('① 예문',None,ex=[E('A+flying^a_S bird^n_S is^beV_V cute.','날고 있는 새는 귀엽다.',size=30),E('The+crying^a_S babies^n_S are^beV_V pretty.','울고 있는 그 아기들은 예쁘다.',size=30)]),
 Q('The crying babies ____ pretty.','(울고 있는 그 아기들은 예쁘다.)',['is','are','am'],1,'수일치는 @n ⇒ babies ( 복수 ) ⇒ are'),
 sc('② @v -ing + a / the + @n + @v s',['@v -ing ( @n ) ⇒ 동명사, @S 자리','!@v -ing ( @n ) 는 셀 수 없는 ⇒ @v s'],ex=[E('Meeting+Syd^n_S is^beV_V important.','Syd를 만나는 것은 중요하다.',size=30),E('Making+trouble^n_S is^beV_V not+good for+you.','사고를 치는 것은 너에게 좋지 않다.',size=27)]),
 Q('Helping the people ____ nice.','(그 사람들을 돕는 것은 좋다.)',['are','help','is'],2,'Helping ( @n ) 이 @S ⇒ 단수 ⇒ is'),
 sc('③ A / the + @v -ing ( @n ) + @n + @v (s)',['⇒ 명칭','The running shoes / A walking stick','The sleeping bag / The living room','A swimming pool / The parking lot']),
 sc('③ 예문',['!수일치는 뒤의 @n 가 함'],ex=[E('The+running^n_S shoes^n_S are^beV_V dirty.','그 운동화는 더럽다.',size=30),E('The+sleeping^n_S bag^n_S is^beV_V expensive.','그 침낭은 비싸다.',size=30)]),
 Q('The running shoes ____ dirty.','(그 운동화는 더럽다.)',['are','is','runs'],0,'shoes ( 복수 ) ⇒ are'),
 sc('핵심 정리',['① @v -ing ( @a ) + @n ⇒ 현재분사','② @v -ing ( @n ) 가 @S ⇒ 동명사, @v s','③ 명칭 : @v -ing ( @n ) + @n ⇒ 동명사','!①, ③ 수일치는 뒤의 @n'],hold=2)],4)
