import re,glob,json
R='/home/claude/spanu/';RX=re.compile(r'\b(vas|vam|vama|vaš\w*)\b');o=[]
for f in ('a1','a2','b1','b2','c1','c2','sentences','verbs'):
    L=open(R+f'data/hr/{f}.js').read().split('\n')
    for i,s in enumerate(L):
        if not RX.search(s) or 'vašar' in s:continue
        if '"lv":' in s:
            de=next((L[k] for k in range(i-1,max(0,i-4),-1) if '"de":' in L[k]),'');h=s.split('"lv":',1)[1]
        elif ' – ' in s and '"example"' in s:de,h=s.split(' – ',1)
        else:de,h='?',s
        o.append((f,i+1,de.strip()[:110],h.strip()[:130]))
for x in o:print('S' if re.search(r'\b(Sie|Ihnen|Ihr\w*)\b',x[2]) else ' ',*x,sep=' | ')
print('ES')
for i,s in enumerate(open(R+'courses/es/lang/hr/teikumi.tsv'),1):
    if RX.search(s):print(i,s.strip())
