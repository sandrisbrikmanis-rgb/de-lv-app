import json,sys;sys.path.insert(0,'.')
import nbtok
W='Språkrådet: aiz kola pilnu teikumu sāk ar lielo burtu. Atrada 2. palīgs'
N={x[1]:(x[4].replace(': det er én',': Det er én'),W) for x in nbtok.lessons() if ': det er én' in x[4]}
P=[];R=[]
