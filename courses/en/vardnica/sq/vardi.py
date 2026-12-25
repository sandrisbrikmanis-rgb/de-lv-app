"""Biblioteka/SQ/vardi.tsv: visi kursa vārdi ar godīgu statusu (biblioteka-plans.md, 3. punkts). Pirms tam: sqtok.py, lem.py, saraksti.py (atjauno lem/how)."""
from sqan import *
from paradigma import gen
ST=str.maketrans('áéíóúýÁÉÍÓÚÝ','aeiouyAEIOUY')
DAT='2026-12-25';OUT='/home/claude/w/bib/SQ/vardi.tsv';K='/home/claude/w/kt/sq/'
W=json.load(open(D+'W.json'));AL=json.load(open(D+'al.json'))
VF={}
for p in (K+'vard1-avoti.tsv',K+'claude-avoti.tsv'):
    if os.path.exists(p):
        for s in open(p):
            x=s.rstrip('\n').split('\t')
            if len(x)>2:VF[N(x[0].strip())]=(x[1].strip(),x[2].strip())
PV='pārbaudīts vārdnīcā'
VS=[('emër i gjinisë mashkullore','lietvārds','m'),('emër i gjinisë femërore','lietvārds','f'),('mbiemër','īpašības vārds',''),('ndajfolje','apstākļa vārds',''),('folje','darbības vārds',''),('parafjalë','prievārds',''),('përemër','vietniekvārds',''),('numëror','skaitļa vārds',''),('lidhëz','saiklis',''),('pasthirrm','izsauksmes vārds',''),('pjesëz','partikula',''),('emër','lietvārds','')]
WP={'noun':'lietvārds','verb':'darbības vārds','adj':'īpašības vārds','adv':'apstākļa vārds','prep':'prievārds','pron':'vietniekvārds','num':'skaitļa vārds','conj':'saiklis','intj':'izsauksmes vārds','particle':'partikula','name':'īpašvārds','phrase':'izteiciens'}
WGEN={}
for l in open('/home/claude/w/src/kaikki.org-dictionary-Albanian.jsonl'):
    d=json.loads(l);e=(d.get('head_templates') or [{}])[0].get('expansion','');m=re.search(r' (m|f|n)\b',e)
    if m:WGEN.setdefault((d['word'].lower(),d['pos']),m[1])
# GRUPA: neatrasto formu pamatforma (fjale.al -> Vikivārdnīcas formas -> galotņu likumi starp pašiem neatrastajiem)
import lem as LM
KF=collections.defaultdict(list)
for l in open('/home/claude/w/src/kaikki.org-dictionary-Albanian.jsonl'):
    d=json.loads(l)
    for f in d.get('forms',[]):
        if not set(f.get('tags',[]))&{'table-tags','inflection-template','romanization'}:KF[f['form'].lower().split(' ')[-1]].append(d['word'].lower())
UN={N(w) for w in W if N(w) not in L};cnt=collections.Counter()
for w in sorted(UN,key=len):
    if all(x[:1].isupper() for x in W if N(x)==w) and w not in KF:continue
    a=AL.get(w)
    if a and len(a[0])>3 and a[0]!=w:L[w]=[a[0]];continue
    k=[x for x in KF.get(w,[]) if x!=w and len(x)>2 and x in G and x[:3]==w[:3] and not any(g[0]=='verb' for g in G[x])]
    if w in G:continue
    if k:L[w]=[k[0]];continue
    c=[x for x in LM.cands(w) if x in UN and len(x)>3]
    m=re.match(r'^(.+?)(oi|on|ova|ove|uan|ohet|ohen|ohem|uar|oni|ojnë|ojmë|onte|ojë|osh|onin)$',w)
    if m and (m[1]+'oj' in UN or m[1]+'oj' in G):c=[m[1]+'oj']
    if c:L[w]=[c[0]]
UZ=collections.defaultdict(set);BV=collections.defaultdict(lambda:[0,0])
for w,v in W.items():
    for l in lem(w)[:1]:UZ[l].add(N(w))
    b=BV[N(w)];b[w[:1].isupper()]+=len(v)
