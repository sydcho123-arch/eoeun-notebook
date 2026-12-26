import json,sys
for n in sys.argv[1:]:
    print('##',n)
    for i,x in enumerate(json.load(open(n+'.json'))):
        if x.get('w'):continue
        print(i,x['q'].replace('\n',' / '),'|',' '.join('①②③④⑤'[k]+o for k,o in enumerate(x['o'])))
