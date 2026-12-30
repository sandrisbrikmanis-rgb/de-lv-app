"""es_sync.py: spāņu nodarbību i18n/<l>.json saskaņo ar uzbūvētajiem failiem (LV teksti mainīti pēc tulkošanas, uzbūvētie laboti tieši)."""
import json,os,sys,collections
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));import lesson_i18n as M
ES=os.path.abspath(M.ES)
lv=json.load(open(M.I18N+'/lv.json')) if os.path.exists(M.I18N+'/lv.json') else {};LL=[f[:-5] for f in sorted(os.listdir(M.I18N)) if f!='lv.json' and f.endswith('.json')]
def par(a,b,o,p=''):
    if isinstance(a,dict):
        if not isinstance(b,dict) or a.keys()!=b.keys():o['__uzb'].append(p);return
        for k in a:
            if k in M.FIELDS and isinstance(a[k],str) and a[k]:o[M.fkey(a[k],k)].append(b[k])
            else:par(a[k],b[k],o,p+'/'+k)
    elif isinstance(a,list):
        if len(a)!=len(b):o['__uzb'].append(p);return
        for i,(x,y) in enumerate(zip(a,b)):par(x,y,o,p+f'[{i}]')
    elif a!=b:o['__es'].append((p,a,b))
def pilns(l,d):
    """i18n ar trūkstošajām atslēgām, paņemtām no uzbūvētajiem failiem"""
    o=collections.defaultdict(list)
    for f,dst in M.files():
        par(M.split_ids(json.load(open(f)),f),json.load(open(os.path.join(ES,dst.format(l=l),os.path.basename(f)))),o,os.path.basename(f))
    d=dict(d)
    for k in lv:
        if k not in d:assert len(set(o[k]))==1,(l,k,o[k]);d[k]=o[k][0]
    return d
if __name__=='__main__':
  for l in LL:
    d=json.load(open(f'{M.I18N}/{l}.json'));o=collections.defaultdict(list)
    for f,dst in M.files():
        g=os.path.join(ES,dst.format(l=l),os.path.basename(f))
        par(M.split_ids(json.load(open(f)),f),M.split_ids(json.load(open(g)),g) if 0 else json.load(open(g)),o,os.path.basename(f))
    u=o.pop('__uzb',[]);es=o.pop('__es',[]);es=[x for x in es if not x[0].endswith('/id')]
    tr=[k for k in lv if k not in d];nav=[k for k in tr if k not in o];ats=[k for k in lv if k in d and k in o and set(o[k])!={d[k]}];daz=[k for k in o if len(set(o[k]))>1]
    print(l,'trūkst',len(tr),'nav arī uzb.',len(nav),'uzbūve',u[:3],'es',len(es),'atšķiras',len(ats),'dažādi',len(daz))
    if len(sys.argv)>1 and l==sys.argv[1]:
        for k in ats[:40]:print('  A',lv[k],'| i18n:',d[k],'| uzb:',set(o[k]))
        for k in tr[:80]:print('  T',lv[k],'|',set(o[k]))
        print(es[:4])
