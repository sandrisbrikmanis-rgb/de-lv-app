import re,sys;sys.path.insert(0,'.')
from nkan import *
FV=lambda w:any(a[2] in('vb.præs','vb.præt') for a in an(w))
AMB=lambda w:any(a[1] in 'NASCRPX' or a[1]=='Np' for a in an(w))
SB=set('som når hva hvem hvis å at fordi mens hvor hvordan der om enten både for en-'.split())
PR=set('jeg du han hun det den vi de man dette disse dere noe noen ingen alle alt'.split())
def main(c):
    if ' — ' in c or c.startswith('«'):return False
    w=[q.lower() for q in re.findall(r"[^\W\d_]+",re.sub(r'\*[^*]*\*','',c))]
    for j,q in enumerate(w[:9]):
        if q in SB and j>0 and q in('som','når','hva','hvem','at','fordi','å','hvor','hvordan','der','om'):return False
        if q in('å','hva','hvem','som','når','enten','både'):return False
        if FV(q) and (not AMB(q) or (j and w[j-1] in PR) or q in('er','var','har','betyr','står','kan','må','blir','får','går')):return j>0
    return False
if __name__=='__main__':
    R=[x.rstrip('\n').split('|',4) for x in open('nb/kolon_c.txt')][1:]
    Y=[r for r in R if main(r[4])];N=[r for r in R if not main(r[4])]
    import random,collections;random.seed(3);print(len(Y),len(N),collections.Counter(re.sub(r'(/nb.*|/k-.*)','',r[0]) for r in Y))
    print('\n'.join('Y '+r[4] for r in random.sample(Y,40)));print('\n'.join('N '+r[4] for r in random.sample(N,60)))