_i={}
def info(l,prefer=None):
    """(vārdšķira, dzimte, formas, avots|None)"""
    k=(l,prefer)
    if k in _i:return _i[k]
    r=fj.get(l);o=None
    if r:
        E=r['e'];e=E[0]
        if prefer:
            e=next((x for x in E if prefer in x['g']),e)
        v=d=''
        for a,b,c in VS:
            if a in e['g']:v,d=b,c;break
        o=(v,d,', '.join(dict.fromkeys(re.sub(r'\(.*?\)','',b.replace('\u0301','').translate(ST)).strip() for _,b in e['f'] if len(b)<40)),'Fjalor i Gjuhës Shqipe (fjalorthi.com)'+(f"; šķirklis {r['v']}" if r['v'].lower()!=l.lower() else ''))
        if v=='darbības vārds':
            q=fj.verb(r['v'],False)
            q=q[0] if isinstance(q,list) and q else q
            try:
                i=q['MOOD']['INDICATIVE'];o=(v,d,', '.join([i['PRESENT']['AC']['III_S'],i['PAST_DEFINITE']['AC']['I_S'],i['PAST_DEFINITE']['AC']['III_S'],q['PARTICIPLE']]),o[3])
            except Exception:pass
    else:
        t=fj.al(l)
        if t and re.match(re.escape(l)+r'\b',t,re.I):
            h=t[len(l):len(l)+40];v,d=('lietvārds','m') if re.search(r'\bm\.',h) else ('lietvārds','f') if re.search(r'\bf\.',h) else ('īpašības vārds','') if 'mb.' in h else ('darbības vārds','') if 'kal.' in h else ('apstākļa vārds','') if 'ndajf' in h else ('','')
            o=(v,d,'','fjale.al')
    if o is None:
        g=G.get(l.lower());o=(WP.get(g[0][0],'') if g else '',WGEN.get((l.lower(),g[0][0]),'') if g else '','',None)
    _i[k]=o;return o
IZR=re.compile('shqiptohe|tingëllo|tingull|rimon|zanor|theks|shkronj',re.I)
RW=collections.defaultdict(list)
def cln(s):return re.sub(r'[_*]','',s)
ALL=list(sqtok.cards())+list(sqtok.lessons())
for x in ALL:
    for w in set(WR.findall(sqtok.clean(x[4]))):RW[N(w)].append(bool(IZR.search(x[4])))
SENT={}
for x in ALL:
    if x[2]=='@':continue
    s=cln(x[4]);s=s.split(' = ',1)[-1] if x[2]=='C' else s
    if 3<=len(s.split())<=14 and x[2] in 'ECL' and re.search(r'[.?!]$',s) and '{' not in s and '*' not in x[4]:
        for w in WR.findall(s):SENT.setdefault(N(w),s)
rows=[]
def cards(p):
    o=[]
    for s in open(p):
        s=s.rstrip('\n')
        if s[:2]=='@ ':o.append([s[2:],[]])
        elif s[1:2]==' ' and s[0] in 'XECTI':o[-1][1].append(s)
    return o
def add(m,lv,en,t,k):
    m=re.sub(r'\s*\([^)]*\)','',m).strip(' .!?')
    if m:rows.append((m,lv.strip(),en.strip(),t,k))
SQ=sqtok.R+'cards/tulk/sq/'
for p in sorted(glob.glob(SQ+'*.txt')):
    for (h,A),(h2,B) in zip(cards(p),cards(p.replace('/sq/','/src/'))):
        en,_,ms=h.partition(' | ');q=h2.split(' | ');lv=(q[3] if len(q)>3 else '').split(' • ');ms=ms.split(' • ');E=[s[2:] for s in A if s[0]=='E']
        for i,m in enumerate(ms):
            lm={l for w in cw(m) for l in lem(w)}
            ex=next((cln(e) for e in E if any(set(lem(w))&lm for v in re.findall('_([^_]+)_',e) for w in cw(v))),'')
            add(m[0].lower()+m[1:] if not re.match(r'[A-ZËÇ]{2}',m) else m,lv[i] if len(lv)==len(ms) else '',en,ex,'k')
        for a,b in zip([s[2:] for s in A if s[0]=='C'],[s[2:] for s in B if s[0]=='C']):
            m,ex=a.split(' = ',1);e,l=b.split(' = ')[:2];P=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',m));Z=re.split(r'[;,] ',re.sub(r'\([^)]*\)','',l))
            for x,y in (zip(P,Z) if len(P)==len(Z) else [(P[0],l)]):
                add(x,y,e,ex if any(set(lem(w))&set(lem(u)) for w in cw(x) for u in cw(ex)) else '','k')
sys.path.insert(0,sqtok.R+'tools');import lesson_i18n as LL
for f,i,t,en,m,lv in sqtok.lessons():
    if en and m and '*' not in m and '{' not in m and len(m.split())<=3 and not re.search(r'[.?!—/=]',m) and not any(len(w)<2 or w!=w.lower() and w[1:]!=w[1:].lower() for w in WR.findall(m)):add(m,lv,en,'','n')
