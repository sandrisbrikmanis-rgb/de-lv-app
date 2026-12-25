import sys;sys.path.insert(0,'/home/claude/w/mk');from an import *
def baze(l):
    """DRMJ pamatvārds regulāram atvasinājumam vai None"""
    l=re.sub('^(се|си) ','',l.lower());T=[]
    if l in IX:return l
    def vb(x):
        T.append(x)
        for a,b in(('ува',('и','е','а','не','ува','')),('ива',('ие','и')),('ава',('аде','ае')),('аѓа',('адне','ади')),('егува',('езе',)),('јува',('е','и','ја')),('ира',('ира',)),('а',('и','е','не'))):
            if x.endswith(a):T.extend(x[:-len(a)]+z for z in b)
        if x.endswith('ува'):
            y=x[:-3];
            for a,b in(('ќ','ти'),('ѓ','ди'),('ј','и'),('љ','ли'),('њ','ни'),('шт','сти')):
                if y.endswith(a):T.append(y[:-len(a)]+b)
    for pre in('','по','нај','не'):
        if pre and not l.startswith(pre) or len(l)-len(pre)<3:continue
        x=l[len(pre):];T.append(x);vb(x)
        if x.endswith('ње'):vb(x[:-2]);vb(x[:-2][:-1]+'и') if len(x)>4 else 0
        if x.endswith('о'):T+= [x[:-1]+'ен',x[:-2]+'ен',x[:-1],x[:-2]+'ок',x[:-1]+'и',x[:-2]+'ов']
        if x.endswith(('а','и')):T+=[x[:-1],x[:-1]+'ен',x[:-2]+'ен',x[:-1]+'а',x[:-1]+'о']
        if x.endswith('ски'):T+=[x[:-3],x[:-3]+'а',x[:-3]+'ја']
        if x.endswith(('ка','че')):T+=[x[:-2],x[:-2]+'а',x[:-1],x[:-2]+'ец',x[:-2]+'о']
        if x.endswith('ост'):T+=[x[:-3],x[:-3]+'ен',x[:-4]+'ен']
        if x.endswith(('ан','ен','ат','ет')):T+=[x[:-2]+z for z in('а','и','е','не')]+[x[:-1]]
    for t in T:
        if t!=l and t in IX and len(t)>2:return t
if __name__=='__main__':
    un=json.load(open(D+'un.json'));b={};no=[]
    for l in un:
        x=baze(l)
        if x:b[l]=x
        elif l.lower() not in IX and dr(l) is None:no.append(l)
    print(len(b),list(b.items())[::25]);print(len(no),no)
    no.sort(key=lambda l:-len(un[l]));open(D+'todo.txt','w').write('\n'.join(no))
