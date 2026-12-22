import csv,glob,sys,collections
ES='/home/claude/repo/courses/es/'
idx=collections.defaultdict(list)
for f in sorted(glob.glob(ES+'work/out/es-*.tsv')):
    for r in csv.DictReader(open(f,encoding='utf8'),delimiter='\t',quoting=3):
        d=r['de']; idx[d].append((r['id'],r['es']))
        if d.split(' ')[0] in ('der','die','das') and ' ' in d: idx[d.split(' ',1)[1]].append((r['id'],(r['es_article']+' '+r['es']).strip()))
mx={r['id']:r['mx'] for r in csv.DictReader(open(ES+'variants/mx/vardi.tsv',encoding='utf8'),delimiter='\t',quoting=3)}
for w in sys.argv[1].split(';'):
    w=w.strip(); h=idx.get(w,[])
    print(w,'=>',' | '.join(f"{i} {e}"+(f" [MX {mx[i]}]" if i in mx else '') for i,e in h[:2]) or 'NAV')
