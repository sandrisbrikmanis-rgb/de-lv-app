import sys;sys.path.insert(0,'/home/claude/w/mk');from an import *
# DRMJ atgriež tuvāko pēc sākuma: šķirklis ir derīgs, ja sakrīt vai vārds ir tā forma (Wikt vai pēc „formas”)
def derigs(l,r):
    l=re.sub('^(се|си) ','',l).lower()
    o=[]
    for e in r:
        n=e['n'].split('/')[0].lower();f=set(WR.findall(e['f'].lower()))
        if n==l or l in f or n in [x.lower() for x in K.get(l,[])] or not n.startswith(l):o.append(e)
    return o
if __name__=='__main__':
    W=json.load(open(D+'W.json'));ls=sorted({x for w in W for x in B[w.lower()]});v=[];nd=[]
    for l in ls:
        r=dr(l)
        if r:
            d=derigs(l,r)
            if not d:v.append((l,r[0]['n']))
            elif d[0]['n'].split('/')[0].lower()!=l:nd.append((l,d[0]['n']))
    print('viltus atradumi',len(v),v);print('cita pamatforma',len(nd),nd)
