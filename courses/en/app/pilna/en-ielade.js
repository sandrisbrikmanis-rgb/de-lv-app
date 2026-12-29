// Dati ir saspiesti (gzip + base64): data/<valoda>.js un data/en.js → window.EN_Z = { nosaukums: [mainīgais, dati, pamats?] }
// Ja ir pamats (USA slānis), skaitlis nozīmē „tāda pati rinda kā pamatā”.
(() => {
  const packs = {}, packOf = (n) => /^[vk]-(gb|us)$/.test(n) ? "en" : n.match(/^(?:[vk]-)?(\w\w)/)[1];
  const pack = (p) => packs[p] || (packs[p] = new Promise((ok, no) => {
    const s = document.createElement("script"); s.src = "data/" + p + ".js";
    s.onerror = () => { delete packs[p]; s.remove(); no(new Error("Nav: " + p)); };
    s.onload = () => { s.remove(); ok(window.EN_Z); };
    document.head.append(s);
  }));
  const get = async (name) => { const [v, b, base] = (await pack(packOf(name)))[name]; return [v, await new Response(new Blob([Uint8Array.from(atob(b), (c) => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream("gzip"))).json(), base]; };
  const strings = (x, a = []) => { if (typeof x === "string") a.push(x); else if (x && typeof x === "object") Object.values(x).forEach((y) => strings(y, a)); return a; };
  const fill = (x, a) => typeof x === "number" ? a[x] : Array.isArray(x) ? x.map((y) => fill(y, a)) : x && typeof x === "object" ? Object.fromEntries(Object.entries(x).map(([k, y]) => [k, fill(y, a)])) : x;
  window.enLoad = async (name) => { let [v, d, base] = await get(name); if (base) d = fill(d, strings((await get(base))[1])); window[v] = d; };
})();
