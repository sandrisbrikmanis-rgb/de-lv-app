"""Audio saraksts abiem variantiem (tvērums kā spāņu kursam: vārdi, daudzskaitļi, nenoteiksmes, teikumi, kartīšu virsraksti).
python3 tools/audio_saraksts.py -> audio/gb.tsv, audio/us.tsv: fails ⇥ atslēga ⇥ ko ierunā (SSML); audio/otras.json: id -> atslēga „vārds#2”, kur tai pašai rakstībai ir otra izruna.
Fails = sha1(runājamais)[:12].mp3: nemainīts teksts nav jāierunā otrreiz, mainīta izruna dod jaunu failu. Izrunas: tools/izrunas.py."""
import csv,glob,re,json,hashlib,os,sys,collections
from xml.sax.saxutils import escape
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from izrunas import DEF,ARTIKULS,ARTDEF,OTRA,VARDKOPAS
T=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
sp=lambda s:[x.strip() for x in (s or '').split('•') if x.strip()]
def runa(s): return re.sub(r'\s+',' ',re.sub(r'\s*\([^)]*\)','',s).replace('…','')).strip()
def bez_punktiem(t): return re.sub(r'\s*\.\.\.',',',re.sub(r'\s*\.\.\.(?=[?!]?$)','',t)).replace(',,',',')   # „Not only..., but also...” -> „Not only, but also”
def ph(w,ipa): return f'<phoneme alphabet="ipa" ph="{ipa}">{escape(w)}</phoneme>'
def ssml(t,g):
    "g: 0 = GB, 1 = US"
    for q,w,p in VARDKOPAS:
        if q==t: m=re.search(rf'\b{w}\b',t,re.I); return escape(t[:m.start()])+ph(m[0],p[g])+escape(t[m.end():])
    m=re.match(r'^((?:a|an|the) )?([A-Za-z]+)$',t)
    if m:
        p=(ARTIKULS.get(m[2]) or (DEF[m[2]] if m[2] in ARTDEF else None)) if m[1] else DEF.get(m[2])
        if p: return (m[1] or '')+ph(m[2],p[g])
    return escape(bez_punktiem(t))
def fails(r): return hashlib.sha1(r.encode()).hexdigest()[:12]+'.mp3'
def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');os.makedirs('audio',exist_ok=True)
    out={r['id']:r for f in sorted(glob.glob('work/out/en-*.tsv')) for r in T(f)}
    W=T('lang/lv/vardi.tsv');S=T('lang/lv/teikumi.tsv')
    US={r['id']:r for r in T('variants/us/vardi-formas.tsv')};UT={r['idx']:r['us'] for r in T('variants/us/teikumi.tsv')}
    V=json.load(open('verbs/verbs-en.json'));UV={x['id']:x for x in json.load(open('variants/us/verbi.json'))}
    O={i:w for w,(_,_,I) in OTRA.items() for i in I};redz=set();lietots=set()
    for g,n in enumerate(('gb','us')):
        L={}
        def add(k,s,i=None):
            for x in sp(s):
                t=runa(x)
                if not t: continue
                w=O.get(i)
                if w and t==w: L.setdefault(t+'#2',(k,ph(w,OTRA[w][g])));redz.add(i)
                else: L.setdefault(t,(k,ssml(t,g)))
        for r in W:
            i=r['id'];u=n=='us' and i in US
            add('vārds',US[i]['us'] if u else r['en'],'v:'+i);add('daudzskaitlis',US[i]['daudzskaitlis'] if u else out[i]['en_plural'],'d:'+i)
        for r in S: add('teikums',UT.get(r['idx'],r['en']) if n=='us' else r['en'])
        for x in V: add('darbības vārds',(UV.get(x['id'],x) if n=='us' else x)['infinitive'])
        for k in json.load(open(f'variants/us/cards/build/kartites-{n}.json')): add('kartīte',k['en'],'k:'+k['id'])
        F={}
        for t,(_,r) in L.items(): assert F.setdefault(fails(r),r)==r
        assert len(F)==len({r for _,r in L.values()})
        for q,w,_ in VARDKOPAS:
            if q in L: lietots.add(q)
        open(f'audio/{n}.tsv','w',encoding='utf-8').write(''.join(f'{fails(r)}\t{t}\t{r}\n' for t,(_,r) in L.items()))
        print(n,'atslēgas',len(L),'faili',len(F),'zīmes',sum(len(re.sub('<[^>]+>','',r)) for r in {r for _,r in L.values()}),'ar norādītu izrunu',sum('<ph' in r for _,r in L.values()),dict(collections.Counter(k for k,_ in L.values())))
    assert redz==set(O),set(O)-redz
    assert lietots=={q for q,_,_ in VARDKOPAS},{q for q,_,_ in VARDKOPAS}-lietots
    json.dump({i:w+'#2' for i,w in O.items()},open('audio/otras.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__': main()
