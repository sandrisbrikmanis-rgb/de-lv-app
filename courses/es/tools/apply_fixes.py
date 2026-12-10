#!/usr/bin/env python3
"""Labojumu faili (id<TAB>glosa<TAB>kods) → lang/<l>/labojumi.tsv ar iemeslu tekstiem.
Kodi: P precizēts, N nozīme izņemta, R R1 abi spāņu vārdi, A pievienota nozīme, F viltus draugs, X neitrāls vārds, U LV lietotāja lēmums, M formāts.
Lietošana: python3 tools/apply_fixes.py <l> "<avoti, piem. Hunspell pt_PT, Priberam, PONS>" kārta1.tsv [--k2 kārta2.tsv]
Kārta 1 iemeslā: „1. kārta, pēc <visas pabeigtās valodas>; <L> — <avoti>”."""
import csv, glob, os, sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
l, src = sys.argv[1], sys.argv[2]
args = sys.argv[3:]
k2 = args[args.index('--k2') + 1] if '--k2' in args else None
k1 = [a for a in args if a != '--k2' and a != k2]
R = {'P': 'precizēts pēc spāņu vārda nozīmes', 'N': 'nozīme izņemta — spāņu vārds to nesedz', 'R': 'R1: abi spāņu vārdi',
     'A': 'pievienota spāņu vārda nozīme', 'F': 'viltus draugs — vācu glosa neatbilst spāņu vārdam', 'X': 'neitrāls vārds',
     'U': 'pēc LV lietotāja lēmuma', 'M': 'formāts'}
ORDER = ['lv', 'en', 'de', 'ru', 'uk', 'pl', 'cs', 'sk', 'hr', 'sr', 'bs', 'sl', 'bg', 'mk', 'gr', 'tr', 'fi', 'sv', 'da', 'nb', 'nn', 'nl', 'is', 'lt', 'et', 'hu', 'ro', 'pt', 'it', 'fr', 'sq', 'lb']
done = [x for x in ORDER if x != l and os.path.exists(f'{B}/lang/{x}/labojumi.tsv')]
S1 = f"1. kārta, pēc {'/'.join(x.upper() for x in done)}; {l.upper()} — {src}"
S2 = f"2. kārta; {l.upper()} — {src}"
seen, rows = set(), []
for fn, S in [(f, S1) for f in k1] + ([(k2, S2)] if k2 else []):
    for line in open(fn, encoding='utf-8'):
        if not line.strip(): continue
        i, g, c = line.rstrip('\n').split('\t')
        assert ';' not in g and i not in seen, (i, g)
        seen.add(i); rows.append(f'{i}\t{g}\t{R[c]} ({S})')
open(f'{B}/lang/{l}/labojumi.tsv', 'w', encoding='utf-8').write('id\tglosa\tiemesls\n' + '\n'.join(rows) + '\n')
print(f'{l}: {len(rows)} labojumi')
