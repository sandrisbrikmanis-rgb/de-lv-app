import sys,json
sys.path.insert(0,'/home/claude/de-lv-app/courses/en/tools');sys.dont_write_bytecode=True;import lesson_i18n as L
p='/home/claude/de-lv-app/courses/en/lessons/i18n/mk.json';raw=open(p).read();d=json.loads(raw)
N={i:L.key(t) for i,t,_ in L.order()};E={i:(t,c) for i,t,c in L.order()};o=[]
for s in open(sys.argv[1]):
    x=s.rstrip('\n').split('\t')
    if len(x)<4:continue
    k=N[int(x[0])];assert d[k]==x[1],(x,d[k]);d[k]=x[2];o.append(s);print(E[int(x[0])],x[1],'=>',x[2])
for ind in (None,0,1,2):
    if json.dumps(json.loads(raw),ensure_ascii=False,indent=ind)==raw.rstrip('\n'):break
else:print('formāts?')
open(p,'w').write(json.dumps(d,ensure_ascii=False,indent=ind)+('\n' if raw.endswith('\n') else ''))
open('/home/claude/de-lv-app/courses/en/lessons/i18n/parbaude/mk-vardnica.tsv','a').writelines(o)
