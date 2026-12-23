#!/usr/bin/env python3
"""Angļu kursa 21 lekcijas un 6 lapu tulkošana no LV (GB + USA slānis).
  extract            teksti -> skaits (LV avots: lessons/lv, variants/us/lessons/lv)
  prep  <l>          W/<l>/todo-1..5.txt  (nr|EN|LV|=ieteikums) un W/<l>/izruna.txt
  asm   <l>          W/<l>/gatavs-*.txt (+ labojumi*.txt) -> lessons/i18n/<l>.json un pārbaude
  view  <l>          W/<l>/skats-1..5.txt pārbaudītājam (nr | EN | LV | tulkojums)
  fix   <l> [nr,nr]  pārbaudītāja rev.tsv ielikšana, izņemot norādītos nr
  build <l>          lessons/<l>/*.json un variants/us/lessons/<l>/*.json
Izrunas teksti (ipa) un izruna iekavās tiek pārrakstīta automātiski (pron.py): tulkojamā tekstā tā ir {kam}.
Atslēga = sha1(LV)[:12]; izrunai sha1('ipa:'+LV)[:12] — tāpēc vārds „ir” un izruna „ir” nesajaucas."""
import glob,hashlib,json,os,re,sys,collections
T=os.path.dirname(os.path.abspath(__file__));EN=os.path.join(T,'..');sys.path.insert(0,T)
from pron import Pron
W=os.environ.get('TRW','/home/claude/w/tr');TM=os.environ.get('TRTM','/home/claude/w/es/courses/es/lessons/i18n')
FIELDS=('lv','title','subtitle','intro','ipa');SRC=[('lessons/lv','lessons/{l}'),('variants/us/lessons/lv','variants/us/lessons/{l}')]
LVPAR=set("iekšā|pie|mājās|šurp|turp|noliek|apsēžas|sēž|saukt|tuvoties|teikt|vairāk|pirms|uz|palikt|raksta kopā".split('|'))
XPRON=set("dōr nāt äsk njū nū grou dhī iz jang sez seiz sei ken".split())
key=lambda t,ipa=0:hashlib.sha1((('ipa:' if ipa else '')+t).encode()).hexdigest()[:12]
def files():
    for s,d in SRC:
        for f in sorted(glob.glob(f'{EN}/{s}/*.json')):yield f,d
def walk(x,fn,en=''):
    if isinstance(x,dict):
        en=x.get('en') or en
        for k,v in list(x.items()):
            if k in FIELDS and isinstance(v,str) and v:x[k]=fn(v,k=='ipa',en if k!='title' else '')
            else:walk(v,fn,x.get('en','') if 'items' not in x and 'sections' not in x else '')
    elif isinstance(x,list):[walk(v,fn) for v in x]
def pars():
    R=set()
    def f(t,ipa,en):
        for m in re.finditer(r'\(([^()]*)\)',t):
            p=m[1]
            if ipa or p in LVPAR or not re.fullmatch(r'[a-zA-ZāēīōūäčšžĀĒĪŌŪÄČŠŽ ]+',p):continue
            if p in XPRON or p!=p.lower() or re.search(r'(\*[^*]+\*(?:,? vai \*[^*]+\*)?|:) $',t[:m.start()]):R.add(p)
        return t
    for p,_ in files():walk(json.load(open(p)),f)
    return R
PR=pars()
mark=lambda t:re.sub(r'\b(biHAIND|biTWĪN)\b',r'{\1}',t) if 'biHAIND' in t else re.sub(r'\(([^()]*)\)',lambda m:'({'+m[1]+'})' if m[1] in PR else m[0],t)
def texts():
    O=collections.OrderedDict()
    for p,_ in files():
        n=('USA ' if 'variants' in p else '')+os.path.basename(p)[:-5]
        def f(t,ipa,en):
            O.setdefault((t,ipa),(n,en));return t
        walk(json.load(open(p)),f)
    return O
def order():return [(i,t,c) for i,((t,ipa),c) in enumerate((x for x in texts().items() if not x[0][1]),1)]
STAR=re.compile(r'\*[^*]+\*');PL=re.compile(r'\{[^{}]*\}')
LAT=re.compile(r'latvi|lettisch|lettesch|letton|lettone|letón|letton|letão|letã|letsk|lettisk|латыш|латыс|латв|латиськ|латис|латви|łotew|łotys|lotyš|lotyš|latvij|läti|\blett |\bleton|letonc|letoni|λετον|lets(?:e)? |latvia',re.I)
def problems(lv,tr,en=''):
    p=[]
    if sorted(STAR.findall(lv))!=sorted(STAR.findall(tr)):p.append('angļu vārdi *…* atšķiras')
    if sorted(PL.findall(mark(lv)))!=sorted(PL.findall(tr)):p.append('izruna {…} atšķiras')
    if sorted(re.findall(r'\d+',lv))!=sorted(re.findall(r'\d+',tr)):p.append('skaitļi')
    if LAT.search(tr):p.append('min latviešu valodu')
    if not tr.strip():p.append('tukšs')
    if '|' in tr:p.append('zīme |')
    return p
NAMES=re.compile(r'\b(Mart[au]|Albert|Robert|Alm|Ann[aui])')
def usable(t):return '*' not in t and '(' not in t and t not in('ir','no','es','jo','viņas') and not NAMES.search(t)   # spāņu kursa tulkojums der
def tm(l):
    p=f'{TM}/{l}.json';return json.load(open(p)) if os.path.exists(p) else {}
def split(rows,size):   # 4 daļas pamatam + atsevišķa USA slānim
    b=[r for r in rows if not r[2][0].startswith('USA')];return split4(b,sum(len(r[1]) for r in b)/4)+[rows[len(b):]]
