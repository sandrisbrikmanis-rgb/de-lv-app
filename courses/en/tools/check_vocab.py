"""Vai teikumu, vingrinājumu un Pārtulko vārdi ir šīs vai agrākas lekcijas vārdiņos (tikai forma, ne nozīme)."""
import json,re,os
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','')
IR={}
for l in """be am is are was were been being|have has had|do does did done|go goes going went|come coming came|say said|tell told|take took|give gave|stand stood|sit sat|child children|man men|woman women|foot feet|tooth teeth|goose geese|mouse mice|knife knives|shelf shelves|leaf leaves|wolf wolves|good better best|bad worse worst|much more most many|little less least|old older oldest|I me my mine|you your|he him his|she her hers|it its|we us our|they them their|this these|that those|a an|who whom whose|can cannot can't|not don't doesn't|lie lying|put putting|run running|cut cutting|swim swimming|dig digging|big bigger biggest|thin thinner thinnest|speak spoke|not isn't aren't|step stepping""".split('|'):
    w=l.split()
    for x in w:IR[x.lower()]=w[0].lower()
def lem(w):
    w=w.lower().replace('’',"'")
    if w.endswith("'s"):w=w[:-2]
    if w.endswith("s'"):w=w[:-1]
    w=w.strip("'")
    c={w}
    if w in IR:c.add(IR[w])
    for a,b in(('ies','y'),('es',''),('s',''),('ing',''),('ing','e'),('ed',''),('ed','e'),('ier','y'),('iest','y'),('er',''),('est',''),('er','e'),('est','e'),('ily','y'),('ly','')):
        if w.endswith(a) and len(w)-len(a)>=2:
            s=w[:-len(a)]+b;c.add(s)
            if len(s)>2 and s[-1]==s[-2]:c.add(s[:-1])
    return c
W=lambda t:re.findall(r"[A-Za-z][A-Za-z'’]*",re.sub(r'\([^)]*\)',' ',t))
def items(s):return [i for g in s['groups'] for i in g['items']]
NAMES=set("albert martha paul mary anna jack frank helen max robert edward grace oscar adam peter john ralph ella ivy alice pitt mr mrs miller fred carol lucy tom".split())
def run(show=1):
    voc=set();gram=set();tot=0
    for n in range(1,22):
        j=json.load(open(BASE+f'lessons/lv/lesson-{n:02d}.json'))
        for s in j['sections']:
            for i in items(s):
                if s['key'] in('vardini','vardi','verbi') or (n==1 and 'arbīb' in s['title']):
                    for w in W(i.get('en','')):voc|=lem(w)
                elif s['key']=='gramatika':
                    for w in W(i.get('en','')+' '+' '.join(re.findall(r'\*([^*]+)\*',i.get('lv','')))):gram|=lem(w)
        A={};B={}
        for s in j['sections']:
            if s['key'] in('vardini','vardi','verbi','gramatika','izruna') or (n==1 and 'arbīb' in s['title']):continue
            for i in items(s):
                t=(i.get('answer') or i.get('en',''))
                for w in W(t):
                    if w.lower() in NAMES:continue
                    c=lem(w)
                    if c&voc:continue
                    (B if c&gram else A).setdefault(w.lower(),(i.get('id'),t))
        tot+=len(A)
        print(n,'NAV NEKUR:',' ; '.join(f'{w} [{x[0]}: {x[1]}]' for w,x in A.items()),'\n   tikai gramatikā:',', '.join(B))
    print(tot)
run()
