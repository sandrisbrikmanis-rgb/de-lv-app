"""Spāņu kursa tulkojumu pārbaude vārdnīcās (31 valoda): kopīgā daļa. Dati (repo NELIKT): /home/claude/w/lib/<l>/*.sqlite un vardi.tsv no lietotāja bibliotēkas, /home/claude/cache/<l>/*.dic."""
import re,os,sys,json,glob,sqlite3,subprocess,functools,unicodedata,collections
W='/home/claude/w/';ES=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))+'/';EN='/home/claude/de-lv-app/courses/en/'
BIB='/mnt/user-data/uploads/X - Orbiglot/Biblioteka/';D='/home/claude/w/esv/'
sys.dont_write_bytecode=True;sys.path.insert(0,ES+'tools');import lesson_i18n as M
VAL=dict(bg='bulgāru',bs='bosniešu',cs='čehu',da='dāņu',de='vācu',en='angļu',et='igauņu',fi='somu',fr='franču',gr='grieķu',hr='horvātu',hu='ungāru',it='itāļu',lb='luksemburgiešu',lt='lietuviešu',mk='maķedoniešu',nb='norvēģu bokmål',nl='nīderlandiešu',nn='norvēģu nynorsk',pl='poļu',pt='portugāļu',ro='rumāņu',ru='krievu',sk='slovāku',sl='slovēņu',sq='albāņu',sr='serbu (latīņu raksts)',sv='zviedru',tr='turku',uk='ukraiņu')
VAL['is']='islandiešu'
LET=r"[^\W\d_]";TK=re.compile(rf"{LET}+(?:[-’']{LET}+)*")
def low(w,l):
    w=unicodedata.normalize('NFC',w).replace('’',"'")
    if l=='tr':w=w.replace('İ','i').replace('I','ı')
    if l in('ru','uk','bg'):w=unicodedata.normalize('NFC',unicodedata.normalize('NFD',w).replace('\u0301',''))
    return w.lower()
def clean(t):return re.sub(r'\s+',' ',re.sub(r'\*[^*]*\*',' ',t).replace('_',''))
def units():
    """nodarbības un lapas: [nr, atslēga, vieta, lauks, spāņu, latviešu]"""
    U=collections.OrderedDict()
    for f,_ in M.files():
        d=M.split_ids(json.load(open(f)),f);b=os.path.basename(f)[:-5].replace('lesson-','L').replace('page-','P-');b=('MX ' if '/mx/' in f else '')+b
        def go(x,es,i):
            if isinstance(x,dict):
                e=x.get('es') or x.get('answer') or '';e=e if isinstance(e,str) else ' / '.join(map(str,e));i=x.get('id') or x.get('key') or i
                for k,v in x.items():
                    if k in M.FIELDS and isinstance(v,str) and v:U.setdefault(M.fkey(v,k),(b+' '+str(i),k,e,re.sub(r'^id\|[^|]*\|','',v)))
                    else:go(v,e,i)
            elif isinstance(x,list):
                for v in x:go(v,es,i)
        go(d,'','')
    return [(n,k)+v for n,(k,v) in enumerate(U.items(),1)]
