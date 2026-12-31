import re,glob,os,shutil,json
P='/home/claude/';HK='window.__qzTabRender=tabRender;tabRender();'
L={}
for f in glob.glob(P+'*/_blob/*')+glob.glob(P+'*/*/_blob/*')+glob.glob(P+'*/*/*/_blob/*')+glob.glob(P+'eoeun-*/a/*.json')+glob.glob(P+'on5/blob/*'):
    '/T/' in f or L.setdefault(os.path.basename(f).split('.')[0],f)
std=open(P+'b1228/q/items.json').read()
for c in ('e5a','e5b','e6a','m1b','m1c'):
    D=P+'o1231/T/'+c;shutil.rmtree(D,1);shutil.copytree(P+'m1230/S/'+c,D)
    for x in ('index.html','game.js','sets.js'):shutil.copy(P+f'on5/{c}/out/{x}',D)
    s=open(D+'/sets.js').read();assert s.count(HK)==1
    hook='window.__ev2=function(s){return eval(s)};'
    open(D+'/sets.js','w').write(s.replace(HK,hook+HK))
    ids=set(re.findall(r"/_blob/([0-9a-f]{32})",s));no=[]
    for i in ids:
        f=L.get(i)
        if f:shutil.copy(f,D+'/_blob/'+i)
        else:
            k=s.index(i);js='XMLHttpRequest' in s[max(0,k-60):k]
            if js:open(D+'/_blob/'+i,'w').write(std)
            no.append((i[:8],'문제칸 대신채움' if js else s[max(0,k-50):k]))
    print(c,len(ids),'없는 것',len(no),[x for x in no if '대신' in x[1]],[x for x in no if '대신' not in x[1]][:3],hook[:80])
