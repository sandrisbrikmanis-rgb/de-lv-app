"""Claude 6. kārta: vārdi, kam vārdnīcā ir cita rakstība"""
import re,sys;sys.path.insert(0,'.')
import nbtok
R_=[('ramragende','remragende','Norsk ordbank un Bokmålsordboka: ir tikai „fremragende”; „framragende” bokmål vārdnīcā nav (vācu kursā lietotājs to jau apstiprināja 16.12.). Citur kursā jau „fremragende”. Atrada Claude'),
('grønnsaksbed','grønnsakbed','Norsk ordbank: grønnsakbed (tāpat grønnsakhage), bez -s-. Atrada Claude'),
('skattekiste','skattkiste','Bokmålsordboka, Norsk ordbank: skattkiste; „skattekiste” ir dāņu forma. Atrada Claude'),
('kittentøyskurv','kittentøykurv','Bokmålsordboka: skittentøykurv, bez -s-. Atrada Claude'),
('vitløksfedd','vitløkfedd','Norsk ordbank: hvitløkfedd, bez -s- (Vikivārdnīcā forma ar -s- ir tikai variants). Atrada Claude'),
('nødsituasjon','nødssituasjon','Bokmålsordboka, Norsk ordbank: nødssituasjon (ar diviem s). Atrada Claude')]
P=[];N={}
D={}
for x in list(nbtok.cards())+list(nbtok.lessons()):
    for a,b,w in R_:
        n=x[4].count(a)
        if n:
            if x[0]=='nod':N[x[1]]=(x[4].replace(a,b),w)
            else:P.append((x[0],x[1],[(a,b)]*n,w))
R=[]
