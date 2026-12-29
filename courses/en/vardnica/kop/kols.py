"""kop/kols.py <l>: pēc kola — mazais/lielais burts un vai ir locīts darbības vārds (spaCy). → <l>/kols.tsv"""
import sys;from pamats import *
l=sys.argv[1];nlp=None
if l not in('cs','tr'):import spacy;nlp=spacy.load({'gr':'el'}.get(l,l)+'_core_news_md',exclude=['ner'])
MAIN={'sv':'Grundidé','de':'Hauptgedanke','tr':'Temel anlam'}.get(l,'§§');O=[]
for x in list(cards(l))+list(lessons(l)):
    t=re.sub(r'\*[^*]*\*','X',re.sub(r'\{[^}]*\}','X',x[4])).replace('_','')
    for m in re.finditer(r': ',t):
        r=re.split(r'(?<=[.!?;]) ',t[m.end():])[0]
        if len(r.split())<3 or t[:m.start()].endswith(MAIN):continue
        c=r.lstrip('”“„«»"(‘’\'');k='X' if c[:1]=='X' else 'L' if c[:1].isupper() else 'm'
        fin='?'
        if nlp:
            d=nlp(r);fin='+' if any('Fin' in w.morph.get('VerbForm') or 'Imp' in w.morph.get('Mood') for w in d) and any(w.dep_.startswith(('nsubj','sb','expl')) for w in d) else '-'
        O.append((k+fin,f'{x[0]}:{x[1]}',x[2],t[max(0,m.start()-45):m.end()]+'¦'+r))
print(l,collections.Counter(o[0] for o in O));open(f'{l}/kols.tsv','w').write('\n'.join('\t'.join(o) for o in O)+'\n')
