"""Citu kursu kandidāti: pilns teikums aiz kola ar mazo burtu, sākas ar norvēģu vārdu → nb/kolon-kand.tsv (id, vieta, teksts)"""
import re,sys,collections;sys.path.insert(0,'.')
from kolon_h import main
from nkan import *
ES=set(open('nb/es_words.txt').read().split()) if 0 else set()
R=[x.rstrip('\n').split('|',4) for x in open('nb/kolon_c.txt')][1:]
OKX=set('jeg du han hun det den de vi man dette disse dere noe noen ingen alle alt en ei et én ett i på med til for fra av ved om under over etter før som mange noen begge hver hvert her der da så også bare først verbet ordet substantivet adjektivet'.split())
o=[]
for f,i,p,j,c in R:
    if not main(c):continue
    k=re.sub('^[_«(*]+','',c);w=re.findall(r"[^\W\d_]+",k)
    if re.match(r'(der|die|das|dem|den|ein|eine) [A-ZÄÖÜ]',k) or re.match(r'(el|la|los|las|un|una|lo|al|en|de|por|a|con|es|me|te|se|ser|estar|no|si|más|muy) ([a-záéíóúñ]+)',k) and not (an(w[1].lower()) and w[0] in('en','de')):continue
    if c.startswith('*'):continue
    if re.match(r'[\wäöüßáéíóúñ]+ (betyr|er|heter|kommer)\b',k) and not (w[0].lower() in OKX or any(a[1]=='N' and a[2].endswith('best') and not a[2].endswith('ubest') or a[2].endswith('pl.ubest') for a in an(w[0].lower()))):continue
    o.append((f,i,p,c))
print(len(o),collections.Counter(re.sub(r'(/nb.*|/k-.*)','',x[0]) for x in o))
open('nb/kolon-kand.tsv','w').write(''.join(f'{n}\t'+'\t'.join(x)+'\n' for n,x in enumerate(o,1)))
t=list(dict.fromkeys(x[3] for x in o));print(len(t),sum(map(len,t)))
