"""Claude 2. kārta: izvērtētās 2. palīga atzīmes un „hvor fra”"""
M='Aiz sieviešu dzimtes formas ar -a jābūt „mi/di/si” (boka mi) vai arī „boken min”. Bokmålsordboka: min, sieviešu dz. mi, piemērs „veska mi”; Riksmålsforbundet: aiz -a „min” lietot nevar. Kursā citur jau ir „boka mi”, „notatboka di”. Atrada 2. palīgs'
P=[('k-01',284,[('notatboka din','notatboka di')],M),('k-02',229,[('boka min','boka mi')],M),('k-03',317,[('boka min','boka mi')],M)]
H='Bokmålsordboka un Norsk ordbank: „hvorfra” raksta kopā (bet „hvor hen” šķirti). Atrada Claude'
N={1931:('Tjueførste leksjon: where … from? (hvorfra?), where … to? (hvor hen?) og where? (hvor?), preposisjonene from, out of og with.',H)}
import sys;sys.path.insert(0,'.')
import nbtok
for x in nbtok.lessons():
    if x[1] in(1931,1958,1972) and 'hvor fra' in x[4].lower():N[x[1]]=(x[4].replace('hvor fra','hvorfra').replace('Hvor fra','Hvorfra'),H)
R=[]
