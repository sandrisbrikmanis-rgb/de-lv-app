#!/usr/bin/env python3
"""Izrunas tabulas (latviešu burtu izruna -> mērķa valodas burti) -> tools/pron/<l>.json. Labo ŠEIT, tad palaiž.
Kopīgais: viena skaņa = viens pieraksts. „:” aiz patskaņa = garš. e0 = neuzsvērts e (skaņa ə)."""
import json,os
C=dict(b='b',d='d',f='f',g='g',h='h',k='k',l='l',m='m',n='n',p='p',r='r',s='s',t='t',v='v',z='z',j='j',w='w',th='th',dh='dh',ng='ng',**{'š':'š','ž':'ž','č':'č','dž':'dž'})
L=dict(a='a',e='e',e0='e',i='i',o='o',u='u',ei='ei',ai='ai',oi='oi',au='au',ou='ou',ea='ea',ia='ia',**{'ä':'ä','ā':'a:','ē':'e:','ī':'i:','ō':'o:','ū':'u:'})
def T(rules=None,**k):
    d={**C,**L};d.update({{'ae':'ä','aa':'ā','ee':'ē','ii':'ī','oo':'ō','uu':'ū','sh':'š','zh':'ž','ch':'č','dzh':'dž'}.get(a,a):b for a,b in k.items()})
    if rules:d['rules']=rules
    return d
