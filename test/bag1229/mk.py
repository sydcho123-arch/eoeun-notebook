import shutil,os
A="window.__bst=function(){return BT};"
for c in os.listdir('live'):
    for tag,src in (('old','live'),('new','up')):
        d=f't/{c}_{tag}';shutil.copytree(f'/home/claude/d1228/t/{c}_new',d,dirs_exist_ok=True)
        for f in os.listdir(f'{src}/{c}'): shutil.copy(f'{src}/{c}/{f}',d)
        g=f'{d}/'+('index.html' if c=='h2a' else 'game.js');s=open(g,encoding='utf-8').read();assert s.count(A)==1
        open(g,'w',encoding='utf-8').write(s.replace(A,A+"window.__ev=function(s){return eval(s)};"))
