const fs=require('fs');let src=fs.readFileSync('data/courseLessons.js','utf8');
globalThis.window=globalThis;
src=src.replace(/(^|\n)\s*(const|let|var)\s+(COURSE_LESSON_\w+)\s*=/g,'$1globalThis.$3=');
eval(src);
const D=globalThis.COURSE_LESSON_DATA;
function txt(x,ind){ind=ind||'';
 if(x==null)return '';
 if(typeof x==='string')return ind+x+'\n';
 if(Array.isArray(x))return x.map(y=>txt(y,ind)).join('');
 let o='';for(const [k,v] of Object.entries(x)){ if(['id','legacyHtml','accent','color','icon','number','key'].includes(k))continue;
   if(typeof v==='string')o+=ind+k+': '+v+'\n'; else o+=ind+k+':\n'+txt(v,ind+' ');}
 return o;}
const n=process.argv[2];
process.stdout.write(txt(D['kurssLesson'+n]));
