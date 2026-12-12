// Saliek izmēģinājuma lapu vienā failā: page/izmeginajums.src.html + ai-tutor-core.js + ai-tutor-tests.js
// Palaist: node ai-tutor/build-page.js  →  ai-tutor/izmeginajums.html
const fs = require("fs"), path = require("path");
const d = __dirname;
const rd = f => fs.readFileSync(path.join(d, f), "utf8");
const safe = s => { if (/<\/script/i.test(s)) throw new Error("</script> iekš JS"); return s; };
let html = rd("page/izmeginajums.src.html")
  .replace("/*__CORE__*/", () => safe(rd("ai-tutor-core.js")))
  .replace("/*__TESTS__*/", () => safe(rd("ai-tutor-tests.js")));
fs.writeFileSync(path.join(d, "izmeginajums.html"), html);
console.log("izmeginajums.html", html.length, "baiti");
