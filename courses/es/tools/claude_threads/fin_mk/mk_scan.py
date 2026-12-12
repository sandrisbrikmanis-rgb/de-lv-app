#!/usr/bin/env python3
"""mk_scan.py k-NN … — MK sistemātiskās kļūdas visos teksta laukos (tikai izdruka)."""
import json,re,sys
ES='/home/claude/de-lv-app/courses/es/cards/mk/'
PREP=r'(?:со|од|по|пред|за|на|во|до|при|без|кон|преку|како|над|под|меѓу|кај|низ|околу|освен|спроти|после)'
SPW=r'(?:se|si|que|de|a|el|la|lo|le|los|las|en|por|para|con|un|una|ser|estar|haber|hay|tú|yo|usted|ya|muy|más|me|te|nos|os)'
P={'prep+es':re.compile(r'(?<![^\W\d_])'+PREP+r' '+SPW+r'(?![^\W\d_])'),
   'со се':re.compile(r'(?<![^\W\d_])[Сс]о се(?![^\W\d_])'),
   'разговорот':re.compile(r'во разговор(?:от)?(?![^\W\d_])|во разговор[:—]'),
   'N. лице':re.compile(r'\d\.? ?лице'),
   ', дека':re.compile(r', дека(?![^\W\d_])'),
   'по-X':re.compile(r'(?<![^\W\d_])(?:по|нај)-[а-шѓќѕљњџј]'),
   'ке':re.compile(r'(?<![^\W\d_])[Кк]е(?![^\W\d_])'),
   'се менува e':re.compile(r'[Сс]е менува (?:со |како )?[a-z]'),
   'BG clitic':re.compile(r'(?:^|[.!?] )(?:[А-ШЃЌЅЉЊЏЈ][а-шѓќѕљњџј]+(?:ов|ав|ив|ев|вме|вте|ше|ам|еш|иш|аш|ме|те)) (?:го|ја|ги|ми|ти|му|ѝ|им|ме|те|ве|нѐ)[ .,!?]'),
   'jaukti':re.compile(r'[а-шѓќѕљњџјѐѝ][A-Za-z]|[A-Za-z][а-шѓќѕљњџјѐѝ]')}
def texts(c):
    yield 'translation',c['translation']
    for i,t in enumerate(c['explanation']): yield f'explanation[{i}]',t
    for i,e in enumerate(c['examples']): yield f'examples[{i}].lv',e['lv']
    for i,e in enumerate(c['comparison']):
        yield f'comparison[{i}].meaning',e['meaning']; yield f'comparison[{i}].example',e['example'].split(' – ',1)[-1]
    for k in ('tip','important'):
        for i,t in enumerate(c[k]): yield f'{k}[{i}]',t
from collections import Counter; C=Counter()
for f in sys.argv[1:]:
    for c in json.load(open(ES+f+'.json',encoding='utf-8')):
        for k,t in texts(c):
            for n,p in P.items():
                for m in p.finditer(t):
                    C[n]+=1; print(f'{n}\t{c["id"]}\t{k}\t…{t[max(0,m.start()-30):m.end()+30]}…')
print(C,file=sys.stderr)
