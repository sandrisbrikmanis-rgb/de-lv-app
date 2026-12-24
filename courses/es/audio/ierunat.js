// Spāņu audio ar Azure AI Speech (tāpat kā vācu kursam: 24 kHz MP3, sieviešu balss).
// node courses/es/audio/ierunat.js paraugs   -> 12 paraugi katram variantam
// node courses/es/audio/ierunat.js viss      -> viss; ja apstājas, palaist vēlreiz: gatavos failus izlaiž
// Atslēgu prasa uz ekrāna un nekur nesaglabā.
const fs = require('fs'), path = require('path'), rl = require('readline');
const VOICE = { es: ['es-ES', 'es-ES-ElviraNeural'], mx: ['es-MX', 'es-MX-DaliaNeural'] };
const OUT = path.join(__dirname, '..', '..', '..', 'public', 'audio-es');
const sample = process.argv[2] !== 'viss';
const ask = (q, hide) => new Promise(ok => {
  const r = rl.createInterface({ input: process.stdin, output: process.stdout, terminal: true });
  r.question(q, a => { r.close(); if (hide) process.stdout.write('\n'); ok(a.trim()); });
  if (hide) r._writeToOutput = s => { if (s.includes(q)) process.stdout.write(q); };
});
const xml = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const wait = ms => new Promise(r => setTimeout(r, ms));
const ok = f => { try { return fs.statSync(f).size > 500; } catch { return false; } };
const PICK = ['¿Cuándo es', 'el coche', 'el zapato', 'la cerveza', 'la ciudad', 'los jefes', 'gracias', 'el pollo', 'la lluvia', 'yo', 'por desgracia', 'el año'];
(async () => {
  const key = process.env.AZURE_SPEECH_KEY || await ask('Azure atslega (Key 1), to nerada uz ekrana: ', true);
  const region = (process.env.AZURE_SPEECH_REGION || await ask('Azure regions (Location/Region), piem. germanywestcentral: ')).toLowerCase().replace(/\s/g, '');
  if (!key || !region) return console.log('Nav atslegas vai regiona.');
  const url = process.env.AZURE_SPEECH_URL || `https://${region}.tts.speech.microsoft.com/cognitiveservices/v1`;
  let gap = 60, made = 0, bad = 0, stop = '';
  for (const v of ['es', 'mx']) {
    let L = fs.readFileSync(path.join(__dirname, v + '.tsv'), 'utf8').split('\n').filter(Boolean).map(x => x.split('\t'));
    if (sample) L = PICK.map(p => L.find(x => x[1] === p) || L.find(x => x[1].startsWith(p))).filter(Boolean);
    const dir = path.join(OUT, v); fs.mkdirSync(dir, { recursive: true });
    const todo = L.filter(([f]) => !ok(path.join(dir, f))); let i = 0;
    console.log(`${v}: ${L.length} ieraksti, jaieruna ${todo.length}`);
    const work = async () => {
      while (i < todo.length && !stop) {
        const [f, t] = todo[i++];
        for (let n = 0; ; n++) {
          await wait(gap);
          let r; try {
            r = await fetch(url, { method: 'POST', headers: { 'Ocp-Apim-Subscription-Key': key, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3', 'User-Agent': 'orbiglot' }, body: `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="${VOICE[v][0]}"><voice name="${VOICE[v][1]}">${xml(t)}</voice></speak>` });
          } catch (e) { r = { status: 0 }; }
          if (r.status === 200) {
            const b = Buffer.from(await r.arrayBuffer());
            if (b.length > 500) { fs.writeFileSync(path.join(dir, f + '.tmp'), b); fs.renameSync(path.join(dir, f + '.tmp'), path.join(dir, f)); made++; if (made % 200 === 0) console.log(`  gatavi ${made}, ${v} atlicis ${todo.length - i}`); break; }
          }
          if (r.status === 401 || r.status === 403) { stop = 'Azure nepienem atslegu vai regionu.'; break; }
          if (r.status === 429) { gap = Math.min(gap * 2, 12500); await wait(20000 * (process.env.AZURE_SPEECH_URL ? 0.001 : 1)); if (n > 60) { stop = 'Azure limits beidzies. Palaid velak velreiz.'; break; } continue; }
          if (n >= 5) { bad++; console.log('  neizdevas:', t, r.status); break; }
          await wait(1000 * n);
        }
      }
    };
    await Promise.all(Array.from({ length: 4 }, work));
    if (stop) break;
  }
  console.log(stop || (bad ? `Beidzies, neizdevas ${bad}. Palaid velreiz.` : 'VISS GATAVS.'), `Ierunati ${made}. Mape: ${OUT}`);
})();
