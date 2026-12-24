"""Saliek Meksikas LV kartītes no r*.tsv; view: vNN.txt pārbaudītājam"""
import json,glob,copy,re,sys
from parb import C,get
W='/home/claude/w/mxk/'
def rows(n): return [x.rstrip('\n').split('\t') for x in open(f'{W}r{n}.tsv',encoding='utf-8') if x.strip()]
def apply(R):
    M={};ch={};Z={}
    for t,id,es,l,a,b,why,d in R:
        k=(id,es)
        if t=='Z': Z[k]=why; continue
        c=M.setdefault(k,copy.deepcopy(C[k])); ch.setdefault(k,{}).setdefault(l[:2] if l[0] in'xetic' and l not in('es','f') else l,[]).append((t,a,b,why,d))
        n=int(l[1]) if len(l)>1 and l[1].isdigit() else None
        if t=='F':
            L=c[{'x':'explanation','t':'tip','i':'important'}[l[0]]]
            if a not in L[n]: print('F nav',id,es,l,a); continue
            L[n]=L[n].replace(a,b)
        elif t=='V': c['translation']=b
        elif l=='es': c['es']=b
        elif l=='f': c['forms']=[x.strip() for x in b.split(',')]
        elif t=='N':
            p=b.split(' = ')
            if l[0]=='e':
                assert len(p)==2,(id,es,l,b); c['examples'][n]={'es':p[0],'lv':p[1]}
            else:
                assert len(p)==3,(id,es,l,b); c['comparison'][n]={'word':p[0],'meaning':p[1],'example':p[2]}
        elif t=='E' and l[0]=='e': c['examples'][n]['es']=b
        elif t=='E' and l[2:]=='w': c['comparison'][n]['word']=b
        elif t=='E' and l[2:]=='e': x=c['comparison'][n]['example']; c['comparison'][n]['example']=b+x[len(x.split(' – ')[0]):]
        elif t=='T' and l[2:]=='m': c['comparison'][n]['meaning']=b
        elif t=='T': c[{'x':'explanation','t':'tip','i':'important'}[l[0]]][n]=b
        else: print('?',t,l)
    return M,ch,Z
if __name__=='__main__':
    for f in sorted(glob.glob(W+'r[0-9][0-9].tsv')):
        n=f[-6:-4]; M,ch,Z=apply(rows(n)); o=[]
        for k,w in Z.items(): o.append(f'\n@@ {k[0]} | {k[1]} | NERĀDA: {C[k]["translation"]} | {w}')
        for k,c in M.items():
            s=C[k];h=ch[k]
            def ln(l,new,old): return f'{l}{"*" if new!=old else ""} {new}'+(f'\n      BIJA: {old}' if new!=old else '')
            o.append(f"\n@@ {k[0]} | {k[1]}"+(f" → {c['es']}" if c['es']!=k[1] else '')+f" | {c['translation']}"+(f" (BIJA: {s['translation']})" if c['translation']!=s['translation'] else '')+f" | f: {', '.join(c['forms'])}")
            for i,(x,y) in enumerate(zip(c['explanation'],s['explanation'])): o.append(ln(f'x{i}',x,y))
            for i,(x,y) in enumerate(zip(c['examples'],s['examples'])): o.append(ln(f'e{i}',f"{x['es']} = {x['lv']}",f"{y['es']} = {y['lv']}"))
            for i,(x,y) in enumerate(zip(c['comparison'],s['comparison'])): o.append(ln(f'c{i}',f"{x['word']} = {x['meaning']} = {x['example']}",f"{y['word']} = {y['meaning']} = {y['example']}"))
            for i,(x,y) in enumerate(zip(c['tip'],s['tip'])): o.append(ln(f't{i}',x,y))
            for i,(x,y) in enumerate(zip(c['important'],s['important'])): o.append(ln(f'i{i}',x,y))
        open(f'{W}v{n}.txt','w').write('\n'.join(o)); print(n,len(M),len(Z),sum(len(x) for x in o))
