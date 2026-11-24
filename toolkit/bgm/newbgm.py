import numpy as np, subprocess, io, sys, os, wave, random
from PIL import Image
SR=44100
def mid(n): return 440*2**((n-69)/12)
def env_add(out,t0,sig,vol):
    i0=int(t0*SR)
    if i0>=len(out): return
    e=min(len(out),i0+len(sig)); out[i0:e]+=sig[:e-i0]*vol
def kick(L=0.22):
    t=np.arange(int(L*SR))/SR; f=45+80*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*13)
def snare(L=0.18,rng=None):
    t=np.arange(int(L*SR))/SR; n=rng.standard_normal(len(t))
    n=n-np.concatenate([[0],n[:-1]])*0.6  # brighten
    return (n*0.6*np.exp(-t*24)+np.sin(2*np.pi*190*t)*0.5*np.exp(-t*30))
def hat(L=0.05,rng=None,open_=False):
    L=0.2 if open_ else L; t=np.arange(int(L*SR))/SR; n=rng.standard_normal(len(t)); n=n-np.concatenate([[0],n[:-1]])
    return n*np.exp(-t*(14 if open_ else 70))*0.5
def ride(L=0.35,rng=None):
    t=np.arange(int(L*SR))/SR; n=rng.standard_normal(len(t)); n=n-np.concatenate([[0],n[:-1]])
    return (n*0.25+np.sin(2*np.pi*5200*t)*0.05)*np.exp(-t*12)
def bass(f,L,wave_='sine'):
    t=np.arange(int(L*SR))/SR
    w=np.sin(2*np.pi*f*t)+0.45*np.sin(2*np.pi*2*f*t)*np.exp(-t*8)+0.15*np.sin(2*np.pi*3*f*t)*np.exp(-t*12)
    e=np.minimum(1,t/0.006)*np.exp(-t*(3.5 if L>0.3 else 6)); e[-int(0.01*SR):]*=np.linspace(1,0,int(0.01*SR)) if len(e)>int(0.01*SR) else 1
    return w*e
def epiano(f,L):
    t=np.arange(int(L*SR))/SR
    m=1.2*np.sin(2*np.pi*f*t)*np.exp(-t*5)
    w=np.sin(2*np.pi*f*t+m)+0.3*np.sin(2*np.pi*2*f*t)*np.exp(-t*7)
    e=np.minimum(1,t/0.004)*np.exp(-t*3.2); k=int(0.02*SR)
    if len(e)>k: e[-k:]*=np.linspace(1,0,k)
    return w*e
def vibes(f,L):
    t=np.arange(int(L*SR))/SR
    w=np.sin(2*np.pi*f*t)*np.exp(-t*3)+0.3*np.sin(2*np.pi*4*f*t)*np.exp(-t*9)
    w*=1+0.15*np.sin(2*np.pi*5.5*t)
    return w*np.minimum(1,t/0.003)
def guitar(f,L):  # plucky funk chank
    t=np.arange(int(L*SR))/SR
    w=sum(np.sin(2*np.pi*f*k*t)/k for k in (1,2,3,4,5))*np.exp(-t*22)
    return w
def brass(f,L):
    t=np.arange(int(L*SR))/SR
    w=sum(np.sin(2*np.pi*f*k*t)/k for k in (1,2,3,4,5,6))
    e=np.minimum(1,t/0.02)*np.exp(-t*4); k=int(0.03*SR)
    if len(e)>k: e[-k:]*=np.linspace(1,0,k)
    return w*e*0.5
