"""viena.py <l>: vārdu saraksta rindas, kur spāņu un latviešu pusē ir vairākas nozīmes, bet tulkojumā viena -> esv/<l>/d2/viena.tsv"""
import sys,json
for l in sys.argv[1:]:
    O=f'/home/claude/w/esv/{l}/d2/';R=json.load(open(O+'rindas.json'));P='/home/claude/w/sv-es/courses/es/lang/'
    b={x.split('\t')[0]:x.split('\t') for x in open(P+l+'/vardi.tsv').read().split('\n')[1:] if x};o=[]
    for r in R:
        if r[1]!='vardi':continue
        g=b[r[2]][4]
        if '•' in r[4] and '•' in r[5] and not any(c in g for c in '•;,/'):o.append(f'{r[0]}\t{r[4]}\t{r[5]}\t{g}')
    open(O+'viena.tsv','w').write('\n'.join(o)+'\n');print(l,len(o),end=' ')
