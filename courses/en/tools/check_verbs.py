#!/usr/bin/env python3
"""Pārbauda verbs-en.json un ASV tabulas: Hunspell, Vikivārdnīcas formas (VFORMS json), PONS neregulārās formas <…>.
python3 check_verbs.py VFORMS.json PONS.json"""
import json,re,sys,os
from spylls.hunspell import Dictionary
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');H=os.environ.get('EN_HUNSPELL','/home/claude/w/hs')
W=json.load(open(sys.argv[1]));P=json.load(open(sys.argv[2]));PE={}
for x in P['en']:
    m=re.search(r'<([^>]*)>',x[2]+' '+x[3][:120]);h=re.sub(r'[|·¹²³*]','',x[1]).strip()
    if m and re.search(r'\bv[ti]?\b|vb',x[2]+x[3][:60]): PE.setdefault(h,[]).append(m.group(1))
e=0;ponsok=0
for f,d in(('verbs/verbs-en.json','en_GB'),('variants/us/verbi.json','en_US')):
    D=Dictionary.from_files(f'{H}/{d}')
    for v in json.load(open(R+'/'+f)):
        w=v['infinitive']
        if v['model']=='MOD':continue
        past=[x.strip() for x in re.sub(r'^(he|it) ','',v['forms']['past']).split('/')];pp=[x.strip() for x in v['forms']['participle'].split('/')]
        s3=v['forms']['present'].split()[-1];ok={}
        for a in past+pp+[v['ing'],s3]:
            if not D.lookup(a): print('Hunspell',d,w,a);e+=1
        F=set();T={}
        for en in W.get(w,[]):
            for a,t in en[1]: F.add(a);[T.setdefault(k,set()).add(a) for k in t]
        F|={w}
        for a in past+pp+[v['ing'],s3]:
            if a not in F and w!='be': print('Vikivārdnīcā nav',d,w,a);e+=1
        for k,L in(('past',past),):
            for a in L:
                if T.get('past') and a not in T['past'] and a!=w and w!='be': print('nav pagātne',w,a)
        if w in PE:
            s=re.sub(r"-(\w+)-",'',' '.join(PE[w]))
            miss=[a for a in past+pp if a not in s and not(v['model']=='REG')]
            if miss and '-' not in ' '.join(PE[w])[:3]: print('PONS citādi',d,w,miss,'|',PE[w][:2])
            else: ponsok+=1
print('kļūdas',e,'PONS sakrīt',ponsok)
