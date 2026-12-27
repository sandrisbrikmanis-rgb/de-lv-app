import collections
R=[l.rstrip('\n').split('\t') for l in open('/home/claude/w/bib/HU/vardi.tsv')][1:]
def g(r):
    a=r[9];return 'rakstība nav' if 'rakstība nav' in a else '2+' if 'nozīmi apstiprina' in a and r[8][:3]=='pār' else 'tikai rakstība' if 'nav salīdzin' in a else '1 avots' if 'viens avots' in a else 'tikai palīgs'
print(len(R),collections.Counter(map(g,R)),'ar nozīmi',sum(bool(r[4]) for r in R),'ar nr',sum(len(r)>11 and bool(r[11]) for r in R))
