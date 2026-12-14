#!/usr/bin/env python3
"""sv_scan.py k-NN … — gala skenēšana: tipiskas SV kļūdas no c1–c7 mācībām (ziņo, nelabo)."""
import json, re, sys, glob
ES = '/home/claude/de-lv-app/courses/es'
P = [(r'(?<![^\W\d_])i samtal(?![^\W\d_])', 'i samtal (LV sarunā → i vardagligt tal)'),
     (r'(?<![^\W\d_])i rummet(?![^\W\d_])', 'i rummet (LV telpā → om plats?)'),
     (r'(?<![^\W\d_])behöver att(?![^\W\d_])', 'behöver att + sats'),
     (r'(?<![^\W\d_])skall(?![^\W\d_])', 'skall → ska'),
     (r'(?<![^\W\d_])(?:plugga\w*|tenta\w*|kolla\w*|fixa\w*|jobba\w*|grej\w*|tuff\w*|synt\w*|natta\w*|snacka\w*|käka\w*|kille\w*|tjej\w*)(?![^\W\d_])', 'vard.'),
     (r'(?<![^\W\d_])[Ss]kjut(?![^\W\d_])', 'skjut (durvīm Tryck)'),
     (r'(?<![^\W\d_])ej(?![^\W\d_])', 'ej → inte'),
     (r'(?<![^\W\d_])(?:hans|hennes) egen', 'hans/hennes egen → sin egen?'),
     (r'\b(?:Jag|Du|Han|Hon|Vi|De|Man) (?:inte|aldrig) (?:är|har|kan|vill|ska|går|kommer|vet)\b', 'inte pirms verba galvenajā teikumā?'),
     (r'(?:att|om|eftersom|när|som|därför att|innan|fast) (?:jag|du|han|hon|vi|ni|de|det|man) (?:är|har|kan|vill|ska|vet|kommer) (?:inte|aldrig)\b', 'BIFF: palīgteikumā inte pirms verba'),
     ]
files = sys.argv[1:] or [f.split('/')[-1][:-5] for f in sorted(glob.glob(ES + '/cards/sv/k-*.json'))]
for f in files:
    for c in json.load(open(f'{ES}/cards/sv/{f}.json', encoding='utf-8')):
        T = {'translation': c['translation']}
        for i, x in enumerate(c['explanation']): T[f'explanation[{i}]'] = x
        for i, x in enumerate(c['examples']): T[f'examples[{i}].lv'] = x['lv']
        for i, x in enumerate(c['comparison']): T[f'comparison[{i}].meaning'] = x['meaning']; T[f'comparison[{i}].example'] = x['example'].split(' – ', 1)[-1]
        for s in ('tip', 'important'):
            for i, x in enumerate(c[s]): T[f'{s}[{i}]'] = x
        for k, t in T.items():
            for p, why in P:
                for m in re.finditer(p, t):
                    print(f'{c["id"]}\t{k}\t{why}\t…{t[max(0, m.start()-35):m.end()+25]}…')
