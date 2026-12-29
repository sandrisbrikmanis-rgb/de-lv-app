"""Kopīgā daļa visām valodām. Valoda: vides mainīgais L vai set_l(). Darba mape /home/claude/w; dati lib/<l> (bibliotēkas zip), dl/ (kop/dl.py), fq/, vd/ (lietotāja vārdnīcas), <l>/k.sqlite (kop/taisi.py)."""
import re,os,sys,json,glob,sqlite3,subprocess,functools,unicodedata,collections
W='/home/claude/w/';R='/home/claude/de-lv-app/courses/en/';os.chdir(W);sys.dont_write_bytecode=True
VAL=dict(sv='zviedru',ro='rumāņu',gr='grieķu',tr='turku',cs='čehu',uk='ukraiņu',pl='poļu',nl='nīderlandiešu',pt='portugāļu',it='itāļu',fr='franču',es='spāņu',ru='krievu',de='vācu')
HUN=dict(sv='sv_SE',ro='ro_RO',gr='el_GR',tr='tr_TR',cs='cs_CZ',uk='uk_UA',pl='pl_PL',nl='nl_NL',pt='pt_PT',it='it_IT',fr='fr_FR',es='es_ES',ru='ru_RU',de='de_DE')
ED=dict(gr='el',tr='tr',cs='cs',pl='pl',nl='nl',pt='pt',it='it',fr='fr',es='es',ru='ru',de='de')
ART=dict(sv='en ett den det de att sig',ro='a se un o al ai ale cel cea',gr='ο η το οι τα ένας μια μία ένα τον την του της των τους τις να',tr='bir',cs='se si',uk='ся',pl='się',nl='de het een te zich',pt='o a os as um uma uns umas se',it='il lo la i gli le un uno una',fr='le la les un une des se de du',es='el la los las un una unos unas se',ru='',de='der die das den dem des ein eine einen einem einer sich zu')
LET=r"[^\W\d_]"
AP="'’"
def tokre(l):
    if l in('it','fr'):return re.compile(rf"{LET}+(?:-{LET}+)*(?:[{AP}](?=\w))?")
    return re.compile(rf"{LET}+(?:[-{AP}]{LET}+)*")
def lower(w,l):
    w=w.replace('’',"'")
    if l=='tr':w=w.replace('İ','i').replace('I','ı')
    if l=='ro':w=w.replace('ş','ș').replace('ţ','ț').replace('Ş','ș').replace('Ţ','ț')
    if l in('ru','uk'):w=unicodedata.normalize('NFC',unicodedata.normalize('NFD',w).replace('\u0301',''))
    return w.lower()
def clean(t):return re.sub(r'\*[^*]*\*',' ',re.sub(r'\{[^}]*\}',' ',t)).replace('_','')
def cards(l):
    for f in [f for f in sorted(glob.glob(R+f'cards/tulk/{l}/*.txt')) if os.path.basename(f)!='ok.txt']:
        en=''
        for n,s in enumerate(open(f),1):
            if not re.match(r'[@XECTI] ',s):continue
            s=s.rstrip('\n');b=os.path.basename(f)[:-4]
            if s[0]=='@':en,_,h=s[2:].partition(' | ');en=en.strip();yield b,n,'@',en,h
            else:yield b,n,s[0],en,s[2:]
@functools.lru_cache(None)
def LSN():
    sys.path.insert(0,R+'tools');import lesson_i18n as M;return M
def lessons(l):
    M=LSN();d=json.load(open(R+f'lessons/i18n/{l}.json'))
    for i,t,(n,en) in M.order():yield 'nod',i,'L',en,d.get(M.key(t),''),t
