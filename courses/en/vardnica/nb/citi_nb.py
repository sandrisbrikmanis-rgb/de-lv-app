"""Citi kursi (vācu data/da, spāņu, Meksikas): DA teksta rindas. lines() → (fails, rindas nr, teksts)"""
import glob,os,re,sys
E='/home/claude/w/es/'
def files():
    F=glob.glob(E+'data/nb/*.js')+glob.glob(E+'courses/es/cards/nb/*.json')+glob.glob(E+'courses/es/cards/nozimes/tulk/nb/*.txt')+glob.glob(E+'courses/es/lang/nb/*')+[E+'courses/es/lessons/i18n/nb.json',E+'languages/nb/ui.js']+glob.glob(E+'courses/es/variants/mx/**/nb*',recursive=True)+glob.glob(E+'courses/es/variants/mx/**/nb/*',recursive=True)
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
