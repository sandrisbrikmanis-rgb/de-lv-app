import re,glob,collections
D='/home/claude/de-lv-app/courses/en/cards/tulk/cs/';C=collections.Counter()
V=r'(?=(?:také |obvykle |často )?(?:to )?(?:znamená|znamenají|může(?: \*[^*]+\*)?(?: také)? znamenat)\b)'
NV=r'(?!kabriolet|agent|kabinet|let_|pult|plot|kriket|stout|zvrat|citát|nehet|záchvat|kontakt|dirigent|účet|toast|hit_|mat_)'
def f(x):
    if x[:2] in('X ','T ','I '):
        def s(p,r,n):
            nonlocal x
            y=re.sub(p,r,x)
            if y!=x:C[n]+=1;x=y
        s(r'(^[XTI] |[.:] )O(b?) ([^*.:,;–—_]{3,60}?) (\*[^*]+\*) '+V,r'\1Když je řeč o\2 \3, \4 ','O X *w*')
        s(r'(^[XTI] |[.:] )O(b?) ([^*.:,;–—_]{3,60}?) '+V,r'\1Když je řeč o\2 \3, ','O X')
        s(r'(řeč o svátcích)',r'\1','')
        s(r'(\*[^*]+\*) o ([^*.:,;–—_]{3,50}?) (?=znamená|je )',r'\1, když je řeč o \2, ','w o X')
        s(r'^X O(b?) ([^*.:,–—]{3,40}): (?=\*)',r'X Když je řeč o\1 \2: ','O X:')
        s(r'je to (?=_'+NV+r'(?:si |se )?[a-zěščřžýáíéúůňťď]+(?:at|it|et|nout|ít|át|ýt)\b[^_]*_)','znamená to ','je to inf')
        s(r'\(britsky\)','(v britské angličtině)','b');s(r'\(americky\)','(v americké angličtině)','b')
    return x
for p in sorted(glob.glob(D+'*.txt')):
    t=open(p).read();u='\n'.join(f(x) for x in t.split('\n'))
    if u!=t:open(p,'w').write(u)
print(C)
