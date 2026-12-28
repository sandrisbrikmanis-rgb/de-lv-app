import kts,time,sys
S=open('fi/seciba.txt').read().split('\n');t=time.time()
for i,w in enumerate(S):
    if not w:continue
    try:kts.mekle(w)
    except SystemExit:raise
    except Exception as e:print('kļūda',w,e,flush=True);time.sleep(10)
    if i%200==0:print(i,len(S),w,int(time.time()-t),flush=True)
    if time.time()-t>7000:print('laiks',i);break
print('GALS')
