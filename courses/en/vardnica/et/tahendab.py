import re,collections,ettok,et_ord as O
CN=collections.Counter();ex=collections.defaultdict(list);seen=set()
def cs(w):
    a=O.look(w);return {('sg p' if z[2]=='adt' and 0 else z[2]) for z in a if z[1] in 'SACUPNOH' and z[2]},{z[2] for z in a if z[1]=='V'}
for x in list(ettok.cards())+list(ettok.lessons()):
    if x[2] not in 'XTIL':continue
    for m in re.finditer(r'\btähenda(?:b|da|s|ks|vad)\b',x[4]):
        seg=re.split(r'[.;:!?–—](?=\s|$)',x[4][m.end():])[0]
        for ph in re.findall(r'(„?)_([^_]+)_',seg):
            q,ph=ph;ws=re.findall(r'[^\W\d_]+',ph)
            if not ws:continue
            n,v=cs(ws[-1])
            if v and 'ma' in v:k='ma'
            elif v and 'da' in v:k='da'
            elif 'sg n' in n or 'pl n' in n:k='nim'+('/osa' if 'sg p' in n or 'pl p' in n else '')
            elif 'sg p' in n or 'pl p' in n:k='osa'
            elif n:k='cits '+'/'.join(sorted(n))
            else:k='muutumatu'
            k+=' „' if q else '';CN[k]+=1;ex[k].append(f'{x[0]}:{x[1]} [{ph}] {x[4][:200]}')
print(CN.most_common(30))
for k in ex:print('##',k);print('\n'.join(ex[k]))
