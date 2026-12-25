"""Pārlūka rezultāts (DLKŽ) → lt/dlkz.json un lt/blkz-sk.jsonl"""
import json,glob,sys,os
R=json.load(open('lt/dlkz.json')) if os.path.exists('lt/dlkz.json') else {}
for p in glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__javascript_tool-*.txt'):
    if 'lxly' in p or 'vtiew' in p:continue
    for d in json.load(open(p)):
        t=d.get('text','');i=t.find('{"q":') if '{"q":' in t else -1
        s=t[:t.rfind('(captured')].strip() if '(captured' in t else t.strip()
        for q in (s,):
            try:
                x=json.loads(q)
                if isinstance(x,str):x=json.loads(x)
            except Exception as e:
                k=q.find('"{\\"q\\"');
                if k<0:print(p[-20:],e,q[:80]);continue
                x=json.loads(json.JSONDecoder().raw_decode(q[k:])[0])
            if 'r' in x:R.update(x['r'])
json.dump(R,open('lt/dlkz.json','w'),ensure_ascii=False)
with open('lt/blkz-sk.jsonl','w') as f:
    for k,v in R.items():
        t=[]
        for n,o in zip(v['N'] if len(v['N'])==len(v['o']) else ['']*9,v['o']):
            a,_,b=o.partition('\n');t.append(b or a)
        t=' ¶ '.join(x.replace('\n',' ') for x in dict.fromkeys(t) if x)
        if t:f.write(json.dumps([k,t],ensure_ascii=False)+'\n')
print(len(R),'bez šķirkļa',len([k for k in R if not R[k]['o']]),[k for k in R if not R[k]['o']])
bad=[(k,R[k]['N'][:2]) for k in R if R[k]['o'] and not any(n.split(',')[0].rstrip('0123456789').lower()==k.lower() for n in R[k]['N'])]
print('cits virsraksts',len(bad),bad[:60])
