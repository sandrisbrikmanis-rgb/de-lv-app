import subprocess,gzip,json,sys,zlib
out=open('dl/tr_hr.tsv','w')
for ed in ('cswiktionary','dewiktionary','plwiktionary','ruwiktionary','frwiktionary'):
    p=subprocess.Popen(f'curl -sSfL https://kaikki.org/{ed}/raw-wiktextract-data.jsonl.gz | zcat',shell=True,stdout=subprocess.PIPE);n=0
    for l in p.stdout:
        if not any(z in l for z in (b'"hr"',b'"sh"')):continue
        d=json.loads(l)
        if ed=='frwiktionary' and d.get('lang_code')!='fr':continue
        for t in d.get('translations',[]):
            if t.get('lang_code') in ('hr','sh') and t.get('word'):
                out.write('\t'.join([ed[:2],d['word'],d.get('pos',''),t['word'],str(t.get('sense','')).replace('\n',' ').replace('\t',' ')])+'\n');n+=1
        if d.get('lang_code') in ('hr','sh'):
            for s in d.get('senses',[]):
                g='; '.join(s.get('glosses',[]))
                if g:out.write('\t'.join([ed[:2]+'>',d['word'],d.get('pos',''),d['word'],g.replace('\n',' ').replace('\t',' ')])+'\n');n+=1
    out.flush();print(ed,n,flush=True)
