import pikepdf,re,sys,pdfplumber
from decimal import Decimal
LW,LH,RM,BM=78.0,20.654,30.0,28.0   # 기준: 78×20.654pt, 오른쪽 30pt·아래 28pt (중2 1학기 중간 예상문제 1회 PDF)
def num(b): return float(b)
def fix(src,dst,log=print):
    ref=pikepdf.open('/home/claude/work/logofix/ref.pdf')
    refimg=None
    for k,x in ref.pages[0].Resources.XObject.items():
        if x.get('/Subtype')=='/Image': refimg=x
    pdf=pikepdf.open(src)
    pl=pdfplumber.open(src)
    changed=0
    for pi,(pg,ppg) in enumerate(zip(pdf.pages,pl.pages)):
        W,H=float(ppg.width),float(ppg.height)
        xo=pg.Resources.get('/XObject',{})
        cands=[im for im in ppg.images if im['x0']>W*0.55 and im['top']>H*0.85]
        if not cands: log(f'p{pi+1}: no logo'); continue
        im=cands[-1]; name='/'+im['name'] if not im['name'].startswith('/') else im['name']
        cont=pg.Contents
        streams=list(cont) if isinstance(cont,pikepdf.Array) else [cont]
        done=False
        newname=pikepdf.Name('/EngliSydStd')
        for st in streams:
            data=st.read_bytes()
            pat=re.compile(rb'([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) cm(\s+(?:[^\n]*\n){0,4}?)'+re.escape(name.encode())+rb' Do')
            ms=list(pat.finditer(data))
            if not ms: continue
            m=ms[-1]; a,b,c,d,e,f=map(num,m.groups()[:6])
            # 현재 위치(pdfplumber 좌표)와 행렬로 페이지 변환 구하기
            sx=(im['x1']-im['x0'])/abs(a); tx=im['x0']-sx*(e if a>0 else e+a)
            sy=(im['bottom']-im['top'])/abs(d)
            # top-down y = ty + s*y_user (flip) 또는 ty - s*y_user
            # 두 경우 시험
            y_lo,y_hi=min(f,f+d),max(f,f+d)
            if abs((im['bottom']-im['top'])-(sy*(y_hi-y_lo)))>0.5: log('scale mismatch');
            # flip 판단: CTM이 y를 뒤집으면 top-down = c0 + s*y
            c0a=im['top']-sy*y_lo; c0b=im['top']+sy*y_hi  # case A: td=c0+s*y ; case B: td=c0-s*y
            # 목표
            X0=W-RM-LW; TOP=H-BM-LH; BOT=H-BM
            na=LW/sx; ne=(X0-tx)/sx
            # 두 케이스 중 원래 bbox를 재현하는 쪽 사용
            if d<0:   # 이미지 위쪽이 f+d? 일반적으로 Chromium: d<0, f=아래쪽(td 큰 값)
                # case A: td=c0a+s*y -> 이미지 td범위 [c0a+s*y_lo, c0a+s*y_hi]
                nf=(BOT-c0a)/sy; nd=-(LH/sy)
                # 이미지 행렬: 단위정사각형 y 0..1 -> f..f+d ; 그대로 유지
            else:
                nf=(TOP-c0b)/sy*-1 if False else None
            if nf is None: log('unsupported orientation'); continue
            rep=f'{na:.5f} 0 0 {nd:.5f} {ne:.5f} {nf:.5f} cm'.encode()+m.group(7)+b'/EngliSydStd Do'
            data=data[:m.start()]+rep+data[m.end():]
            st.write(data); done=True; break
        if not done: log(f'p{pi+1}: Do not found'); continue
        xo=pg.Resources.XObject
        xo[newname]=pdf.copy_foreign(refimg)
        changed+=1
    pdf.save(dst); pl.close()
    # 검증
    with pdfplumber.open(dst) as q:
        out=[]
        for ppg in q.pages:
            W,H=float(ppg.width),float(ppg.height)
            c=[i for i in ppg.images if i['x0']>W*0.55 and i['top']>H*0.85]
            out.append([(round(i['x0'],2),round(i['top'],2),round(i['x1'],2),round(i['bottom'],2),round(W-i['x1'],2),round(H-i['bottom'],2)) for i in c])
    return changed,out
if __name__=='__main__':
    print(fix(sys.argv[1],sys.argv[2]))
