"""tā pati kļūda („znamená” + nominatīvs) spāņu, Meksikas un vācu kursa SK tulkojumos; arī nápoveda"""
import glob,os,re,sys
from skan import *
def NM(w):
    f=F(w,'SAPNG');return bool(f) and any(q[2]=='1' for q in f) and not any(q[2]=='4' for q in f)
def files(R):
    P=set()
    for g in('data/sk/**','courses/es/lang/sk/**','courses/es/cards/nozimes/tulk/sk/**','courses/es/variants/mx/**/sk*','courses/es/variants/mx/**/sk/**','courses/es/lessons/**/sk*','courses/es/lessons/**/sk/**','courses/es/cards/**/sk/**'):P|={p for p in glob.glob(R+g,recursive=True) if os.path.isfile(p)}
    return sorted(P)
RX=re.compile(sys.argv[1] if len(sys.argv)>1 else r'nápoved[auyeo]\w*',re.I)
if __name__=="__main__":
  for R in('/home/claude/sv-wt/','/home/claude/pv-wt/'):
      P=files(R);n=0
      for p in P:
          for i,s in enumerate(open(p,errors='replace'),1):
              for m in RX.finditer(s.replace('_','').replace('*','')):print('VĀRDS',p[len(R):]+f':{i}',s.strip()[:260]);n+=1
              t=re.sub(r'\*[^*]*\*','§',s)
              for m in re.finditer(r'\b(znamená|znamenajú|znamenať|znamenal[aoi]?)\b',t):
                  seg=re.split(r'[.;:!?–—"„(]|\b(?:je|sú|to|že|ale|ak|keď|ktor\w+)\b',t[m.end():])[0]
                  for w in re.findall(r'[^\W\d_]{3,}',seg):
                      if NM(w):print('ZNAM',p[len(R):]+f':{i} [{w}]',s.strip()[:300]);n+=1;break
      print('==',R,n,'faili',len(P))
  