out={};seen=set()
RK={PV:2,'neapstiprināts':1,'mūsu tulkojums':0}
def put(v,lv,en,ex,ws,kur):
    ls=[]
    for w in ws:
        c=lem(w);l=N(w);ls.append(c[0] if c else l)
    pref='mbiemër' if re.match(r'(i|e|të|së) ',v) else 'folje' if en and len(ws)==1 and N(ws[0]).endswith(('j','em')) else None
    I=[info(l,pref) for l in ls];one=len(ls)==1
    vs,dz,fo,_=I[0] if one else ('izteiciens' if len(ls)>1 else '','','',None)
    uf=sorted(set().union(*[UZ.get(l,set()) for l in ls])-{ls[0].lower()})[:12] if one else []
    fo=', '.join(dict.fromkeys([x for x in fo.split(', ') if x]+uf))
    ov=[VF[k] for k in [N(v)]+[N(x) for x in ws]+[l.lower() for l in ls] if k in VF]
    nav=[l for l,i in zip(ls,I) if i[3] is None];src='; '.join(dict.fromkeys(i[3] for i in I if i[3]));dau='' if one else ' (katrs vārds atsevišķi)'
    nz=('' if not en else '; nozīme sakrīt ar Vikivārdnīcas angļu nozīmi' if hit(en,v) else '; nozīmi pret skaidrojumu salīdzināja palīgs') if (en or lv) else '; rakstība un formas, nozīme nav salīdzināta'
    if not nav:st,av=PV,src+dau+nz
    elif ov and ov[0][0]=='apstiprināts' and len(nav)==1:st,av=PV,'fjalorthi.com un fjale.al nav; apstiprina: '+ov[0][1]
    else:
        cap=all(BV[N(w)][0]==0 for w in ws)
        st='neapstiprināts';av=('īpašvārds; ' if cap else '')+'fjalorthi.com un fjale.al nav: '+', '.join(nav)+('; '+ov[0][1] if ov else '')+('; Vikivārdnīcā ir (palīgs)' if all(l.lower() in G for l in nav) else '')
    g=''
    if one:
        gl2=[x[1][:45] for x in G.get(ls[0].lower(),[])[:3]];g=('angļu: '+en if en else '')+(('; ' if en else '')+'Vikiv.: '+' / '.join(gl2) if gl2 else '')
    elif en:g='angļu: '+en
    k=(v.lower(),lv.lower());row=[v,vs,dz,fo,lv,g,ex,'EN kartītes un nodarbības',st,av,DAT];o=out.get(k)
    if not o or (RK[st],bool(ex))>(RK[o[8]],bool(o[6])):out[k]=row
    return ls
for m,lv,en,ex,kur in rows:
    a=WR.findall(m)
    if not a:continue
    c=cw(m) or a;v=m
    if len(c)==1 and len(a)==1:
        l=lem(a[0])[0]
        v=l if N(a[0])!=l.lower() and kur=='k' and not re.match('[A-Z]',l) else a[0]
    seen|=set(put(v,lv,en,ex or '',c,kur))
enw=set()
for p in glob.glob(sqtok.R+'cards/tulk/src/*.txt'):
    for s in open(p):enw|={x.lower() for x in re.findall(r"[A-Za-z']+",' '.join(re.findall(r'\*([^*]+)\*',s))+' '+(s[2:].split(' = ')[0] if s[:1]=='E' else '')+(s[2:].split(' | ')[0] if s[:1]=='@' else ''))}
from spylls.hunspell import Dictionary
HQ=Dictionary.from_files('/home/claude/w/src/sq_AL');HE=[Dictionary.from_files('/home/claude/w/hs/'+x) for x in('en_GB','en_US')]
STOP=set('fell flo qij uells garoj nu liv desert memories verb rkër uo käçiz minit bejkër mark excercise hood-i ik tria lids p-ja r-ja lulediellet cd-ve paninja tymit'.split())
UZlow={w for w in W if w==w.lower()}
CAS={}
for w in W:CAS.setdefault(N(w),w)
L3={s.split('\t')[0]:s for s in open(D+'L3-nav.txt')}
for l,fs in sorted(UZ.items()):
    if l in seen or len(l)<2:continue
    if info(l)[3] is None:
        if l.lower() not in G and (all(all(RW[f]) for f in fs if RW[f]) or all(f in enw for f in fs)):continue
        if VF.get(l.lower(),('',''))[1].startswith(('izruna','angļu')):continue
        if l.lower() in STOP:continue
        c=CAS.get(l.lower(),l)
        if c==c.lower() and l.lower() not in UZlow and all(BV[f][0]==0 for f in fs):c=c.capitalize()
        sq=any(HQ.lookup(x) for x in(c,c.lower(),c.capitalize())) or l.lower() in G
        if not sq and (any(h.lookup(c) or h.lookup(c.lower()) for h in HE) and c[:1].islower() or c[:1].islower() and l.lower() not in VF or len(l)<4 and not c.isupper()):continue
        put(c,'','',next((SENT[f] for f in sorted(fs) if f in SENT),''),[l],'');continue
    put(l if BV[l.lower()][0] or l!=l.lower() else l.capitalize(),'','',next((SENT[f] for f in sorted(fs) if f in SENT),''),[l],'')
H='vards vardskira dzimte formas nozime skaidrojums teikums kurss statuss avots datums'.split()
with open(OUT,'w') as f:
    f.write('\t'.join(H)+'\n')
    for r in sorted(out.values(),key=lambda r:(r[0].lower(),r[4])):f.write('\t'.join(re.sub(r'\s+',' ',x) for x in r)+'\n')
print(len(out),collections.Counter(r[8] for r in out.values()));print('atsevišķi vārdi',len({r[0].lower() for r in out.values()}))
print([r[0] for r in out.values() if r[8]!=PV][:400])
