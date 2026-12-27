const fs=require("fs"),vm=require("vm");const h=fs.readFileSync("/mnt/user-data/uploads/X - Orbiglot/Digitalizetas vardnicas/vardnica-en-de.html","utf8");
const a=h.lastIndexOf("RAW",3400);const i=h.slice(3380,3500).indexOf("RAW")+3380;const j=h.search(/\bART\s*=/);let s=h.slice(i,j).replace(/(const|let|var)\s*$/,"").trim().replace(/;$/,"");
const c={};vm.createContext(c);vm.runInContext(s.replace(/^RAW/,"RAW"),c);const R=c.RAW;console.log(Array.isArray(R),Object.keys(R).slice(0,5),JSON.stringify(R).slice(0,400));
fs.writeFileSync("dl/en-de.json",JSON.stringify(Array.isArray(R)?{en:R}:R));
