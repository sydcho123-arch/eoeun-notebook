exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1a_dconr','중1 A반','2026-11-18','접속사','등위 (Con) 규칙','3블록 1회차',[
 sc('① 등위 Con 의 종류',['And · or · but · yet · so','!but = yet (반전)']),
 sc('② 앞에서부터 같은 단어 생략',['같은 단어는 생략해요'],ex=[E('Syd^S_S bought^V_V a+car^O and^Con he bought a+truck.^O','(he) (bought) 는 앞과 같은 단어',size=26),E('Syd^S_S bought^V_V a+car and^Con a+truck.','⇒ Syd는 차와 트럭을 샀다.',size=32)]),
 Q('Syd bought a car and (he) (bought) a truck. 생략할 수 있는 말은?','',['he bought','a truck','Syd bought a'],0,'앞에서부터 같은 단어 (he) (bought) 생략'),
 sc('③ 양쪽 문장의 시제는 동일',['과거 = 과거','!단, @S + @v 가 다 있으면 다를 수 있다'],ex=E('Syd^S_S made^V_V a+box and^Con took^V_V a+rest.','Syd는 상자를 만들고 휴식을 취했다. (과거 = 과거)',size=30)),
 sc('④ Con 뒤에 S + v 가 다 나오면',['@S + @v , Con + @S + @v','!콤마( , ) 사용'],ex=E('Syd^S_S found^V_V a+wallet, but^Con he^S_S didn’t+use^V_V the+money.','Syd는 지갑을 찾았지만, 그는 그 돈을 쓰지 않았다.',size=24)),
 Q('Syd found a wallet ___ but he didn’t use the money.','빈칸에 알맞은 것은?',['콤마 ( , )','마침표 ( . )','아무것도 안 씀'],0,'but 뒤에 S + v (he didn’t use) 가 다 있으니 콤마'),
 sc('⑤ 문장 규칙 1',['@S + @v + Con + @v','① S 수일치','② v 시제 일치']),
 sc('⑥ 문장 규칙 2',['@S + m.v + @v + Con + @v','!뒤의 v 도 m.v 를 받아서 원형']),
 sc('⑦ 문장 규칙 3',['@S + @v + @v-ing + Con + @v-ing','!둘 다 v-ing (같은 형태)']),
 sc('⑧ 문장 규칙 4',['@S + @v + to + @v + Con + (to) + @v','!뒤의 v 는 원형']),
 Q('S + m.v + v + Con + v 에서 뒤의 v 는?','',['원형','과거형','v-ing'],0,'m.v 를 받아서 원형 사용'),
 sc('핵심 정리',['등위 Con : and · or · but(=yet) · so','① 같은 단어 생략 · ② 시제 동일','③ Con 뒤 S + v ⇒ 콤마','m.v ⇒ 원형 · v-ing ⇒ v-ing · to v ⇒ 원형'],hold=2)],7)
