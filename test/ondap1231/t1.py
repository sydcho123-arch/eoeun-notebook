import sys,json
sys.path.insert(0,'/home/claude/hp')
from lib import *
c=sys.argv[1];port=int(sys.argv[2])
E2=lambda g,s:g.evaluate("s=>{const r=__ev2(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}",s)
def OFF(g): g.evaluate("()=>{const e=document.getElementById('chA');e&&(e.className='');document.querySelectorAll('#qzResumeW').forEach(x=>x.remove());if(!document.getElementById('tst')){const t=document.createElement('style');t.id='tst';t.textContent='.v10,.chbig{display:none!important}';document.head.appendChild(t)}}")
def load(g,w=3500): g.goto(g.U);g.wait_for_timeout(w);OFF(g)
def play(g,right,stop=None):
    """right = 맞힐 개수. 화면의 실제 버튼/입력칸을 눌러 풂"""
    n=E2(g,"items.length");
    for i in range(n):
        if stop is not None and i==stop:return
        it=E2(g,"cur.items[items[idx]]");good=i<right
        if it.get('w'):
            g.fill('#qzbody .qwta',it['ans'][0] if good else 'zzz');g.evaluate("()=>document.querySelector('#qzbody .qsub').click()");g.wait_for_timeout(220)
        elif it.get('m'):
            bs=[it['o'][k] for k in it['m']] if good else [o for k,o in enumerate(it['o']) if k not in it['m']]+[it['o'][it['m'][0]]]
            for t in bs[:len(it['m'])]: g.evaluate("t=>[...document.querySelectorAll('#qzbody .qo button')].find(b=>b.textContent===t).click()",t)
            g.evaluate("()=>document.querySelector('#qzbody .qsub').click()")
        else:
            t=it['o'][it['a']] if good else it['o'][(it['a']+1)%len(it['o'])]
            r=g.evaluate("t=>{const n=x=>x.replace(/^[①②③④⑤]?\\s*/,'').trim();const L=[...document.querySelectorAll('#qzbody .qo button')],b=L.find(b=>b.textContent===t)||L.find(b=>n(b.textContent)===n(t));if(b)b.click();return b?1:[...document.querySelectorAll('#qzbody .qo button')].map(b=>b.textContent)}",t)
            if r!=1:print('못 누름',it,r);raise SystemExit
        g.wait_for_timeout(30);tx=g.evaluate("()=>document.querySelector('#qzbody .qr').innerText")
        assert ('정답입니다!' in tx)==good,(i,it,tx)
        g.evaluate("()=>document.querySelector('#qzbody .qn').click()");g.wait_for_timeout(30)
def TAB(g):
    g.evaluate("()=>{const x=document.getElementById('qtabbox');let e=x;while(e&&e.offsetParent===null&&e.parentElement){e=e.parentElement}document.getElementById('tab-q').click();return 1}")
