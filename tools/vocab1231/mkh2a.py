# 고2A(선생님 전용)에 단어 칸: python3 mkh2a.py <지금 index.html> <단어표> <나갈 폴더>
import sys,os,subprocess,shutil
P='/home/claude/eoeun-notebook/tools/';src,vl,out=sys.argv[1:4]
shutil.rmtree(out,1);os.makedirs(out);t=out+'_t';shutil.rmtree(t,1);os.makedirs(t);shutil.copy(src,t+'/game.js')
subprocess.run([sys.executable,P+'ondap1231/zgrew.py',t]);s=open(t+'/game.js',encoding='utf-8',newline='').read();shutil.rmtree(t)
def R(a,b):
    global s
    if b in s:return
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R('function grade(s,n){return s>=n','function grade(s,n){if(n===25)return s>=24?"perfect":s>=22?"better":s>=18?"good":"again";return s>=n')
R('var qpass=score>=Math.ceil(full*.8);','var qpass=score>=(full===25?18:Math.ceil(full*.8));')
open(out+'/index.html','w',encoding='utf-8',newline='').write(s)
subprocess.run([sys.executable,P+'vocab1231/patch.py',out,vl],check=True)
