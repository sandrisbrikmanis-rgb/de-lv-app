import gzip,json,collections
L={'sr','sh','bs','hr','cs','pl','ru','fr','de'};o=open('dl/en_x.tsv','w');n=0
for l in gzip.open('dl/dictionary_English.jsonl.gz','rt'):
    if '"translations"' not in l:continue
    d=json.loads(l)
    T=list(d.get('translations',[]))
    for s in d.get('senses',[]):
        for t in s.get('translations',[]):T.append(dict(t,sense=t.get('sense') or '; '.join(s.get('glosses',[])[-1:])))
    for t in T:
        c=t.get('lang_code') or t.get('code')
        if c in L and t.get('word'):o.write('\t'.join([d['word'],d.get('pos',''),c,t['word'],str(t.get('sense',''))[:160].replace('\n',' ').replace('\t',' ')])+'\n');n+=1
print(n)
