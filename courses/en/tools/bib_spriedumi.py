#!/usr/bin/env python3
"""Pārbaudītie vārdi → Bibliotēkas EN/parbauditie.tsv (papildina, vecos nepārraksta). python3 bib_spriedumi.py PARTIJA PONS_SAKRIT.txt BIB/EN/parbauditie.tsv DATUMS"""
import sys,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');part,okf,out,dat=sys.argv[1:]
ok=set(open(okf).read().split());H='vards\tnr\tkurss\tspriedums\taizstaj\tavots\tdatums\n'
old=open(out,encoding='utf-8').read() if os.path.exists(out) else H
have={(l.split('\t')[1],l.split('\t')[3][:3]) for l in old.split('\n')[1:] if l}
us={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(R+'/variants/us/vardi.tsv',encoding='utf-8')};n=0
for l in list(open(f'{R}/work/out/en-{part}.tsv',encoding='utf-8'))[1:]:
    f=l.rstrip('\n').split('\t');i=f[0]
    if f[7] in('DUP','R3-SKIP'):continue
    if (i,'der') not in have:
        old+='\t'.join([f[2],i,'EN kurss','der — '+f[1],'','PONS EN–DE' if i in ok else 'izlemts pārbaudē, PONS formulē citādi vai šķirkļa nav',dat])+'\n';n+=1
    if i in us and (i,'ASV') not in have: old+='\t'.join([f[2],i,'EN kurss','ASV '+{'M':'jāmaina','P':'ieteicams','R':'rakstība'}[us[i][3]],us[i][2],us[i][5],dat])+'\n';n+=1
open(out,'w',encoding='utf-8').write(old);print('pievienoti',n)
