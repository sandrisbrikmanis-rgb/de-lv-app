from huskan import *
W=json.load(open(D+'W.json'));low=collections.defaultdict(list)
for w,v in W.items():low[w.lower()]+=v
bi=collections.defaultdict(list)
for x in list(hutok.cards())+list(hutok.lessons()):
    t=x[4].replace('_','')
    for m in re.finditer(r"(?<![\w*])([a-záéíóöőúüű]+) (?=([a-záéíóöőúüű]+)(?![\w*]))",t,re.I):bi[(m[1]+m[2]).lower()].append((f'{x[0]}:{x[1]}',m[1]+' '+m[2],t[max(0,m.start()-25):m.end()+30]))
print('## abējādi kursā')
for k,v in sorted(bi.items()):
    if k in low and len(k)>5 and not re.match(r'(az|a|ha|és|de|is|ne) ',v[0][1]):print(k,f'×{len(low[k])}',low[k][:2],'|',v[0][0],v[0][2],f'×{len(v)}')
print('## šķirti rakstīts, bet kopā ir HuWN/kaikki virsraksts')
for k,v in sorted(bi.items()):
    if k not in low and len(k)>5 and head(k):print(k,'|',v[0][0],v[0][2],f'×{len(v)}')
O.preload(list(low))
syl=lambda w:len(re.findall('[aáeéiíoóöőuúüű]',w))
print('## >6 zilbes bez defises');s=set()
for w in low:
    A=O.look(w)
    if '-' in w or not A:continue
    l=an(w)[0][0] if an(w) else w
    for a in A:
        n=a['comp'].count('+')+1 if a['comp'] else 1
        if n>=2 and syl(l)>6 and l not in s:s.add(l);print(l,a['comp'],low[w][0])
print('## defise');print(' '.join(sorted({w for w in low if '-' in w})))
print('## skaitļi');print(' '.join(sorted(w for w in low if re.match(r'(egy|két|három|négy|öt|hat|hét|nyolc|kilenc|tíz|húsz|száz|ezer|fél|több|sok|nagy|kis|hosszú|rövid|magas|jó|rossz)\w+[úűsi]\w{0,4}$',w) and len(w)>8)))
