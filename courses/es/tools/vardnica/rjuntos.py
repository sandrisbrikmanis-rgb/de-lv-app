import json,glob,re,subprocess,sys
sys.path.insert(0,'tools');import lesson_i18n as M
T1='Divskani ue un ie izrunā vienā zilbē: *tienes* (TJEnes), *juntos* (HUNtos) — j kā h.'
T2='Divskani ue un ie izrunā vienā zilbē: *puedo* (PUEdo), *tienes* (TJEnes). Burtu j izrunā kā h: *juntos* (HUNtos).'
JL='Burtu j izrunā kā h: *jarra* (HArra), *junto* (HUNto).'
IP={'responDER':'rresponDER','regaLAR':'rregaLAR','rekoHER':'rrekoHER','roDAR':'rroDAR','el reLOH':'el rreLOH'}
SR=glob.glob('lessons/lv/*.json')+glob.glob('variants/mx/lessons/lv/*.json')
# 1) avots: visi ipa ar vienu r vārda sākumā
def ipas(x,o):
    if isinstance(x,dict):
        if 'ipa' in x and re.search(r'(^|[ /(])[rR](?![rR])',x['ipa']):o.append((x.get('es'),x['ipa']))
        for v in x.values():ipas(v,o)
    elif isinstance(x,list):
        for v in x:ipas(v,o)
for p in sorted(SR):
    o=[];ipas(json.load(open(p)),o)
    for a in o:print('viens r:',p,a)
for p in SR:
    s=open(p,encoding='utf8').read()
    for a in list(IP)+[T1]:
        n=s.count('"'+a+'"')
        if n:print(p,a[:30],n)
    if 'juntos* (HUNtos)' in s and T1 not in s:print('CITS',p)
if len(sys.argv)>1:
    for p in SR:
        s=s0=open(p,encoding='utf8').read()
        for a,b in IP.items():s=s.replace('"'+a+'"','"'+b+'"')
        s=s.replace('"'+T1+'"','"'+T2+'"')
        if s!=s0:open(p,'w',encoding='utf8').write(s)
    k=M.key
    for f in sorted(glob.glob('lessons/i18n/*.json')):
        l=f.split('/')[-1][:-5]
        if l=='lv':continue
        s=open(f,encoding='utf8').read();d=json.loads(s)
        for a,b in IP.items():
            t=d.pop(k(a),None)
            if t is None:t_=[x for x in d if x==k(b)];print('NAV',l,a,t_);continue
            u=re.sub(r'(^|(?<= ))([rрρ])(?!\2)',lambda m:m[2]*2,t,count=1)
            d[k(b)]=u
        t=d.pop(k(T1));J=d[k(JL)]
        pu=d[k('PUEdo')];m=re.search(r'\*tienes\* \([^)]*\)',t);ju=re.search(r'\*juntos\* \([^)]*\)',t)
        d[k(T2)]=t[:m.start()]+f'*puedo* ({pu}), '+m[0]+'. '+J[:J.index('*jarra*')]+ju[0]+'.'
        json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=0 if '\n' in s[:5] else None,sort_keys=list(json.loads(s))==sorted(json.loads(s)))
        print(l,[d[k(b)] for b in IP.values()],d[k(T2)])
