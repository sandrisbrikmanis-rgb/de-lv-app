import re,glob,os,sys
RX=re.compile(r"(edasi-tagasi[ -]pilet\w*|stjuard\w*|sõna-sõnali\w*|pinnasete\w*|vaikuseminut\w*|vaikusehet\w*|arsti kabinet\w*|ettemaksuka\w*|satelliiditaldrik\w*|telefoniputka\w*|padakun\w*|\bpada\b|\bpadaga\b|möödasõidute\w*|tagasiraha\w*|\bpraht[iu]\w*|\bprahi[tb]\w*|\w*tagasilugem\w*|\w*mahalugem\w*|"+(sys.argv[1] if len(sys.argv)>1 else 'zzzz')+")",re.I)
for d in('sv-wt','pv-wt'):
    R='/home/claude/'+d+'/';n=0
    for g in('data/et/*','courses/es/lang/et/*','courses/es/cards/nozimes/tulk/et/*','courses/es/variants/mx/nozimes-darbs/tulk/et/*','courses/es/lessons/**/et*','courses/es/lessons/et/**','courses/es/cards/et/*'):
        for p in sorted(set(glob.glob(R+g,recursive=True))):
            if os.path.isdir(p):continue
            for i,s in enumerate(open(p,errors='replace'),1):
                for m in RX.finditer(s):print(p[len(R):]+f':{i} [{m[1]}]',s.strip()[max(0,m.start()-90):m.end()+110].replace('\t',' | '));n+=1;break
    print('==',d,n)
