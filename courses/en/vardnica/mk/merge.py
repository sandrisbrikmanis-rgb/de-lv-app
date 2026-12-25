import json,glob,urllib.parse,os,collections
R={}
def put(n,f,g,ds):
    e=R.setdefault(n,{'n':n,'f':f,'g':g,'d':{}});e['f']=e['f'] or f
    for m,en,u,ex in ds:
        d=e['d'].setdefault(m,{'m':m,'en':[],'u':u,'ex':ex});d['en']+=[x for x in en if x not in d['en']]
for p in glob.glob('/home/claude/w/onto-cache/*.json'):
    en=urllib.parse.unquote(os.path.basename(p)[:-5]).split('|')[0]
    for e in json.load(open(p)):put(e['n'],e['f'],e['g'],[(m,[en],', '.join(e['u']),[]) for m in e['m']])
for p in glob.glob('/home/claude/w/drmj-cache/*.json'):
    for e in json.load(open(p)):put(e['n'],e['f'],e['g'],[(d['m'],[y for x in d['en'] for y in x.split(', ')],d['u'],d['ex']) for d in e['d']])
I=collections.defaultdict(list)
for e in R.values():
    e['d']=list(e['d'].values());I[e['n'].split('/')[0].lower()].append(e)
json.dump(I,open('/home/claude/w/mk/drmj-visi.json','w'),ensure_ascii=False);print('šķirkļi',len(R),'vārdi',len(I))
