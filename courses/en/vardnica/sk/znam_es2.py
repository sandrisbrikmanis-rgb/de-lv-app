"""precīzāk: lietvārda frāze TIEŠI aiz „znamená” (vai uzskaitījumā) ir tikai nominatīvs"""
import glob,os,re,sys,collections
from skan import *
from znam_es import NM
STOP=set('byť ako keď ak čo kto že aby človek firma vec veta predložka iná para nástroj auto'.split())
R=sys.argv[1]
G=sys.argv[2:]
for g in G:
  for p in sorted(glob.glob(R+g,recursive=True)):
    if not os.path.isfile(p):continue
    for i,s in enumerate(open(p,errors='replace'),1):
        t=re.sub(r'\*[^*]*\*','§',s).replace('_','')
        hit=[]
        for m in re.finditer(r'\b(znamená|znamenajú|znamenať)\b',t):
            seg=re.split(r'[.;:!?–—"„(]|\b(?:je|sú|že|ale|ak|keď|ktor\w+|kto|čo|aby|ako|v|pri|o|s|so|z|na)\b',t[m.end():])[0]
            for part in re.split(r',| alebo | aj | a | či ',seg):
                w=re.findall(r'[^\W\d_]+',part)
                if not w or any(re.search(r'(ť|ovať)$',x) for x in w) :continue
                if any(NM(x) for x in w) and not any(x.lower() in STOP for x in w):hit.append(' '.join(w))
        if hit:print(p[len(R):]+f':{i}',hit,s.strip()[:280])
