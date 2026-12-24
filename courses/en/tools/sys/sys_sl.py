import re,glob,collections
D='/home/claude/de-lv-app/courses/en/cards/tulk/sl/';C=collections.Counter()
def f(x):
    def s(p,r,n):
        nonlocal x
        y=re.sub(p,r,x)
        if y!=x:C[n]+=1;x=y
    if x[:2] in('X ','T ','I '):
        s(r'^X O(b?) ([^*.:,–—]{3,40}): (?=\*)',lambda m:m[0] if ' se ' in m[2] or m[1] else f'X Ko govorimo o {m[2]}: ','O X:')
        s(r'^X Za ([^*.:,–—]{3,40}): (?=\*)',lambda m:m[0] if 'uporab' in m[1] or 'osebe' in m[1] or ' se ' in m[1] else f'X Kadar gre za {m[1]}: ','Za X:')
        s(r'X Za uro \*sharp\*','X Kadar gre za uro, *sharp*','Za')
        s(r'O človeku pomeni','Ko govorimo o človeku, pomeni','O')
        s(r'za osebo pomeni _hrepeneti_','in oseba pomeni _hrepeneti_','')
        s(r'Za (človeka|ljudi) je to (slab|zelo)',r'Kadar gre za \1, je to \2','Za')
        s(r'X O sončnem vzhodu se reče:','X Ko govorimo o sončnem vzhodu, rečemo:','O')
        s(r'X O zlomljeni roki se pogosto reče','X Ko govorimo o zlomljeni roki, pogosto rečemo','O')
        s(r'\bO sebi (ne )?reci',r'Ko govoriš o sebi, \1reci','sebi')
        s(r'\bO (televiziji|jezikih|nastopu|človeku|dobri stvari) (ne )?reci',r'Ko govoriš o \1, \2reci','reci')
        s(r'Glej na smisel, ne samo na','Bodi pozoren na smisel, ne samo na','')
    return x
for p in sorted(glob.glob(D+'*.txt')):
    t=open(p).read();u='\n'.join(f(x) for x in t.split('\n'))
    if p.endswith('/k-22.txt'):u=u.replace('E _Pojav_ prvih','E _Pojavitev_ prvih').replace('pa _pojav_ ali _nastop_','pa _pojavitev_ ali _nastop_')
    if u!=t:open(p,'w').write(u)
print(C)
