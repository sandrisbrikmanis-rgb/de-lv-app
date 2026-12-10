#!/usr/bin/env python3
"""Formāta pārbaude visām glosām: ;  /  dubultatstarpes  >3 alternatīvas  lielais sākuma burts  tukši •.
Lietošana: python3 tools/scan_format.py <l> [--three]  (--three: izdrukā arī glosas ar 3 alternatīvām 2. kārtai)"""
import csv, os, re, sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
l = sys.argv[1]
for r in csv.DictReader(open(f'{B}/lang/{l}/vardi.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    g, p = r['glosa'], []
    if ';' in g: p.append(';')
    if '/' in g: p.append('/')
    if '  ' in g or g != g.strip(): p.append('atstarpe')
    if g.count(' • ') >= 3: p.append('>3')
    if g[:1].isupper(): p.append('LIELAIS')
    if re.search(r'•\s*•|^•|•$', g): p.append('•')
    if '--three' in sys.argv and g.count(' • ') == 2: p.append('3 alt.')
    if p: print(r['id'], r['es'], '|', g, '|', ' '.join(p), r['avots'])
