import json,sys
f,idx,seq,les,hw=sys.argv[1:6]; idx=int(idx); hw=hw.replace('\\n','\n')
d=open(f,encoding='utf-8').read(); a='{"index":%d,"sessions":['%idx; assert d.count(a)==1; i=d.index(a)+len(a); j=d.index(']}]',i); assert '2026-12-28' not in d[i:j] and '"index"' not in d[i:j]
d=d[:j]+','+json.dumps({"seq":int(seq),"date":"2026-12-28","lesson":les,"homework":hw},ensure_ascii=False,separators=(',',':'))+d[j:]; open(f,'w',encoding='utf-8').write(d)
