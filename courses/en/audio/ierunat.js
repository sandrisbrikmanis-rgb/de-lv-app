// Anglu audio (Lielbritanija un ASV) ar Azure AI Speech. Palaiz lietotaja datora: node ierunat.js
// Blakus jabut gb.tsv un us.tsv (fails, atslega, ko ierunat). Rezultats: mp3/gb, mp3/us un anglu-gb.tar, anglu-us.tar.
// Ja apstajas, palaist velreiz: gatavos failus izlaiz. Azure atslegu nem no starpliktuves, nekur nesaglaba un nerada.
const fs = require('fs'), path = require('path'), cp = require('child_process');
const TEST = process.env.TESTA_SERVERIS, HOST = TEST || 'https://germanywestcentral.tts.speech.microsoft.com';
const BALSS = { gb: ['en-GB', 'en-GB-SoniaNeural', 'Lielbritanija'], us: ['en-US', 'en-US-JennyNeural', 'ASV'] };
const wait = ms => new Promise(r => setTimeout(r, TEST ? Math.min(ms, 2) : ms));
const ok = f => { try { return fs.statSync(f).size > 500; } catch { return false; } };
const looks = k => /^[a-f0-9]{32}$/i.test(k) || /^[A-Za-z0-9]{80,100}$/.test(k);
const ps = c => { const r = cp.spawnSync('powershell.exe', ['-NoProfile', '-STA', '-Command', c], { encoding: 'utf8', windowsHide: true }); return r.error || r.status ? null : String(r.stdout || '').trim(); };
const clip = () => TEST ? 'a'.repeat(32) : ps('Get-Clipboard -Raw');
async function atslega() {
  console.log('Azure lapa nokope SCHLUESSEL 1. Seit nekas nav jaraksta, programma gaida (lidz 15 minutem)...');
  let last = '', seen = null;
  for (const end = Date.now() + 15 * 60000; Date.now() < end;) {
    const k = clip();
    if (k === null) { console.log('Neizdevas nolasit starpliktuvi.'); return ''; }
    if (!looks(k)) { if (k !== seen) { console.log(k ? '  Nokopets kaut kas cits, ne atslega. Gaidu...' : '  Pagaidam nekas nav nokopets. Gaidu...'); seen = k; } await wait(1500); continue; }
    if (k === last) { await wait(1500); continue; }
    last = k; let st = 0;
    try { st = (await fetch(HOST + '/cognitiveservices/voices/list', { headers: { 'Ocp-Apim-Subscription-Key': k } })).status; } catch (e) { st = 'nav savienojuma'; }
    if (st === 200) { console.log('  Atslega der.'); if (!TEST) ps("Set-Clipboard -Value ' '"); return k; }
    console.log(`  Neder (Azure atbilde: ${st}). Nokope SCHLUESSEL 2. Gaidu...`);
  }
  return '';
}
(async () => {
  const S = {}, V = ['gb', 'us'];
  for (const v of V) {
    // vispirms vardi ar noradito izrunu: ja Azure kadu nepienem, to redz uzreiz
    const L = fs.readFileSync(path.join(__dirname, v + '.tsv'), 'utf8').split('\n').filter(Boolean).map(x => x.split('\t')).sort((a, b) => b[2].includes('<phoneme') - a[2].includes('<phoneme'));
    const dir = path.join(__dirname, 'mp3', v), mark = path.join(__dirname, 'mp3', v + '.balss'); fs.mkdirSync(dir, { recursive: true });
    if (!fs.existsSync(mark)) fs.writeFileSync(mark, BALSS[v][1]);
    if (fs.readFileSync(mark, 'utf8') !== BALSS[v][1]) { console.log(`Mape mp3\\${v} ir cita balss. Pasaki to Claude.`); process.exitCode = 1; return; }
    S[v] = { L, dir, todo: L.filter(x => !ok(path.join(dir, x[0]))) };
    console.log(`${BALSS[v][2]}: ${L.length} teksti, jaieruna ${S[v].todo.length}`);
  }
  let made = 0, stop = ''; const bad = [];
  if (S.gb.todo.length + S.us.todo.length) {
    const key = await atslega(); if (!key) { console.log('Atslega netika sanemta. Palaid velreiz.'); process.exitCode = 1; return; }
    let awake; if (!TEST && process.platform === 'win32') try { // neljauj datoram aizmigt, kamer programma strada
      awake = cp.spawn('powershell.exe', ['-NoProfile', '-Command', `$t=Add-Type -PassThru -Name P -Namespace W -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'; while(Get-Process -Id ${process.pid} -ErrorAction SilentlyContinue){[void]$t::SetThreadExecutionState([uint32]2147483649); Start-Sleep 20}`], { stdio: 'ignore', windowsHide: true }); awake.on('error', () => {}); awake.unref();
    } catch {}
    let gap = 60;
    for (const v of V) {
      const { dir, todo } = S[v], [lang, voice, nos] = BALSS[v]; let i = 0;
      const work = async () => {
        while (i < todo.length && !stop) {
          const [f, t, s] = todo[i++];
          for (let n = 0; ; n++) {
            await wait(gap); let st = 0, b;
            try {
              const r = await fetch(HOST + '/cognitiveservices/v1', { method: 'POST', headers: { 'Ocp-Apim-Subscription-Key': key, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3', 'User-Agent': 'orbiglot' }, body: `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="${lang}"><voice name="${voice}">${s}</voice></speak>` });
              b = Buffer.from(await r.arrayBuffer()); st = r.status;
            } catch (e) { st = 0; }
            if (st === 200 && b.length > 500) {
              fs.writeFileSync(path.join(dir, f + '.tmp'), b); fs.renameSync(path.join(dir, f + '.tmp'), path.join(dir, f));
              if (++made % 200 === 0) console.log(`  gatavi ${made}, ${nos} atlicis ${todo.length - i}`); break;
            }
            if (st === 401 || st === 403) { stop = 'Azure vairs nepienem atslegu.'; break; }
            if (st === 429) { gap = Math.min(gap * 2, 12500); await wait(20000); if (n > 60) { stop = 'Azure limits beidzies. Palaid velak velreiz.'; break; } continue; }
            if (st === 400 || n >= 5) { bad.push(`${v}\t${t}\t${st}`); console.log('  neizdevas:', t, st); if (bad.length > 30) stop = 'Parak daudz kludu. Pasaki to Claude.'; break; }
            await wait(1000 * (n + 1));
          }
        }
      };
      await Promise.all(Array.from({ length: 4 }, work));
      if (stop) break;
    }
    if (awake) awake.kill();
  }
  fs.writeFileSync(path.join(__dirname, 'neizdevas.txt'), bad.join('\n'));
  let trukst = 0;
  for (const v of V) { const n = S[v].L.filter(x => !ok(path.join(S[v].dir, x[0]))).length; trukst += n; console.log(`${BALSS[v][2]}: gatavi ${S[v].L.length - n} no ${S[v].L.length}`); }
  if (stop) console.log(stop);
  if (trukst) { console.log(`Vel trukst ${trukst}. Palaid velreiz.`); process.exitCode = 1; return; }
  console.log('Iepakoju...');
  for (const v of V) { const r = cp.spawnSync('tar', ['-cf', `anglu-${v}.tar`, '-C', 'mp3', v], { cwd: __dirname }); if (r.status !== 0) { console.log('Iepakosana neizdevas. Pasaki to Claude.'); process.exitCode = 1; return; } }
  console.log('VISS GATAVS.');
})();
