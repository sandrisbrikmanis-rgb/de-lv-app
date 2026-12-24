import miniaudio,numpy as np,os,csv
from multiprocessing import Pool
R='/home/claude/spa-audio';T='/mnt/user-data/outputs/spanu-audio/courses/es/audio'
def f(a):
    v,n,t=a
    try:
        d=miniaudio.decode_file(f'{R}/{v}/{n}',nchannels=1,output_format=miniaudio.SampleFormat.SIGNED16)
        x=np.frombuffer(d.samples,dtype=np.int16).astype(np.float32)/32768;sr=d.sample_rate
        w=sr//100;k=len(x)//w;e=np.sqrt((x[:k*w].reshape(k,w)**2).mean(1));on=np.where(e>0.006)[0]
        if not len(on): return v,n,t,sr,len(x)/sr,0,float(abs(x).max()),0,0,0
        sp=on[-1]-on[0]+1;gap=np.diff(on).max() if len(on)>1 else 0
        return v,n,t,sr,round(len(x)/sr,3),sp/100,round(float(abs(x).max()),3),gap/100,round((k-1-on[-1])/100,2),round(20*np.log10(np.sqrt((x[on[0]*w:(on[-1]+1)*w]**2).mean())),1)
    except Exception as ex: return v,n,t,'ERR '+str(ex)[:60],0,0,0,0,0,0
if __name__=='__main__':
    J=[(v,*l.split('\t')) for v in('es','mx') for l in open(f'{T}/{v}.tsv',encoding='utf8').read().split('\n') if l]
    with Pool(2) as p: r=p.map(f,J,64)
    csv.writer(open('/home/claude/darbs/skana.csv','w')).writerows(r)
    for v in('es','mx'):
        q=[z for z in r if z[0]==v];ok=[z for z in q if not isinstance(z[3],str)]
        print(v,len(q),'err',len(q)-len(ok),'sr',{z[3] for z in ok},'klusi',sum(z[5]==0 for z in ok),'h',round(sum(z[4] for z in ok)/3600,2))
        rate=np.array([len(z[2])/max(z[5],.01) for z in ok]);print(' zimes/s pct',np.percentile(rate,[0,.1,1,50,99,99.9,100]).round(1))
        L=np.array([z[9] for z in ok]);print(' dB pct',np.percentile(L,[0,.1,1,50,99,100]).round(1))
        print(' beigu klusums min',min(z[8] for z in ok),' <0.1:',sum(z[8]<.1 for z in ok),' peak>=.99',sum(z[6]>=.99 for z in ok))
        s=sorted(ok,key=lambda z:len(z[2])/max(z[5],.01))
        print(' LENI',[(z[2],z[5]) for z in s[:15]]);print(' ATRI',[(z[2],z[5]) for z in s[-15:]])
        print(' KLUSI',[(z[2],z[9]) for z in sorted(ok,key=lambda z:z[9])[:8]]);print(' PAUZES',[(z[2],z[7]) for z in sorted(ok,key=lambda z:-z[7])[:12]])
