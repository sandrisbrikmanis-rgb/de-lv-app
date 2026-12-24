import sys,re,json,glob
W='/home/claude/w/mxk/';C={}
for f in glob.glob('/home/claude/sv/courses/es/cards/nozimes/lv/*.json'):
    for c in json.load(open(f)): C[(c['id'],c['es'])]=c
def get(c,l):
    k,n=l[0],int(l[1]) if len(l)>1 and l[1].isdigit() else None
    if l=='es': return c['es']
    if l=='f': return ', '.join(c['forms'])
    if l=='virsraksts' or l=='kartīte': return c['translation']
    if k=='x': return c['explanation'][n]
    if k=='t': return c['tip'][n]
    if k=='i': return c['important'][n]
    if k=='e': return c['examples'][n]['es']
    if k=='c':
        x=c['comparison'][n]; s=l[2:]
        return {'w':x['word'],'e':x['example'].split(' – ')[0],'m':x['meaning'],'':f"{x['word']} = {x['meaning']} = {x['example']}"}[s]
VOS=re.compile(r"(?<![\wáéíóúñü])(vosotr\w+|vuestr\w+|os|sois|vais|\w+(áis|éis))(?![\wáéíóúñü])",re.I)
def load(n):
    return [x.rstrip('\n').split('\t') for x in open(f'{W}r{n}.tsv',encoding='utf-8') if x.strip()]
def run(n):
    E=[];seen=set();R=load(n)
    for i,r in enumerate(R,1):
        w=f'{i}. rinda'
        if len(r)!=8: E.append(f'{w}: {len(r)} lauki, vajag 8'); continue
        t,id,es,l,a,b,why,d=r; c=C.get((id,es)); w+=f' {id} {es} {l}'
        if not c: E.append(w+': nav tādas kartītes'); continue
        if t not in 'EFTNVZ': E.append(w+': tips '+t); continue
        if d not in('A','B'): E.append(w+': A/B')
        try: o=get(c,l)
        except Exception as e: E.append(w+': nav tāda lauka'); continue
        if t in 'ETV' and o!=a: E.append(w+f': „bija” nesakrīt: {o}')
        if t=='F' and a not in o: E.append(w+': frāzes laukā nav')
        if t!='Z' and (not b.strip() or a==b): E.append(w+': „ir” tukšs vai tāds pats')
        if t in 'EFN' and VOS.search(b.split(' = ')[0]): E.append(w+': palicis vosotros')
        if t=='N' and ' = ' not in b: E.append(w+': N vajag „ = ”')
        if t!='F' and (id,es,l) in seen: E.append(w+': lauks divreiz')
        seen.add((id,es,l))
    # nepārklāti vosotros
    Z={(r[1],r[2]) for r in R if len(r)==8 and r[0]=='Z'}
    ids=re.findall(r'(?m)^@@ (\S+) \| es: (.*?) \|',open(f'{W}d{n}.txt').read())
    for k in ids:
        if k in Z: continue
        c=C[k]
        for j,e in enumerate(c['examples']):
            if VOS.search(e['es']) and (k[0],k[1],f'e{j}') not in seen: E.append(f'{k} e{j}: vosotros palicis: '+e['es'])
        for j,e in enumerate(c['comparison']):
            if VOS.search(e['example'].split(' – ')[0]) and (k[0],k[1],f'c{j}e') not in seen and (k[0],k[1],f'c{j}') not in seen: E.append(f'{k} c{j}: vosotros palicis: '+e['example'])
    from collections import Counter
    print(n,'KĻŪDAS',len(E),dict(Counter(r[0] for r in R)),'kartītes',len({(r[1],r[2]) for r in R if len(r)>2})); print('\n'.join(E[:40]))
if __name__=='__main__': run(sys.argv[1])
