const fs=require("fs"), vm=require("vm");
const out={};
for (const f of ["a1","a2","b1"]) {
  const ctx={window:{}}; vm.createContext(ctx);
  vm.runInContext(fs.readFileSync("data/"+f+".js","utf8"),ctx);
  const arr=Object.values(ctx.window)[0];
  out[f]=arr.map(w=>({de:w.de,art:w.de_article||"",pl:w.de_plural||"",lv:w.lv,level:w.level}));
}
fs.writeFileSync("/home/claude/work/words.json",JSON.stringify(out));
console.log(Object.entries(out).map(([k,v])=>k+":"+v.length).join(" "));
