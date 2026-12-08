// Spāņu kursa teikumi (2. posms): ES = mācību teikums (data/es/sentences.js, pārbaudīts),
// DE = vācu oriģināls (data/sentences.js). Pārējo 30 valodu teksts = data/<l>/sentences.js tajā pašā indeksā.
// Lietošana: node courses/es/tools/build_sentences.js
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', '..', '..');
const load = p => new Function('window', fs.readFileSync(path.join(root, p), 'utf8') + ';return SENTENCE_ENTRIES')({});
const de = load('data/sentences.js'), es = load('data/es/sentences.js');
if (de.length !== es.length) throw new Error('garums atšķiras');
const errs = [];
const rows = ['idx\tes\tde'];
es.forEach((e, i) => {
  if (e.de !== de[i].de) errs.push(`${i}: DE nesakrīt`);
  const s = (e.lv || '').trim();
  if (!s) errs.push(`${i}: ES tukšs`);
  for (const part of s.split(' • ')) {
    if (part.endsWith('?') !== part.startsWith('¿') && !part.includes('¿')) errs.push(`${i}: ¿? — ${part}`);
    if (part.endsWith('!') && !part.includes('¡')) errs.push(`${i}: ¡! — ${part}`);
  }
  rows.push(`${i}\t${s}\t${de[i].de}`);
});
fs.writeFileSync(path.join(__dirname, '..', 'sentences', 'sentences-es.tsv'), rows.join('\n') + '\n');
console.log(`${es.length} teikumi; ${es.filter(e => e.lv.includes(' • ')).length} ar 2 variantiem; kļūdas: ${errs.length}`);
errs.forEach(e => console.log(e));
