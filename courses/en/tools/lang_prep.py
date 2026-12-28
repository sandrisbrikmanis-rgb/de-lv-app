#!/usr/bin/env python3
"""Sagatavo valodu 1. palīgiem: lapas v-01..08, teikumi.txt, verbi.txt mapē $W/<l>. python3 lang_prep.py <l>"""
import sys,os,csv,json,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang_sheet import rd,E,W
l=sys.argv[1]; o=f'{W}/{l}'
for d in('out','rev'): os.makedirs(f'{o}/{d}',exist_ok=True)
subprocess.run([sys.executable,f'{E}/tools/lang_sheet.py',l,o,'8'],check=True)
S={r['idx']:r for r in rd(f'{W}/sentences-glosses.tsv')}; LT={r['idx']:r for r in rd(f'{E}/lang/lv/teikumi.tsv')}; col='de' if l=='de' else l
open(f'{o}/teikumi.txt','w').write(''.join(f"{i}|{r['en']}|TAGAD: {S[i][col]}|LV{' MAINĪTS' if r['avots']=='LAB' else ''}: {r['teikums']}\n" for i,r in LT.items()))
js=f"const fs=require('fs'),vm=require('vm');const c=vm.createContext({{window:{{}}}});vm.runInContext(fs.readFileSync('{W}/pap/data/{'' if l=='de' else l+'/'}verbs.js','utf8').replace(/\\bconst /g,'var '),c);console.log(JSON.stringify(c.VERB_ENTRIES))"
V={v['infinitiv']['de']:v for v in json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout)}
k0='de' if l=='de' else None
G={r['id']:r['glosa'] for r in rd(f'{E}/lang/lv/vardi.tsv')}; T={r['id']:r for r in rd(f'{W}/glosses.tsv')}; L={r['id']:r for r in rd(f'{E}/lang/lv/verbi.tsv')}; F=['present','continuous','past','perfect','future','participle']; m=0
with open(f'{o}/verbi.txt','w') as f:
    for r in rd(f'{E}/verbs/verbs-en.tsv'):
        v=V.get(r['de']); m+=bool(v)
        g=[(x.get(l) or x.get('lv') or '') if l!='de' else x['de'] for x in v.values()] if v else []
        f.write('|'.join([r['id'],r['infinitive']]+[r[k] or '(nav)' for k in F]+['TAGAD: '+T[r['id']]['de_gl' if l=='de' else l],'LV: '+' ; '.join([L[r['id']]['infinitive']]+[L[r['id']][k] for k in F])]+(['VĀCU KURSĀ: '+' ; '.join(g)] if g else []))+'\n')
print(l,'verbi ar gatavām formām',m)
