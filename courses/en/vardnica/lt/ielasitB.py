"""Pārlūka BLKŽ rezultāts → lt/blkzR.json; blkz-sk.jsonl papildina tur, kur DLKŽ nav"""
import json,glob,os,sys
R=json.load(open('lt/blkzR.json')) if os.path.exists('lt/blkzR.json') else {}
p=max(glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__javascript_tool-*.txt'),key=os.path.getmtime)
t=json.load(open(p))[0]['text'];x=json.JSONDecoder().raw_decode(t)[0]
x=json.loads(x) if isinstance(x,str) else x
R.update(x['r']);json.dump(R,open('lt/blkzR.json','w'),ensure_ascii=False)
S=dict(json.loads(s) for s in open('lt/blkz-sk.jsonl'));n=0
for k,v in R.items():
    if v['o'] and k not in S:S[k]='(BLKŽ) '+' ¶ '.join(o.partition('\n')[2].replace('\n',' ') for o in v['o']);n+=1
open('lt/blkz-sk.jsonl','w').write('\n'.join(json.dumps([k,v],ensure_ascii=False) for k,v in S.items())+'\n');print(x['q'],len(R),'pielikti',n,'kopā',len(S),[k for k in R if not R[k]['o']])
