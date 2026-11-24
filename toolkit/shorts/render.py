#!/usr/bin/env python3
import sys, json, re, os, subprocess, wave, random, asyncio, shutil, zlib
import numpy as np
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); SR=44100
MIN_T,MAX_T=90.0,180.0
def date_ko(d):
    y,m,dd=d.split('-'); return f'{int(m)}월 {int(dd)}일'
def plain(s): return re.sub(r'<[^>]+>|[\^_@*][A-Za-z+]*','',s or '')
def step_len(sc,k,n):
    if sc.get('quiz'): return {0:1.5,1:6.0,2:3.0,3:3.5}[k]
    if k==0: return 1.8
    its=[]+sc.get('lines',[])
    ex=sc.get('ex') or []; ex=ex if isinstance(ex,list) else [ex]
    for e in ex: its.append(e['s']+(e.get('tr') or ''))
    if sc.get('table'): its.append(' '.join(' '.join(r) for r in sc['table']['rows']))
    its+=sc.get('post',[])
    L=len(plain(its[k-1])); base=2.4+0.075*L
    if k==n: base+=sc.get('hold',1.5)
    return min(base,9.0)
def bgm(idx,dur):
    rnd=random.Random(idx*977+13)
    roots=[196,220,233,247,262,175,185,208,147,165]; root=roots[idx%10]
    prog_sets=[[0,5,3,4],[0,3,4,0],[0,4,5,3],[0,2,3,4],[5,3,0,4]]
    prog=prog_sets[(idx//4)%5]; scale=[0,2,4,5,7,9,11]
    bpm=62+idx%5*6; beat=60/bpm; n=int(dur*SR); out=np.zeros(n)
    def note(f,t0,ln,vol,kind):
        i0=int(t0*SR); m=int(ln*SR)
        if i0>=n: return
        m=min(m,n-i0); t=np.arange(m)/SR
        if kind=='pad': w=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)
        else: w=np.sin(2*np.pi*f*t)*np.exp(-t*5)+0.2*np.sin(2*np.pi*3*f*t)*np.exp(-t*9)
        a=min(m,int(0.5*SR)) if kind=='pad' else min(m,int(0.01*SR)); env=np.ones(m)
        env[:a]=np.linspace(0,1,a); r=min(m,int(0.7*SR)) if kind=='pad' else 0
        if r: env[-r:]*=np.linspace(1,0,r)
        out[i0:i0+m]+=w*env*vol
    bar=4*beat; t=0.0; bi=0
    while t<dur:
        deg=prog[bi%4]; r=root*2**(scale[deg%7]/12)
        for iv in (0,4,7 if deg in(0,3,4) else 6): note(r*2**(iv/12)/2,t,bar*1.02,0.05,'pad')
        for s in range(8):
            if rnd.random()<0.72:
                d2=(deg+rnd.choice([0,2,4,7,9]))%7; f=root*2**((scale[d2]+12)/12)
                note(f,t+s*beat/2,beat*1.6,0.035,'pl')
        t+=bar; bi+=1
    fi=int(2*SR); out[:fi]*=np.linspace(0,1,fi); fo=int(3*SR); out[-fo:]*=np.linspace(1,0,fo)
    return out/(np.abs(out).max()+1e-9)*0.22
def sfx(buf,t,kind='tick'):
    i0=int(t*SR); m=int(0.12*SR); tt=np.arange(m)/SR
    f=330 if kind=='tick' else 523
    w=np.sin(2*np.pi*f*tt)*np.exp(-tt*28)*0.07
    if kind=='ok': w+=np.sin(2*np.pi*659*tt)*np.exp(-tt*22)*0.06
    e=min(len(buf),i0+m)
    if e>i0: buf[i0:e]+=w[:e-i0]
async def run(src,out,bgm_idx):
    S=json.load(open(src,encoding='utf8'))
    meta=dict(cls=S['cls'],dateKo=date_ko(S['date']),title=S['title'],kind=S.get('kind',''),block=S.get('block',''))
    tmp=os.path.join(HERE,'tmp',os.path.basename(out).replace('.mp4','')); shutil.rmtree(tmp,ignore_errors=True); os.makedirs(tmp)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':720,'height':1280})
        await pg.goto('file://'+os.path.join(HERE,'page.html')); await pg.wait_for_timeout(400)
        await pg.evaluate('m=>init(m)',meta)
        states=[]
        await pg.evaluate('m=>showIntro(m)',meta)
        await pg.wait_for_timeout(300); f=os.path.join(tmp,'000.png'); await pg.screenshot(path=f); poster=f
        states.append((f,3.6,None)); idx=1
        for sc in S['scenes']:
            n=await pg.evaluate('s=>countSteps(s)',sc)
            for k in range(0,n+1):
                if sc.get('quiz') and k==0: continue
                await pg.evaluate('([s,k])=>showScene(s,k)',[sc,k]); await pg.wait_for_timeout(560)
                ov=await pg.evaluate("document.getElementById('body').getBoundingClientRect().bottom")
                if ov>1235: print(f'WARN 장면 "{sc.get("h") or "quiz"}" 아래로 넘침({int(ov)}px)')
                f=os.path.join(tmp,f'{idx:03d}.png'); idx+=1; await pg.screenshot(path=f)
                kind='ok' if (sc.get('quiz') and k==2) else ('tick' if k>0 else None)
                states.append((f,step_len(sc,k,n),kind))
        await b.close()
    total=sum(s for _,s,_ in states)
    if total<MIN_T: fac=MIN_T/total; states=[(f,s*fac,k) for f,s,k in states]
    elif total>MAX_T: fac=MAX_T/total; states=[(f,s*fac,k) for f,s,k in states]
    total=sum(s for _,s,_ in states)+1.0
    idx_b=bgm_idx if bgm_idx is not None else S.get('bgm',zlib.crc32((S['title']+S['date']).encode())%20)
    audio=bgm(int(idx_b),total); t=0.0
    for f,s,k in states:
        if k: sfx(audio,t+0.05,k)
        t+=s
    wav=os.path.join(tmp,'a.wav'); w=wave.open(wav,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(audio,-1,1)*32767).astype('<i2').tobytes()); w.close()
    lst=os.path.join(tmp,'list.txt')
    with open(lst,'w') as fh:
        for f,s,k in states: fh.write(f"file '{f}'\nduration {s:.3f}\n")
        fh.write(f"file '{states[-1][0]}'\n")
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',lst,'-i',wav,
        '-vf','fps=24,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','23','-c:a','aac','-b:a','96k',
        '-movflags','+faststart','-shortest',out],check=True)
    shutil.copy(poster,out.replace('.mp4','.png'))
    m,s=divmod(int(round(total)),60); print(f'{out}  {total:.1f}s  len="{m}분 {s:02d}초"  bgm={idx_b}')
if __name__=='__main__':
    asyncio.run(run(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else None))
