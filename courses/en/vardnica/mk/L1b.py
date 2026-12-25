import sys;sys.path.insert(0,'/home/claude/w/mk');from an import *
# īss: tikai rindas, kur DRMJ ir skaidrojums; sākot ar aizdomīgākajām
def gl(w):
    o=[]
    for l in (B.get(w.lower()) or [w.lower()]):
        for e in (dr(l) or [])[:3]:
            o.append(e['n']+': '+' / '.join((d['m'][:60]+(' ['+','.join(d['en'][:3])+']' if d['en'] else '')+('{'+d['u'][:20]+'}' if d['u'] else '')) for d in e['d'][:4]))
    return ' ‖ '.join(o)[:330] or 'DRMJ —'
o=[]
for s in open(D+'L1-virsraksti.txt'):
    x=s.rstrip('\n').split('\t')
    m=[w for w in WR.findall(re.sub(r'\([^)]*\)','',x[2])) if w.lower() not in FN]
    o.append('\t'.join([x[0],x[1],x[2],x[3][4:],' ;; '.join(gl(w) for w in m[:3])]))
open(D+'L1b.txt','w').write('\n'.join(o))
o=[]
for s in open(D+'L2c-nozimes.txt'):
    x=s.rstrip('\n').split('\t');m=[w for w in WR.findall(re.sub(r'\([^)]*\)','',x[2].split(' = ')[-1])) if w.lower() not in FN]
    o.append('\t'.join([x[0],x[1],x[2],x[3][:90],' ;; '.join(gl(w) for w in m[:3])]))
open(D+'L2cb.txt','w').write('\n'.join(o))
