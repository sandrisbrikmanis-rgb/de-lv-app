"""HR: Sie/usted vienam cilvēkam → Vas/Vam/Vaš. (fails, rinda, vecais, jaunais) saraksts vas_L"""
import re
A={'a1':[12286,23014,30881],'a2':[7074,30093,43268,43277,44745],'b1':[5067,8779,9215,11703,19071,22412,24022],'b2':[13622,13971,23359,27690,27854],'sentences':[94,149,174,209,319,924,1084,1239,1399,1504,2329,2414,2419,2424,3264,3284,3584,3619,3679,3704,3719,3784,3849,3859,3904,3949]}
T='courses/es/lang/hr/teikumi.tsv';TR=[20,31,36,43,65,186,218,249,281,285,302,467,484,485,486,654,658,718,725,737,742,745,758,771,773,782,791]
def build(R):
    o=[]
    for f,v in [(f'data/hr/{k}.js',v) for k,v in A.items()]+[(T,TR),('courses/es/lang/hr/teikumi-labojumi.tsv',[3])]:
        L=open(R+f,encoding='utf-8',newline='').read().split('\n')
        for i in v:
            s=L[i-1];n=re.sub(r'\bva(s|m|ma|š\w*)\b(?!ar)',lambda m:'V'+m[0][1:],s);assert n!=s,(f,i,s);o.append((f,i,s,n))
    return o
if __name__=='__main__':
    import sys;x=build('/home/claude/spanu/');print(len(x));[print(a,b,'\n ',d.strip()[-150:]) for a,b,c,d in x if a.endswith(('a2.js','b2.js','.tsv'))]
