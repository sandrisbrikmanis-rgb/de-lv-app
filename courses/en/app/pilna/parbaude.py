"""Atver darba versiju pārlūkā: 32 valodas x GB/USA, visi Kursa skati, visas skaidrojošās kartītes. python3 parbaude.py http://localhost:8123/ [valodas]"""
import sys
from playwright.sync_api import sync_playwright as P
U=sys.argv[1]
JS='''async(v)=>{await EnVariant.set(v);const B=[];let n=0,k=0,w=0;const l=AppLanguageContext.getNativeLanguage();
const bad=h=>/undefined|\\[object|NaN|\\bnull\\b(?! and void)/.test(h)||/\\*[^*<>]+\\*/.test(h);
for(const q of ["A1","A2","B1","B2","C1","C2"])for(const c of window[q+"_WORDS"]){w++;if(!c.de||!c.lv)B.push("vārds "+c.id);if(c.study){k++;state.revealed=true;try{renderStudyCard(c,-1)}catch(e){B.push(c.de+" "+e)}const h=elements.cardStudyExtra.innerHTML;if(h.length<300||bad(h)||/(^|[ (>])_[^_<]+_/.test(h))B.push("kartīte "+c.de)}}
state.revealed=false;
if(SENTENCE_ENTRIES.some(x=>!x.de||!x.lv))B.push("teikumi");if(VERB_ENTRIES.some(x=>enVerbStages(verbForms(x)).some(s=>!s.translation)))B.push("verbi");
openKurss();await new Promise(r=>setTimeout(r,500));const D=EN_KURSS;if(D.l!==l||D.v!==v)B.push("kurss "+D.l+D.v);
const body=document.getElementById("body");const go=async x=>{const b=document.createElement("button");b.dataset.go=x;document.body.append(b);b.click();b.remove();await 0;await 0;n++;const h=body.innerHTML;if(h.length<200||bad(h)||!document.getElementById("title").textContent)B.push("skats "+x);if(body.scrollWidth>body.clientWidth+1)B.push("platums "+x);
for(const d of body.querySelectorAll("[data-deck]")){d.click();if(!d.querySelector(".lesson1-training-answer")||bad(d.innerHTML))B.push("treniņš "+x)}};
for(const x of ["sounds","lessons","gram",...["articles","pronouns","pronunciation","consonants","verbs","sentences"].map(x=>"page/"+x),...D.lessons.map((_,i)=>"lesson/"+i),...D.gram.map((_,i)=>"g/"+i)])await go(x);
closeKurss();return [l,v,w,k,n,document.title,B.length,B.slice(0,6)]}'''
with P() as p:
    b=p.chromium.launch();er=[];tot=0;t=0
    g=b.new_page(viewport=dict(width=390,height=844));g.on('pageerror',lambda x:er.append(str(x)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    g.goto(U);g.wait_for_timeout(5500);L=g.evaluate('[...document.querySelectorAll(".language-option-btn")].map(x=>x.dataset.langCode)')
    if len(sys.argv)>2:L=sys.argv[2].split(',')
    for l in L:
        g=b.new_context(viewport=dict(width=390,height=844)).new_page();g.on('pageerror',lambda x:er.append(l+' '+str(x)));g.on('console',lambda m:er.append(l+' '+m.text) if m.type=='error' else None)
        g.goto(U);g.wait_for_selector('.language-option-btn',state='visible',timeout=20000);g.wait_for_timeout(300);g.locator(f'.language-option-btn[data-lang-code={l}]').click();g.wait_for_selector('#mainMenuButtons button',timeout=30000);g.wait_for_timeout(1200)
        for v in('gb','us'):
            r=g.evaluate(JS,v);tot+=r[6];t+=r[4];print(*r,flush=True)
        g.context.close()
    print('valodas',len(L),'skati',t,'KĻŪDAS',tot,'pārlūka kļūdas',len(er),er[:5])
