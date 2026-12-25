"""no šķirkļa (dzimte, formas) izveido locījumus"""
import re
def gen(v,e):
    v=v.lower();g=e['g'];f=[(a.lower(),b.lower()) for a,b in e['f']];o={v}
    m='mashkullore' in g;fe='femërore' in g;adj='mbiemër' in g;n=m or fe or 'emër' in g and not adj
    ds=[b for a,b in f if 'njëjës' in a and 'shquar' in a and 'pashquar' not in a];pi=[b for a,b in f if 'shumës' in a and 'pashquar' in a];pd=[b for a,b in f if 'shumës' in a and 'pashquar' not in a and 'shquar' in a]
    exp=lambda x:[v[:-len(x)+1]+x[1:] if False else x]
    o|=set(ds+pi+pd)
    if m or (n and not fe):
        D=ds or [v+'u' if v[-1] in 'kgh' or v[-1]=='i' and len(v)>2 else v+'i',v+'u' if v[-1] in 'aeiouy' else v+'i']
        if v[-2:] in('ër','ël','ën','ëz'):D+=[v[:-2]+v[-1]+'i']
        if v[-1]=='r':D+=[v[:-1]+'ri']
        for d in D:o|={d,d+'n',d+'t',d[:-1]+'i'}
        pi=pi or [v+x for x in('ë','e','a','','nj','ra','ër')]+([v[:-1]+'nj'] if v[-1]=='r' else [])+[v[:-1]+'q'] 
    if fe:
        st=v[:-1] if v[-1]=='ë' else v
        if v[-1]=='ë' or v[-1] not in 'aeiouy':
            S=[st]+([v[:-2]+v[-1]] if v[-2:] in('ër','ël','ur') else [])
            for s in S:o|={s+'a',s+'ën',s+'ës',s+'e',s+'at',s+'ave',s+'ash',s+'ëve',s+'ët',s+'ësh'}
        elif v[-1]=='e':o|={v+'ja',v[:-1]+'ja',v+'n',v+'s',v+'je',v+'t',v+'ve',v+'sh'}
        else:o|={v+'a',v+'ja',v+'në',v+'së',v+'e',v+'je',v+'n',v+'s',v+'të',v+'ve',v+'sh',v+'ra'}
        pi=pi or [v,v+'ra',st+'a',st+'e']
    if n:
        for p in pi+[x[:-1] for x in pd if x.endswith('t')]+[x[:-2] for x in pd if x.endswith('të')]:o|={p,p+'t',p+'të',p+'it',p+'ve',p+'ëve',p+'sh',p+'ësh',p+'vet'}
    if adj or 'pjesore' in g:
        s=v[:-1] if v[-1]=='ë' else v
        o|={s+x for x in('','ë','e','a','i','u','it','ut','in','un','ën','ës','ja','jen','jes','en','es','at','ët','et','ave','ëve','eve','ash','ësh','esh','më','sa')}
        if v.endswith('ëm'):
            t=v[:-2]+'m';o|={t+x for x in('e','et','ja','en','es','i','it','in','eve','esh','jen','jes')}
        if v.endswith('ër') or v.endswith('ël'):
            t=v[:-2]+v[-1];o|={t+x for x in('a','ën','ës','at','ave','i','it','in','ë','ët','ëve','e')}
        o|={v+x for x in('ët','ëve','at','ave','a','i','it','in')}
    if 'numëror' in g:o|={v+x for x in('t','ta','ve','sh','a','i','ën')}
    return o
