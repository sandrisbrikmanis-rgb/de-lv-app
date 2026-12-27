"""68 vietas → avoti (kartītes, nodarbības + uzbūvētās, teksti). MX nozimes: tikai būvējot (gala.tsv papildina atsevišķi)"""
import re,json,glob
B='/home/claude/w/es/courses/es/';R=[x.rstrip('\n').split('\t') for x in open('/home/claude/w/hu/citi-ieteikumi.tsv',encoding='utf-8')];n=0
val=lambda s:json.loads(re.match(r'(?:"[^"]+": )?(".*"),?$',s)[1])
for f,i,a,b,w in R:
    if f.endswith('nozimes/hu.json'):continue
    p=B+f;s=open(p,encoding='utf-8',newline='').read();L=s.split('\n');q=L[int(i)-1];assert q.strip()==a,(f,i,q,a);L[int(i)-1]=q.replace(a,b);open(p,'w',encoding='utf-8',newline='').write('\n'.join(L));n+=1
    if f.startswith('lessons'):
        x,y=val(a),val(b);h=0
        for g in glob.glob(B+'lessons/hu/*.json')+glob.glob(B+'variants/mx/lessons/hu/*.json'):
            t=open(g,encoding='utf-8',newline='').read();j,k=json.dumps(x,ensure_ascii=False),json.dumps(y,ensure_ascii=False);c=t.count(j)
            if c:open(g,'w',encoding='utf-8',newline='').write(t.replace(j,k));h+=c;print('  uzbūvēts',g[len(B):],c,y[:60])
        if not h:print('NAV uzbūvētajos',x)
print('ielikts',n)
