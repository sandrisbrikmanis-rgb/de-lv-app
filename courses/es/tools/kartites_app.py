"""Jaunās skaidrojošās kartītes darba versijai: python3 tools/kartites_app.py <izvades mape>
data/k-<l>.js = Spānijas kartītes, data/k-<l>-mx.js = tikai Meksikas atšķirības (ceļš → vērtība), data/k-es.js = kopīgais spāņu teksts. Teksts ar zīmēm *zils* _violets_. Pārbauda pret cards/nozimes/<l>/*.json un variants/mx/nozimes/<l>.json."""
import sys,os,re,json
OUT=os.path.abspath(sys.argv[1])+'/data/'; sys.argv=['x']
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mx_nozimes_buve as B
os.makedirs(OUT,exist_ok=True)
fmt=lambda s:re.sub(r'[*_]','',s)
def flat(r): return [r[3],*map(fmt,r[5]),*[fmt(y) for e in r[6] for y in e],*[y for c in r[7] for y in (c[0],c[1],c[2]+' – '+c[3])],*map(fmt,r[8]),*map(fmt,r[9])]
def flatj(k): return [k['translation'],*k['explanation'],*[y for e in k['examples'] for y in (e['es'],e['lv'])],*[c[n] for c in k['comparison'] for n in('word','meaning','example')],*k['tip'],*k['important']]
def w(n,v,d): open(OUT+n+'.js','w',encoding='utf-8').write(f'window.{v}='+json.dumps(d,ensure_ascii=False,separators=(',',':'))+';\n')
LV=B.X.load('lv'); Z=[f'{r[1]}|{r[2]}' for r in B.G if r[0]=='Z']
key=lambda k:(LV[k][0][2].strip(),re.sub(r'^(el/la|el|la|los|las) ','',k[1].lower()).translate(str.maketrans('áéíóúüñ','aeiouun')))
for l in sorted(os.listdir('variants/mx/nozimes')):
    l=l[:2]; T=B.X.load(l); o=[]
    for k in sorted(T,key=key):
        h,r=T[k]; lh,lr=LV[k]; es=[x.split(' = ') for x in lr['E']]; C=[x.split(' = ') for x in lr['C']]
        ev=[x[1] for x in es] if l=='lv' else r['E']; cc=[(c[1],c[2].split(' – ',1)[1]) for c in C] if l=='lv' else [x.split(' = ') for x in r['C']]
        o.append([k[0],lh[2].strip(),k[1],(lh[3] if l=='lv' else h[1]).strip(),lh[4].strip(),r['X'],[[a[0],b] for a,b in zip(es,ev)],[[a[0],b[0],a[2].split(' – ',1)[0],b[1]] for a,b in zip(C,cc)],r['T'],r['I']])
    J={}
    for f in os.listdir('cards/nozimes/'+l):
        if f.endswith('.json'): J.update({(k['id'],k['es']):k for k in json.load(open(f'cards/nozimes/{l}/{f}'))})
    assert len(o)==len(J)==1371,(l,len(o),len(J))
    for r in o: assert flat(r)==flatj(J[r[0],r[2]]),(l,r[2],[x for x in zip(flat(r),flatj(J[r[0],r[2]])) if x[0]!=x[1]][:2])
    if l=='bg': ES=[[r[0],r[1],r[2],r[4],[e[0] for e in r[6]],[[c[0],c[2]] for c in r[7]]] for r in o]; w('k-es','ES_KART_ES',ES)
    assert ES==[[r[0],r[1],r[2],r[4],[e[0] for e in r[6]],[[c[0],c[2]] for c in r[7]]] for r in o],l
    w('k-'+l,'ES_KART',[[r[3],r[5],[e[1] for e in r[6]],[[c[1],c[3]] for c in r[7]],r[8],r[9]] for r in o]); IX={(r[0],r[2]):i for i,r in enumerate(o)}
    R,_=B.salikt(l); M=json.load(open(f'variants/mx/nozimes/{l}.json')); m=[[q['id'],q['lvl'],q['es0'],q['v'],q['f'],q['x'],q['e'],q['c'],q['t'],q['i'],q['es']] for q in R.values()]
    assert M['nerada']==Z and len(m)==len(M['kartites'])==828
    for r,k in zip(m,M['kartites']): assert flat(r)==flatj(k) and r[2]==k['es'],(l,r[2])
    D={}
    def df(a,b,p,d):
        if isinstance(a,list):
            assert len(a)==len(b),p
            for i,(x,y) in enumerate(zip(a,b)): df(x,y,p+[i],d)
        elif a!=b: d['.'.join(map(str,p))]=b
    for r in m:
        i=IX[r[0],r[2]]; d={}; df(o[i],r[:10],[],d)
        if r[10]!=r[2]: d['10']=r[10]
        D[i]=d
    w('k-'+l+'-mx','ES_KART_MX',{'n':[IX[tuple(z.split('|'))] for z in Z],'c':D})
print('kartītes: 32 valodas, 1371 + 828/59; saskan ar cards/nozimes un variants/mx/nozimes')
