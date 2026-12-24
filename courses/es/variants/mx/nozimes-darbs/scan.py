import re
from galigi import main
from liek import apply
from parb import C
M,ch,Z=apply(main())
def fields(c):
    for a,n in(('x','explanation'),('t','tip'),('i','important')):
        for i,x in enumerate(c[n]): yield a+str(i),x
    for i,x in enumerate(c['examples']): yield f'e{i}',x['es']+' = '+x['lv']
    for i,x in enumerate(c['comparison']): yield f'c{i}',x['word']+' = '+x['meaning']+' = '+x['example']
W=r"Spānij|\bzoo\b|atasco|camiseta|final de mes|\breserva\b|[Rr]ellen|Perdone|\b112\b|vosotr|\b\w+(áis|éis)\b|\bos\b|móvil|ordenador|\bpiso\b.*dzīvok|nevera|coger|\bcoge|\bcojo|billete|aparcar|gafas|zumo|patata|melocot|autobuses de|grifo|lavabo|servicio|\bmando\b|enchufe|conducir|carné|tarta\b|bañador|bocadillo|\bcaña\b|ascensor|cerilla|chaqueta|vaquero|jersey|zapatilla|bolígraf|\bboli\b|pajita|albornoz|fontaner|sello|\bpiscina|\bcaducad|cabina|\bcubo\b|fregona|\bbasura\b.*cubo|coche de línea|autocar|\bprimero\b hay|De primero|anular|\bme apunto|pinch|atascad|torcer|Tuerce|cristal|pulsa|Pulsa|cigarrillo|embarque|\bvale\b|\btío|\bguay|enfad|\bmaleta|farmacia de guardia|euro"
from collections import Counter; n=Counter()
for k in C:
    if k in Z: continue
    c=M.get(k) or C[k]
    for l,x in fields(c):
        for m in re.finditer(W,x):
            n[m.group()]+=1
            if m.group() not in('euro','maleta'): print(*k,l,'|',x); break
print(n)
