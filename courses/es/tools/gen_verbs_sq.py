#!/usr/bin/env python3
"""SQ darbības vārdi (4. posms): verbs/spec-sq.txt (es|rādāmais infinitīvs|konjugējamais verbs|AC/PS|klitika|piebilde)
→ formas no FGJSH konjugācijas tabulām (fjalorthi.com/prod/conjugateverb/<verbs>, kešs /home/claude/w/conj) → lang/sq/verbi.tsv.
Stils kā data/sq/verbs.js: „unë shkruaj · ai shkruan”, aorists „ai shkroi”, „ai shkruante”, „ai do të shkruajë”, „që ai të shkruajë”, „shkruar”.
Ar roku (MAN/MF): haber, llover, nevar, doler; dridhem, përpiqem, paralajmëroj, vdes (fjalorthi 3. pers. konj. „të vdes” → „të vdesë”).
Lietošana: python3 tools/gen_verbs_sq.py && python3 tools/build_verbs_lang.py sq"""
import os,urllib.parse,urllib.request
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
C='/home/claude/w/conj'
def conj(b):
    import json
    fn=f'{C}/{b}.json'
    if not os.path.exists(fn):
        os.makedirs(C,exist_ok=True)
        json.dump(json.load(urllib.request.urlopen('https://fjalorthi.com/prod/conjugateverb/'+urllib.parse.quote(b),timeout=30)),open(fn,'w'),ensure_ascii=False)
    return json.load(open(fn))
import json,csv,re
ES=json.load(open(B+'/verbs/verbs-es.json'))
spec={}
for l in open(B+'/verbs/spec-sq.txt'):
    if not l.strip(): continue
    p=l.rstrip('\n').split('|')+['','']
    spec[p[0]]=dict(disp=p[1],base=p[2],v=p[3],pre=p[4],post=p[5])
def first(x): return x.split('|')[0].strip() if x else x
def tag(s,pre,post):
    s=s.strip()
    if pre:
        if s.startswith('do të '): s='do '+("t'"+pre)+' '+s[6:]
        elif s.startswith('të '): s="t'"+pre+' '+s[3:]
        else: s=pre+' '+s
    return (s+(' '+post if post else '')).strip()
MAN={
 'haber':['kam (ndihmëse) • ka (ekziston)','unë kam (+ pjesore) · ka','pati','kishte','do të ketë','që të ketë','pasur'],
 'llover':['bie shi','bie shi','ra shi','binte shi','do të bjerë shi','që të bjerë shi','rënë shi'],
 'nevar':['bie borë','bie borë','ra borë','binte borë','do të bjerë borë','që të bjerë borë','rënë borë'],
 'doler':['dhemb','i dhemb','i dhembi','i dhembte',"do t'i dhembë","që t'i dhembë",'dhembur'],
}
MF={ # p1,p3,aor,impf,fut,subj,part
 'dridh':['dridhem','dridhet','u drodh','dridhej','do të dridhet','të dridhet','dridhur'],
 'përpiq':['përpiqem','përpiqet','u përpoq','përpiqej','do të përpiqet','të përpiqet','përpjekur'],
 'paralajmëroj':['paralajmëroj','paralajmëron','paralajmëroi','paralajmëronte','do të paralajmërojë','të paralajmërojë','paralajmëruar'],
 'vdes':['vdes','vdes','vdiq','vdiste','do të vdesë','të vdesë','vdekur'],
 'tingëlloj':['tingëlloj','tingëllon','tingëlloi','tingëllonte','do të tingëllojë','të tingëllojë','tingëlluar'],
}
rows=[];log=[]
for v in ES:
    es=v['infinitivo']
    if es in MAN:
        m=MAN[es]; rows.append([es]+m); continue
    s=spec[es]; b=s['base']
    if b in MF: p1,p3,aor,impf,fut,subj,part=MF[b]
    else:
        d=conj(b)
        e=[x for x in d if first(x['VERB'])==b] or d
        e=e[0]; M=e['MOOD']; vo=s['v']
        g=lambda T,k,mood='INDICATIVE': first(M[mood][T][vo][k])
        p1,p3,aor,impf=g('PRESENT','I_S'),g('PRESENT','III_S'),g('PAST_DEFINITE','III_S'),g('IMPERFECT','III_S')
        fut,subj,part=g('FUTURE','III_S'),g('PRESENT','III_S','SUBJUNCTIVE'),e['PARTICIPLE']
        if None in (p1,p3,aor,impf,fut,subj,part): log.append((es,b,p1,p3,aor,impf,fut,subj,part))
    pre,post=s['pre'],s['post']
    rows.append([es,s['disp'],f"unë {tag(p1,pre,post)} · ai {tag(p3,pre,post)}",f"ai {tag(aor,pre,post)}",f"ai {tag(impf,pre,post)}",
                 f"ai {tag(fut,pre,post)}",f"që ai {tag(subj,pre,post)}",tag(first(part),'',post)])
for x in log: print('MISSING',x)
with open(B+'/lang/sq/verbi.tsv','w') as f:
    f.write('es\tinfinitivo\tpresente\tindefinido\timperfecto\tfuturo\tsubjuntivo\tparticipio\n')
    for r in rows: f.write('\t'.join(r)+'\n')
print(len(rows))