class Val:
    def __init__(s,l):
        s.l=l;s.db={t:sqlite3.connect(f'{W}lib/{l}/{t}.sqlite') if os.path.exists(f'{W}lib/{l}/{t}.sqlite') else None for t in('formas','vardnica','tulkojumi')}
        s.lib=collections.defaultdict(list);p=BIB+l.upper()+'/vardi.tsv'
        if os.path.exists(p):
            for r in open(p,encoding='utf8').read().split('\n')[1:]:
                r=r.split('\t')
                if len(r)<10:continue
                ok=r[8].startswith('pārbaud');s.lib[s.low(r[0])].append((ok,r[4],r[5],r[9],r[2]))
                if ok:
                    for f in r[3].split(','):
                        f=s.low(f.strip())
                        if f:s.lib[f].append((ok,'','','forma: '+r[0],r[2]))
        s.hc={}
    def low(s,w):return low(w,s.l)
    def toks(s,t):return TK.findall(clean(t))
    @functools.lru_cache(None)
    def kurss(s):
        t=''.join(open(p).read() for p in glob.glob(EN+f'cards/tulk/{s.l}/*.txt'));p=EN+f'lessons/i18n/{s.l}.json'
        if os.path.exists(p):t+=' '.join(json.load(open(p)).values())
        return {s.low(w) for w in s.toks(t)}
    @functools.lru_cache(None)
    def lem(s,w):
        w=s.low(w);o=[w]
        if s.db['formas']:
            for v in {w,w[:1].upper()+w[1:]}:o+=[s.low(x) for (x,) in s.db['formas'].execute('select distinct lemmas.l from formas join lemmas on lemmas.id=formas.l where f=?',(v,))]
        o+=[a[3][7:].lower() for a in s.lib.get(w,()) if a[3].startswith('forma: ')]
        return tuple(dict.fromkeys(o))
    def hun(s,ws):
        """Hunspell/Voikko: kuri vārdi NAV pazīstami"""
        ws=[w for w in dict.fromkeys(ws) if w not in s.hc]
        if ws:
            if s.l=='fi':
                try:
                    import libvoikko;v=libvoikko.Voikko('fi');bad={w for w in ws if not v.spell(w)}
                except Exception:
                    k={x.split(';')[0].strip().lower() for x in open('/home/claude/cache/fi/kotus-sanalista.txt')};bad={w for w in ws if w.lower() not in k}
            else:
                P=[p for p in glob.glob(f'/home/claude/cache/{s.l}/*.dic') if '_US' not in p and 'frami' not in p];bad=set(ws)
                for p in P:bad&=set(subprocess.run(['hunspell','-i','utf-8','-d',p[:-4],'-l'],input='\n'.join(ws),capture_output=True,text=True,env={**os.environ,'LC_ALL':'C.UTF-8'}).stdout.split('\n'))
            for w in ws:s.hc[w]=w not in bad
        return s.hc
    def rakst(s,w):
        """avotu burti: B bibliotēkā pārbaudīts, K angļu kursā (pārbaudīts teksts), H Hunspell/Voikko, F locījumu tabula"""
        q=s.low(w);o=''
        if any(a[0] for a in s.lib.get(q,())):o+='B'
        if q in s.kurss():o+='K'
        if s.hun([w])[w] or s.hun([w.lower()])[w.lower()]:o+='H'
        if len(s.lem(w))>1 or (s.db['formas'] and s.db['formas'].execute('select 1 from lemmas where l=?',(q,)).fetchone()):o+='F'
        return o
    def sk(s,w,z=220):
        """skaidrojumi angliski/latviski"""
        o=[]
        for x in s.lem(w)[:4]:
            if s.db['vardnica']:
                g=[f"{(d or '')[:4]} {k}".strip()[:90] for d,k in s.db['vardnica'].execute('select dz,sk from nozimes where v=? or v=? limit 4',(x,x[:1].upper()+x[1:]))]
                if g:o.append(f'[{x}] '+'; '.join(g))
            n=[a[1] for a in s.lib.get(x,()) if a[1] and a[0]]
            if n:o.append(f'{x} = LV '+' / '.join(dict.fromkeys(n[:3])))
        return ' ¦ '.join(o)[:z*2]
    @functools.lru_cache(None)
    def en2l(s,en):
        if not s.db['tulkojumi']:return set()
        o=set()
        for (t,) in s.db['tulkojumi'].execute('select es from no_en where en=?',(en,)):o.add(s.low(re.sub(r'\([^)]*\)','',t)).strip())
        if s.db['vardnica']:
            pass
        return o
ESD=sqlite3.connect(W+'lib/es/vardnica.sqlite');ESF=sqlite3.connect(W+'lib/es/formas.sqlite')
ART={'el','la','los','las','un','una','unos','unas'}
@functools.lru_cache(None)
def es_lem(e):
    e=re.sub(r'\([^)]*\)|[¿?¡!.,…]','',e.lower()).strip();t=e.split()
    while len(t)>1 and t[0] in ART:t=t[1:]
    e=' '.join(t);o=[e]
    if len(t)==1:o+=[x for (x,) in ESF.execute('select distinct lemmas.l from formas join lemmas on lemmas.id=formas.l where f=?',(e,))]
    return tuple(dict.fromkeys(o))
@functools.lru_cache(None)
def es_en(e):
    """spāņu vārds → angļu skaidrojumi"""
    o=[]
    for x in es_lem(e):o+=[k for (k,) in ESD.execute("select sk from nozimes where v=? and a='en'",(x,))]
    return tuple(o)
def en_keys(e):
    K=set()
    for g in es_en(e):
        for p in re.split(r'[;,/]',re.sub(r'\([^)]*\)','',g)):
            p=re.sub(r'^(to be|to|a|an|the) ','',p.strip().lower())
            if p and len(p.split())<=3:K.add(p)
    return K
