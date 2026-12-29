// Izvelk lietotāja digitalizētās vārdnīcas JSON failos blakus vd.py kopijai ĀRPUS repo (datus repo NELIKT).
// node vd_dump.js "<mape Digitalizetas vardnicas>" <izvades mape ārpus repo>; tur iekopēt arī vd.py
const fs=require('fs'),vm=require('vm'),[,,U,O]=process.argv;
const load=(f,v)=>{const h=fs.readFileSync(U+'/'+f,'utf8'),m=h.match(new RegExp('(const|let|var)\\s+'+v+'\\s*=\\s*')),r=h.slice(m.index+m[0].length);
 const e=r[0]=='`'?[r.indexOf('`;',1)+1]:[];if(!e.length){let k=-1;while((k=r.indexOf(';\n',k+1))>0){try{return vm.runInNewContext('('+r.slice(0,k)+')')}catch(x){}}}
 return vm.runInNewContext('('+r.slice(0,e[0])+')')};
for(const l of ['en','es','gr','it','pl','tr']){const s=load(`vardnica-${l}-de.html`,'RAW');for(const d in s){fs.writeFileSync(`${O}/${l}-RAW-${d}.json`,JSON.stringify(s[d]));console.log(l,d,s[d].length)}}
for(const v of ['RAW','ISDE_RAW']){const s=load('vardnica-de-is.html',v);fs.writeFileSync(`${O}/is-${v}.txt`,s);console.log('is',v,s.split('\n').length)}
