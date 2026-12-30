"""parbaudi2.py [l…]: vai visi d2/mainitas.txt teksti tiešām ir datos (kartītes, Meksika, gramatika, vārdu saraksts)"""
import sys,json,re,os,glob
E='/home/claude/w/esv/';ES=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))+'/';st=lambda x:re.sub('[*_]','',x)
tot=0
for l in sys.argv[1:] or sorted(x for x in os.listdir(E) if os.path.exists(E+x+'/d2/mainitas.txt')):
    R={r[0]:r for r in json.load(open(E+l+'/d2/rindas.json'))};b={x.split('\t')[0]:x.split('\t')[4] for x in open(ES+f'lang/{l}/vardi.tsv').read().split('\n')[1:] if x}
    K={};bad=0;n_=0
    for m in re.finditer(r'(?m)^(\d+) \| .*\n   BIJA: .*\n   IR:   (.*)$',open(E+l+'/d2/mainitas.txt').read()):
        r=R[int(m[1])];t=m[2];n_+=1;f=r[1]
        if f=='vardi':ok=b[r[2]]==t
        else:
            p=ES+(f'variants/mx/nozimes/{l}.json' if f=='mx' else f'lessons/gramatika/{l}/{r[2].split("/")[0]}.json' if f=='gram' else '')
            if p==ES:
                c=[x for x in glob.glob(ES+f'cards/nozimes/{l}/*{f}*.json')+glob.glob(ES+f'cards/**/{l}/*{f}*.json',recursive=True)];p=c[0] if c else ''
            if p not in K:K[p]=json.dumps(json.load(open(p)),ensure_ascii=False) if p else ''
            q=json.dumps(st(t),ensure_ascii=False)[1:-1];ok=q in K[p] or json.dumps(t,ensure_ascii=False)[1:-1] in K[p]
        if not ok:bad+=1;print('NAV',l,m[1],f,r[4][:40],t[:90])
    tot+=n_;print(l,n_,'trūkst',bad)
print('kopā',tot)
