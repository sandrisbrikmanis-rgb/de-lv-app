"""Citi kursi (vācu data/hu, spāņu, Meksikas): HU teksta rindas. lines() → (fails, rindas nr, teksts)"""
import glob,os,re,sys
E='/home/claude/w/es/'
def files():
    F=glob.glob(E+'data/hu/*.js')+glob.glob(E+'courses/es/cards/hu/*.json')+glob.glob(E+'courses/es/cards/nozimes/tulk/hu/*.txt')+glob.glob(E+'courses/es/lang/hu/*')+[E+'courses/es/lessons/i18n/hu.json',E+'languages/hu/ui.js']+glob.glob(E+'courses/es/variants/mx/**/hu*',recursive=True)+glob.glob(E+'courses/es/variants/mx/**/hu/*',recursive=True)
    return sorted({f for f in F if os.path.isfile(f)})
def lines():
    for f in files():
        for i,s in enumerate(open(f,encoding='utf-8',newline='').read().split('\n'),1):
            if s.strip():yield f[len(E):],i,s
if __name__=='__main__':
    n=0
    for f,i,s in lines():
        t=re.sub('[*_]','',s)
        for m in re.finditer(sys.argv[1],t):n+=1;print(f,i,'|',t[max(0,m.start()-70):m.end()+70].strip())
    print(n)
