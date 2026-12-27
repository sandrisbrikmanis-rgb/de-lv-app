import json,re,subprocess,sys
R=sys.argv[1]
def load(t):
    i=min(x for x in(t.find('['),t.find('{')) if x>=0);return json.JSONDecoder().raw_decode(t[i:])[0]
def has(t,x):return re.search(r'(?<![^\W\d_])'+re.escape(t)+r'(?![^\W\d_])',x) is not None
def bad(d):
    o=set()
    def cols(a):
        if isinstance(a,dict):
            for k,v in a.items():
                if isinstance(v,list):yield from((k,x) for x in v if isinstance(x,str))
                else:yield from cols(v)
        elif isinstance(a,list):
            for v in a:yield from cols(v)
    for e in (d if isinstance(d,list) else sum((v for v in d.values() if isinstance(v,list)),[])):
        s=e.get('study') or {}
        for sec,a in (s.get('sectionAccents') or {}).items():
            x=json.dumps(s.get(sec),ensure_ascii=False)
            for k,t in cols(a):
                if not has(t,x) and t not in x:o.add((e['de'],sec,k,t))
                elif not has(t,x):o.add((e['de'],sec,k,t))
    return o
for f in('a1','a2','b1','c1'):
    old=subprocess.run(['git','-C',R,'show',f'HEAD:data/sr/{f}.js'],capture_output=True,text=True).stdout;new=open(f'{R}/data/sr/{f}.js').read()
    a,b=bad(load(old)),bad(load(new));print(f,'vecās',len(a),'jaunas:',sorted(b-a))
