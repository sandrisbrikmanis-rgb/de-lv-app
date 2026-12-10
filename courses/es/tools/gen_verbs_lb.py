#!/usr/bin/env python3
"""LB darbības vārdu formas no LOD.lu konjugācijas tabulām (lod.lu/api/lb/entry/<ID> → tables.verbConjugation).
Spec: verbs/spec-lb.tsv (es, rādāmais infinitīvs, LOD lemma, refleksīvs 0/1, subjekts hie/et, [objekts, piem. Äddi]).
Laiki: presente „ech … · hie(n) …”, indefinido = Perfekt, imperfecto = Imperfekt (ja LOD ir) / Perfekt (stāvokļa un „et” verbi) /
„hie war amgaang ze …”, futuro „hie wäert …”, subjuntivo „datt hie(n) …”, participio. n-likums (Eifeler Regel) piemērots.
Lietošana: python3 tools/gen_verbs_lb.py → lang/lb/verbi.tsv"""
import os
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
import json, sys, urllib.parse, urllib.request, os, re, concurrent.futures as cf
CACHE=os.environ.get('LOD_CACHE','/tmp/lod-cache'); os.makedirs(CACHE, exist_ok=True)
def get(url):
    fn=os.path.join(CACHE, re.sub(r'[^\w]+','_',url)[-180:])
    if os.path.exists(fn): return json.load(open(fn))
    try:
        d=json.load(urllib.request.urlopen(url, timeout=30))
    except Exception as e:
        d={'error':str(e)}
    json.dump(d, open(fn,'w')); return d
def search(q, lang='lb'):
    return get(f"https://lod.lu/api/lb/search?query={urllib.parse.quote(q)}&lang={lang}").get('results',[])
def entry(i):
    return get(f"https://lod.lu/api/lb/entry/{i}").get('entry',{})
def meanings(i):
    e=entry(i); out=[]
    for ms in e.get('microStructures',[]):
        for gu in ms.get('grammaticalUnits',[]):
            for m in gu.get('meanings',[]):
                tl=m.get('targetLanguages',{})
                de=' '.join(p.get('content','') for p in tl.get('de',{}).get('parts',[]) if p.get('type')=='translation')
                en=' '.join(p.get('content','') for p in tl.get('en',{}).get('parts',[]) if p.get('type')=='translation')
                cl=' '.join(p.get('content','') for p in tl.get('de',{}).get('parts',[]) if p.get('type')=='semanticClarifier')
                out.append(f"{de} [{cl}] / {en}")
    return e.get('lemma'), e.get('partOfSpeechLabel'), out

def conj(lemma):
    r=search(lemma,'lb'); ids=[x['id'] for x in r if x['word_lb'].lower()==lemma.lower() and x.get('pos','').startswith('VRB')]
    for i in ids:
        t=entry(i).get('tables',{}).get('verbConjugation')
        if t: return i,t
    return None,None

