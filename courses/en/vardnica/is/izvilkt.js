const fs=require('fs'),vm=require('vm');const D="/mnt/user-data/uploads/X - Orbiglot/Digitalizetas vardnicas/";
for(const f of ['de-is','en-de','de-lv']){const h=fs.readFileSync(D+`vardnica-${f}.html`,'utf8');
 const o={};const re=/(?:const|let|var)\s+(RAW|ISDE_RAW)\s*=\s*/g;let m;
 while(m=re.exec(h)){let i=m.index+m[0].length;const q=h[i];let s;
  // take the expression by trying to run progressively at line ends
  let e=i;while(true){e=h.indexOf(';',e+1);if(e<0)break; if(!/^\s*(\r?\n|<\/script|const|let|var|function)/.test(h.slice(e+1,e+30)))continue; s=h.slice(i,e);try{o[m[1]]=vm.runInNewContext('('+s+')',{},{timeout:20000});break}catch(x){}}
  console.log(f,m[1],typeof o[m[1]], o[m[1]]&&(o[m[1]].length||Object.keys(o[m[1]])))}
 fs.writeFileSync(`dati-vardnicas/${f}.json`,JSON.stringify(o))}
