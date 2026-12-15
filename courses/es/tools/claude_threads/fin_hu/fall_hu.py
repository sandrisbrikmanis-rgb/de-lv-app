#!/usr/bin/env python3
"""fall_hu.py [k-NN …] — gala skenēšana (hu_ord.py, bez tīkla):
TÁRGYAS  — noteikts papildinātājs (azt/ezt/őt/őket/a(z) X-t) blakus darb. vārdam alanyi (nenoteiktā) konjugācijā; ALANYI — egy X-t/valamit/semmit/mit/engem-tips blakus tárgyas darb. vārdam;
VAN      — īpašības vārds + van/vannak 3. personā (Ana fáradt ✗van); SZÁM — skaitlis + lietv. + darb. v. daudzskaitlī; NÁK — én + -nák; IK — -ik verbs 1. pers. ar -ek/-ok (eszek);
BAN      — kustības verbs + -ban/-ben vai atrašanās verbs + -ba/-be. Viltus trauksmes iespējamas — skatīt ar aci."""
import glob, json, re, sys
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, hu_ord as H
E = '/home/claude/de-lv-app/courses/es'
ks = sys.argv[1:] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/hu/k-*.json'))
DEFPR = {'azt', 'ezt', 'őt', 'őket', 'azokat', 'ezeket', 'önt', 'önöket', 'magát', 'egymást', 'mindkettőt', 'mindegyiket'}
IND = {'valamit', 'semmit', 'mit', 'valakit', 'senkit', 'kit', 'mindent', 'sokat', 'egyet', 'mennyit', 'mindenkit'}
MOVE = {'megy', 'jön', 'utazik', 'elmegy', 'bemegy', 'költözik', 'elutazik', 'érkezik', 'megérkezik', 'siet', 'indul', 'elindul', 'visszamegy', 'hazamegy', 'beül', 'belép'}
STAY = {'lakik', 'él', 'van', 'dolgozik', 'ül', 'fekszik', 'áll', 'alszik', 'tartózkodik', 'található', 'marad'}
n = 0
def rep(*a):
    global n; n += 1; print(*a, sep='\t')
def kinds(w): return {x[1] for x in H.verbs(w)}
def onlyverb(w): a = H.look(w); return bool(a) and all(x['pos'] == 'vrb' and (not x['ds'] or 'vrb' in x['ds'][-1]) for x in a)
for k in ks:
    D = json.load(open(f'{E}/cards/hu/{k}.json', encoding='utf-8'))
    H.preload({w for c in D for _, t in C.texts(c) for w in C.toks(t)})
    for c in D:
        S = C.spanish_tokens(c)
        for f, t in C.texts(c):
            for s in re.split(r'(?<=[.!?;:])\s+|\s–\s|,\s|[()„”]', t):
                T = C.toks(s); low = [w.lower() for w in T]
                if sum(w in S and not H.look(w) for w in low) > 1: continue
                V = [i for i, w in enumerate(T) if onlyverb(w) and low[i] not in S]
                if len(V) == 1:
                    i = V[0]; K = kinds(T[i]); other = False
                    inf = any('INF' in kinds(w) for w in T)
                    dobj = [w for j, w in enumerate(low) if w in DEFPR or (j > 0 and any(x in ('a', 'az') for x in low[max(0, j - 2):j]) and H.nomcase(w) and 'ACC' in H.nomcase(w) and not 'NOM' in H.nomcase(w))]
                    iobj = [w for j, w in enumerate(low) if w in IND or (j > 0 and 'egy' in low[max(0, j - 2):j] and 'ACC' in H.nomcase(w) and not 'NOM' in H.nomcase(w))]
                    if dobj and not iobj and K == {'INDEF'} and not inf and not any(x in low for x in ('aki', 'ami', 'amit', 'akit', 'nap', 'napot')): rep('TÁRGYAS', k, c['id'], f, s)
                    if iobj and not dobj and K == {'DEF'}: rep('ALANYI', k, c['id'], f, s)
                    L = {x[0] for x in H.verbs(T[i])}
                    cs = [H.nomcase(w) for w in T]
                    if L & MOVE and any(x == {'INE'} for x in cs) and not any(x & {'ILL', 'SBL', 'ALL'} for x in cs) and not any(re.search('[áé]s(?:ban|ben)$|percben|órában|időben|évben|(?:uár|lis|jus|ius|tus|ber)[a-z]*ban', w) for w in low): rep('BAN?', k, c['id'], f, s)
                    if L & STAY and any(x == {'ILL'} for x in cs): rep('BA?', k, c['id'], f, s)
                for i in range(len(T) - 1):
                    a, b = low[i], low[i + 1]
                    if b in ('van', 'vannak') and a not in S and (x := H.look(T[i])) and all(y['pos'] == 'adj' and not (y['inf'] and y['inf'][-1] not in ('NOM', 'PLUR')) and not y['ds'] for y in x) and a not in ('jó', 'rossz'): rep('VAN', k, c['id'], f, s)
                    if a == 'én' and re.search('nák$', b): rep('NÁK', k, c['id'], f, s)
                    if a in ('két', 'három', 'négy', 'öt', 'sok', 'néhány', 'több', 'minden') and i + 2 < len(T) and H.nomcase(b) == {'NOM'} and any('_PL_3' in v[2] for v in H.verbs(T[i + 2])) and onlyverb(T[i + 2]): rep('SZÁM', k, c['id'], f, s)
                for w in T:
                    if w.lower() in ('eszek', 'iszok', 'alszok', 'lakok', 'dolgozok', 'emlékezek', 'játszok', 'haragszok', 'fázok', 'utazok', 'reggelizek', 'ebédelek_', 'vacsorázok', 'mosakodok', 'öltözködök', 'találkozok', 'hiányzok', 'érdeklődök', 'gondolkodok', 'foglalkozok', 'költözök', 'aggódok', 'csodálkozok', 'bízok', 'nyugodjál', 'úszok', 'hazudok_', 'fürdök', 'telefonálok_', 'lefekszek', 'fekszek', 'szokok'): rep('IK', k, c['id'], f, s)
print('kopā', n, file=sys.stderr)
