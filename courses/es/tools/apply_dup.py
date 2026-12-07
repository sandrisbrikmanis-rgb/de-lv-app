#!/usr/bin/env python3
"""Ieraksta work/dup/dup-0N-out.tsv izmaiņas (rindas bez keep) atpakaļ work/out/es-NN.tsv."""
import csv, glob, os
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'work')
COLS = ['es','es_article','es_gender','es_plural','pos','rule','card','note']
upd = {}
for p in sorted(glob.glob(f'{W}/dup/dup-*-out.tsv')):
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        if r['keep'] != '1': upd[r['id']] = r
n = 0
for p in sorted(glob.glob(f'{W}/out/es-*.tsv')):
    L = open(p, encoding='utf-8').read().split('\n')
    H = L[0].split('\t'); ch = 0
    for i, l in enumerate(L[1:], 1):
        c = l.split('\t')
        if c[0] in upd:
            u = upd[c[0]]
            for col in COLS: c[H.index(col)] = u[col]
            L[i] = '\t'.join(c); ch += 1
    if ch: open(p, 'w', encoding='utf-8').write('\n'.join(L)); n += ch
print('atjaunotas rindas', n, 'no', len(upd))
