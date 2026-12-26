"""python3 vacu.py ZARA_MAPE FAILS.tsv(valoda id vecais jaunais) — maina glosu (un kartītes translation) data/ failos pēc vietas"""
import re,sys
root,src=sys.argv[1:3]
def item(t,k):
  # k-tais augšējā līmeņa objekts masīvā
  p=t.index('[');d=0;s=None;n=-1;i=p+1;esc=False
  while True:
    c=t[i]
    if s:
      if c=='\\':i+=1
      elif c==s:s=None
    elif c in '"\'`':s=c
    elif c in '{[':
      if d==0:
        n+=1;st=i
      d+=1
    elif c in '}]':
      d-=1
      if d==0 and n==k:return st,i+1
    i+=1
import json
for l in open(src,encoding='utf8'):
  if not l.strip():continue
  lang,id,old,new=l.rstrip('\n').split('\t');n,k=id.split(':')
  f=f"{root}/data/{'' if lang=='lv' else lang+'/'}{n}.js";t=open(f,encoding='utf8',newline='').read()
  a,b=item(t,int(k));o=t[a:b];js=lambda x:json.dumps(x,ensure_ascii=False)
  c1=o.count(f'"lv": {js(old)}');c2=o.count(f'"translation": {js(old)}')
  assert c1==1,(lang,id,c1,o[:200])
  o=o.replace(f'"lv": {js(old)}',f'"lv": {js(new)}').replace(f'"translation": {js(old)}',f'"translation": {js(new)}')
  open(f,'w',encoding='utf8',newline='').write(t[:a]+o+t[b:]);print(lang,id,old,'→',new,'+kartīte' if c2 else '')
