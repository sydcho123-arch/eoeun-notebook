import sys,json,random
sys.path.insert(0,'/home/claude/hp')
from lib import *
c=sys.argv[1];port=int(sys.argv[2]);random.seed(5)
src=open('/home/claude/o1231/t1.py').read();exec(src[src.index('E2=lambda'):src.index('def play')])
NODE='/home/claude/eoeun-notebook/tools/munjang1231'
def ans(g,txt):
    g.fill('#qzbody .qwta',txt);g.evaluate("()=>document.querySelector('#qzbody .qsub').click()");g.wait_for_timeout(175)
    return g.evaluate("()=>document.querySelector('#qzbody .qr').innerText")
nx=lambda g:(g.evaluate("()=>document.querySelector('#qzbody .qn').click()"),g.wait_for_timeout(25))
def mess(t,k):
    if k==1:return t.lower().rstrip('.?')
    if k==2:return t.replace("n't"," not").replace('ca not','cannot').replace('wo not','will not')
    if k==3:return t.replace(' ','',1)
    if k==4:return t.replace(', ',' ,')+' '
    return t
with sync_playwright() as p:
    g=mk(p,port,'/home/claude/o1231/N/'+c+'/site');load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,6000)
    st=lambda:g.evaluate("()=>{const s=__CHX.st();return [s.pt,s.lv.lv,s.lv.g,s.ub||0,s.ap.n]}")
    TAB(g) if 'TAB' in globals() else g.evaluate("()=>document.getElementById('tab-q').click()")
    g.wait_for_timeout(300);g.evaluate("()=>{document.getElementById('qm6').click();document.getElementById('qm1').scrollIntoView();scrollBy(0,-20)}");g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/o1231/N/{c}_mk1.png')
    print(g.evaluate("()=>document.getElementById('qtabbox').innerText").replace('\n',' | ')[:500])
    C=E2(g,"MKCFG");tot=0;bad=0
    for ci,x in enumerate(C):
        seen=set();S="openQz(mkSetOf(MKCFG[%d]))"%ci
        # 0) 10/15 → 미통과, 11 통과, 13 BETTER, 그다음 만점들
        for rd,good in enumerate([10,11,13]+[15]*7):
            a=st();E2(g,S);lv=E2(g,"cur.items.map(i=>i.l).join('')");assert E2(g,"items.length")==15
            for i in range(15):
                it=E2(g,"cur.items[items[idx]]");seen.add(it['q'])
                if i==0 and rd==0:g.wait_for_timeout(250);g.screenshot(path=f'/home/claude/o1231/N/{c}_mk2_{ci}.png')
                if i<good:
                    t=it['ans'][0]
                    if rd>4 and it['y']:t=it['y']
                    r=ans(g,mess(t,random.randrange(5)));tot+=1
                    if '정답입니다!' not in r:bad+=1;print('✗',it['q'],t,r[:120])
                else:
                    t=it['ans'][0].replace(',','') if ',' in it['ans'][0] else it['ans'][0].replace(' ',', ',1);r=ans(g,t)
                    if '콤마' not in r or '정답입니다!' in r:bad+=1;print('콤마✗',t,r[:120])
                    if rd==0 and i==14:g.evaluate("()=>document.querySelector('#qzbody .qwta').scrollIntoView()");g.screenshot(path=f'/home/claude/o1231/N/{c}_mk3_{ci}.png')
                nx(g)
            rs=g.evaluate("()=>document.getElementById('qzbody').innerText")
            if rd in(0,1,2,3,7):print(x['t'],lv,good,'→',rs[:40].replace('\n',' '),a,'→',st())
            if '이번 15문제 전체 해설지' not in rs:print('해설지 없음')
            E2(g,"closeRaw()")
        print(x['t'],'나온 문제',len(seen),'/ 150')
    # 시간 초과 · 이어 풀기
    E2(g,"openQz(mkSetOf(MKCFG[0]))");it=E2(g,"cur.items[items[idx]]");g.fill('#qzbody .qwta',it['ans'][0]);print('시간',it['TL'],[ (i['TL'],len(i['ans'][0].split())) for i in E2(g,"cur.items")])
    E2(g,"(function(){tmStart(1,document.querySelector('.qtm'),function(){})})()")
    ans(g,it['ans'][0]);nx(g);g.goto(g.U);g.wait_for_timeout(6000);g.evaluate("()=>document.querySelector('#qzResumeW [data-k=y]').click()");g.wait_for_timeout(400);it=E2(g,"cur.items[items[idx]]");print('이어 풀기',E2(g,"[cur.id,idx,score]"),ans(g,it['ans'][0])[:8]);E2(g,"closeRaw()")
    print('오답노트에 안 섞임',g.evaluate("()=>JSON.stringify(__CHX.st().wn)"),'채점',tot,'틀림',bad,'오류',g.er[:3]);g.b.close()