import json, csv, re, sys
rowsS=[l.rstrip('\n').split('\t') for l in open(f'{B}/verbs/spec-lb.tsv') if l.strip()]
C={l:conj(l)[1] for l in sorted({r[2] for r in rowsS})}
C['falen']=entry('FALEN1')['tables']['verbConjugation']  # nokrist (nevis falten)
DE={r['es']:r for r in csv.DictReader(open(f'{B}/lang/de/verbi.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
KEEP=set('aeiouäëéöüAEIOUÄËÉÖÜ'+'ndtzh')
def nrule(s):
    w=s.split(' ')
    for i in range(len(w)-1):
        a,b=w[i],w[i+1]
        if a.endswith('n') and b[:1].isalpha() and b[0] not in KEEP:
            w[i]=a[:-2] if a.endswith('nn') else a[:-1]
    return ' '.join(w)
def first(s):
    return s.split(' / ')[0].strip() if s else s
def clean(s, refl):
    s=first(s) if s else s
    if refl: s=s.replace('(mech)','mech').replace('(sech)','sech')
    else: s=re.sub(r'\s*\(?\b(mech|sech|dech|eis|iech)\b\)?','',s)
    return re.sub(r'\s+',' ',s).strip()
def form(raw, refl, sep_particle, pron='sech'):
    s=clean(raw, refl)
    if refl and not re.search(r'\b(mech|sech)\b', s):
        t=s.split(); s=' '.join(t[:1]+[pron]+t[1:])
    if sep_particle and not s.endswith(' '+sep_particle) and s!=sep_particle:
        s=s+' '+sep_particle
    return s
rows=[]
for line in open(f'{B}/verbs/spec-lb.tsv'):
    p=line.rstrip('\n').split('\t'); es,disp,lem,refl,subj=p[:5]; obj=p[5] if len(p)>5 else ''
    refl=refl=='1'; t=C[lem]; ind=t['indicative']
    sep=t['@attributes'].get('separableVerb')=='yes'
    p3raw=ind['present']['p3']; part=None
    prefix=None
    if sep:
        PART=['zefridden','zesummen','zeréck','ervir','eraus','eran','erof','erop','ewech','duerch','fort','heem','lass','aus','bäi','zou','op','un','of','ëm','mat','no','vir','an']
        last=first(p3raw).split()[-1]
        cand=[last]+PART
        for c in cand:
            if lem.startswith(c) and c!=lem: part,prefix=c,c; break
            if c.endswith('n') and lem.startswith(c[:-1]) and c in PART: part,prefix=c,c[:-1]; break
    sep=sep and part is not None
    if t['@attributes'].get('separableVerb')=='yes' and not sep: print("NOSEP",lem,p3raw)
    inf=lem
    base=inf[len(prefix):] if sep else inf
    zeinf=(part+'ze'+base) if sep else (("z'" if inf[0] in 'aeiouäëéöüAEIOU' else 'ze ')+inf)
    pp=first(t['pastParticiple'])
    aux=t['auxiliaryVerb']
    p1raw=ind['present'].get('p1') or ((base+' '+part) if sep else inf)
    p1=form(p1raw,refl,part,'mech')
    p3=form(p3raw,refl,part)
    # subordinate p3: particle joins verb
    def sub(s):
        if sep:
            toks=s.split(); toks=[x for x in toks if x!=part]
            # verb is first token
            if not toks: print('ERR',lem,s); return s
            v=toks[0]; rest=toks[1:]
            return ' '.join(rest+[prefix+v])
        if refl:
            toks=s.split(); return ' '.join(toks[1:]+[toks[0]])
        return s
    S='hien' if subj=='hie' else 'et'
    o=(obj+' ') if obj else ''
    pres=(f"ech {p1}{' '+obj if obj else ''} · " if p1 else 'ech '+'?'+' · ')+f"{S} {p3}{' '+obj if obj else ''}"
    if subj=='et' and es in DE and not DE[es]['presente'].startswith('ich'): pres=f"et {p3}"
    auxw='huet' if aux=='hunn' else 'ass'
    perf=f"{S} {auxw} {'sech ' if refl else ''}{o}{pp}"
    stative='gerade' not in DE[es]['imperfecto']
    ps=ind.get('pastSimple',{}).get('p3')
    if ps:
        imp=f"{S} {form(ps,refl,part)}{' '+obj if obj else ''}"
    elif stative or subj=='et':
        imp=perf
    else:
        imp=f"{S} war amgaang {'sech ' if refl else ''}{o}{zeinf}"
    fut=f"{S} wäert {'sech ' if refl else ''}{o}{inf}"
    subj_=f"datt {S} {o}{sub(p3)}" if not obj else f"datt {S} {obj} {sub(p3)}"
    partic=(o+pp)
    r=[es,disp]+[nrule(x) for x in (pres,perf,imp,fut,subj_,partic)]
    rows.append(r)
MAN=[
['haber','hunn (Hëllefsverb) • et gëtt','ech hunn (+ Participe passé) · et gëtt','et gouf','et gouf','et wäert ginn','datt et gëtt','gehat'],
['llover','reenen','et reent','et huet gereent','et huet gereent','et wäert reenen','datt et reent','gereent'],
['nevar','schneien','et schneit','et huet geschneit','et huet geschneit','et wäert schneien','datt et schneit','geschneit'],
['doler','wéidoen','et deet him wéi','et huet him wéigedoen','et doung him wéi','et wäert him wéidoen','datt et him wéideet','wéigedoen'],
['entumecerse','steif ginn','ech gi steif · hie gëtt steif','hien ass steif ginn','hie gouf steif','hie wäert steif ginn','datt hie steif gëtt','steif ginn'],
['desenvolverse','eens ginn','ech gi mat eppes eens · hie gëtt mat eppes eens','hien ass eens ginn','hie gouf eens','hie wäert eens ginn','datt hien eens gëtt','eens ginn'],
]
allr={r[0]:r for r in rows+MAN}
out=[['es','infinitivo','presente','indefinido','imperfecto','futuro','subjuntivo','participio']]
for es in DE: out.append(allr[es])
for r in out:
    if r[0]=='contener': r[2]='ech enthalen · et enthält'  # LOD p1 ir refleksīvs
open(f'{B}/lang/lb/verbi.tsv','w').write('\n'.join('\t'.join(r) for r in out)+'\n')
print(len(out)-1, 'trūkst', [e for e in DE if e not in allr])
