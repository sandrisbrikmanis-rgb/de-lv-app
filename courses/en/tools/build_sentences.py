#!/usr/bin/env python3
"""796 teikumi: data/en/sentences.js + sentences/labojumi.tsv (idx, en, iemesls) → sentences/sentences-en.tsv; pārbauda variants/us/teikumi.tsv.
python3 courses/en/tools/build_sentences.py"""
import json,os,re,subprocess
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');ROOT=os.path.abspath(R+'/../..')
js="const fs=require('fs');const l=p=>new Function('window',fs.readFileSync(p,'utf8')+';return SENTENCE_ENTRIES')({});console.log(JSON.stringify([l('data/en/sentences.js'),l('data/sentences.js')]))"
en,lv=json.loads(subprocess.run(['node','-e',js],cwd=ROOT,capture_output=True,text=True,check=True).stdout)
E=[];fix={}
for l in list(open(R+'/sentences/labojumi.tsv',encoding='utf-8'))[1:]: x=l.rstrip('\n').split('\t');fix[int(x[0])]=x[1]
out=[]
for i,(a,b) in enumerate(zip(en,lv)):
    if a['de']!=b['de']: E.append(f'{i} DE')
    s=fix.get(i,a['lv'].strip())
    if not s or len(s.split(' • '))>2 or '  ' in s: E.append(f'{i} {s}')
    out.append(s)
open(R+'/sentences/sentences-en.tsv','w',encoding='utf-8').write('idx\ten\tde\n'+''.join(f"{i}\t{s}\t{lv[i]['de']}\n" for i,s in enumerate(out)))
us={}
for l in list(open(R+'/variants/us/teikumi.tsv',encoding='utf-8'))[1:]:
    i,g,u,v,d,av=l.rstrip('\n').split('\t');us[int(i)]=u
    if out[int(i)]!=g or g==u or v not in 'MPR' or d not in 'AB' or not av: E.append('US '+i)
print(len(out),'teikumi, laboti',len(fix),', ASV',len(us),', kļūdas',len(E),E)
# ASV slāņa vārdi, kas vēl britu formā ASV teikumos (izskatīt)
W=[]
for l in list(open(R+'/variants/us/vardi.tsv',encoding='utf-8'))[1:]:
    x=l.split('\t')
    for w in x[1].split(' • '):
        if w not in x[2].split(' • '): W.append((w,x[2],x[3]))
for i,s in enumerate(out):
    t=us.get(i,s)
    for w,u,v in W:
        if re.search(r'(?<![a-z])'+re.escape(w)+r'(s|ed|ing)?(?![a-z])',t,re.I): print('  izskatīt',i,t,'|',w,'→',u,v)