def split4(rows,size):
    out=[[]];n=0
    for r in rows:
        if n>size and r[2][0]!=out[-1][-1][2][0]:out.append([]);n=0
        out[-1].append(r);n+=len(r[1])
    return out
def prep(l):
    d=f'{W}/{l}';os.makedirs(d,exist_ok=True);m=tm(l);have=0;R=order()
    parts=split(R,sum(len(r[1]) for r in R)/4)
    for k,part in enumerate(parts,1):
        with open(f'{d}/todo-{k}.txt','w') as o:
            cur=''
            for i,t,(n,en) in part:
                if n!=cur:o.write(f'## {n}\n');cur=n
                s=m.get(key(t)) if usable(t) else None
                if s and problems(t,s):s=None
                have+=bool(s);o.write(f'{i}|{en}|{mark(t)}'+(f'|={s}' if s else '')+'\n')
    P=Pron(l);ex='kam gou ständ hängz dhe TEIbl dhea hia TĪča gēl SINGing wot jes jū dō MAdha sei nau boi benč džamp get buk hū'.split()
    with open(f'{d}/izruna.txt','w') as o:
        o.write('LV pieraksts -> šajā valodā\n'+'  '.join(f'{a}->{b}' for a,b in P.t.items() if a!='rules')+'\n(e0 = neuzsvērts e)\n\n'+'\n'.join(f'{x} -> {P(x)}' for x in ex)+'\n')
    print(l,len(R),'teksti, ieteikumi',have,'daļas',len(parts))
def load(l):
    tr={}
    for f in sorted(glob.glob(f'{W}/{l}/gatavs-*.txt'))+sorted(glob.glob(f'{W}/{l}/labojumi*.txt')):
        for ln in open(f):
            m=re.match(r'(\d+)\|(.*)',ln.rstrip('\n'))
            if m:tr[int(m[1])]=m[2].strip()
    s=tm(l)
    for i,t,c in order():
        x=s.get(key(t))
        if i not in tr and x and usable(t) and not problems(t,x):tr[i]=x
    return tr
def asm(l):
    tr=load(l);P=Pron(l);E=[];o={}
    for i,t,(n,en) in order():
        if i not in tr:E.append(f'{i}: trūkst | {t}');continue
        p=problems(t,tr[i])
        if p:E.append(f'{i}: {", ".join(p)} | {mark(t)} | {tr[i]}')
        o[key(t)]=PL.sub(lambda m:P(m[0][1:-1]),tr[i])
    for (t,ipa),_ in texts().items():
        if ipa:o[key(t,1)]=P(t)
    for e in E[:12]:print(e)
    print(l,'kļūdas:',len(E))
    os.makedirs(f'{EN}/lessons/i18n',exist_ok=True)
    json.dump(o,open(f'{EN}/lessons/i18n/{l}.json','w'),ensure_ascii=False,indent=0,sort_keys=True);return not E
def view(l):
    o=json.load(open(f'{EN}/lessons/i18n/{l}.json'));R=order()
    for k,part in enumerate(split(R,sum(len(r[1]) for r in R)/4),1):
        with open(f'{W}/{l}/skats-{k}.txt','w') as f:
            cur=''
            for i,t,(n,en) in part:
                if n!=cur:f.write(f'## {n}\n');cur=n
                f.write(f'{i} | {en} | {t} | {o.get(key(t),"—")}\n')
def build(l):
    o=json.load(open(f'{EN}/lessons/i18n/{l}.json'))
    for f,d in files():
        j=json.load(open(f));walk(j,lambda t,ipa,en:o[key(t,ipa)])
        p=os.path.join(EN,d.format(l=l),os.path.basename(f));os.makedirs(os.path.dirname(p),exist_ok=True)
        json.dump(j,open(p,'w'),ensure_ascii=False,indent=1)
    print(l,'uzbūvēts')
def fix(l,no=()):
    """rev.tsv -> labojumi-rev.txt (izņemot nepieņemtos nr) + žurnāls lessons/i18n/parbaude/<l>.tsv"""
    T_={i:t for i,t,_ in order()};old=load(l);os.makedirs(f'{EN}/lessons/i18n/parbaude',exist_ok=True);n=[0,0]
    with open(f'{W}/{l}/labojumi-rev.txt','w') as o,open(f'{EN}/lessons/i18n/parbaude/{l}.tsv','w') as j:
        for ln in open(f'{W}/{l}/rev.tsv'):
            x=ln.rstrip('\n').split('\t')
            if len(x)<3 or not x[0].strip().isdigit():
                if ln.strip():print('? ',ln[:120])
                continue
            i=int(x[0]);ok=i not in no and not problems(T_[i],x[2]);n[0 if ok else 1]+=1
            if i not in no and not ok:print('formāts',i,problems(T_[i],x[2]),x[2][:200])
            if ok:o.write(f'{i}|{x[2]}\n')
            j.write('\t'.join([x[0],x[1],'ielikts' if ok else 'nav',old.get(i,''),x[2],x[3] if len(x)>3 else ''])+'\n')
    print(l,'ielikti',n[0],'nav',n[1])
if __name__=='__main__':
    c=sys.argv[1]
    if c=='extract':R=order();print(len(R),'teksti',sum(len(r[1]) for r in R),'zīmes; izrunas',sum(1 for k in texts() if k[1]))
    elif c=='fix':fix(sys.argv[2],{int(x) for x in (sys.argv[3].split(',') if len(sys.argv)>3 else [])})
    else:
        for l in sys.argv[2].split(','):
            r={'prep':prep,'asm':asm,'view':view,'build':build}[c](l)
            if r is False:sys.exit(1)
