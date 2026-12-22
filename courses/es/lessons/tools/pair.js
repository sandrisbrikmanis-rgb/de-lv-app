const fs=require('fs');
function load(p){let src=fs.readFileSync(p,'utf8');const g={window:{}};g.window=g;
 src=src.replace(/(^|\n)\s*(const|let|var)\s+(COURSE_LESSON_\w+)\s*=/g,'$1var $3=G.$3=');new Function('G','window',src)(g,g);return g;}
const A=load('data/courseLessons.js'),B=load(process.argv[2]);const m={};
function walk(a,b){ if(typeof a==='string'&&typeof b==='string'){ if(a!==b){ // split "de — lv"
   const x=a.split(' — '),y=b.split(' — '); if(x.length==2&&y.length==2&&x[0]==y[0]) m[x[1].trim()]=y[1].trim(); else m[a.trim()]=b.trim();} return;}
 if(Array.isArray(a)&&Array.isArray(b)){for(let i=0;i<Math.min(a.length,b.length);i++)walk(a[i],b[i]);return;}
 if(a&&b&&typeof a==='object'&&typeof b==='object') for(const k of Object.keys(a)) if(k in b) walk(a[k],b[k]);}
walk(A.COURSE_LESSON_DATA,B.COURSE_LESSON_DATA);
fs.writeFileSync(process.argv[3],JSON.stringify(m));console.log(Object.keys(m).length);
