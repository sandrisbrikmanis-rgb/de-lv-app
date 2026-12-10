#!/usr/bin/env python3
"""Darbības vārdu formas romāņu valodām ar verbecc (pip install --break-system-packages verbecc; valodas: pt, it, fr, ro, es, ca).
Spec fails (TSV, 210 rindas verbs/verbs-es.json secībā): es<TAB>infinitīvs rādīšanai<TAB>konjugējamais verbs[<TAB>R = atgriezenisks].
Izvade: TSV (es, infinitivo, presente, indefinido, imperfecto, futuro, subjuntivo, participio) → pēc tam labot ar roku
(bezpersonas llover/nevar/doler/haber, defektīvie, participio ar palīgverbu) un saglabāt lang/<l>/verbi.tsv ar virsrakstu.
Lietošana: python3 tools/gen_verbs_verbecc.py <l> spec.tsv > raw.tsv
PT stils (apstiprināts 2026-12-10): „eu escrevo · ele escreve”, „ele escreveu” (pretérito perfeito), „ele escrevia”, „ele escreverá”,
„que ele escreva”, atgriezeniskie „eu sento-me · ele senta-se”, „ele sentar-se-á”, „que ele se sente”.
IT/FR: tagadnes un laiku nosaukumi verbecc atšķiras — pārbaudīt json atslēgas (print(json.loads(...)['moods'].keys())) un pielāgot T."""
import json, logging, sys
logging.disable(logging.CRITICAL)
from verbecc import CompleteConjugator
l = sys.argv[1]
cg = CompleteConjugator(lang=l)
if l == 'fr':
    # FR stils kā data/fr/verbs.js: „je … · il …”, passé simple „il écrivit”, „il écrivait”, „il écrira”, „qu'il écrive”, „écrit”.
    # Atgriezeniskie: spec 3. kolonnā „se lever” (verbecc konjugē ar se/s'); participe bez „étant”. SPECIAL/IMP rindas — ar roku.
    def c3(m, mood, tense, pr='il'):
        for x in m[mood][tense]:
            if x.get('pr') == pr: return x['c'][0]
        return '?'  # defektīvs (piem. dissoudre bez passé simple) — ar roku
    for line in open(sys.argv[2], encoding='utf-8'):
        p = line.rstrip('\n').split('\t'); es, disp, v = p[:3]
        if v in ('SPECIAL', 'IMP'):
            print('\t'.join([es, disp] + ['?'] * 6)); continue
        m = json.loads(cg.conjugate(v).to_json())['moods']
        part = m['participe']['participe-passé'][0]['c'][0].replace('étant ', '')
        row = [f"{c3(m, 'indicatif', 'présent', 'je')} · {c3(m, 'indicatif', 'présent')}", c3(m, 'indicatif', 'passé-simple'),
               c3(m, 'indicatif', 'imparfait'), c3(m, 'indicatif', 'futur-simple'), c3(m, 'subjonctif', 'présent'), part]
        print('\t'.join([es, disp] + row))
    sys.exit()
T = {'pt': dict(pr=('indicativo', 'presente'), perf=('indicativo', 'pretérito-perfeito'), imp=('indicativo', 'pretérito-imperfeito'),
                fut=('indicativo', 'futuro-do-presente'), conj=('subjuntivo', 'presente'), part=('particípio', 'particípio'),
                p1='eu', p3='ele', que='que ele', refl=('me', 'se'))}[l]
def g(m, key, pr):
    for x in m[T[key][0]][T[key][1]]:
        if x.get('pr') == pr: return x['c'][0].split(' ')[-1]
for line in open(sys.argv[2], encoding='utf-8'):
    p = line.rstrip('\n').split('\t'); es, disp, v = p[:3]; R = len(p) > 3 and p[3] == 'R'
    m = json.loads(cg.conjugate(v).to_json())['moods']
    eu, ele = g(m, 'pr', T['p1']), g(m, 'pr', T['p3'])
    perf, imp, fut, conj = g(m, 'perf', T['p3']), g(m, 'imp', T['p3']), g(m, 'fut', T['p3']), g(m, 'conj', T['p3'])
    part = m[T['part'][0]][T['part'][1]][0]['c'][0]
    a, b, q = T['p1'], T['p3'], T['que']
    if R:
        r1, r3 = T['refl']
        row = [f'{a} {eu}-{r1} · {b} {ele}-{r3}', f'{b} {perf}-{r3}', f'{b} {imp}-{r3}', f'{b} {fut[:-1]}-{r3}-{fut[-1]}', f'{q.replace(b, b + " " + r3)} {conj}', part]
    else:
        row = [f'{a} {eu} · {b} {ele}', f'{b} {perf}', f'{b} {imp}', f'{b} {fut}', f'{q} {conj}', part]
    print('\t'.join([es, disp] + row))
