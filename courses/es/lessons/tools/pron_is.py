"""Izruna: latviešu burti -> is."""
from pron_base import *
def D(u,i):
    # islandiešu á = [au], æ = [ai], oj = [oi]; „au” lasītu kā [öi], „ai” neraksta
    c,up=u[i];n=at(u,i+1);p=at(u,i-1)
    same=lambda a,b:not(u[b][1] and not u[a][1])
    if c=='a' and n in('i','u') and n and same(i,i+1): return 'æ' if n=='i' else 'á'
    if i and p=='a' and c in('i','u') and same(i-1,i): return ''
    if i and c=='i' and p=='e' and same(i-1,i): return 'i'
    if i and c=='i' and p=='o' and same(i-1,i): return 'j'
    if i and c=='i' and p=='u' and i==len(u)-1 and same(i-1,i): return 'j'
# d starp patskaņiem un vārda beigās = ð
def E(u,i):
    if u[i][0]=='d' and i and at(u,i-1) in tuple(VOW) and (at(u,i+1) in tuple(VOW) or i==len(u)-1): return 'ð'
# g aiz patskaņa pirms e, i islandiešiem kļūst par j („segir”) -> gg vai jauna zilbe ar defisi
def G(u,i):
    if u[i][0]=='g' and i and at(u,i-1) in tuple(VOW) and at(u,i+1) in('e','i'): return '-g' if u[i][1] else 'gg'
# f starp patskaņiem islandiešiem = v -> ff
def F(u,i):
    if u[i][0]=='f' and i and not u[i][1] and at(u,i-1) in tuple(VOW) and at(u,i+1) in tuple(VOW): return 'ff'
# defise tur, kur islandieši burtus lasītu citādi: rn [rtn], ng/nk (a -> á, e -> ei), kt [xt], ee (garš)
pron=make('is',{'u':'ú','i':'í','č':'tsj','ņ':'nj','th':'þ'},[D,E,G,F],[(r'(?i)(r)(?=n)',r'\1-'),(r'(?i)(n)(?=[gk])',r'\1-'),(r'(?i)(k)(?=t(?!s))',r'\1-'),(r'(?i)(e)(?=e)',r'\1-')])
