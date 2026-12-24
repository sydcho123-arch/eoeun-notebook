import sys,re,hashlib,json
mode,src,dst=sys.argv[1:4]
P=['b01230993df652f67bcb70e9efc58d8a','f8b8a9c33a2cdca4c06002f2ceb0767b','55f4f77e6c044262a509bbda806bde23','a93021cee41bac25fe2618872e6804aa','37404994ed312042f76d1f04a99ae6ff','19656c09598d9daa8308f343c6419eeb']
MV,PO='5b7895d7d2759f99bc3de54118b1593d','cc0bd79bca1bae7455d57a351435ea73'
u=(lambda i,ext:'/_blob/'+i) if mode=='art' else (lambda i,ext:'a/'+i+'.'+ext)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
KEY='m.v — may / will / be going to'; D='2026-12-24'
d=open(src+'/data.js',encoding='utf-8').read(); assert D not in d
a='],"blocks":'; assert d.count(a)==1
d=d.replace(a,','+J({"date":D,"title":"<m.v - may · will · be going to>","topic":"조동사(m.v)","seq":6,"pages":[u(i,"png") for i in P]})+a)
s=open(src+'/sets.js',encoding='utf-8').read(); assert 'e6a-1224' not in s
items=json.load(open('/home/claude/e6a1224/q/items.json')); assert len(items)==145
st=J({"link":D+"|"+KEY,"title":KEY+" 20문제","sub":"허가 · 추측 · 미래 (즉흥적 / 계획적)","id":"e6a-1224-18","items":items})
a2='}];\n/* 12-22 선생님: 문제 오류 점검'; assert s.count(a2)==1; s=s.replace(a2,'},'+st+a2[1:])
h=open(src+'/index.html',encoding='utf-8').read(); k='var REVIEWS=['; assert h.count(k)==1
h=h.replace(k,k+J({"d":D,"kind":"조동사","title":KEY,"len":"2분 59초","video":u(MV,'mp4'),"poster":u(PO,'png')})+',')
hv=hashlib.sha256(s.encode()).hexdigest()[:10]; m=re.findall(r'sets\.js\?v=[0-9a-f]+',h); assert len(m)==1; h=h.replace(m[0],'sets.js?v='+hv)
for n,t in (('data.js',d),('sets.js',s),('index.html',h)): open(dst+'/'+n,'w',encoding='utf-8').write(t)
print('ok',mode)
