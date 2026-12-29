import re,hashlib,glob
F='/tmp/claude-tool-results/a2c243a6-2044-59ed-a276-80c0123cb94a/';B=open('/home/claude/k1229/block.js',encoding='utf-8').read()
A='/* 12-28 23:28 선생님: 중1 A반 정시윤'
import os
for s0,h0,d in ((glob.glob(F+'*f6d644ad.js')[0],glob.glob(F+'*cb5af974.html')[0],'up'),('/home/claude/eoeun-m1a/sets.js','/home/claude/eoeun-m1a/index.html','git')):
    s=open(s0,encoding='utf-8').read();h=open(h0,encoding='utf-8').read();assert s.count(A)==1 and 'gift1229dw' not in s
    s=s.replace(A,B+A);m=re.findall(r'sets\.js\?v=[0-9a-f]+',h);assert len(m)==1;h=h.replace(m[0],'sets.js?v='+hashlib.sha256(s.encode()).hexdigest()[:10])
    os.makedirs(d,exist_ok=True);open(d+'/sets.js','w',encoding='utf-8').write(s);open(d+'/index.html','w',encoding='utf-8').write(h)
