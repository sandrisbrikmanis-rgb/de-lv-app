import re,glob
D='/home/claude/de-lv-app/courses/en/cards/tulk/pl/'
import collections;C=collections.Counter()
W=r'(?:znaczy|oznacza|też znaczy|zwykle znaczy|także znaczy|może też znaczyć|może też oznaczać|brzmi)'
def f(x):
    if x[:2] in('X ','T ','I '):
        def s(p,r,n):
            nonlocal x
            y=re.sub(p,r,x)
            if y!=x:C[n]+=1;x=y
        s(r'(^[XTI] |[.:] )O(b?) ([^*.:,;–—_]{3,60}?) (\*[^*]+\*) (?='+W+r'\b|to )',r'\1Gdy mowa o\2 \3, \4 ','O X *w*')
        s(r'(^[XTI] |[.:] )O(b?) ([^*.:,;–—_]{3,60}?) (?='+W+r'\b|to _)',r'\1Gdy mowa o\2 \3, ','O X')
        s(r'(^[XTI] |[.:] )(\*[^*]+\*) o ([^*.:,;–—_]{3,50}?) (?='+W+r'\b|to )',r'\1\2, gdy mowa o \3, ','*w* o X')
        s(r'(?<!jeśli )chodzi o (?=_(?![^_]*(?:ość|iec)[_ ])[^_ ]*(?:ć|c)(?: [^_]*)?_)','chodzi o znaczenie ','chodzi o')
        s(r'( [—–]) o (?=_(?![^_]*(?:ość|iec)[_ ])[^_ ]*(?:ć|c)(?: [^_]*)?_)',r'\1 ','– o')
        s(r'jeśli chodzi o _uczestniczyć_','gdy masz na myśli _uczestniczyć_','uczest')
        s(r'podaje się z (?=\*)','podaje się po ','podaje po')
        s(r'(mówi się) z (?=\*)',r'\1, używając ','mówi używając')
        s(r'(mówi się) z czasownikiem (?=\*)',r'\1, używając czasownika ','mówi używając')
        s(r'„_nie musisz_”','„nie _musisz_”','x')
        s(r'To, komu lub czemu się _ustępuje_, podaje','Osobę lub rzecz, której się _ustępuje_, podaje','komu')
        s(r'To, komu się lek przepisuje, pokazuje \*for\* albo osoba tuż po czasowniku','Osobę, której przepisuje się lek, podaje się po *for* albo tuż po czasowniku','komu')
        s(r'(\w+) angielszczyzna\b',r'\1 angielski','ang');
        s(r'(brytyjskiej|amerykańskiej) angielszczyźnie',lambda m:m[1][:-2]+'m angielskim','ang')
        s(r'(brytyjskiej|amerykańskiej) angielszczyzny',lambda m:m[1][:-2]+'go angielskiego','ang')
    if x[:2]=='E ':
        y=re.sub(r'_(Nie) (zadręczaj się|zdradzaj|nadużywaj|schlebiaj|angażuj|przekręcaj)_',r'\1 _\2_',x)
        if y!=x:C['E nie']+=1;x=y
    for a,b in H:
        if a in x:x=x.replace(a,b);C['roka']+=1
    return x
H=[l.split('⇒') for l in '''_Budzik_ nastawia się czasownikiem *set*⇒O nastawianiu _budzika_ mówi się *set*
_Głośność_ zmienia się za pomocą⇒O zmianie _głośności_ mówi się
O _przewadze_ mówi się z czasownikiem⇒O _przewadze_ mówi się, używając czasownika
Lekarz za pomocą *stitches* zaszywa ranę⇒*Stitches* to szwy, którymi lekarz zaszywa ranę
Sznurowadła wiąże się za pomocą *tie*⇒O wiązaniu sznurowadeł mówi się *tie*
człowieka zatrzymuje się za pomocą *stop*⇒o zatrzymaniu człowieka mówi się *stop*
urządzenie wyłącza się za pomocą *turn off*⇒o wyłączaniu urządzenia mówi się *turn off*
spotkanie odwołuje się za pomocą *cancel*⇒o odwołaniu spotkania mówi się *cancel*
Ubranie zdejmuje się za pomocą⇒O zdejmowaniu ubrania mówi się
Ubrania zdejmuje się za pomocą⇒O zdejmowaniu ubrania mówi się
_Wykład_ wygłasza się za pomocą⇒O wygłaszaniu _wykładu_ mówi się
człowiek za pomocą *suggest* coś _proponuje_⇒gdy mowa o człowieku, *suggest* znaczy _proponować_
_Wypowiedzenie_ składa się za pomocą⇒O składaniu _wypowiedzenia_ mówi się
aproszenie przyjmuje się za pomocą⇒aproszenie przyjmuje się słowem
Piłkę łapie się czasownikiem⇒O łapaniu piłki mówi się
_Umowę_ podpisuje się czasownikiem⇒O podpisywaniu _umowy_ mówi się
Pokój _sprząta się_ czasownikiem⇒O _sprzątaniu_ pokoju mówi się
pole zaznacza się czasownikiem⇒o zaznaczaniu pola mówi się
Zaproszenie przyjmuje się słowem⇒O przyjmowaniu zaproszenia mówi się
Zaproszenie przyjmuje się czasownikiem⇒O przyjmowaniu zaproszenia mówi się
z czasem — _spędzać_⇒z określeniem czasu — _spędzać_'''.split('\n')]
for p in sorted(glob.glob(D+'*.txt')):
    if p.endswith('NOTEIKUMI.md'):continue
    t=open(p).read();u='\n'.join(f(x) for x in t.split('\n'))
    if u!=t:open(p,'w').write(u)
print(C)
