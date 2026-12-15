#!/usr/bin/env python3
"""fall_et.py [k-NN …] — gala skenēšana (et_ord.py, bez tīkla): SASKAŅA (īp.v./asesõna + nimisõna bez kopīga skaitļa-locījuma), EITUS (ei/pole/ära … + papildinātājs omastavā — jābūt osastav),
MA/DA (pean/hakkan + da; tahan/võin/oskan + ma), REKTSIOON (ootama, armastama … + osastav; meeldib + nimetav; huvituma … + -st; kohtuma … + -ga), HULK (palju/vähe + osastav).
Viltus trauksmes iespējamas — skatīt ar aci."""
import glob, json, re, sys
sys.path[:0] = ['/home/claude/de-lv-app/courses/es/tools', '/home/claude/de-lv-app/courses/es/tools/claude_threads']
import check_cards_lang as C, et_ord
E = '/home/claude/de-lv-app/courses/es'
ks = sys.argv[1:] or sorted(re.search(r'k-\d+', f).group() for f in glob.glob(E + '/cards/et/k-*.json'))
MA = {'pidama', 'hakkama', 'minema', 'õppima', 'sundima', 'jääma', 'harjuma', 'sattuma', 'kutsuma', 'saatma', 'tulema', 'panema', 'asuma', 'kippuma'}
DA = {'tahtma', 'võima', 'saama', 'oskama', 'tohtima', 'suutma', 'julgema', 'püüdma', 'proovima', 'jõudma', 'kavatsema', 'armastama', 'unustama', 'otsustama', 'lubama', 'soovima', 'aitama', 'laskma', 'viitsima', 'meeldima', 'paluma', 'käskima', 'lootma', 'kartma', 'üritama', 'plaanima', 'tavatsema', 'mõistma'}
OSA = {'ootama', 'armastama', 'otsima', 'kartma', 'aitama', 'vajama', 'usaldama', 'kuulama', 'vihkama', 'külastama', 'vältima', 'tänama', 'austama', 'jälgima', 'toetama', 'imetlema', 'igatsema', 'puudutama', 'kasutama', 'nautima'}
ST = {'huvituma', 'sõltuma', 'koosnema', 'loobuma', 'hoolima', 'unistama', 'erinema'}
GA = {'kohtuma', 'tutvuma', 'abielluma', 'harjuma', 'nõustuma', 'tegelema', 'sarnanema', 'arvestama', 'leppima'}
n = 0
def rep(k, c, f, kind, frag):
    global n; n += 1; print(kind, k, c['id'], f, frag, sep='\t')
def verb(w):
    a = et_ord.look(w); return {x[0] for x in a} if a and all(x[1] == 'V' for x in a) else set()
def noun(w):
    a = et_ord.look(w); return a and all(x[1] == 'S' and x[2] for x in a)
for k in ks:
    for c in json.load(open(f'{E}/cards/et/{k}.json', encoding='utf-8')):
        S = C.spanish_tokens(c)
        for f, t in C.texts(c):
            T = [(m.group(), m.start(), m.end()) for m in C.WORD.finditer(t)]
            for i, (w, a, b) in enumerate(T):
                if w.lower() in S: continue
                nxt = T[i + 1] if i + 1 < len(T) and t[b:T[i + 1][1]] == ' ' and T[i + 1][0].lower() not in S else None
                frag = t[max(0, a - 25):b + 45]
                vs = verb(w)
                if nxt and noun(nxt[0]):
                    aw = et_ord.look(w); A = et_ord.cases(w); B = et_ord.cases(nxt[0])
                    if aw and all(x[1] in ('A', 'C', 'U', 'O') and ' ' in x[2] or x[0] in ('see', 'too', 'iga', 'mõni', 'teine', 'kogu') and x[1] == 'P' for x in aw):
                        ok = A & B or any(x[:2] + ' g' in A or x[:2] + ' ' + x[3:] in A for x in B if x[3:] in ('ter', 'es', 'ab', 'kom')) or ('sg g' in A and 'sg adt' in B) or ('sg adt' in B and 'sg p' in A) or ('sg ill' in A and 'sg adt' in B) or ('sg adt' in A and 'sg ill' in B)
                        if not ok: rep(k, c, f, 'SASKAŅA', frag)
                    if vs & OSA and not B & {'sg p', 'pl p'} and B & {'sg g', 'sg n', 'pl n', 'pl g'}:
                        nn = T[i + 2] if i + 2 < len(T) and t[nxt[2]:T[i + 2][1]] == ' ' else None
                        if not (B & {'sg g', 'pl g'} and nn): rep(k, c, f, 'REKTSIOON osastav', frag)
                    if vs & ST and not {x[3:] for x in B} & {'el', 'g'}: rep(k, c, f, 'REKTSIOON -st', frag)
                    if vs & GA and not {x[3:] for x in B} & {'kom', 'g'}: rep(k, c, f, 'REKTSIOON -ga', frag)
                    if 'meeldima' in vs and B and B <= {'sg p', 'pl p', 'sg g', 'pl g'} and not (i + 2 < len(T) and t[nxt[2]:T[i + 2][1]] == ' ' and B & {'sg g', 'pl g'}): rep(k, c, f, 'MEELDIMA + nimetav', frag)
                    if w.lower() in ('palju', 'vähe', 'rohkem', 'vähem', 'natuke', 'veidi', 'piisavalt') and B and not B & {'sg p', 'pl p'} and B & {'sg n', 'sg g', 'pl n'} and nxt[0].lower() not in ('aega',): rep(k, c, f, 'HULK + osastav', frag)
                if w.lower() in ('ei', 'pole', 'ära', 'ärge', 'ärme') and i + 2 < len(T):
                    j = i + (1 if w.lower() == 'pole' else 2)
                    if w.lower() == 'ei' and j < len(T) and T[j][0].lower() in ('ole', 'saa', 'tohi', 'taha', 'oska') : pass
                    if j < len(T) and t[b:T[j][1]].count(',') == 0 and noun(T[j][0]) and T[j][0].lower() not in S:
                        B = et_ord.cases(T[j][0]); end = t[T[j][2]:T[j][2] + 1]
                        if B and B <= {'sg g', 'sg adt'} and end in '.,!?;)“' : rep(k, c, f, 'EITUS + osastav', frag)
                if vs:
                    for q in range(i + 1, min(i + 5, len(T))):
                        if re.search(r'[,.;:!?–(„“]', t[b:T[q][1]]): break
                        if T[q][0].lower() in S: break
                        an = et_ord.look(T[q][0])
                        if an and all(x[1] == 'V' for x in an):
                            F = {x[2] for x in an}
                            if vs & MA and not vs & DA and F == {'da'} and not (vs & {'tulema', 'minema', 'jääma', 'panema', 'õppima'}): rep(k, c, f, 'MA-tegevusnimi', frag)
                            if vs & DA and not vs & MA and F == {'ma'}: rep(k, c, f, 'DA-tegevusnimi', frag)
                            break
print('kopā', n, file=sys.stderr)
