"""с/със, в/във pirms svešvārda (*…*, citos kursos arī bez zīmēm): pēc izrunas"""
import re,sys
import bgtok
def snd(w):
    w=w.lower().lstrip('_')
    if re.match('(sh|schedule|sugar|sure)',w):return 'š'
    if re.match('(s|z|c[eiy]|ps)',w):return 's'
    if re.match('(f|ph|v)',w):return 'f'
    return '-'
def scan(items):
    for v,s in items:
        for m in re.finditer(r"(?<![А-Яа-яѝ-])([Сс]ъс|[Сс]|[Вв]ъв|[Вв]) [„«(]?\*?([A-Za-z][\w'’-]*)",s):
            p=m[1].lower();z=snd(m[2]);w=None
            if len(m[2])==1 or m[2].isupper():continue
            if p=='с' and z=='s':w='със'
            if p=='със' and z!='s':w='с'
            if p=='в' and z=='f':w='във'
            if p=='във' and z!='f':w='в'
            if w:yield v,m,w,s
if __name__=='__main__':
    n=0
    for v,m,w,s in scan([(f'{x[0]}:{x[1]}',x[4]) for x in list(bgtok.cards())+list(bgtok.lessons())]):n+=1;print(v,'|',m[0],'→',w,'|',s[max(0,m.start()-30):m.end()+30])
    al=[(x[4]) for x in list(bgtok.cards())+list(bgtok.lessons())]
    import collections;c=collections.Counter()
    for s in al:
        for m in re.finditer(r"(?<![А-Яа-я-])([Сс]ъс|[Сс]|[Вв]ъв|[Вв]) [„«(]?\*([A-Za-z][\w'’-]*)",s):c[m[1].lower(),snd(m[2])]+=1
    print(n,c)