ENG=re.compile(r"[a-z]")
def norm(e):return re.sub(r'\s+',' ',re.sub(r'^(to be|to|be|a|an|the|some) ','',re.sub(r'\([^)]*\)|\*|_','',e.lower()).replace('’',"'").strip(' .!?…,'))).strip()
class Val:
    def __init__(s,l):
        s.l=l;s.TK=tokre(l);s.D=W+l+'/';os.makedirs(s.D,exist_ok=True);s.K=sqlite3.connect(s.D+'k.sqlite',timeout=60);s.art=set(ART[l].split());s.low=functools.partial(lower,l=l)
    def toks(s,t):return s.TK.findall(clean(t))
    @functools.lru_cache(None)
    def lem(s,w):
        w=s.low(w);o=[x[0] for x in s.K.execute('select distinct l from f where f=?',(w,))]
        return tuple(dict.fromkeys(([w] if s.K.execute('select 1 from d where w=? limit 1',(w,)).fetchone() else [])+o)) or (w,)
    @functools.lru_cache(None)
    def defs(s,w):return s.K.execute('select src,pos,dz,g,t from d where w=? order by rowid',(s.low(w),)).fetchall()
    def key(s,m):
        """nozīmes teksts bez artikula un iekavām"""
        t=[s.low(x) for x in s.TK.findall(re.sub(r'\([^)]*\)|[*_]','',m))]
        while len(t)>1 and t[0].rstrip("'") in s.art|{'l','d','un','s','dell','all','qu'}:t=t[1:]
        while len(t)>1 and t[-1] in('se','si','się','sig','zich') and s.l in('cs','pl','sv','nl'):t=t[:-1]
        return ' '.join(t)
    @functools.lru_cache(None)
    def tr(s,en):
        o=collections.defaultdict(set)
        for t,src in s.K.execute('select t,src from e where en=?',(norm(en),)):o[t].add(src)
        return o
    @functools.lru_cache(None)
    def hits(s,en,m):
        """avoti, kas apstiprina, ka angļu en = m"""
        k=s.key(m);T=s.tr(en);z=set(T.get(k,()))
        if ' ' not in k:
            L=set(s.lem(k))|{k}
            for t,v in T.items():
                if ' ' not in t and (t in L or L&set(s.lem(t))):z|=v
        else:
            ks=[set(s.lem(x)) for x in k.split()]
            for t,v in T.items():
                q=t.split()
                if len(q)==len(ks) and all(set(s.lem(x))&y for x,y in zip(q,ks)):z|=v
        return tuple(sorted(z))
    @functools.lru_cache(None)
    def fq(s,w):
        r=s.K.execute('select n from q where w=?',(s.low(w),)).fetchone();return r[0] if r else 0
    @functools.lru_cache(None)
    def rakst(s,w):
        r=s.K.execute('select r from r where w=?',(s.low(w),)).fetchone();return r[0] if r else ''
    @functools.lru_cache(None)
    def web(s,w):
        r=s.K.execute('select ok,t from web where w=?',(s.low(w),)).fetchone();return r
    def expl(s,m,z=260):
        k=s.key(m);o=[]
        C=([k] if ' ' in k else [])+k.split()[:4]
        for w in C:
            if ' ' in k and w!=k and w in s.art:continue
            best='';L=s.lem(w) if ' ' not in w else (w,)
            for l_ in L[:3]:
                x=s.sk(l_,z)
                if x and l_ not in best:best+=(' ¦ ' if best else '')+l_+' = '+x
            if best:o.append(best[:z*2])
            elif ' ' not in w:o.append(w+' = NAV')
        return ' ;; '.join(o)
    def sk(s,w,z=260):
        q=s.web(w);o=[]
        if q and q[0] and q[1]:o.append('['+NORM.get(s.l,'norma')+'] '+q[1][:z])
        by=collections.OrderedDict()
        for src,pos,dz,g,t in s.defs(w):by.setdefault(src,[]).append((pos+' ' if pos else '')+g[:110]+(f' [{t[:40]}]' if t else ''))
        for src,G in by.items():o.append(f'[{src}] '+'; '.join(G[:4])[:z])
        return ' '.join(o)[:z*2]
NORM=dict(ro='DEX',gr='Triantafyllidis',cs='SSJČ',uk='СУМ',nl='Woordenlijst',fr='TLFi/Académie',sv='SAOL/SO')
