import glob,os,collections
K='kt/sl/';T='/home/claude/de-lv-app/courses/en/cards/tulk/sl/'
O=collections.OrderedDict();nor=[]
REJ={'reference':'Noraidīts: SSKJ² šīs nozīmes nav, bet „sklic” = atsauce lieto Slovēnijas augstskolu norādījumos („Sklic na celotni vir”, dlib.si; „bibliografski sklici”, mfdps.si, teof.uni-lj.si)',
'weird':'Noraidīts: SSKJ² hecen 2. nozīmes piemērs „imajo precej hecno mnenje”; LV „savāds, jocīgs (sarunvalodā)”, kartītē atzīmēts (pogovorno)',
'pitcher':'Noraidīts: vārdam „udarjalec” avota nav, bet arī citam sporta terminam avota nav; pēc lietotāja noteikuma atstāj un pieraksta kā neapstiprinātu'}
MOD={'minister':(' _Pastor_ ',' _Duhovnica_ ','SSKJ² duhovnica = „ženska, ki opravlja bogoslužje … evangeličanska duhovnica”; tā arī RTV SLO („evangeličanska duhovnica Jana Kerčmar”). „Pastorica” nav SSKJ², Pravopisā un Sloleksā (1. palīgs ieteica „Pastor”, Claude pārrakstīja, jo runa ir par sievieti)'),
'cord':('potrebujem tanko vrvico','potrebujem vrvico','SSKJ² motvoz ir „star.”; neitrāls vārds „vrvica” (SSKJ²: „tanka vrvica”), tas pats vārds ir šajā kartītē (Claude saīsināja piemēru)')}
for d in('claude1','vard1'):
    for p in sorted(glob.glob(K+d+'/*.tsv')):
        f=os.path.basename(p)[:-4]
        for s in open(p):
            x=s.rstrip('\n').split('\t');k=x[0]
            if d=='vard1' and k in REJ and not(k=='pitcher' and 'šilt' in x[2]):nor.append(f'{f}\t'+'\t'.join(x[:4])+'\t'+REJ[k]);continue
            if d=='vard1' and k in MOD:
                a,b,w=MOD[k];assert a in x[3],x;x[3]=x[3].replace(a,b);x[4]=w
            assert (f,x[2]) not in O;O[f,x[2]]=x
os.makedirs(K+'vard1f',exist_ok=True)
by=collections.defaultdict(list)
for (f,_),x in O.items():by[f].append('\t'.join(x))
for f,v in by.items():open(K+f'vard1f/{f}.tsv','w').write('\n'.join(v)+'\n')
open(K+'noraiditie.tsv','w').write('\n'.join(nor)+'\n')
open(K+'vard1f-nod.tsv','w').write('1947\tura (na steni)\tura\tTā pati latviešu atslēga „pulkstenis” ir „the watch” (21. lekcija) un „clock” (izrunas lapa); „na steni” kabatas pulkstenim nav pareizi (1999. rindā to ņem no kabatas). SSKJ² ura = ierīce laika mērīšanai, der abiem (1. palīgs ieteica „žepna ali zapestna”, Claude pārrakstīja)\n1761\tUsede se pred tablo.\tUseda se pred tablo.\tis sitting down = notiek tagad: nedov. usedati se (SSKJ²), kā 1756., 1765. un 1766. rindā\n')
print(len(O),len(nor));L=set()
for (f,o),x in O.items():
    for p in glob.glob(T+'*.txt'):
        g=os.path.basename(p)[:-4]
        if g!=f and o in open(p).read().split('\n'):print('ARĪ',g,o[:100])
