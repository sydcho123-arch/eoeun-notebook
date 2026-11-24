exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m2_perc','중2','2026-11-19','지각동사','지각 @v','4블록 2회차',[
 sc('① 지각 / 관찰 @v 란?',['보고, 듣고, 느끼는 동사','!hear, see, watch, feel, observe, notice, smell','look at, listen to …']),
 sc('② 문장의 모양 (V5)',['@S + @v + @O (alive) + @C','!@C 자리 ⇒ v-ing','^to + v 는 쓰지 않아요 (✗)']),
 sc('③ 시제',['문장의 시제는 !과거 기준','예전에 관찰했던 사건을 말해요']),
 sc('④ 예문 1',['지각 @v + @O + v-ing'],ex=[E('I^S_S saw^V_V her+son^O eating^C pizza.','나는 그녀의 아들이 피자를 먹고 있는 것을 보았다.',size=34),E('She^S_S watched^V_V the+ground^O shaking.^C','그녀는 땅이 흔들리는 것을 지켜보았다.',size=34)]),
 Q('I saw her son ____ pizza.','(나는 그녀의 아들이 피자를 먹고 있는 것을 보았다.)',['to eat','eating','eats'],1,'지각 v + O + v-ing (to + v ✗)'),
 sc('⑤ 예문 2 (수동)',['@O 가 당하는 상황 ⇒ being + p.p.'],ex=E('Syd^S_S felt^V_V his+arm^O being+injured.^C','Syd는 그의 팔이 다치는 것을 느꼈다.',size=34)),
 sc('⑥ 예문 3',['@S + 지각 @v + @O + v-ing + 어구'],ex=E('The+girl^S_S observed^V_V her+friend^O sleeping^C on+the+bench.','그 소녀는 친구가 벤치에서 자고 있는 것을 관찰했다.',size=19)),
 Q('The girl observed her friend ____ on the bench.','(그 소녀는 친구가 벤치에서 자고 있는 것을 관찰했다.)',['to sleep','sleeps','sleeping'],2,'지각 v + O + v-ing'),
 sc('⑦ 이런 문장은 ✗',['She watched the ground to shake. ✗','!She watched the ground shaking. ✓','^지각 v 뒤 C 자리에 to + v 를 쓰지 않아요']),
 sc('핵심 정리',['지각 / 관찰 v : hear, see, watch, feel, observe, notice, smell, look at, listen to','@S + @v + @O + v-ing (@C)','!to + v ✗ / 시제는 과거 기준'],hold=2)],17)
