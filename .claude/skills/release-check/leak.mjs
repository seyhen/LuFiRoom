// node .claude/skills/release-check/leak.mjs <pièceA,pièceB> [tours] : va et vient entre les pièces, compte les textures et les géométries vivantes.
// Il faut un serveur Vite (LOFI_URL, défaut http://localhost:5173) et aucun fichier modifié pendant la mesure. 4 tours : 1 à 3 minutes.
// Lecture : les chiffres de chaque pièce se stabilisent dès le tour 1, à 2 près. S'ils montent à chaque tour, il y a une fuite ;
// les « orphelines » sont les textures vivantes qu'aucun matériau de la scène n'utilise (4 cibles de rendu y sont normales).
import { chromium } from 'playwright'
;(async () => {
  const [ids, n = 4] = process.argv.slice(2), rooms = ids.split(',')
  const b = await chromium.launch({ executablePath: process.env.LOFI_CHROMIUM || undefined }), p = await b.newPage({ viewport: { width: 700, height: 500 } })
  p.on('pageerror', (e) => console.log('ERR', e.message))
  await p.addInitScript(() => {
    const P = WebGL2RenderingContext.prototype, live = (window.__live = new Map()); let id = 0, cur = null
    const c = P.createTexture, d = P.deleteTexture, bi = P.bindTexture, s = P.texStorage2D, i2 = P.texSubImage2D, t2 = P.texImage2D
    P.createTexture = function () { const t = c.call(this); live.set(t, { id: ++id }); return t }
    P.deleteTexture = function (t) { live.delete(t); return d.call(this, t) }
    P.bindTexture = function (k, t) { cur = t; return bi.call(this, k, t) }
    P.texStorage2D = function (...a) { const o = live.get(cur); if (o) { o.size = a[3] + 'x' + a[4]; o.fmt = a[2]; o.stack ??= new Error().stack.split('\n').slice(2, 14).map((l) => l.trim().replace(/https?:\/\/[^/]*\//, '').replace(/^at /, '')).filter((l) => !/three/.test(l)).join(' | ').slice(0, 260) } return s.apply(this, a) }
    P.texSubImage2D = function (...a) { const o = live.get(cur), im = a[a.length - 1]; if (o && im && im.constructor) o.src = im.constructor.name + (im.dataset?.n || ''); return i2.apply(this, a) }
    P.texImage2D = function (...a) { const o = live.get(cur); if (o && a.length === 9) o.size = a[3] + 'x' + a[4] + 'i'; return t2.apply(this, a) }
  })
  await p.goto(`${process.env.LOFI_URL || 'http://localhost:5173'}/?room=${rooms[0]}&go`, { timeout: 180000 })
  await p.waitForFunction(() => window.__lofi?.three && !document.getElementById('splash'), null, { timeout: 240000 })
  let prev = null
  for (let k = 0; k < n; k++) {
    for (const r of rooms) {
      const o = await p.evaluate(async (r) => {
        const fr = (n) => new Promise((res) => { let i = 0; const t = () => (++i >= n ? res() : requestAnimationFrame(t)); requestAnimationFrame(t) })
        const st = window.__lofi.store
        if (st.getState().room !== r) { st.getState().goto(r); while (st.getState().room !== r || st.getState().leaving) await fr(1) }
        await fr(40)
        const { gl, scene } = window.__lofi.three(), used = new Set()
        scene.traverse((o) => { for (const m of [].concat(o.material ?? [])) for (const v of Object.values(m)) if (v?.isTexture) used.add(v) })
        const names = new Map(); for (const t of used) { const w = gl.properties.get(t).__webglTexture; if (w) names.set(w, t.name || t.uuid.slice(0, 6)) }
        return { mem: gl.info.memory.textures, geo: gl.info.memory.geometries, live: [...window.__live].map(([w, v]) => ({ ...v, used: names.get(w) ?? null })) }
      }, r)
      console.log(k, r, 'tex', o.mem, 'geo', o.geo, 'vivantes', o.live.length)
      if (r === rooms[rooms.length - 1]) {
        if (prev && k >= 2) for (const t of o.live) if (!prev.has(t.id) && !t.used) console.log('   orpheline', JSON.stringify(t))
        prev = new Set(o.live.map((t) => t.id))
      }
    }
  }
  await b.close()
})()
