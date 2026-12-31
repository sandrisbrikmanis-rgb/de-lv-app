// saliek study objektu br: vācu teksts un zilais/zaļais no pt; violetais no _x_
// lietošana: node courses/de/br/kartites.js [izvade.json]; require(...).studijas dod {id: study}. Rindu skaitam jāsakrīt ar data/pt, citādi apstājas.
const fs=require('fs'),vm=require('vm'),path=require('path');const R=path.resolve(__dirname,'../../..');
const load=dir=>{const o={};for(const l of ['a1','a2','b1','b2','c1','c2']){const c={window:{}};vm.createContext(c);const s=fs.readFileSync(`${dir}/${l}.js`,'utf8');vm.runInContext(s+`;globalThis.X=${s.match(/const (\w+)\s*=/)[1]}`,c);o[l]=JSON.parse(JSON.stringify(c.X))}return o};
const pt=load(path.join(R,'data/pt'));const G={};
for(const l in pt){let c;for(const x of fs.readFileSync(path.join(__dirname,'kartites',l+'.txt'),'utf8').split('\n')){if(x.startsWith('### '))G[c=x.slice(4).split(' | ')[0]]={};else if(x){const m=x.match(/^([TSPCIB]\d*): (.+)$/);if(!m)throw Error('br: '+c+' '+x);G[c][m[1]]=m[2]}}}
const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');const out={};const W=[],P=[];
const un=t=>t.replace(/_/g,''),pu=t=>[...new Set([...t.matchAll(/_([^_]+)_/g)].map(m=>m[1]))];
const STOP=/^(a|o|as|os|à|às|ao|aos|um|uma|e|é|em|de|do|da|dos|das|no|na|nos|nas|se|que|com|por|para|não|mais|ou|já|para o|para a|como|lá|sem|seu|sua|ele|ela|me)$/i;
const pux=(t,all)=>{const rest=all.replace(/_[^_]+_/g,'§');const q=new Set();for(const m of t.matchAll(/_([^_]+)_/g)){let x=m[1];if(STOP.test(x)&&has(rest,x)){const n=t.slice(m.index+m[0].length).match(/^ ([\p{L}-]+)/u),p=t.slice(0,m.index).match(/([\p{L}-]+) $/u);if(n)x=x+' '+n[1];else if(p)x=p[1]+' '+x;else{ZUD.push(x);continue}}q.add(x)}return [...q]};const ZUD=[];
const has=(t,x)=>new RegExp('(?<![\\p{L}\\p{N}_])'+esc(x)+'(?![\\p{L}\\p{N}_])','iu').test(t);
for(const l in pt)pt[l].forEach((w,i)=>{const s=w.study;if(!s)return;const id=l+':'+i,g=G[id],A=s.sectionAccents;
 if(!g)throw Error('br: nav kartītes '+id);const r=(k,n)=>{if(g[k+n]!==undefined)throw Error('br: lieka rinda '+id+' '+k+n);return Array.from({length:n},(_,j)=>g[k+j]||(()=>{throw Error('br: trūkst '+id+' '+k+j)})())};const S=r('S',s.explanation.length),E=r('P',s.examples.length),C=r('C',s.comparison.length).map(x=>x.split(' | ')),I=r('I',s.tip.length),B=r('B',s.important.length);
 const keep=(o,t,p)=>{const q={};for(const c of ['blue','green'])if(o?.[c]){const k=o[c].filter(x=>has(t,x));o[c].filter(x=>!has(t,x)).forEach(x=>W.push([id,p,c,x]));if(k.length)q[c]=k}return q};
 const ex={...keep(A.explanation,un(S.join('\n')),'S')};const pp=pux(S.join('\n'),S.join('\n'));if(pp.length)ex.purple=pp;
 // violets, kas trāpītu arī nemarkētā vietā
 S.forEach((t,j)=>{const rest=t.replace(/_[^_]+_/g,'§');pp.forEach(x=>{if(has(rest,x))P.push([id,'S'+j,x,rest.slice(0,0)])})});
 (ex.blue||[]).concat(ex.green||[]).forEach(x=>{if(/^(a|o|as|os|um|uma|e|da|do|das|dos|de|em|no|na|se|so|mal|per|tal|vor|ab|an|am|im|in|es|er|du|bei|mit|was|so|nun|gern|man|ein|eine|der|die)$/i.test(x)){const n=S.join(' ').match(new RegExp('(?<![\\p{L}])'+esc(x)+'(?![\\p{L}])','giu'))||[];if(/^(as|os|um|uma|e|da|do|das|dos|de|em|no|na|se|a|o|mal|tal)$/i.test(x))W.push([id,'S','PT=DE',x+' ×'+n.length])}});
 out[id]={id:s.id,layout:s.layout,translation:g.T,explanation:S.map(un),examples:s.examples.map((e,j)=>({de:e.de,lv:un(E[j])})),
 comparison:s.comparison.map((c,j)=>{const a=c.example.split(' – '),h=a.length/2;return{word:c.word,meaning:un(C[j][0]),example:a.slice(0,h).join(' – ')+' – '+un(C[j][1])}}),tip:I,important:B,
 sectionAccents:{explanation:ex,examples:s.examples.map((e,j)=>{const q={};const a=A.examples?.[j];if(a?.de)q.de=a.de;const v=pux(E[j],E[j]);if(v.length)q.lv={purple:v};return q}),comparison:s.comparison.map((c,j)=>{const q={};const a=A.comparison?.[j];if(a?.word)q.word=a.word;const v=pu(C[j][0]);if(v.length)q.meaning={purple:v};return q}),tip:I.map((t,j)=>keep(A.tip?.[j],t,'I'+j)),important:B.map((t,j)=>keep(A.important?.[j],t,'B'+j))}};
});
module.exports={studijas:out};
if(require.main===module){if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(out));console.log(Object.keys(out).length,'kartītes')}
