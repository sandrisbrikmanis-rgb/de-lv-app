"""Saskaņa, prievārdu locījumi, noliegums, rekcija LT kartītēs un nodarbībās (lt_ord.py)."""
import re,sys,collections
sys.path.insert(0,'/home/claude/w');import lt_ord as O, lttok
PR={}
for ws,c in(('iš be nuo iki prie ant dėl tarp šalia virš vietoj vietoje anapus ligi netoli pasak išilgai link viduryje dėka virš žemiau aukščiau','K'),('į per pas prieš pro apie aplink pagal palei skersai priešais','G'),('su ties sulig','Įn'),('po','K G Įn'),('už','K G')):
    for w in ws.split():PR[w]=set(c.split())
g=lambda s:s.replace(' įv.','')
REK={r'(?:nor(?:iu|i|ime|ite|ėjau|ėjo|ėčiau|ėtum|ėtų|ėti|s|ėsi)|(?:pa|su)?ieško\w*|(?:pa|su)?lauk(?:iu|i|ia|iame|iate|iau|ė|ti|siu|s|k|kite)|(?:pa|iš|su)?praš(?:o\w*|au|ė\w*|yti|yk\w*)|bijo\w*|klausau|klauso|klausė|klausausi|klausosi|(?:pa)?siek\w+|(?:iš)?veng\w*|reikia|reikėjo|reikės|reikėtų|trūksta|trūko|užtenka|užteko|užteks|mokausi|mokosi|mokėsi|mokytis|(?:pa)?siilg\w+|atsisak\w+|(?:pa)?reikalau\w+|(?:pa)?linkiu|(?:pa)?linkėti|netekti|neteko|atsikrat\w+|(?:pri)?pil\w+)':{'K'},
 r'(?:(?:pa)?pad(?:eda|edu|edi|ėjo|ėti|ės|ėk|ėtų|ėsiu)|(?:pa)?skambin\w+|patinka|patiko|(?:pa)?dėkoj\w+|(?:su)?trukdo|trukdė|pritar\w*|vadovauj\w+|vadovav\w+|atstovauj\w+|atstovav\w+|priklaus\w+|priešin\w+si|paklus\w+)':{'N'},
 r'(?:(?:ap|nu|pra)?džiaug\w+|(?:su)?domi(?:uosi|si|masi)|domėjosi|domėtis|didžiuoj\w+|(?:pa)?naudoj(?:uosi|asi|amės)|(?:pa)?naudotis|(?:pa)?rūpin\w+si|(?:pa)?tik(?:iu|i|ėjo|ėti)|pasitik\w+|(?:pa)?sižavė\w+|(?:pa)?naudokis|(?:su)?rizik\w+|tapo|tapti|tampa|dirb\w+|serg\w+|sirg\w+|susirg\w+|pasirūp\w+)':{'Įn','V','N'}}
out=collections.defaultdict(list);seen=set();c={}
def look(w):
    if w not in c:c[w]=O.look(w)
    return c[w]
TIME=re.compile(r'(?:dien|nakt|valand|savait|mėnes|met|minut|vakar|ryt|vasar|žiem|ruden|pavasar|sekund|kart|\w+dien|sausi|vasar|kov|baland|geguž|birž|liep|rugp|rugs|spal|lapkr|gruod|laik|ilg|vis|kelis)',re.I)
SKIP=set('savo tavo mano jo jos jų mūsų jūsų noriu nori labai man tau jau gerai tiek visai reikia tai viso daug mažai kiek keli kelios tik ne ar per kam ką kas ko viena vieną vienas'.split())
for x in list(lttok.cards())+list(lttok.lessons()):
    s=lttok.clean(x[4])
    if s in seen:continue
    seen.add(s)
    def rep(k,fr):out[k].append(f"{x[0]}:{x[1]}\t{x[3][:50]}\t{fr}\t{x[4][:300]}")
    for seg in re.split(r'[^\w\s’\'-]+|\s[—–-]\s|\s{2,}',s):
        ws=seg.split()
        for i in range(len(ws)-1):
            w,v=ws[i],ws[i+1];lw=w.lower();av=look(v);aw=look(w)
            CASX={z[4] for z in av if z[4]}
            NX=[look(q) for q in ws[i+2:i+5]] if 'K' in CASX or v.lower() in('savo','mano','tavo','jo','jos','jų','kiek','kelis') else []
            if v.lower() in('per','savo','mano','tavo','to','kitų','kitokiu') and lw in PR:continue
            nn=[z for z in av if z[1].startswith('lietv') and z[4]]
            if aw and lw not in SKIP and not re.search('(?:iai|iau)$',lw) and av and len(nn)==len(av) and all(z[1].startswith(('īp. v.','aukš','nev.','veik.')) or z[0] in('tas','šis','kitas','kuris','visas') for z in aw):
                A={(g(z[2]),z[3],z[4]) for z in aw if z[4]};B={(z[2],z[3],z[4]) for z in nn}
                if A and not A&B and not any((z[2],z[3],z[4]) in A for q in NX for z in q if z[1].startswith('lietv')) and not (lw in('galima','paprastai','rašomas','rašoma') or NX==[] and {z[4] for z in nn}<={'K','Vt'} or {z[4] for z in nn}<={'Įn','N','Vt'} and w.endswith(('as','a','i','us','ti'))):rep('SASKANA',w+' '+v)
            if lw in PR and av and all(z[4] in O.CASES for z in av if z[1]!='darb. v.') and not any(z[1]=='darb. v.' for z in av):
                C={z[4] for z in av}
                if not C&PR[lw] and not any(z[4] in PR[lw] for q in NX for z in q):rep('PRIEVARDS',w+' '+v)
            if av and len(nn)==len(av):
                cv={z[4] for z in nn}
                if re.match(r'ne[^\W\d_]{3,}$',lw) and cv<={'G','V'} and 'G' in cv and all(z[1]=='darb. v.' for z in aw) and lw not in('nebent','netgi','neseniai') and not TIME.match(v):rep('NOLIEGUMS',w+' '+v)
                for rx,q in REK.items():
                    if re.fullmatch('(?:ne|nebe)?'+rx,lw) and not cv&q and not cv<={'Vt'} and not any(z[4] in q for qq in NX for z in qq if z[1].startswith('lietv')) and not TIME.match(v):rep('REKCIJA '+'/'.join(sorted(q)),w+' '+v)
for k,v in out.items():print(k,len(v))
open('/home/claude/w/lt/L5-saskana.txt','w').write('\n'.join(f'{k}\t{l}' for k,v in out.items() for l in v))
