import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f)); print('=====',f,'|',d['title'],'|',d['subtitle'],'|',d['pec']); print(d['intro'])
    for s in d['sections']:
        print('##',s['title'])
        for b in s['b']:
            if b['t']=='text': print('  ·',b['s'])
            elif b['t']=='forms': print('  T',b['head'],' / '.join(' '.join(r[1:]) for r in b['rows']))
            else: print('  '+b['t'][0].upper(),' ;; '.join(' — '.join(r) for r in b['rows']))
