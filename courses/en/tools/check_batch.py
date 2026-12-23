#!/usr/bin/env python3
"""Vienas partijas pārbaude: python3 check_batch.py PARTIJA (check_en.py tikai šai partijai + neparastie daudzskaitļi)"""
import os,sys,subprocess
d=os.path.dirname(os.path.abspath(__file__));p=sys.argv[1]
r=subprocess.run([sys.executable,d+'/check_en.py'],env={**os.environ,'EN_PART':p}).returncode
print('DAUDZSKAITĻI, kas nav vienkārši +s, un artikuls "an"/"a" pirms u,h,eu:')
for l in list(open(f'{d}/../work/out/en-{p}.tsv',encoding='utf-8'))[1:]:
    f=l.split('\t')
    if f[4] and (f[4]!=f[2]+'s' and ' • ' not in f[2] or f[2][0].lower() in 'uhe' and f[2][1:2] in 'nosu'): print(f[0],f[3],f[2],'→',f[4],end='; ')
print();sys.exit(r)
