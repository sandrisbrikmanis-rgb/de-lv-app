// Spāņu audio ar Azure AI Speech (tāpat kā vācu kursam: 24 kHz MP3, sieviešu balss).
// node courses/es/audio/ierunat.js paraugs   -> 12 paraugi katram variantam
// node courses/es/audio/ierunat.js viss      -> viss; ja apstājas, palaist vēlreiz: gatavos failus izlaiž
// Atslēgu prasa uz ekrāna un nekur nesaglabā.
const fs = require('fs'), path = require('path'), rl = require('readline');
const VOICE = { es: ['es-ES', 'es-ES-TrianaNeural'], mx: ['es-MX', 'es-MX-DaliaNeural'] };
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
  const region = (process.env.AZURE_SPEECH_REGION || await ask('Azure regions (Location/Region), piem. germanywestcentral: ')).toLowerCase().replace(/\s/g, '');
  const host = process.env.AZURE_SPEECH_URL ? new URL(process.env.AZURE_SPEECH_URL).origin : `https://${region}.tts.speech.microsoft.com`;
  // Atslegu nem no starpliktuves (nokopets teksts), tikai ja tas izskatas pec Azure atslegas; nekur nesaglaba.
  const looks = k => /^[a-f0-9]{32}$/i.test(k) || /^[A-Za-z0-9]{80,100}$/.test(k);
  const clip = arg => { const r = require('child_process').spawnSync('powershell.exe', ['-NoProfile', '-STA', '-Command', arg], { encoding: 'utf8', windowsHide: true }); return r.error || r.status ? null : String(r.stdout || '').trim(); };
  let key = '', last = '', seen = null;
  if (!process.env.AZURE_SPEECH_KEY) console.log('Tagad Azure lapa nokope SCHLUESSEL 1. Seit nekas nav jaielime, programma gaida...');
  for (const end = Date.now() + 15 * 60000; !key && Date.now() < end;) {
    const k = process.env.AZURE_SPEECH_KEY || clip('Get-Clipboard -Raw');
    if (k === null) { console.log('Neizdevas nolasit starpliktuvi.'); break; }
    if (!looks(k)) {
      if (k !== seen) { console.log(k ? `  Nokopets kaut kas cits (${k.length} zimes), ne atslega. Gaidu...` : '  Pagaidam nekas nav nokopets. Gaidu...'); seen = k; }
      await wait(1500); continue;
    }
    if (k === last) { await wait(1500); continue; }
    last = k; console.log(`  Atslega sanemta (${k.length} zimes), parbaudu...`);
    let st = 0, msg = ''; try { const r = await fetch(host + '/cognitiveservices/voices/list', { headers: { 'Ocp-Apim-Subscription-Key': k } }); st = r.status; if (st !== 200) msg = (await r.text()).split(k).join('***').slice(0, 200); } catch (e) { msg = String(e.cause && e.cause.code || e.message); }
    if (st === 200) { key = k; console.log('  Atslega der.'); if (!process.env.AZURE_SPEECH_KEY) clip("Set-Clipboard -Value ' '"); }
    else { console.log(`  Azure atbilde: ${st} ${msg}`); if (process.env.AZURE_SPEECH_KEY) return; console.log('  Nokope SCHLUESSEL 2. Gaidu...'); }
  }
  if (!key || !region) return console.log('Nav derigas atslegas.');
  const url = process.env.AZURE_SPEECH_URL || `https://${region}.tts.speech.microsoft.com/cognitiveservices/v1`;
  if (process.argv[2] === 'balsis') { // Spanijas balsu salidzinajums: viens MP3 katrai balsij
    const dir = path.join(__dirname, '..', '..', '..', 'balsis'); fs.mkdirSync(dir, { recursive: true });
    const T = ['¿Cuándo está abierto el museo?', 'el zapato', 'la cerveza', 'la ciudad', 'gracias', 'los jefes'];
    const B = [['Elvira', 0], ['Elvira', -12], ['Ximena', 0], ['Abril', 0], ['Vera', 0], ['Triana', 0]]; let good = 0;
    for (const [i, [name, rate]] of B.entries()) {
      const parts = []; let st = 0;
      for (const t of T) {
        try {
          const r = await fetch(url, { method: 'POST', headers: { 'Ocp-Apim-Subscription-Key': key, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3', 'User-Agent': 'orbiglot' }, body: `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="es-ES"><voice name="es-ES-${name}Neural"><prosody rate="${rate}%">${xml(t)}</prosody></voice></speak>` });
          st = r.status; if (st !== 200) break; parts.push(Buffer.from(await r.arrayBuffer()));
        } catch (e) { st = 0; break; }
        await wait(100);
      }
      const f = `${i + 1}-${name}${rate ? '-lenak' : ''}.mp3`;
      if (parts.length === T.length) { fs.writeFileSync(path.join(dir, f), Buffer.concat(parts)); good++; console.log('  gatavs', f); } else console.log('  neizdevas', f, st);
    }
    return console.log(`${good === B.length ? 'VISS GATAVS' : 'Beidzies'}. Balsis: ${good}. Mape: ${dir}`);
  }
  let awake; if (!sample && process.platform === 'win32') try { // neljauj datoram aizmigt, kamer programma strada
    awake = require('child_process').spawn('powershell.exe', ['-NoProfile', '-Command', `$t=Add-Type -PassThru -Name P -Namespace W -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'; while(Get-Process -Id ${process.pid} -ErrorAction SilentlyContinue){[void]$t::SetThreadExecutionState([uint32]2147483649); Start-Sleep 20}`], { stdio: 'ignore', windowsHide: true }); awake.on('error', () => {}); awake.unref();
  } catch {}
  let gap = 60, made = 0, bad = 0, stop = '';
  for (const v of ['es', 'mx']) {
    let L = fs.readFileSync(path.join(__dirname, v + '.tsv'), 'utf8').split('\n').filter(Boolean).map(x => x.split('\t'));
    if (sample) L = PICK.map(p => L.find(x => x[1] === p) || L.find(x => x[1].startsWith(p))).filter(Boolean);
    const dir = path.join(OUT, v); fs.mkdirSync(dir, { recursive: true });
    const mark = path.join(OUT, v + '.balss'); // ja balss mainita, vecos failus ieruna no jauna
    if (!fs.existsSync(mark) || fs.readFileSync(mark, 'utf8') !== VOICE[v][1]) { for (const f of fs.readdirSync(dir)) if (f.endsWith('.mp3')) fs.unlinkSync(path.join(dir, f)); fs.writeFileSync(mark, VOICE[v][1]); }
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
  if (awake) awake.kill();
  console.log(stop || (bad ? `Beidzies, neizdevas ${bad}. Palaid velreiz.` : 'VISS GATAVS.'), `Ierunati ${made}. Mape: ${OUT}`);
})();
