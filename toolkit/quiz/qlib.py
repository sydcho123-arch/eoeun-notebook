import json,random
OX=['O 맞아요','X 틀려요']
class Q:
    def __init__(s,seed,OKS,QOK='다음 중 어법상 알맞은 문장은?',QBAD='다음 중 어법상 틀린 문장은?'):
        s.R=random.Random(seed); s.OKS=OKS; s.cnt={}; s.QOK=QOK; s.QBAD=QBAD
    def put(s,lst,q,c,wr,e,h='알맞은 것을 골라요',tag=None):
        n=len(wr)+1; k=s.cnt.get(n,0)%n; s.cnt[n]=s.cnt.get(n,0)+1
        o=list(wr); o.insert(k,c); d={'q':q,'o':o,'a':k,'e':e,'h':h}
        if tag: d.update(tag)
        lst.append(d)
    def ox(s,lst,q,t,e,h='맞는 말일까요?'): lst.append({'q':q,'o':OX,'a':0 if t else 1,'e':e,'h':h})
    def mput(s,lst,q,oks,bads,e,tag):
        allv=[(o,1) for o in oks]+[(o,0) for o in bads]; s.R.shuffle(allv)
        pos='알맞은' in q
        m=[i for i,(o,k) in enumerate(allv) if (k if pos else not k)]
        d={'q':f'{q} ({len(m)}개 고르세요)','o':[o for o,_ in allv],'m':m,'a':m[0],'e':e}; d.update(tag); lst.append(d)
    def check(s,full,skip=('뜻','한국어')):
        for it in full:
            if it.get('w'):
                for a in it['ans']:
                    for part in a.split(', and '):
                        p=part.strip(); p=p if p.endswith('.') else p+'.'
                        assert any(p.lower()==x.lower() for x in s.OKS),('ans',p)
                continue
            assert len(set(it['o']))==len(it['o']),it
            keys=it['m'] if 'm' in it else [it['a']]
            if any(skp in it['q'] for skp in skip): continue
            if any(o.endswith('.') and o.isascii() for o in it['o']):
                pos='틀린' not in it['q'].split('\n')[0]
                for k,o in enumerate(it['o']):
                    if not o.isascii(): continue
                    isok=any(o.lower()==x.lower() for x in s.OKS)
                    assert (k in keys)==(isok if pos else not isok),(it['q'],o)
def finish(full,outdir):
    json.dump(full,open(outdir+'/bank.json','w'),ensure_ascii=False)
    open(outdir+'/blind.txt','w').write('\n'.join(f"[{i}] {it['q']}\n"+''.join(f"  {j}) {o}\n" for j,o in enumerate(it['o'])) for i,it in enumerate(full)))

