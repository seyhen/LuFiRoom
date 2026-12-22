// node .claude/skills/blender-models/closeup.mjs <dossier> <pièce,pièce> [d|n] : une capture 2880 × 1800 (densité 2) par pièce, dans une seule page.
// Il faut un serveur Vite ; LOFI_URL change l'adresse (défaut http://localhost:5173), LOFI_CHROMIUM le binaire. Compte 3 à 5 min en rendu logiciel.
import { chromium } from 'playwright'
import { mkdirSync } from 'node:fs'
const [out, list, mode = 'd'] = process.argv.slice(2)
mkdirSync(out, { recursive: true })
const ids = list.split(',')
const b = await chromium.launch({ executablePath: process.env.LOFI_CHROMIUM || undefined, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] })
const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 })
p.setDefaultTimeout(240000)
p.on('pageerror', (e) => console.log('ERREUR page :', e.message))
await p.goto(`${process.env.LOFI_URL || 'http://localhost:5173'}/?room=${ids[0]}&go${process.env.BRUT ? "&brut" : "&maquette"}`)
await p.waitForFunction(() => window.__lofi && !document.getElementById('splash'), null, { timeout: 240000 })
for (const room of ids) {
  await p.evaluate(async ([room, night]) => {
    const frames = (n) => new Promise((res) => { let i = 0; const t = () => (++i >= n ? res() : requestAnimationFrame(t)); requestAnimationFrame(t) })
    const st = window.__lofi.store
    if (st.getState().room !== room) { st.getState().goto(room); while (st.getState().room !== room || st.getState().leaving) await frames(1) }
    if (st.getState().night !== night) st.getState().toggleNight()
    if (window.__lofi.mood) window.__lofi.mood.night = night ? 1 : 0
    st.getState().muteAll()
    await frames(60)
  }, [room, mode === 'n'])
  await p.screenshot({ path: `${out}/${room}-${mode}.png`, timeout: 240000 })
  console.log(room, 'ok')
}
await b.close()
