# art_scan_bg.py <l> k-NN … — BG/MK: pilnais artikuls (-ът/-ят) pēc prievārda, „Глагола …” teikuma sākumā, prievārds + spāņu vārds. MK: pārrakstīt prievārdus/artikulus.
import json,re,sys,glob
import sys as _s; ES="/home/claude/de-lv-app/courses/es/cards/"+_s.argv.pop(1)+"/"
PREP=r'(?:с|със|след|пред|от|за|на|в|във|до|при|без|към|по|чрез|като|над|под|между|у|през|около|освен|срещу)'
pat1=re.compile(r'(?<![^\W\d_])'+PREP+r' (\w+(?:ът|ят))(?![^\W\d_])',re.I)   # пълен член след предлог
pat2=re.compile(r'(?:^|[.!?:] )((?:Глагола|Предлога|Члена|Съюза|Израза|Изразa|Съществителното|Местоимението)) [a-zñáéíóú¿¡]')  # кратък член като подлог?
pat3=re.compile(r'(?<![^\W\d_])'+PREP+r' (?:се|si|se|que|de|a|el|la|lo|le|en|por|para)(?![^\W\d_])')  # предлог + испанска дума
def texts(c):
    yield 'translation',c['translation']
    for i,t in enumerate(c['explanation']): yield f'explanation[{i}]',t
    for i,e in enumerate(c['examples']): yield f'examples[{i}].lv',e['lv']
    for i,e in enumerate(c['comparison']):
        yield f'comparison[{i}].meaning',e['meaning']; yield f'comparison[{i}].example',e['example'].split(' – ',1)[-1]
    for k in ('tip','important'):
        for i,t in enumerate(c[k]): yield f'{k}[{i}]',t
files=sys.argv[1:] or sorted(glob.glob(ES+'k-*.json'))
n=0
for f in files:
    for c in json.load(open(f if '/' in f else ES+f+'.json',encoding='utf-8')):
        for k,t in texts(c):
            for nm,p in (('PULNS',pat1),('KRATAK?',pat2),('PREP+ES',pat3)):
                for m in p.finditer(t):
                    n+=1; print(nm,c['id'],k,'…'+t[max(0,m.start()-30):m.end()+30]+'…')
print('kopā',n)
