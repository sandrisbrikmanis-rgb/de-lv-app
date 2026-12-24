// Datu faili ir saspiesti (gzip + base64), lai darba versija ietilpst 256 MB: window.ES_Z=[mainīgais, dati, pamats?]
// Ja ir pamats (Meksikas nodarbības), skaitlis nozīmē „tāda pati rinda kā pamata failā”.
(() => {
  const get = (name) => new Promise((ok, no) => {
    const s = document.createElement("script"); s.src = "data/" + name + ".js"; s.onerror = () => no(new Error("Nav: " + name));
    s.onload = () => {
      s.remove(); const [v, b, base] = window.ES_Z;
      new Response(new Blob([Uint8Array.from(atob(b), (c) => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream("gzip"))).json().then((d) => ok([v, d, base]), no);
    };
    document.head.append(s);
  });
  const strings = (x, a = []) => { if (typeof x === "string") a.push(x); else if (x && typeof x === "object") Object.values(x).forEach((y) => strings(y, a)); return a; };
  const fill = (x, a) => typeof x === "number" ? a[x] : Array.isArray(x) ? x.map((y) => fill(y, a)) : x && typeof x === "object" ? Object.fromEntries(Object.entries(x).map(([k, y]) => [k, fill(y, a)])) : x;
  window.esLoad = async (name) => { let [v, d, base] = await get(name); if (base) d = fill(d, strings((await get(base))[1])); window[v] = d; };
})();
