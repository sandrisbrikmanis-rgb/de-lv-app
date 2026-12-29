"""python3 tools/build_us_formas.py — ASV vārdi ar artikulu un daudzskaitli: variants/us/vardi-formas.tsv (id, us, daudzskaitlis).
Nāk no variants/us/vardi.tsv un pamata artikula/daudzskaitļa (work/out). Izņēmumus labot šeit, nevis tsv."""
import csv,glob,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
T=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
G={r['id']:r for f in sorted(glob.glob('work/out/en-*.tsv')) for r in T(f)}
NEVIENA={'light rail','pavement','lost and found'}   # bez daudzskaitļa
BEZART={'light rail','pavement'}
TIESI={'a2:1545':('a scale','scales'),'a2:629':('a carry-on','carry-ons')}   # ASV skaitāmi, britu vārds ne
PL={"doctor's office":"doctors' offices",'moose':'moose','shrimp':'shrimp','mailman':'mailmen','handyman':'handymen','young man':'young men','means of transportation':'means of transportation','lad':'lads','john':'johns','gentleman':'gentlemen','matter of honor':'matters of honor','place of honor':'places of honor','guard of honor':'guards of honor','word of honor':'words of honor','obligation of honor':'obligations of honor','center of gravity':'centers of gravity','main focus':'main focuses','center of an epidemic':'centers of an epidemic','offense against public morals':'offenses against public morals'}
def art(w):
    if re.match(r'(uni|use|euro|one\b|US\b)',w,re.I):return 'a'
    if re.match(r'(hour|hono|heir|ATM\b|X-)',w):return 'an'
    return 'an' if w[0].lower() in 'aeiou' else 'a'
def pl(w):
    if w in PL:return PL[w]
    if w in NEVIENA:return ''
    if re.search(r'[^aeiou]y$',w):return w[:-1]+'ies'
    return w+('es' if re.search(r'(s|x|z|ch|sh)$',w) else 's')
o=[]
for r in T('variants/us/vardi.tsv'):
    g=G[r['id']];A=g['en_article'].split(' • ') if g['en_article'] else [];P=g['en_plural'];W=r['us'].split(' • ');B=g['en'].split(' • ');q=P.split(' • ')
    full=len(A)>=len(B)
    a=[]; b=[]
    for i,w in enumerate(W):
        has=bool(A) and (full or i<len(A))
        a.append((art(w)+' ' if has and full and w not in BEZART else '')+w)
        if P and has:
            if w in B and len(q)==len(B):b.append(q[B.index(w)])
            else:b.append(pl(w))
    if r['id'] in TIESI:o.append((r['id'],*TIESI[r['id']],'',g['en'],P));continue
    o.append((r['id'],' • '.join(a),' • '.join(x for x in b if x),g['en_article'],g['en'],P))
open('variants/us/vardi-formas.tsv','w',encoding='utf-8').write('id\tus\tdaudzskaitlis\n'+''.join('\t'.join(x[:3])+'\n' for x in o))
if __name__=='__main__':
    print(len(o)); print('; '.join(f'{x[1]} | {x[2]}' for x in o if x[2])); print('--bez dsk., ar artikulu:',[x[1] for x in o if x[3] and not x[2]]); print('--nedaudz.:',[x[1] for x in o if not x[3]])
