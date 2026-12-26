#!/usr/bin/env python3
"""IZLEMTIE VĀRDI (izlemti.tsv): lietotājs tos jau ir izskatījis. Par tiem vairs nejautāt, neapšaubīt un nemainīt.
python3 tools/vardu-parbaude/izlemti.py            pārbauda, vai vācu kursa glosas joprojām ir tādas, kā izlemts (kods 1, ja kāda mainīta)
python3 tools/vardu-parbaude/izlemti.py b2:189     vai šis numurs jau ir izlemts
Mainīt drīkst tikai, ja lietotājs pats to prasa; tad izlabo arī rindu sarakstā."""
import csv,json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));D=os.path.join(H,'..','..','data')
R=list(csv.DictReader(open(H+'/izlemti.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE))
if len(sys.argv)>1:
    for r in R:
        if r['id'] in sys.argv[1:]:print(' | '.join(r.values()))
    sys.exit()
C={};bad=0
def glosas(l,n):
    if (l,n) not in C:
        t=open(os.path.join(D,'' if l=='lv' else l,n+'.js'),encoding='utf8').read()
        C[l,n]=re.findall(r'^    "de": ("(?:[^"\\]|\\.)*"),(?:\n    "de_\w+": .*)*\n    "lv": ("(?:[^"\\]|\\.)*")',t,re.M)
    return C[l,n]
for r in R:
    n,k=r['id'].split(':');de,g=map(json.loads,glosas(r['valoda'],n)[int(k)])
    if de!=r['vacu'] or g!=r['izlemts']:bad+=1;print('ATŠĶIRAS',r['valoda'],r['id'],r['vacu'],'| izlemts:',r['izlemts'],'| tagad:',de,g)
print(len(R),'izlemti, atšķiras',bad);sys.exit(bool(bad))
