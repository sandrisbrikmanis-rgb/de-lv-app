import gzip,json
L={l.lower() for l in json.load(open('fi/LEM.json'))};O={}
N=[('genitive','singular'),('partitive','singular'),('illative','singular'),('nominative','plural'),('partitive','plural')]
V=[({'first-person','singular','present','indicative'},{'negative','perfect','past'}),({'third-person','singular','past','indicative'},{'negative','perfect','pluperfect'}),({'third-person','singular','present','conditional'},{'negative','perfect'}),({'participle','past','active'},{'negative'}),({'indicative','past','passive'},{'negative','perfect','pluperfect'})]
for s in gzip.open('dl/dictionary_Finnish.jsonl.gz','rt'):
    d=json.loads(s);w=d['word']
    if w.lower() not in L or w in O:continue
    F=[(f['form'],set(f.get('tags',[]))) for f in d.get('forms',[]) if not set(f.get('tags',[]))&{'table-tags','inflection-template','possessive','archaic','rare','dated'}]
    o=[]
    if d.get('pos')=='verb':
        for a,b in V:
            q=next((f for f,t in F if a<=t and not t&b),None)
            if q:o.append(q)
    elif d.get('pos') in('noun','adj','num','pron'):
        for a in N:
            q=next((f for f,t in F if set(a)<=t and len(t)<=3),None)
            if q:o.append(q)
        if d.get('pos')=='adj':o+=[f for f,t in F if t in({'comparative'},{'superlative'})][:2]
    if o:O[w]=[x for x in o if x not in('-','—')]
json.dump(O,open('fi/formas.json','w'),ensure_ascii=False);print(len(O),O.get('talo'),O.get('auttaa'),O.get('vanha'))
