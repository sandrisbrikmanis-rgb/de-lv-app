"""Kielitoimiston sanakirja (Kotus), pa vienam vārdam, ar kešu un pauzi. Lieto: python3 kts.py kirja leija …
Keša mape: $KTS_KESS vai /home/claude/w/fi/kts (repo NELIKT). Ja lapa prasa cilvēka pārbaudi vai atsaka (401/403/429): APSTĀTIES, neapiet."""
import sys,os,json,re,time,urllib.request,urllib.parse,urllib.error
B='https://www.kielitoimistonsanakirja.fi/api/'
K=os.environ.get('KTS_KESS','/home/claude/w/fi/kts');T=None;PAUZE=1.0;NAVM=[]
def _get(p,h={}):
    r=urllib.request.Request(B+p,headers={'Accept':'application/json',**h})
    try:
        with urllib.request.urlopen(r,timeout=30) as f:return json.loads(f.read().decode() or 'null')
    except urllib.error.HTTPError as e:
        if e.code==404:return []
        sys.exit(f'KTS atteica: {e.code}. Apstājies, neapej.')
def mekle(w):
    """neapstrādāta atbilde (saraksts; tukšs = vārda nav)"""
    global T
    os.makedirs(K,exist_ok=True);f=os.path.join(K,urllib.parse.quote(w,safe='')+'.json')
    if os.path.exists(f):return json.load(open(f))
    if os.environ.get('KTS_TIKAI_KESS','1')=='1':return NAVM  # 2026-12-28: KTS atteica ar 429; ar tīklu tikai KTS_TIKAI_KESS=0, VIENS darbs, garākas pauzes
    if not T:T=_get('auth/anon-login')['access_token']
    time.sleep(PAUZE)
    d=_get('search/api/v1/search?keyword='+urllib.parse.quote(w),{'Authorization':'Bearer '+T})
    json.dump(d,open(f,'w'),ensure_ascii=False);return d
def _t(x):return re.sub(r'\s+',' ',re.sub('<[^>]*>','',x or '')).replace('\u00ad','').strip()
def isi(w):
    """[(šķirkļa vārds, [(nozīmes nr., atzīmes, skaidrojums, piemēri)], {locījums: forma})]"""
    out=[]
    for e in mekle(w) or []:
        N=[]
        def iet(S,p=''):
            for s in S:
                n=p+str(s.get('senseNum') or '');d=' '.join(_t(x['definition']) for x in s.get('definitions',[]))
                a=' '.join(filter(None,[_t(s.get('senseName'))]+[_t(str(r.get('name',r) if isinstance(r,dict) else r)) for r in s.get('registers',[])]))
                N.append((n,a,d,[_t(x['text']) for x in s.get('examples',[])]));iet(s.get('senses',[]),n+'.')
        iet(e.get('senses',[]))
        F={(_t(g.get('name'))+' '+_t(u.get('name'))+' '+_t(f['name'])).strip():_t(', '.join(f['value'])) for g0 in e.get('inflection_groups',[]) for g in g0.get('groups',[]) for u in g.get('subgroups',[]) for f in u.get('forms',[])}
        out.append((_t(e.get('headword')),N,F))
    return out
if __name__=='__main__':
    for w in sys.argv[1:]:
        r=isi(w);print('==',w,'' if r else 'NAV')
        for h,N,F in r:
            print(' #',h)
            for n,a,d,P in N:print('  ',n,a,'|',d,'|',' ¦ '.join(P)[:300])
            print('   loc.:','; '.join(f'{k} {v}' for k,v in list(F.items())[:16]))
