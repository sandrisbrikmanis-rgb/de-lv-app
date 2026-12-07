const fs=require('fs'),vm=require('vm');
const root=process.argv[2]||'/home/claude/de-lv-app';
function load(f){const c=vm.createContext({window:{}});vm.runInContext(fs.readFileSync(f,'utf8')+'\n;this.__r={A1:typeof A1_WORDS!="undefined"?A1_WORDS:null,A2:typeof A2_WORDS!="undefined"?A2_WORDS:null,B1:typeof B1_WORDS!="undefined"?B1_WORDS:null,B2:typeof B2_WORDS!="undefined"?B2_WORDS:null,C1:typeof C1_WORDS!="undefined"?C1_WORDS:null,C2:typeof C2_WORDS!="undefined"?C2_WORDS:null};',c);return Object.values(c.__r).find(x=>x);}
const lv={},en={},es={};
for(const L of ['a1','a2','b1','b2','c1','c2']){lv[L]=load(`${root}/data/${L}.js`);en[L]=load(`${root}/data/en/${L}.js`);es[L]=load(`${root}/data/es/${L}.js`);}
let rows=[],keys=new Set(),mis=0,lvl={};
for(const L in lv){lv[L].forEach((w,i)=>{Object.keys(w).forEach(k=>keys.add(k));const e=en[L][i];if(!e||e.de!==w.de)mis++;
 lvl[w.level]=(lvl[w.level]||0)+1;
 rows.push([`${L}:${i}`,w.de,w.de_article||'',w.de_plural||'',w.level,w.lv,e?e.lv:'',es[L][i]?es[L][i].lv:'',w.study?'1':''].map(s=>String(s).replace(/\t|\n/g,' ')).join('\t'));});}
fs.writeFileSync(process.argv[3]||'base.tsv','id\tde\tart\tplural\tlevel\tlv\ten\tes\tstudy\n'+rows.join('\n')+'\n');
console.log('rows',rows.length,'mismatch',mis,'keys',[...keys].join(','),JSON.stringify(lvl));
