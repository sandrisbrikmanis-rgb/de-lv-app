"""python3 riki/buve.py <teksts.txt>...: teksts → NN-nosaukums.json. Rindas: '# fails|id|virsraksts|angliski', '> ievads', 'pec: …', '## sadaļa', 'L a|b|c', 'X en|lv', 'C lv|en', 'F galva;rinda;rinda' (šūnas ar |), pārējais = skaidrojums"""
import json,sys,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
K={'L':'list','X':'ex','C':'cards'}
def save(d,f):json.dump(d,open(f'{D}/{f}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for p in sys.argv[1:]:
    d=None
    for x in open(p,encoding='utf-8'):
        x=x.strip()
        if not x:continue
        if x.startswith('# '):
            if d:save(d,f)
            f,i,t,s=[y.strip() for y in x[2:].split('|')];d={'id':i,'title':t,'subtitle':s,'intro':'','sections':[],'pec':'Ieteicams pēc 21. nodarbības'}
        elif x.startswith('> '):d['intro']=x[2:]
        elif x.startswith('pec: '):d['pec']=x[5:]
        elif x.startswith('## '):d['sections'].append({'title':x[3:],'b':[]})
        else:
            b=d['sections'][-1]['b']
            if x[:2] in('L ','X ','C '):
                r=[y.strip() for y in x[2:].split('|')];t=K[x[0]]
                if b and b[-1]['t']==t:b[-1]['rows'].append(r)
                else:b.append({'t':t,'rows':[r]})
            elif x[:2]=='F ':
                R=[[y.strip() for y in z.split('|')] for z in x[2:].split(';')];b.append({'t':'forms','head':R[0],'rows':R[1:]})
            else:b.append({'t':'text','s':x})
    save(d,f)
