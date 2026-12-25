import glob,re,os,collections,sys,json
R='/home/claude/de-lv-app/courses/en/cards/tulk/mk/'
RU=[(r'(?<![а-шј-џѓќ])училишен(?![а-шј-џѓќ])','училиштен','DRMJ „училиштен“ (vīr. dz. ar т; siev. „училишна“); Vikivārdnīca „училишен“ = nenormatīvs'),(r'(?<![а-шј-џѓќ])Училишен(?![а-шј-џѓќ])','Училиштен','DRMJ „училиштен“ (vīr. dz. ar т; siev. „училишна“); Vikivārdnīca „училишен“ = nenormatīvs'),
(r'билијард','билјард','DRMJ „билјард“; „билијард“ Vikivārdnīcā kļūdaina rakstība'),(r'Нерѓосувачки','Не’рѓосувачки','Vikivārdnīca „не’рѓосувачки“ (’рѓосува ar apostrofu)'),
(r'(?<![а-шј-џѓќ])оргулист(?![а-шј-џѓќ])','оргулар','DRMJ „оргулар“ 2. = kas spēlē ērģeles; „оргулист“ DRMJ nav'),(r'(?<![а-шј-џѓќ])доблесен(?![а-шј-џѓќ])','доблестен','DRMJ „доблестен“'),(r'(?<![а-шј-џѓќ])усен преведувач(?![а-шј-џѓќ])','устен преведувач','DRMJ „устен“; „усен“ DRMJ nav'),
(r'(?<![а-шј-џѓќ])пециво(?![а-шј-џѓќ])','печиво','DRMJ „печиво“'),(r'’рбетен',"’рбетен",''),(r'(?<![а-шј-џѓќ])вкиснат(?![а-шј-џѓќ])','скиснат','DRMJ „скисне“ 2. = par ēdienu, sabojājas; „вкисне“ DRMJ nav'),(r'(?<![а-шј-џѓќ])вкиснато(?![а-шј-џѓќ])','скиснато','DRMJ „скисне“; „вкисне“ DRMJ nav'),(r'(?<![а-шј-џѓќ])се вкисна(?![а-шј-џѓќ])','се скисна','DRMJ „скисне“'),
(r'изветрено','изветреано','DRMJ „изветреан“; „изветрен“ DRMJ nav'),(r'крварењето','крвавењето','DRMJ „крвави“ 1. [hemorrhage]; Vikivārdnīca „крварење“ = nenormatīvs'),(r'(?<![а-шј-џѓќ])дамчест(?![а-шј-џѓќ])','дамкав','DRMJ „дамкав“; „дамчест“ DRMJ nav'),(r'(?<![а-шј-џѓќ])кирајџија(?![а-шј-џѓќ])','кираџија','DRMJ „кираџија“'),
(r'се заснова на','се темели на','DRMJ dod tikai „заснован“; Vikivārdnīca „заснова“ = nenormatīvs')]
n=0
for p in sorted(glob.glob(R+'*.txt')):
    o=[];en=''
    for s in open(p).read().split('\n'):
        if s[:2]=='@ ':en=s[2:].split(' | ')[0].strip()
        t=s;w=[]
        for a,b,c in RU:
            u=re.sub(a,b,t)
            if u!=t:w.append(c)
            t=u
        if t!=s:o.append('\t'.join([en,'A',s,t,'Claude: '+'; '.join(dict.fromkeys(w))]))
    if o:open('/tmp/vard1e/'+os.path.basename(p)[:-4]+'.tsv','w').write('\n'.join(o)+'\n');n+=len(o)
print(n)
