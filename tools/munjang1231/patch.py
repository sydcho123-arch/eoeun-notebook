import sys,hashlib,re
# 사용: patch.py <폴더> <반 m1a|e6b> <문제은행 주소>   — sets.js · index.html 을 그 자리에서 고침 (12-31 문장 만들기, 오답노트 patch 뒤에)
d,c,src=sys.argv[1:4];H=__file__.rsplit('/',1)[0]
CFG={'m1a':([('zg-mk-to','mk-to','to부정사'),('zg-mk-ger','mk-ger','동명사'),('zg-mk-con','mk-con','접속사')],'{e:3,n:7,h:5}','[60,80,100]'),
 'e6b':([('zg-mk-wh','mk-wh','의문사 + to+v'),('zg-mk-to','mk-to','to+v 명사적 용법'),('zg-mk-pn','mk-pn','대명사'),('zg-mk-mv','mk-mv','조동사')],'{e:5,n:7,h:3}','[75,95,115]'),
 'e5a':([('zg-mk-to','mk-to','to부정사'),('zg-mk-form','mk-form','문장 형식'),('zg-mk-con','mk-con','접속사'),('zg-mk-rp','mk-rp','관계대명사')],'{e:5,n:7,h:3}','[75,95,115]'),
 'e5b':([('zg-mk-wh','mk-wh','의문사'),('zg-mk-mv','mk-mv','조동사'),('zg-mk-cmp','mk-cmp','비교급 · 최상급')],'{e:5,n:7,h:3}','[75,95,115]'),
 'e6a':([('zg-mk-rp','mk-rp','관계대명사'),('zg-mk-what','mk-what','관계대명사 What'),('zg-mk-wh','mk-wh','의문사'),('zg-mk-form','mk-form','4형식 · 5형식')],'{e:5,n:7,h:3}','[75,95,115]'),
 'm1b':([('zg-mk-to','mk-to','to부정사'),('zg-mk-con','mk-con','접속사'),('zg-mk-mv','mk-mv','조동사')],'{e:3,n:7,h:5}','[60,80,100]'),
 'm1c':([('zg-mk-to','mk-to','to부정사'),('zg-mk-con','mk-con','접속사')],'{e:3,n:7,h:5}','[60,80,100]')}[c]
s=open(d+'/sets.js').read()
if 'function mkShow' in s: sys.exit('이미 있음')
def R(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
g=open(H+'/grade.js').read();g=re.sub(r"if\(typeof module.*\n?",'',g)
J='var MKSRC="%s",MKN15=%s,MKTL=%s,MKCFG=[%s];\n'%(src,CFG[1],CFG[2],','.join('{id:"%s",k:"%s",t:"%s"}'%x for x in CFG[0]))+g+open(H+'/mk.js').read()
s=R(s,"window.__qzTabRender=tabRender;tabRender();",J+"window.__qzTabRender=tabRender;tabRender();")
s=R(s,"if(S.on)return onDraw(S);","if(S.on)return onDraw(S);if(S.mk)return mkDraw(S);")
s=R(s,"if(it.w){showW(S,it,h,q,r,nx);return}","if(it.mk){mkShow(it,h,r,nx);return}if(it.w){showW(S,it,h,q,r,nx);return}")
s=R(s,"(full===25?18:Math.ceil(full*.8))","(full===25?18:S.mk?11:Math.ceil(full*.8))")
s=R(s,'function grade(s,n){','function grade(s,n){if(n===15)return s>=15?"perfect":s>=13?"better":s>=11?"good":"again";/* 12-31 문장 만들기 */')
s=R(s,"if(qMode===5){onRender(box)}","if(qMode===6){mkRender(box)}else if(qMode===5){onRender(box)}")
s=R(s,'if(q5)q5.setAttribute("aria-pressed",String(qMode===5))}','if(q5)q5.setAttribute("aria-pressed",String(qMode===5));var q6=document.getElementById("qm6");if(q6)q6.setAttribute("aria-pressed",String(qMode===6))}')
open(d+'/sets.js','w').write(s);i=open(d+'/index.html').read()
h=hashlib.sha256(s.encode()).hexdigest()[:10];i,n=re.subn(r'sets\.js\?v=[0-9a-f]{10}','sets.js?v='+h,i);assert n>=1;open(d+'/index.html','w').write(i);print('ok',d,c)
