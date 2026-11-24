exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m2_other','중2','2026-11-17','대명사','같은 대상의 (P.n)','4블록 1회차',[
 sc('① Another ⇒ 단수',['Another + ⓝ / Another one / Another','!같은 대상 3개 이상 (가운데 것)','!뜻은 "또 다른 하나" ⇒ 단수 ⓝ'],ex=[E('Syd^S_S bought^V_V another+desk^n_W','Syd는 또 다른 책상 하나를 샀다.',size=34),E('Another^n_W hates^V_V me.','또 다른 한 명은 나를 싫어한다.',size=34)]),
 sc('② other ⇒ 복수',['other + ⓝs / other ones / others','!같은 대상은 2개 이상 (가운데 것들)','!뜻은 "다른 ~들" ⇒ 복수 ⓝs'],ex=[E('Other+people^n_W do+not+like^V_V here.','다른 사람들은 여기를 좋아하지 않는다.',size=32),E('They^S_S do+not+have^V_V any+other+questions^n_W','그들은 다른 질문이 하나도 없다.',size=26)]),
 sc('③ The other(s) ⇒ 단수 / 복수',['The other + ⓝ / ⓝs','The other + one / ones','The other / The others','!마지막 것(들) ⇒ 나머지'],ex=[E('Syd^S_S wants^V_V the+other+pizza^n_W','Syd는 나머지 피자를 원한다.',size=34),E('She^S_S sold^V_V the+other+ones^n_W','그녀는 나머지 것들을 팔았다.',size=34)]),
 Q('Syd bought ____ desk.','(Syd는 또 다른 책상 하나를 샀다.)',['another','other','the others'],0,'another + 단수 ⓝ'),
 sc('핵심 정리',['another ⇒ 단수 (또 다른 하나)','other ⇒ 복수 (다른 ~들)','the other(s) ⇒ 마지막 것(들)','!another + 단수 / other + 복수'],hold=2)],12)