STYLES={
 'funk':dict(bpm=104,chords=[(40,[64,67,71,74]),(45,[64,67,69,72]),(40,[64,67,71,74]),(43,[62,67,71,74])],grid=16),
 'swing':dict(bpm=126,chords=[(38,[60,65,69,72]),(43,[59,65,67,71]),(36,[59,64,67,71]),(33,[61,64,67,70])],grid=12),
 'bossa':dict(bpm=112,chords=[(36,[59,64,67,71]),(33,[61,64,67,70]),(38,[60,65,69,72]),(43,[59,65,67,71])],grid=8),
 'pop':dict(bpm=118,chords=[(36,[64,67,72]),(43,[62,67,71]),(45,[64,69,72]),(41,[65,69,72])],grid=8),
}
PENT=[0,2,4,7,9]
def make_music(style,dur,seed):
    rng=np.random.default_rng(seed); R=random.Random(seed)
    S=STYLES[style]; bpm=S['bpm']+R.choice([-4,0,4]); beat=60/bpm; bar=4*beat
    n=int(dur*SR)+SR; out=np.zeros(n)
    nb=int(dur/bar)+2
    trans=R.choice([0,2,-2,3,5])  # key shift
    for b in range(nb):
        bt=b*bar; root,ch=S['chords'][b%4]; root+=trans; ch=[c+trans for c in ch]
        if style=='funk':
            for s16 in range(16):
                t=bt+s16*beat/4
                if s16 in (0,10) or (s16==7 and b%2==1): env_add(out,t,kick(),0.9)
                if s16 in (4,12): env_add(out,t,snare(rng=rng),0.55)
                env_add(out,t+(beat/4*0.0),hat(rng=rng,open_=(s16==14)),0.22 if s16%2==0 else 0.12)
                # bass groove
                if s16 in (0,3,6,8,10,13): env_add(out,t,bass(mid(root)/ (1 if root>=36 else 1),beat*0.4),0.5 if s16 in(0,8) else 0.34)
                if s16 in (2,5,9,11,14): env_add(out,t,guitar(mid(ch[(s16)%len(ch)]),0.12),0.12)
            # brass hit
            if b%2==1:
                for k,tt in enumerate((0.0,0.75)):
                    for c in ch[:3]: env_add(out,bt+bar*0.5+tt*beat,brass(mid(c),beat*0.4),0.05)
            # lead lick
            if b%2==0 and R.random()<0.8:
                for k in range(4):
                    nt=ch[0]+12+R.choice(PENT); env_add(out,bt+beat*(2+k*0.5),vibes(mid(nt),0.3),0.12)
        elif style=='swing':
            tri=beat/3
            for q in range(4):
                t=bt+q*beat
                env_add(out,t,ride(rng=rng),0.20); env_add(out,t+beat*2/3,ride(L=0.2,rng=rng),0.13)
                if q in (1,3): env_add(out,t,hat(L=0.08,rng=rng),0.25)
                if q==0 and b%2==0: env_add(out,t,kick(),0.35)
                # walking bass
                bn=[root,root+4,root+7,root+9][q] if (b%2==0) else [root+7,root+5,root+4,root+2][q]
                while bn>50: bn-=12
                env_add(out,t,bass(mid(bn),beat*0.9),0.5)
            for k,off in enumerate((0.0,1.67,2.0,3.0)):
                if R.random()<0.75:
                    for c in ch: env_add(out,bt+off*beat,epiano(mid(c),beat*0.6),0.07)
            if R.random()<0.7:
                for k in range(R.choice([3,4,5])):
                    nt=ch[R.randrange(len(ch))]+12*R.choice([0,1])+R.choice([0,2,4]); env_add(out,bt+beat*(1+k*0.67),vibes(mid(nt),0.5),0.13)
        elif style=='bossa':
            for q in range(8):
                t=bt+q*beat/2
                env_add(out,t,hat(L=0.04,rng=rng),0.18)
            for t8 in (0,3,6,8+0,11,14):
                pass
            pat=[0,1.5,3,4.5,6,7.5, 0,1.5, 3,4.5,6,7.5]
            for k,off in enumerate([0,1.5,3,4,5.5]):
                env_add(out,bt+off*beat/ 1 ,bass(mid(root if k%2==0 else root+7),beat*0.8),0.5)
            for off in (0.5,1.0,2.0,2.5,3.5):
                env_add(out,bt+off*beat,snare(L=0.05,rng=rng),0.18)
            for off in (0,1.5,2.5,3.5):
                for c in ch: env_add(out,bt+off*beat,epiano(mid(c),beat*0.9),0.07)
            if b%2==1:
                for k in range(4):
                    nt=ch[0]+12+R.choice(PENT)*1; env_add(out,bt+beat*(1+k*0.5),vibes(mid(nt),0.4),0.12)
        else: # pop / disco
            for q in range(4):
                t=bt+q*beat
                env_add(out,t,kick(),0.85); env_add(out,t+beat/2,hat(rng=rng,open_=True),0.2)
                if q in (1,3): env_add(out,t,snare(rng=rng),0.45)
                env_add(out,t+beat/4,hat(rng=rng),0.1); env_add(out,t+beat*3/4,hat(rng=rng),0.1)
            for q in range(8):
                bn=root if q%4 in (0,1) else (root+12 if q%4==2 else root+7)
                env_add(out,bt+q*beat/2,bass(mid(bn),beat*0.45),0.42)
            for off in (0.5,1.5,2.5,3.5):
                for c in ch: env_add(out,bt+off*beat,epiano(mid(c),beat*0.4),0.06)
            for k in range(8):
                if R.random()<0.6: env_add(out,bt+k*beat/2,vibes(mid(ch[0]+12+R.choice(PENT)),0.3),0.11)
    out=out[:int(dur*SR)]
    fi=int(1.5*SR); fo=int(3*SR); out[:fi]*=np.linspace(0,1,fi); out[-fo:]*=np.linspace(1,0,fo)
    out=np.tanh(out*1.3)
    return out/(np.abs(out).max()+1e-9)*0.3
def boundaries(mp4):
    raw=subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-i',mp4,'-vf','fps=4,scale=90:160,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(-1,160*90).astype(int); d=np.abs(np.diff(fr,axis=0)).mean(1)
    return [ (i+1)/4 for i,x in enumerate(d) if x>0.25 ]
def sfx(buf,t,kind='tick'):
    i0=int(t*SR); m=int(0.12*SR); tt=np.arange(m)/SR
    f=330 if kind=='tick' else 523
    w=np.sin(2*np.pi*f*tt)*np.exp(-tt*28)*0.09
    e=min(len(buf),i0+m)
    if e>i0: buf[i0:e]+=w[:e-i0]
def duration(mp4):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp4],capture_output=True,text=True).stdout)
def process(src,dst,style,seed):
    dur=duration(src); a=make_music(style,dur,seed)
    for t in boundaries(src): sfx(a,t)
    wav=dst+'.wav'; w=wave.open(wav,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',src,'-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','96k','-shortest','-movflags','+faststart',dst],check=True)
    os.remove(wav); return len(boundaries(src))
if __name__=='__main__':
    print(process(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])))