W=lambda g:g.evaluate("()=>JSON.parse(JSON.stringify(__CHX.st().wn||{}))")
def cnt(w):return sum(len(p.split(':')[1].split('.')) for p in w.get('w','').split(';') if p)
with sync_playwright() as p:
    g=mk(p,port,'/home/claude/o1231/T/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,6000)
    sets=E2(g,"sorted().map(S=>S.id)");print(c,'세트',len(sets),'단추',g.evaluate("()=>!!document.getElementById('qm5')"))
    o=lambda i:E2(g,"openQz(SETS.filter(S=>S.id==='%s')[0])"%i)
    st=lambda:g.evaluate("()=>{const s=__CHX.st();return [s.pt,s.lv.lv,s.lv.g,s.ub||0,s.ap.n]}")
    o(sets[0]);play(g,9);print('9/20 → 모인 수',cnt(W(g)));E2(g,"closeRaw()")
    o(sets[0]);play(g,10);print('10/20 → 모인 수',cnt(W(g)));E2(g,"closeRaw()")
    o(sets[1]);play(g,12,stop=15);print('중간에 그만둠 → ',cnt(W(g)));load(g,5500)
    print('꺼졌다 켜도',cnt(W(g)))
    # 같은 문제 두 번
    a=W(g)['w'];ref=E2(g,"(function(){var W=onSt(),r=onParse(W.w)[0],it=onItem(r),S=SETS.filter(S=>S.id===r.split(':')[0])[0];cur={id:'x',items:[it]};wrong=[0];score=1;onCommit(cur);wrong=[];return 1})()");print('같은 문제 또 틀림 →',cnt(W(g)))
    # 199 / 200
    FILL="(function(n){var W=onSt(),A=onParse(W.w),H={};A.forEach(r=>H[r]=1);W.s.forEach(x=>onParse(x[1]).forEach(r=>H[r]=1));SETS.forEach(S=>{if(S.id===sorted()[2].id&&n<200)return;S.items.forEach((it,i)=>{var r=onRef(it,S);if(A.length<n&&r&&!H[r]&&i%%7<3){H[r]=1;A.push(r)}})});W.w=onSer(A);window.__CHX.sv();onBtn();return A.length})(%d)"
    print('채움',E2(g,FILL%199),'단추',g.evaluate("()=>!!document.getElementById('qm5')"))
    o(sets[2]);play(g,19);w=W(g);print('200째 → 섹터',[(x[0],len(E2(g,"onParse(onSt().s[%d][1])"%i))) for i,x in enumerate(w['s'])],'남음',cnt(w));g.wait_for_timeout(3600)
    print('알림',g.evaluate("()=>[...document.querySelectorAll('body *')].map(e=>e.childElementCount?'':e.textContent).filter(t=>/오답노트/.test(t)).slice(0,2)"));E2(g,"closeRaw()");load(g,6000)
    print('다시 켠 뒤 단추',g.evaluate("()=>{const b=document.getElementById('qm5');return b&&b.textContent}"))
    TAB(g);g.wait_for_timeout(800);OFF(g)
    g.evaluate("()=>document.getElementById('qm5').click()");g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/o1231/{c}_on.png');print(g.evaluate("()=>document.getElementById('qtabbox').innerText").replace('\n',' | ')[:600])
    # 뽑기 60번
    r=E2(g,"""(function(){var S=onSet(onSt().s[0]),L=onParse(onSt().s[0][1]),IN={},bad=0,mn=99,mx=0,own=0,no=0;L.forEach(r=>IN[r]=1);var all={};
      L.forEach(r=>{if(!onItem(r))no++});
      for(var k=0;k<60;k++){var D=onDraw(S),q={};if(D.items.length!==25)bad++;var o=0,w=0;D.items.forEach(it=>{var r=onRef(it,D);if(IN[r])o++;if(it.w)w++;var kk=it.q+(it.o||[]).join();if(q[kk])bad++;q[kk]=1;all[kk]=1;});mn=Math.min(mn,o);mx=Math.max(mx,o);own+=w}
      return {bad:bad,틀렸던문제최소:mn,최대:mx,평균서술형:own/60,못찾는번호:no,나온종류:Object.keys(all).length}})()""");print('뽑기 60번',r)
    b0=st();skb0=g.evaluate("()=>__CHX.st().ub||0")
    g.evaluate("()=>document.querySelector('#qtabbox .qtrow').click()");g.wait_for_timeout(400);g.screenshot(path=f'/home/claude/o1231/{c}_q.png');play(g,18);b1=st();print('18/25 GOOD',b0,'→',b1,'표시',onc:=E2(g,"onSt().s.map(x=>onCount(x[2]))"));E2(g,"closeRaw()")
    s1=E2(g,"onSt().s[0][0]")
    def sec(k): E2(g,"openQz(onSet(onSt().s.filter(x=>x[0]===%d)[0]))"%k)
    sec(1);play(g,22);print('22/25 BETTER',st());E2(g,"closeRaw()")
    for k in range(5):
        sec(1);play(g,25);print('PERFECT',k+1,st(),'섹터',[x[0] for x in W(g)['s']],'끝낸',W(g)['c'],'모인',cnt(W(g)))
        if k==4:g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/o1231/{c}_done.png');print(g.evaluate("()=>document.getElementById('qzbody').innerText")[:260].replace('\n',' | '),'| 마지막 단추',g.evaluate("()=>[...document.querySelectorAll('#qzbody .qbtns button')].map(b=>b.textContent)"))
        E2(g,"closeRaw()")
    print('채움',E2(g,FILL%260));E2(g,"(function(){onGrow(onSt());onSave()})()");w=W(g);print('섹터',[x[0] for x in w['s']],'남음',cnt(w))
    E2(g,FILL%250);E2(g,"(function(){onGrow(onSt());onSave()})()");w=W(g);print('3개 꽉 참 → 섹터',[x[0] for x in w['s']],'남음',cnt(w))
    TAB(g);g.evaluate("()=>{document.querySelectorAll('.v10,.chbig').forEach(e=>e.remove());__qzTabRender()}");g.wait_for_timeout(300);g.screenshot(path=f'/home/claude/o1231/{c}_on3.png')
    # 섹터 4 스킬 포인트 없음
    E2(g,"(function(){var W=onSt();W.s[2][0]=4;W.k=4})()");
    for k in (2,4):
        u0=g.evaluate("()=>[__CHX.st().ub||0,__CHX.st().pt]")
        for j in range(5): sec(k);play(g,25);E2(g,"closeRaw()")
        print('섹터',k,'스킬 포인트',u0,'→',g.evaluate("()=>[__CHX.st().ub||0,__CHX.st().pt]"))
    print('남은 섹터',[x[0] for x in W(g)['s']],'오류',g.er[:4]);g.b.close()
