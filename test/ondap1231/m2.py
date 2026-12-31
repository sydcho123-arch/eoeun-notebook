src=open('/home/claude/o1231/m1.py').read().split('with sync_playwright')[0];exec(src)
with sync_playwright() as p:
    g=mk(p,port,'/home/claude/o1231/T2/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,14000)
    E2(g,"openQz(mkSetOf(MKCFG[MKCFG.length-1]))")
    for i in range(14): it=E2(g,"cur.items[items[idx]]");ans(g,it['ans'][0]);nx(g)
    it=E2(g,"cur.items[items[idx]]");ans(g,'I goes to school.');g.evaluate("()=>document.querySelector('#qzbody .mkc').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=c+'_wr.png');E2(g,"closeRaw()")
    # 앞서 있던 문제들도 그대로 풀리는지
    for T in ("sorted()[0]","ztBuild().filter(t=>t.zg)[0]"):
        E2(g,"openQz(%s)"%T);n=E2(g,"items.length")
        for i in range(n):
            it=E2(g,"cur.items[items[idx]]")
            if it.get('w'): r=ans(g,it['ans'][0])
            elif it.get('m'):
                for k in it['m']: g.evaluate("t=>[...document.querySelectorAll('#qzbody .qo button')].find(b=>b.textContent===t).click()",it['o'][k])
                g.evaluate("()=>document.querySelector('#qzbody .qsub').click()");r=g.evaluate("()=>document.querySelector('#qzbody .qr').innerText")
            else: g.evaluate("t=>[...document.querySelectorAll('#qzbody .qo button')].find(b=>b.textContent===t).click()",it['o'][it['a']]);r=g.evaluate("()=>document.querySelector('#qzbody .qr').innerText")
            assert '정답입니다!' in r,(it,r);nx(g)
        print(T,g.evaluate("()=>document.getElementById('qzbody').innerText")[:40].replace('\n',' '));E2(g,"closeRaw()")
    print(g.er);g.b.close()
