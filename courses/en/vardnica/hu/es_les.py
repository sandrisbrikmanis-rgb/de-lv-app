import json,glob,re,sys
B='/home/claude/w/es/courses/es/'
def w(x,p,f):
    if isinstance(x,dict):
        if x.get('lv') and re.search(p,x['lv']):print(f,x.get('es') or x.get('de') or x.get('text') or '',' = ',x['lv'][:200])
        for v in x.values():w(v,p,f)
    elif isinstance(x,list):[w(v,p,f) for v in x]
for f in sorted(glob.glob(B+'lessons/hu/*.json')+glob.glob(B+'variants/mx/lessons/hu/*.json')):w(json.load(open(f)),sys.argv[1],f[len(B):])
