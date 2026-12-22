// node .claude/skills/audit-room/zfight.mjs <dossier> [pièces] [d|n] : les pixels qui clignotent VRAIMENT (deux surfaces au même plan).
// La même image est rendue deux fois : à profondeur égale (à 0,0008 près), la première surface dessinée gagne, puis la dernière. Un pixel qui change
// de couleur a deux surfaces au même plan. Voit aussi l'intérieur des modèles Blender et le dehors, que coplanar.js (des boîtes) ne voit pas.
// Compte aussi les volumes retournés comme un gant (faces vers l'intérieur).
// Écrit <dossier>/<pièce>.png (l'image, les pixels fautifs en magenta) et affiche les amas : pixels, position à l'écran (1440 × 900), et les
// surfaces en cause (nom du modèle ou couleur, position dans la pièce). Il faut un serveur Vite (LOFI_URL, défaut http://localhost:5173).
import { mkdirSync, writeFileSync } from 'node:fs'
import { chromium } from 'playwright'
const ALL = 'bedroom,cabin,cafe,beach,train,roof,atelier,onsen,lighthouse,submarine,market,igloo,treehouse,laundromat,greenhouse,bathroom,airplane,oasis'
const [out, list = ALL, mode = 'd'] = process.argv.slice(2)
if (!out) { console.error('usage : zfight.mjs <dossier> [pièces] [d|n]'); process.exit(1) }
mkdirSync(out, { recursive: true })
const url = process.env.LOFI_URL || 'http://localhost:5173', ids = list.split(',')
const b = await chromium.launch({ executablePath: process.env.LOFI_CHROMIUM || undefined, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })
const p = await b.newPage({ viewport: { width: 1440, height: 900 } })
p.setDefaultTimeout(240000)
p.on('pageerror', (e) => console.log('ERREUR page :', e.message))
await p.goto(`${url}/?room=${ids[0]}&go`)
await p.waitForFunction(() => window.__lofi && !document.getElementById('splash'), null, { timeout: 240000 })
for (const room of ids) {
  const r = await p.evaluate(async ([room, night]) => {
    const T = await import('/node_modules/.vite/deps/three.js')
    const frames = (n) => new Promise((res) => { let i = 0; const t = () => (++i >= n ? res() : requestAnimationFrame(t)); requestAnimationFrame(t) })
    const st = window.__lofi.store
    if (st.getState().room !== room) { st.getState().goto(room); while (st.getState().room !== room || st.getState().leaving) await frames(1) }
    if (st.getState().night !== night) st.getState().toggleNight()
    if (window.__lofi.mood) window.__lofi.mood.night = night ? 1 : 0
    const { gl, scene, camera } = window.__lofi.three(), W = 1440, H = 900
    // la pièce est là quand son nombre de triangles est grand et ne bouge plus : sinon on mesurerait une scène vide, et « zéro défaut »
    let last = -1, still = 0
    for (let i = 0; i < 400 && still < 3; i++) { await frames(5); let n = 0; scene.traverseVisible((o) => { if (o.isMesh) n += (o.geometry.index ?? o.geometry.attributes.position).count }); still = n > 300000 && n === last ? still + 1 : 0; last = n }
    if (still < 3) throw new Error('pièce pas chargée (' + last + ' sommets)')
    // les volumes retournés comme un gant (faces vers l'intérieur) : on voit dedans, et la texture a été cuite dans le noir
    const flipped = [], done = new Set()
    scene.traverseVisible((o) => {
      const g = o.geometry; if (!o.isMesh || !g?.index || done.has(g) || g.attributes.position.count < 60 || o.material.side === T.DoubleSide || o.material.side === T.BackSide) return
      done.add(g)
      const P = g.attributes.position, I = g.index, n = P.count, id = new Int32Array(n), key = new Map(), up = []
      for (let i = 0; i < n; i++) { const k = `${P.getX(i).toFixed(4)},${P.getY(i).toFixed(4)},${P.getZ(i).toFixed(4)}`; let v = key.get(k); if (v === undefined) { v = up.length; up.push(v); key.set(k, v) } id[i] = v }
      const root = (a) => { while (up[a] !== a) a = up[a] = up[up[a]]; return a }
      for (let i = 0; i < I.count; i += 3) { const a = root(id[I.getX(i)]); up[root(id[I.getX(i + 1)])] = a; up[root(id[I.getX(i + 2)])] = a }
      const acc = new Map(), A = new T.Vector3(), B = new T.Vector3(), C = new T.Vector3(), N = new T.Vector3()
      for (let i = 0; i < I.count; i += 3) {
        const r = root(id[I.getX(i)]); let s = acc.get(r)
        A.fromBufferAttribute(P, I.getX(i)); B.fromBufferAttribute(P, I.getX(i + 1)); C.fromBufferAttribute(P, I.getX(i + 2))
        if (!s) acc.set(r, (s = { o: A.clone(), v: 0, a: 0, e: new T.Vector3(), c: new T.Vector3(), t: 0 }))
        N.crossVectors(B.sub(A), C.sub(A)); s.v += N.dot(A.sub(s.o)) / 6; s.a += N.length() / 2; s.e.add(N); s.c.add(A.add(s.o)); s.t++
      }
      // volume fermé (la somme des normales est nulle), négatif, et assez gros pour se voir (un miroir d'échelle négative se corrige de lui-même)
      const k = Math.cbrt(Math.abs(o.matrixWorld.determinant()))
      for (const s of acc.values()) if (s.t > 11 && s.e.length() / 2 < s.a * 0.02 && s.v < -0.01 * s.a ** 1.5 && s.a * k * k > 0.01) flipped.push(`${o.material.type} #${o.material.color?.getHexString()} ${g.type} ${g.userData?.name ?? ''} ${o.isInstancedMesh ? 'série ×' + o.count : ''} : ${s.t} triangles, ${(s.a * k * k).toFixed(3)} m², vers ${s.c.divideScalar(s.t).applyMatrix4(o.matrixWorld).toArray().map((v) => v.toFixed(2))}`)
    })
    const rt = new T.WebGLRenderTarget(W, H, { depthTexture: new T.DepthTexture(W, H, T.UnsignedShortType) })
    const was = gl.getRenderTarget(), auto = gl.shadowMap.autoUpdate, { near, far } = camera, shots = []
    const dir = camera.getWorldDirection(new T.Vector3()), mats = new Set()
    scene.traverse((o) => { for (const m of [o.material].flat()) if (m && m.depthFunc === T.LessEqualDepth) mats.add(m) })
    gl.shadowMap.autoUpdate = false
    const mid = camera.position.length()
    camera.near = Math.max(0.1, mid - 25); camera.far = mid + 25; camera.updateProjectionMatrix() // 16 bits sur 50 m : un cran vaut 0,0008 m
    for (const f of [T.LessEqualDepth, T.LessDepth]) {
      for (const m of mats) m.depthFunc = f
      gl.setRenderTarget(rt); gl.clear(); gl.render(scene, camera)
      const px = new Uint8Array(W * H * 4); gl.readRenderTargetPixels(rt, 0, 0, W, H, px); shots.push(px)
    }
    for (const m of mats) m.depthFunc = T.LessEqualDepth
    camera.near = near; camera.far = far; camera.updateProjectionMatrix()
    gl.setRenderTarget(was); gl.shadowMap.autoUpdate = auto; rt.depthTexture.dispose(); rt.dispose()
    // un pixel fautif : une couleur qui change de plus de 10 d'un rendu à l'autre
    const raw = new Uint8Array(W * H), bad = new Uint8Array(W * H); let total = 0
    for (let i = 0; i < W * H; i++) for (let c = 0; c < 3; c++) if (Math.abs(shots[1][i * 4 + c] - shots[0][i * 4 + c]) > 10) { raw[i] = 1; break }
    // l'arête commune de deux faces fait une ligne d'un pixel, sans clignoter : on garde les vraies surfaces (5 voisins sur 9)
    for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (raw[i] && raw[i - 1] + raw[i + 1] + raw[i - W] + raw[i + W] + raw[i - W - 1] + raw[i - W + 1] + raw[i + W - 1] + raw[i + W + 1] >= 4) { bad[i] = 1; total++ } }
    for (let i = 0; i < W * H; i++) for (let s = 1; s < shots.length && !bad[i]; s++) for (let c = 0; c < 3; c++) if (Math.abs(shots[s][i * 4 + c] - shots[0][i * 4 + c]) > 10) { bad[i] = 1; total++; break }
    // les amas : des cases de 24 px, regroupées de proche en proche
    const G = 24, gw = Math.ceil(W / G), cell = new Map()
    for (let i = 0; i < W * H; i++) if (bad[i]) { const k = Math.floor((i % W) / G) + gw * Math.floor(Math.floor(i / W) / G); (cell.get(k) || cell.set(k, []).get(k)).push(i) }
    const seen = new Set(), groups = []
    for (const k0 of cell.keys()) {
      if (seen.has(k0)) continue
      const stack = [k0], px = []; seen.add(k0)
      while (stack.length) { const k = stack.pop(); px.push(...cell.get(k)); for (const d of [-1, 1, -gw, gw, -gw - 1, -gw + 1, gw - 1, gw + 1]) if (cell.has(k + d) && !seen.has(k + d)) { seen.add(k + d); stack.push(k + d) } }
      if (px.length >= 30) groups.push(px)
    }
    groups.sort((a, c) => c.length - a.length)
    const ray = new T.Raycaster(), meshes = []
    scene.traverseVisible((o) => { if (o.isMesh && !Array.isArray(o.material) && o.material.depthWrite !== false) meshes.push(o) })
    const label = (o) => { const n = []; for (let q = o; q && n.length < 2; q = q.parent) if (q.userData?.id || q.name) n.push(q.userData.id || q.name); return `${n.join('/') || '-'} #${o.material.color?.getHexString()} ${o.geometry.attributes.position.count}s${o.isInstancedMesh ? ' série' : ''}` }
    const rows = groups.slice(0, 8).map((px) => {
      const found = new Map()
      for (let q = 0; q < 6; q++) {
        const i = px[Math.floor(((q + 0.5) / 6) * px.length)], x = i % W, y = Math.floor(i / W)
        ray.setFromCamera(new T.Vector2(((x + 0.5) / W) * 2 - 1, ((y + 0.5) / H) * 2 - 1), camera)
        const hits = ray.intersectObjects(meshes, false).filter((h) => h.face && h.face.normal.clone().transformDirection(h.object.matrixWorld).dot(dir) < 0)
        for (let j = 0; j + 1 < hits.length && j < 6; j++) if (hits[j + 1].distance - hits[j].distance < 0.0015) {
          const k = label(hits[j].object) + '  <>  ' + label(hits[j + 1].object); if (!found.has(k)) found.set(k, hits[j].point.toArray().map((v) => +v.toFixed(2)))
          break
        }
      }
      const xs = px.map((i) => i % W), ys = px.map((i) => H - 1 - Math.floor(i / W))
      const mm = (a) => [a.reduce((m, v) => Math.min(m, v), 1e9), a.reduce((m, v) => Math.max(m, v), 0)]
      return { pixels: px.length, x: mm(xs), y: mm(ys), paires: [...found].map(([k, v]) => `${k} @ ${v}`) }
    })
    const cv = document.createElement('canvas'); cv.width = W; cv.height = H
    const cx = cv.getContext('2d'), im = cx.createImageData(W, H)
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = (H - 1 - y) * W + x, j = (y * W + x) * 4, m = bad[i]; im.data[j] = m ? 255 : shots[0][i * 4]; im.data[j + 1] = m ? 0 : shots[0][i * 4 + 1]; im.data[j + 2] = m ? 255 : shots[0][i * 4 + 2]; im.data[j + 3] = 255 }
    cx.putImageData(im, 0, 0)
    return { flipped, total, amas: groups.length, rows, png: cv.toDataURL('image/png').split(',')[1] }
  }, [room, mode === 'n']).catch((e) => ({ err: String(e).slice(0, 300) }))
  if (r.err) { console.log(`## ${room} ECHEC ${r.err}`); continue }
  writeFileSync(`${out}/${room}.png`, Buffer.from(r.png, 'base64'))
  console.log(`## ${room} : ${r.total} pixels qui clignotent, ${r.amas} amas, ${r.flipped.length} volumes retournés`)
  for (const f of r.flipped.slice(0, 12)) console.log('  RETOURNÉ ' + f)
  for (const g of r.rows) console.log(`  ${g.pixels} px  x ${g.x.join('-')} y ${g.y.join('-')}\n      ${g.paires.join('\n      ') || '(aucune paire trouvée sous le pixel)'}`)
}
await b.close()