J=dict(ei='ej',ai='aj',oi='oj')
CS=dict(aa='á',ee='é',ii='í',oo='ó',uu='ú',**J)
YR=[['([dtnDTN])i',r'\1y'],['([dtnDTN])I',r'\1Y'],['([dtnDTN])í',r'\1ý'],['([dtnDTN])Í',r'\1Ý']]
CYR=dict(b='б',d='д',f='ф',g='г',h='х',k='к',l='л',m='м',n='н',p='п',r='р',s='с',t='т',v='в',z='з',j='й',w='у',th='θ',dh='ð',ng='нг',sh='ш',zh='ж',ch='ч',dzh='дж',ae='æ',a='а',aa='а:',e='е',e0='е',ee='е:',i='и',ii='и:',o='о',oo='о:',u='у',uu='у:',ei='ей',ai='ай',oi='ой',au='ау',ou='оу',ea='еа',ia='иа')
NO=dict(ae='æ',ee='ø:',o='å',oo='å:',u='o',uu='o:',ai='ai',oi='åi',au='ao',ou='åo',ea='æa',sh='sj',zh='zj',ch='tsj',dzh='dzj')
D={
'de':T(aa='ah',ee='öh',ii='ie',oo='oh',uu='uh',ei='ej',s='ß',z='s',v='w',w='u',sh='sch',zh='zh',ch='tsch',dzh='dsch'),
'lb':T(aa='aa',e='é',e0='ë',ee='öö',ii='ii',oo='oo',uu='uu',ei='éi',ea='éa',s='ss',z='s',v='w',w='u',sh='sch',zh='zh',ch='tsch',dzh='dsch'),
'nl':T(ae='è',aa='aa',ee='eu',ii='ie',oo='oo',u='oe',uu='oe:',ei='eej',ai='aj',oi='oj',ou='oow',ea='è:',ia='iea',sh='sj',zh='zj',ch='tsj',dzh='dzj',g='gh'),
'sv':T([['g(?=[eiäö])','gh'],['G(?=[EIÄÖ])','GH']],ee='ö:',o='å',oo='å:',u='o',uu='o:',ei='ej',ai='aj',oi='åj',ou='åo',au='ao',ea='äa',sh='sh',zh='zh',ch='tsh',dzh='dzh'),
'da':T(ae='æ',ee='ø:',o='å',oo='å:',ei='æi',ai='aj',oi='åj',ou='åu',ea='æa',sh='sh',zh='zh',ch='tj',dzh='dj'),
'nb':T(**NO),'nn':T(**NO),
'is':T(ii='í',ee='ö:',u='ú',uu='ú:',ai='æ',oi='oj',au='á',ou='ó',ia='ía',th='þ',dh='ð',sh='sh',zh='zh',ch='tsh',dzh='dzh'),
'fi':T(aa='aa',ee='öö',ii='ii',oo='oo',uu='uu',ea='eä',ch='tš'),
'et':T(aa='aa',ee='öö',ii='ii',oo='oo',uu='uu',ch='tš'),
'hu':T(a='á',aa='á:',ee='ő',ii='í',oo='ó',uu='ú',ei='ej',ai='áj',oi='oj',au='áu',ea='eá',ia='iá',s='sz',sh='s',zh='zs',ch='cs',dzh='dzs'),
'tr':T(e0='ı',ee='ö:',ei='ey',ai='ay',oi='oy',j='y',sh='ş',zh='j',ch='ç',dzh='c'),
'lt':T(ia='ija',ii='y',uu='ū'),
'cs':T(YR,**CS),'sk':T([[a.replace('dtnDTN','dtnlDTNL'),b] for a,b in YR],**CS),
'pl':T(i='y',ei='ej',ai='aj',oi='oj',au='ał',ou='oł',ia='ija',v='w',w='ł',sh='sz',zh='ż',ch='cz',dzh='dż'),
'hr':T(**J),'bs':T(**J),'sr':T(**J),'sl':T(**J),
'ro':T([['s(?=ci)','st'],['S(?=CI)','ST'],['S(?=ci)','St'],['n(?=ğ)','nd'],['N(?=Ğ)','ND'],['N(?=ğ)','Nd'],['(?<![nN])g(?=[ei])','gh'],['(?<![nN])G(?=[EI])','GH'],['ci(?=[ei])','c'],['CI(?=[EI])','C'],['ğ(?=[ei])','g'],['Ğ(?=[EI])','G'],['ğ','gi'],['Ğ','GI']],e0='ă',ee='ă:',ea='e-a',ia='i-a',j='i',w='u',sh='ș',zh='j',ch='ci',dzh='ğ'),
'pt':T([['g(?=[ei])','gu'],['G(?=[EI])','GU'],['(?<=[aeiouóéAEIOUÓÉ:])s(?=[aeiouóé])','ss'],['(?<=[aeiouóéAEIOUÓÉ:])S(?=[AEIOUÓÉ])','SS']],o='ó',oo='ó:',oi='ói',ou='ôu',ea='éa',j='y',w='u',sh='ch',zh='j',ch='tch',dzh='dj'),
'es':T([['g(?=[eiä])','gu'],['G(?=[EIÄ])','GU']],h='j',j='y',w='u',sh='sh',zh='zh',ch='ch',dzh='dzh'),
'it':T([['g(?=[ei])','gh'],['G(?=[EI])','GH']],j='i',w='u',sh='sh',zh='zh',ch='tsh',dzh='dzh'),
'fr':T([['g(?=[eièé])','gu'],['G(?=[EIÈÉ])','GU'],['(?<=[aeiouèäïAEIOUÈÄÏ:])s(?=[aeiouèäï]|$)','ss'],['(?<=[aeiouèäïAEIOUÈÄÏ:])S(?=[AEIOUÈÄÏ])','SS'],['(?<=[aeiouèäï:])n(?![aeiouèäïyn])','nn'],['(?<=[AEIOUÈÄÏ:])N(?![AEIOUÈÄÏYaeiouèäïn])','NN'],['(?<=[aeiouèäï:])m(?![aeiouèäïym])','mm']],e='è',e0='e',ee='eu:',u='ou',uu='ou:',ei='èï',ai='aï',oi='oï',au='aou',ou='ôou',ea='èa',j='y',sh='ch',zh='j',ch='tch',dzh='dj'),
'sq':T(e0='ë',ee='ë:',w='u',sh='sh',zh='zh',ch='ç',dzh='xh',**J),
'ru':T(**{**CYR,**dict(e='э',e0='э',ee='э:',ei='эй',ea='эа')}),
'uk':T([['и$','і'],['И$','І']],**{**CYR,**dict(ii='і:',ia='іа',h='г',g='ґ')}),
'bg':T(**{**CYR,**dict(e0='ъ',ee='ъ:')}),
'mk':T(**{**CYR,**dict(j='ј',dzh='џ',ei='еј',ai='ај',oi='ој')}),
'gr':T([['([ΣΖ])H',r'\1h'],['σ$','ς'],['ν(?=[τκ])','ν-'],['Ν(?=[ΤΚ])','Ν-'],['μ(?=π)','μ-'],['ď','ντ'],['Ď','ΝΤ'],['ƀ','μπ'],['Ƀ','ΜΠ']],b='ƀ',d='ď',f='φ',g='γκ',h='χ',k='κ',l='λ',m='μ',n='ν',p='π',r='ρ',s='σ',t='τ',v='β',z='ζ',j='γι',w='ου',th='θ',dh='δ',ng='νγκ',sh='σh',zh='ζh',ch='τσh',dzh='τζh',ae='æ',a='α',aa='α:',e='ε',e0='ε',ee='ε:',i='ι',ii='ι:',o='ο',oo='ο:',u='ου',uu='ου:',ei='εϊ',ai='αϊ',oi='οϊ',au='αου',ou='οου',ea='εα',ia='ια'),
}
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pron');os.makedirs(P,exist_ok=True)
for l,d in D.items():json.dump(d,open(f'{P}/{l}.json','w'),ensure_ascii=False,indent=0)
print(len(D),'tabulas')
