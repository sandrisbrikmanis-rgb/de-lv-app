import re,glob,sqlite3
c=sqlite3.connect('/home/claude/w/sl/sloleks.sqlite')
def F(w):
    r=set()
    for m, in c.execute('select msd from f where forma=?',(w.lower(),)):
        if m.startswith('Sl'):continue
        r.add(m[2:5] if m[0]=='S' else m[3:6] if m[0] in 'PZK' else 'x')
    return r
R='/home/claude/sv-wt/courses/es/'
for p in sorted(glob.glob(R+'cards/nozimes/tulk/sl/*.txt'))+sorted(glob.glob(R+'variants/mx/**/sl/*.txt',recursive=True))+sorted(glob.glob(R+'variants/mx/**/sl.json',recursive=True))+sorted(glob.glob(R+'lessons/**/sl.json',recursive=True)):
    for i,s in enumerate(open(p),1):
        t=re.sub(r'\*[^*]*\*','§',s)
        for m in re.finditer(r'\bpomeni(?:jo|ta|)?\b',t):
            seg=re.split(r'[.;:!?–—"]|»|„|\(|\b(?:je|so|sta|ki|da|če)\b',t[m.end():])[0]
            for w in re.findall(r'[^\W\d_]{3,}',seg):
                f=F(w)
                if f and all(len(q)==3 for q in f) and any(q[2]=='i' for q in f) and not any(q[2] in 't-rom' for q in f):print(p[len(R):]+f':{i} [{w}]',s.strip()[:230])
