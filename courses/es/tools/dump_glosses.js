// Izvelk vācu kursa glosas visās valodās: id (līmenis:indekss), de, lv + katra data/<l>/ valoda + de_gl (vācu vārds ar artikulu — DE izejas valodas glosa).
// Lietošana: node courses/es/tools/dump_glosses.js [repo] [izvade.tsv]
const fs=require('fs'),vm=require('vm'),path=require('path');
const root=process.argv[2]||path.resolve(__dirname,'../../..');
const outp=process.argv[3]||path.resolve(__dirname,'../work/glosses.tsv');
function load(f){if(!fs.existsSync(f))return null;const c=vm.createContext({window:{}});vm.runInContext(fs.readFileSync(f,'utf8')+'\n;this.__r=[typeof A1_WORDS,typeof A2_WORDS,typeof B1_WORDS,typeof B2_WORDS,typeof C1_WORDS,typeof C2_WORDS].includes("object")?(typeof A1_WORDS!="undefined"?A1_WORDS:typeof A2_WORDS!="undefined"?A2_WORDS:typeof B1_WORDS!="undefined"?B1_WORDS:typeof B2_WORDS!="undefined"?B2_WORDS:typeof C1_WORDS!="undefined"?C1_WORDS:C2_WORDS):null;',c);return c.__r;}
const langs=fs.readdirSync(path.join(root,'data')).filter(d=>fs.statSync(path.join(root,'data',d)).isDirectory()).sort();
const L=['a1','a2','b1','b2','c1','c2'];const rows=[];let mis=0;
for(const l of L){const base=load(path.join(root,'data',l+'.js'));const other={};for(const g of langs)other[g]=load(path.join(root,'data',g,l+'.js'));
 base.forEach((w,i)=>{const r=[`${l}:${i}`,w.de,w.lv];for(const g of langs){const e=other[g]&&other[g][i];if(e&&e.de!==w.de)mis++;r.push(e?e.lv:'');}r.push(w.de_article?w.de_article+' '+w.de:w.de);rows.push(r.map(s=>String(s==null?'':s).replace(/[\t\n]/g,' ')).join('\t'));});}
fs.writeFileSync(outp,['id','de','lv',...langs,'de_gl'].join('\t')+'\n'+rows.join('\n')+'\n');
// teikumi: data/sentences.js (lv) + data/<l>/sentences.js, tajā pašā indeksā
function loadS(f){if(!fs.existsSync(f))return null;const c=vm.createContext({window:{}});vm.runInContext(fs.readFileSync(f,'utf8')+';this.__s=SENTENCE_ENTRIES;',c);return c.__s;}
const sb=loadS(path.join(root,'data','sentences.js'));const so={};for(const g of langs)so[g]=loadS(path.join(root,'data',g,'sentences.js'));
const srows=sb.map((s,i)=>[i,s.de,s.lv,...langs.map(g=>so[g]&&so[g][i]?so[g][i].lv:'')].map(x=>String(x==null?'':x).replace(/[\t\n]/g,' ')).join('\t'));
fs.writeFileSync(path.join(path.dirname(outp),'sentences-glosses.tsv'),['idx','de','lv',...langs].join('\t')+'\n'+srows.join('\n')+'\n');
console.log('teikumi',srows.length);
console.log('rindas',rows.length,'valodas',['lv',...langs].length,'de neatbilst',mis);
