"""„znamená” + violetais: nominatīvs, akuzatīvs vai pēdiņas"""
import re,collections,sqlite3,sktok,sys
c=sqlite3.connect('sk/md.sqlite')
def F(w):
    r=set()
    for l,t in c.execute('select lemma,tag from m where forma in (?,?)',(w,w.lower())):
        if t[0] in 'SAPN' and len(t)>=5 and t[4].isdigit():r.add(t[0]+t[2:5])
        elif t[0]=='V':r.add('V')
        else:r.add('x')
    return r
def kl(ws):
    # pirmais vārds, kam ir S/A analīze un kas viennozīmīgi šķir 1/4
    k=[]
    for w in ws:
        f=F(w);n=[q for q in f if q[0] in 'SAPN']
        if not n:continue
        cs={q[-1] for q in n}
        if '1' in cs and '4' not in cs:k.append('NOM')
        elif '4' in cs and '1' not in cs:k.append('AKUZ')
        elif '1' in cs:k.append('=')
        else:k.append('cits')
    return k
if __name__=='__main__':
    CN=collections.Counter();ex=collections.defaultdict(list)
    for x in list(sktok.cards())+list(sktok.lessons()):
        if x[2] not in 'XTIL':continue
        for m in re.finditer(r'\b(znamená|znamenajú|znamenal[aoi]?|znamenať|neznamená)\b',x[4]):
            seg=re.split(r'[.;:!?–—](?=\s|$)',x[4][m.end():])[0]
            for v in re.finditer(r'([„]?)_([^_]+)_',seg):
                k='Q' if v[1] else '/'.join(dict.fromkeys(kl(re.findall(r'[^\W\d_]+',v[2])))) or '-'
                if k!='Q':k={'NOM':'NOM','AKUZ':'AKUZ'}.get(next((q for q in k.split('/') if q in('NOM','AKUZ')),''),'=')
                CN[k]+=1;ex[k].append(f'{x[0]}:{x[1]}\t[{v[2]}]\t{x[4][:220]}')
    print(CN)
    for k in ex:open(f'sk/zn-{k}.txt','w').write('\n'.join(ex[k]))
