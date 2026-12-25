import re
src=open('/home/claude/w/vardi_is.py').read().split('rows=[]')[0]
exec(src)
seen=set();o=[];n=0
for f,i,t,en,m,lv in istok.lessons():
    if not m or '{' in m or '*' in m or len(m.split())>4 or re.search(r'[.?!]$',m):continue
    k=(en,m)
    if k in seen:continue
    seen.add(k);n+=1
    if en and any(hit(e,m) for e in [en,re.sub(r'^(the|a|an|to|I|you|he|she|we|they|it) ','',en)]) or lv and hit_lv(re.sub(r'\(.*','',lv),m):continue
    o.append(f'{i} | {en} | {lv} | {m}')
print(n,len(o));open('is/L7-nod.txt','w').write('\n'.join(o));print('\n'.join(o))
