// Saliek br kursu: uzbūve, vācu teksts un HTML no data/pt/courseLessons.js, brazīliešu teksts no kurss.txt. node courses/de/br/kurss.js [izvade.json]
// Vieta `Articles#5` / `L1#7` = COURSE_LESSON_HTML teksta posms pēc kārtas (bez HTML zīmēm); `L8.sections.1.items.0` = ceļš COURSE_LESSON_DATA; `T1.0` = treniņa kartīte (nodarbība.kārta).
const fs=require('fs'),vm=require('vm'),path=require('path');const R=path.resolve(__dirname,'../../..');
const run=f=>{const c={window:{}};vm.createContext(c);const s=fs.readFileSync(path.join(R,f),'utf8');const n=[...s.matchAll(/^const (\w+)/gm)].map(m=>m[1]);vm.runInContext(s+';globalThis.X={'+n+'}',c);return JSON.parse(JSON.stringify({...c.window,...c.X}))};
module.exports=()=>{const P=run('data/pt/courseLessons.js'),L=run('data/courseLessons.js'),K=run('data/pt/courseTrainingCards.js');const G=new Map(),used=new Set();
for(const l of fs.readFileSync(path.join(__dirname,'kurss.txt'),'utf8').split('\n')){if(!l||l.startsWith('#'))continue;const m=l.match(/^\[([^\]]+)\] (.+)$/);if(!m||G.has(m[1]))throw Error('br kurss: '+l);G.set(m[1],m[2])}
const need=[];const get=(id,pt,lv)=>{if(G.has(id)){used.add(id);return G.get(id)}if(pt!==lv)need.push(id+' '+pt);return pt};
const H=P.COURSE_LESSON_HTML,D=P.COURSE_LESSON_DATA;const seg=h=>h.split(/(<[^>]+>)/);const pl=h=>seg(h).filter(x=>!x.startsWith('<')&&x.trim()).map(x=>x.trim());
for(const k in H){const n=k.replace('kurss','').replace(/Lesson$/,'').replace('Lesson','L'),lv=pl(L.COURSE_LESSON_HTML[k]);let i=-1;H[k]=seg(H[k]).map(x=>{if(x.startsWith('<')||!x.trim())return x;i++;return x.replace(x.trim(),()=>get(n+'#'+i,x.trim(),lv[i]))}).join('');if(D[k]?.legacyHtml)D[k].legacyHtml=D[k].legacyHtml.match(/^\s*/)[0]+H[k].trim()+D[k].legacyHtml.match(/\s*$/)[0]}
const w=(a,b,q)=>{for(const z in a){const p=q+'.'+z;if(typeof a[z]==='string'){if(!/^(legacyHtml|id|type|exerciseType)$/.test(z))a[z]=get(p,a[z],b?.[z])}else if(a[z]&&typeof a[z]==='object')w(a[z],b?.[z],p)}};
for(let i=1;i<=21;i++)w(D['kurssLesson'+i],L.COURSE_LESSON_DATA['kurssLesson'+i],'L'+i);
const T={};for(const k in K){const n=k.match(/\d/)[0];T[k.replace(/Pt$/,'Br')]=K[k].map((x,i)=>x.front?{...x,front:get(`T${n}.${i}`,x.front)}:{...x,lv:get(`T${n}.${i}`,x.lv)})}
const lieki=[...G.keys()].filter(x=>!used.has(x));if(need.length||lieki.length)throw Error('br kurss: trūkst '+need.slice(0,5)+' | lieki '+lieki.slice(0,5));
return{COURSE_LESSON_HTML:H,COURSE_LESSON_DATA:D,cards:T}};
if(require.main===module){const r=module.exports();if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(r));console.log(Object.keys(r.COURSE_LESSON_HTML).length,Object.keys(r.COURSE_LESSON_DATA).length,'gatavs')}