def compose(cfg,seed=1119):
    OKS=cfg['OKS']; q=Q(seed,OKS); R=q.R
    rows=cfg['rows']; ok=cfg['ok']; wrs=cfg['wrs']; kor=cfg['kor']; blank=cfg['blank']; RULE=cfg['RULE']
    n=len(rows); QOK=q.QOK; QBAD=q.QBAD
    def okx(r): return ok(r)
    def okrow(i): return rows[i%n]
    B2=[]
    for i in range(8):
        r=okrow(i); st,c,w=blank(r); q.put(B2,st,c,[w[i%len(w)]],f"{okx(r)} → {RULE}")
    for i in range(7):
        r=okrow(i+8); q.put(B2,QOK,okx(r),[wrs(r)[i%3]],f"{okx(r)} → {RULE}",h=None)
    for i in range(5):
        r=okrow(i+3)
        if i%2==0: q.ox(B2,f'다음 문장은 어법상 알맞을까요? "{okx(r)}"',1,f"{okx(r)} → {RULE}",'맞는 문장일까요?')
        else: w=wrs(r)[i%4]; q.ox(B2,f'다음 문장은 어법상 알맞을까요? "{w}"',0,f"{w} → 틀려요. 알맞은 문장: {okx(r)}",'맞는 문장일까요?')
    ST=list(cfg['ST']); F=[x for x in ST if not x[1]]; Tt=[x for x in ST if x[1]]
    sel=F+Tt[:35-len(B2)-len(F)]; R.shuffle(sel)
    for s,t,e in sel: q.ox(B2,s,t,e)
    B2=B2[:35]
    B3=[]
    for i in range(8):
        r=okrow(i+2); st,c,w=blank(r); q.put(B3,st,c,w[:2],f"{okx(r)} → {RULE}")
    for i in range(8):
        r=okrow(i+4); q.put(B3,QOK,okx(r),wrs(r)[:2],f"{okx(r)} → {RULE}",h=None)
    for i in range(8):
        r=okrow(i+6); q.put(B3,f'"{okx(r)}"의 뜻으로 알맞은 것은?',kor(r),R.sample([kor(x) for x in rows if x is not r],2),f"{okx(r)} → {kor(r)}")
    for qq,c,w,e in cfg['CON'][:5]: q.put(B3,qq,c,w[:2],e)
    for i in range(6):
        r=okrow(i+12); q.put(B3,QOK,okx(r),wrs(r)[2:4],f"{okx(r)} → {RULE}",h=None)
    B3=B3[:35]
    B4=[]
    for i in range(10):
        r=okrow(i+1); q.put(B4,QOK,okx(r),wrs(r)[:3],f"{okx(r)} → {RULE}",h=None)
    for i in range(5):
        r=okrow(i+5); q.put(B4,f'"{okx(r)}"의 뜻으로 알맞은 것은?',kor(r),R.sample([kor(x) for x in rows if x is not r],3),f"{okx(r)} → {kor(r)}")
    for i in range(5):
        r=okrow(i+7); oth=[okx(okrow(i+7+j)) for j in (2,5,9)]
        q.put(B4,QBAD,wrs(r)[i%5],oth,f"{wrs(r)[i%5]} → 틀려요. 알맞은 문장: {okx(r)}",'틀린 문장을 하나 골라요')
    for i in range(5):
        r=okrow(i+9); st,c,w=blank(r); q.put(B4,st,c,w[:3],f"{okx(r)} → {RULE}")
    B4=B4[:25]
    B5=[]
    for i in range(8):
        r=okrow(i+2); q.put(B5,QOK,okx(r),wrs(r)[:4],f"{okx(r)} → {RULE}",h=None)
    for i in range(7):
        r=okrow(i+10); oth=[okx(okrow(i+10+j)) for j in (1,4,7,11)]
        q.put(B5,QBAD,wrs(r)[i%6],oth,f"{wrs(r)[i%6]} → 틀려요. 알맞은 문장: {okx(r)}",'틀린 문장을 하나 골라요')
    for qq,c,w,e in cfg['CON'][5:10]: q.put(B5,qq,c,w[:4],e)
    for i in range(5):
        r=okrow(i+15); q.put(B5,f'"{kor(r)}"에 알맞은 영어 문장은?',okx(r),wrs(r)[:4],f"{okx(r)} → {kor(r)}",h=None)
    B5=B5[:25]
    W=[]
    for i in range(25):
        r=okrow(i*3+1); w=wrs(r)[i%6]
        W.append({'q':f'{w}\n(틀린 곳을 고쳐 쓰세요)','w':1,'o':[],'a':0,'ans':[okx(r)],'e':f'{w} → 알맞은 문장: {okx(r)}'})
    H={'H':1}; T={'H':1,'T':1}; Hs=[]; Ts=[]
    idx=list(range(n))
    for j in range(4):
        a,b,c,d=R.sample(idx,4)
        q.mput(Hs,'어법상 알맞은 문장을 고르세요.',[okx(rows[a]),okx(rows[b])],[wrs(rows[c])[j],wrs(rows[d])[j+1]],f'{okx(rows[a])} / {okx(rows[b])} → {RULE}. 나머지는 형태 오류',H)
    for j in range(4):
        a,b,c,d=R.sample(idx,4)
        q.mput(Hs,'어법상 틀린 문장을 고르세요.',[okx(rows[c]),okx(rows[d])],[wrs(rows[a])[j],wrs(rows[b])[j+2]],f'{wrs(rows[a])[j]} / {wrs(rows[b])[j+2]} → 틀려요. {RULE}',H)
    for j in range(3):
        a,b,c,d,e2=R.sample(idx,5)
        q.mput(Hs,'어법상 알맞은 문장을 고르세요.',[okx(rows[a]),okx(rows[b]),okx(rows[c])],[wrs(rows[d])[j],wrs(rows[e2])[j+1]],f'{okx(rows[a])} / {okx(rows[b])} / {okx(rows[c])} → {RULE}',H)
    for j in range(5):
        nw=[1,2,3,2,1][j]; ids=R.sample(idx,4); ss=[]
        for k,i in enumerate(ids): ss.append(wrs(rows[i])[(k+j)%5] if k<nw else okx(rows[i]))
        R.shuffle(ss)
        qq='다음 네 문장 중 어법상 틀린 문장은 모두 몇 개인가요?\n'+'\n'.join(f'({"abcd"[k]}) {x}' for k,x in enumerate(ss))
        q.put(Hs,qq,f'{nw}개',R.sample([f'{m}개' for m in (0,1,2,3,4) if m!=nw],3),f'틀린 문장은 {nw}개 → {RULE}',h=None,tag=H)
    for j in range(4):
        r=rows[R.choice(idx)]; r2=rows[R.choice(idx)]
        while r2 is r: r2=rows[R.choice(idx)]
        q.put(Hs,f'한국어 뜻에 맞는 문장을 고르세요.\n{kor(r)}',okx(r),[wrs(r)[0],wrs(r)[1],okx(r2)],f'{okx(r)} → {kor(r)}',h=None,tag=H)
    KEEP=cfg['KEEP']
    def lw(s): w=s.split(' ',1); return (w[0] if w[0] in KEEP else w[0].lower())+' '+w[1]
    for j in range(10):
        a,b=R.sample(idx,2); ra,rb=rows[a],rows[b]
        qs=f"{wrs(ra)[j%5][:-1]}, and {lw(wrs(rb)[(j+1)%5])}"; ans=f"{okx(ra)[:-1]}, and {lw(okx(rb))}"
        Hs.append({'q':f'틀린 곳 2개를 모두 찾아 문장 전체를 바르게 고쳐 쓰세요. (2곳)\n{qs}','w':1,'o':[],'a':0,'ans':[ans],'e':f'{qs} → 알맞은 문장: {ans}','H':1})
    # ---- T
    TR=cfg['TROWS']; tok=cfg['tok']; twrs=cfg['twrs']; TM=cfg['TM']; ti=list(range(len(TR)))
    tp=lambda:R.choice(TM)
    for j in range(4):
        a,b,c,d=R.sample(ti,4); t=tp()
        q.mput(Ts,'어법상 알맞은 문장을 고르세요.',[tok(TR[a],t),tok(TR[b],t)],[twrs(TR[c],t)[j],twrs(TR[d],t)[j+1]],f'{tok(TR[a],t)} / {tok(TR[b],t)} → 과거 단서 + 과거형. {RULE}',T)
    for j in range(4):
        a,b,c,d=R.sample(ti,4); t=tp()
        q.mput(Ts,'어법상 틀린 문장을 고르세요.',[tok(TR[c],t),tok(TR[d],t)],[twrs(TR[a],t)[j],twrs(TR[b],t)[j+2]],f'{twrs(TR[a],t)[j]} / {twrs(TR[b],t)[j+2]} → 틀려요 (시제/형태 오류). 나머지 두 문장은 알맞은 문장',T)
    for j in range(3):
        a,b,c,d,e2=R.sample(ti,5); t=tp()
        q.mput(Ts,'어법상 알맞은 문장을 고르세요.',[tok(TR[a],t),tok(TR[b],t),tok(TR[c],t)],[twrs(TR[d],t)[j],twrs(TR[e2],t)[j+1]],f'{tok(TR[a],t)} / {tok(TR[b],t)} / {tok(TR[c],t)} → 알맞음. 나머지는 시제·형태 오류',T)
    for j in range(5):
        r=TR[ti[j%len(ti)]]; t=tp(); ws=twrs(r,t)
        q.put(Ts,f'다음 중 어법상 알맞은 문장은? ({r["kor"]})',tok(r,t),ws[:3],f'{tok(r,t)} → 과거 단서 + 과거형',h=None,tag=T)
    for j in range(4):
        nr=[1,2,3,2][j]; ids=R.sample(ti,4); t=tp(); ss=[]
        for k,i in enumerate(ids): ss.append(tok(TR[i],t) if k<nr else twrs(TR[i],t)[(k+j)%4])
        R.shuffle(ss)
        qq='다음 네 문장 중 어법상 알맞은 문장은 모두 몇 개인가요?\n'+'\n'.join(f'({"abcd"[k]}) {x}' for k,x in enumerate(ss))
        q.put(Ts,qq,f'{nr}개',R.sample([f'{m}개' for m in (0,1,2,3,4) if m!=nr],3),f'알맞은 문장은 {nr}개 → 과거 + {RULE}',h=None,tag=T)
    for j in range(10):
        r=TR[ti[j%len(ti)]]; t=tp()
        qs,ans,kind=cfg['t2'](r,t,j)
        Ts.append({'q':f'틀린 곳 2개를 모두 찾아 문장 전체를 바르게 고쳐 쓰세요. (2곳)\n{qs}','w':1,'o':[],'a':0,'ans':[ans],'e':f'{qs} → 알맞은 문장: {ans} ({kind})','H':1,'T':1})
    full=B2+B3+B4+B5+W+Hs+Ts
    print(len(B2),len(B3),len(B4),len(B5),len(W),len(Hs),len(Ts),len(full))
    q.check(full)
    return full
