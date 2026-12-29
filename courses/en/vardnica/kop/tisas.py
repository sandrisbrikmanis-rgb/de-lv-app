"""Tīšo kļūdu likumi lasīšanas kopijai: (regex, aizstājējs)"""
T=dict(
sv=[(r'\bett (\w)',r'en \1'),(r' inte\b',''),(r'\b[Hh]ennes\b','hans'),(r'\bär\b','var'),(r'\bden (\w+)a (\w+)en\b',r'den \1a \2'),(r'(\w{4,}ar)\b(?= [a-zåäö])',r'\1na'),(r'\b[Dd]e (\w+)',r'dem \1')],
ro=[(r'\bun (\w)',r'o \1'),(r'\bnu ',''),(r'\beste\b','sunt'),(r'\bsău\b','ei'),(r'\bpentru\b','fără'),(r'\bcele\b','cei'),(r'\bpe care\b','care')],
gr=[(r'\bτο (\w{4,})',r'η \1'),(r'\bδεν ',''),(r'\bείναι\b','ήταν'),(r'\bτης\b','του'),(r'\bμια\b','ένα'),(r'\bχωρίς\b','με'),(r'\bτους\b','τις')],
tr=[(r'\bdeğil\b','var'),(r'(\w{3,})lar\b',r'\1ler'),(r'(\w{3,})de\b',r'\1da'),(r'\bçok\b','az'),(r'\byeni\b','eski'),(r'(\w{3,})(\w)dı\b',r'\1\2dım'),(r'\biki\b','üç')],
cs=[(r'\bne(\w{4,})',r'\1'),(r'\bje\b','jsou'),(r'\bjeho\b','její'),(r'\bs (\w+)em\b',r's \1a'),(r'\bnový\b','nová'),(r'\bna (\w+)u\b',r'na \1a'),(r'\bdva\b','dvě')],
uk=[(r'\bне ',''),(r'\bйого\b','її'),(r'\bновий\b','нова'),(r'\bдва\b','дві'),(r'(\w{3,})ою\b',r'\1а'),(r'\bбув\b','була'),(r'\bбез\b','з')],
pl=[(r'\bnie ',''),(r'\bjego\b','jej'),(r'\bnowy\b','nowa'),(r'\bdwa\b','dwie'),(r'(\w{3,})ą\b',r'\1a'),(r'\bjest\b','są'),(r'\bbez\b','z')],
nl=[(r'\bhet (\w{3,})',r'de \1'),(r' niet\b',''),(r'\bhaar\b','zijn'),(r'\been (\w+)e (\w+)',r'een \1 \2'),(r'\bhebben\b','heeft'),(r'\bgeen\b','een'),(r'\bzonder\b','met')],
pt=[(r'\buma (\w)',r'um \1'),(r'\bnão ',''),(r'\bdele\b','dela'),(r'\bé\b','são'),(r'\bsem\b','com'),(r'\bos (\w+)s\b',r'as \1s'),(r'\bfoi\b','foram')],
it=[(r'\buna (\w)',r'un \1'),(r'\bnon ',''),(r'\bè\b','sono'),(r'\bsenza\b','con'),(r'\bi (\w+)i\b',r'le \1i'),(r'\bdella\b','del'),(r'\bho\b','ha')],
fr=[(r'\bune (\w)',r'un \1'),(r' pas\b',''),(r'\bsans\b','avec'),(r'\best\b','sont'),(r'\bla (\w{4,})',r'le \1'),(r'\bs(on|a) ',r'leurs '),(r'\bavait\b','avaient')],
es=[(r'\buna (\w)',r'un \1'),(r'\bno ',''),(r'\bsin\b','con'),(r'\bes\b','son'),(r'\blos (\w+)s\b',r'las \1s'),(r'\bha\b','han'),(r'\bmuy\b','poco')],
ru=[(r'\bне ',''),(r'\bего\b','её'),(r'\bновый\b','новая'),(r'\bдва\b','две'),(r'(\w{3,})ой\b',r'\1ая'),(r'\bбыл\b','была'),(r'\bбез\b','с')],
de=[(r'\beine (\w)',r'ein \1'),(r' nicht\b',''),(r'\bihre\b','seine'),(r'\bder (\w{4,})',r'das \1'),(r'\bohne\b','mit'),(r'\bist\b','sind'),(r'\bdem\b','den')])
