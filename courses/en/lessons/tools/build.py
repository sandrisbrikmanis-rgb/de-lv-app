"""lessons/txt/*.txt (GB) + lessons/us/*.txt (USA atšķirības) → lessons/lv/*.json + variants/us/lessons/lv/*.json un pārbaude.
Formāts: „L id | title | subtitle | intro”, „S key | title | intro”, „G title | gid”, „r id | en | lv | ipa”, „n id | lv”, „t id | lv | en | also ;; also”, „f id | en ar ... | atbilde”.
USA: „id | -” (rindu nerāda) vai „id | en=… | lv=… | ipa=… | also=… ;; … | answer=… | title=…”.
Lietošana: python3 lessons/tools/build.py lesson-01 page-articles …"""
import sys,os,re,json,glob
from spylls.hunspell import Dictionary as D
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..');os.chdir(R)
dic=lambda n:D.from_files(glob.glob(f'/home/claude/w/**/{n}.dic',recursive=True)[0][:-4])
gb,us,lv=dic('en_GB'),dic('en_US'),dic('lv_LV');E=0
OK=set("doesn don isn aren didn wouldn couldn shouldn hasn haven mustn ll ve Pitt".split())
def err(*a):
    global E;E+=1;print('E',*a)
def parse(p):
    d=None
    for k,l in enumerate(open(p),1):
        l=l.rstrip('\n')
        if not l.strip():continue
        c,rest=l[0],[x.strip() for x in l[2:].split(' | ')]
        if l[2:].endswith(' |'):rest=[x.strip() for x in (l[2:]+' ').split(' | ')]
        if len(l)>1 and l[1]!=' ':err(p,k,'formāts',l[:60]);continue
        g=lambda i:rest[i] if len(rest)>i else ''
        if c=='L':d=dict(id=g(0),title=g(1),subtitle=g(2),intro=g(3),sections=[])
        elif c=='S':
            s=dict(key=g(0),title=g(1));
            if g(2):s['intro']=g(2)
            s['groups']=[];d['sections'].append(s)
        elif c=='G':
            q={}
            if g(0):q['title']=g(0)
            if g(1):q['id']=g(1)
            q['items']=[];d['sections'][-1]['groups'].append(q)
        else:
            if not d['sections'][-1]['groups']:d['sections'][-1]['groups'].append({'items':[]})
            I=d['sections'][-1]['groups'][-1]['items']
            if c=='r':
                i=dict(id=g(0),en=g(1),lv=g(2))
                if g(3):i['ipa']=g(3)
                if not g(1):err(p,k,'nav angļu teksta')
            elif c=='n':i=dict(id=g(0),lv=g(1))
            elif c=='t':
                i=dict(id=g(0),type='translate',lv=g(1),en=g(2))
                if g(3):i['also']=[x.strip() for x in g(3).split(';;')]
                if not g(1) or not g(2):err(p,k,'tukšs')
            elif c=='f':
                i=dict(id=g(0),type='fill',en=g(1),answer=g(2))
                if g(1).count('...')!=1:err(p,k,'vajag tieši vienu ...')
                elif not re.fullmatch(re.escape(g(1)).replace(re.escape('...'),r"[\w' ’-]+"),g(2)):err(p,k,'atbilde neatbilst uzdevumam',g(1),g(2))
            else:err(p,k,'nezināma rinda',l[:60]);continue
            I.append(i)
    return d
def tikai_en(d,m):
    """Kā vācu kursā (lietotājs 2026-12-25): dialogi, teksti un 1. lekcijas piemēri bez tulkojuma; LV paliek lessons/txt un lessons/us. Piezīmes bez angļu teksta paliek."""
    ids=set()
    for s in d['sections']:
        for g in s['groups']:
            for i in g['items']:
                if (s['key'] in('dialogi','teksts') or s['key']=='verbi' and i['id'].startswith('p.')) and 'en' in i:ids.add(i['id']);i.pop('lv',None)
    for k in ids&set(m):
        if m[k] is not None:
            m[k].pop('lv',None)
            if not m[k]:del m[k]
def its(d):
    for s in d['sections']:
        for g in s['groups']:
            if 'id' in g:yield g
            yield from g['items']
def words(t):return re.findall(r"[^\W\d_]+(?:['’][a-z]+)?",t)
def check(n,v,d):
    dc=gb if v=='GB' else us;bad=set();bl=set()
    for i in its(d):
        en=[i.get('en',''),i.get('answer','')]+i.get('also',[]);t=' '.join([i.get('lv',''),i.get('title','')])
        if t.count('*')%2:err(n,v,i['id'],'nepāra *',t[:70])
        en+=re.findall(r'\*([^*]+)\*',t)
        for w in words(' '.join(en)):
            w=w.replace('’',"'")
            if not dc.lookup(w) and not dc.lookup(w.split("'")[0]) and w.split("'")[0] not in OK and len(w)>1:bad.add(w)
        t=re.sub(r'\([^)]*\)',' ',re.sub(r'\*[^*]+\*',' ',t))
        for w in words(t):
            if len(w)>1 and not lv.lookup(w) and not lv.lookup(w.lower()):bl.add(w)
        if i.get('ipa') and re.search(r'[ɪəæθðŋʃʒ]',i['ipa']):err(n,v,i['id'],'IPA zīme izrunā')
    for s in d['sections']:
        for x in(s['title'],s.get('intro','')):
            if x.count('*')%2:err(n,v,'nepāra * sadaļā',x)
    if bad:print('  W',n,v,'angļu vārdnīca nepazīst:',', '.join(sorted(bad)))
    if bl:print('  W',n,v,'latviešu vārdnīca nepazīst:',', '.join(sorted(bl)))
for n in sys.argv[1:]:
    d=parse(f'lessons/txt/{n}.txt');B={}
    for i in its(d):
        if i['id'] in B:err(n,'dublēts id',i['id'])
        B[i['id']]=i
    m={};p=f'lessons/us/{n}.txt'
    for k,l in enumerate(open(p) if os.path.exists(p) else [],1):
        l=l.strip()
        if not l:continue
        x=[y.strip() for y in l.split(' | ')]
        if x[0] not in B:err(n,'USA id nav pamatā',x[0]);continue
        if x[1:]==['-']:m[x[0]]=None;continue
        o={}
        for y in x[1:]:
            a,_,b=y.partition('=')
            if a not in('en','lv','ipa','also','answer','title'):err(n,'USA lauks',y[:50]);continue
            o[a]=[z.strip() for z in b.split(';;') if z.strip()] if a=='also' else b
            if B[x[0]].get(a)==o[a]:err(n,'USA tāds pats kā GB',x[0],a)
        m[x[0]]=o
    import copy
    u=copy.deepcopy(d)
    for s in u['sections']:
        for g in s['groups']:
            if m.get(g.get('id')):g.update(m[g['id']])
            g['items']=[{**i,**(m.get(i['id']) or {})} for i in g['items'] if not(i['id'] in m and m[i['id']] is None)]
    for i in its(u):
        if i.get('type')=='fill' and not re.fullmatch(re.escape(i['en']).replace(re.escape('...'),r"[\w' ’-]+"),i['answer']):err(n,'USA atbilde',i['id'])
    check(n,'GB',d);check(n,'USA',u)
    tikai_en(d,m)
    json.dump(d,open(f'lessons/lv/{n}.json','w'),ensure_ascii=False,indent=1);json.dump(m,open(f'variants/us/lessons/lv/{n}.json','w'),ensure_ascii=False,indent=1)
    print(n,'rindas',sum(1 for i in its(d) if 'items' not in i),'USA atšķiras',len(m))
print('KĻŪDAS',E)
