import { RepeatWrapping } from 'three'
import { TAU } from '../../../math'
import { canvasTex, seeded } from '../../paint'

// Les rides du sable : une tuile de 2 m, presque blanche (elle multiplie la couleur des sommets du sol), des lignes fines à 37° (la direction des crêtes
// du sol, `dune` de ground.ts), ombre d'un côté et éclat de l'autre, un grain. Les lignes sont espacées de 64 pixels sur 512 et leur ondulation fait un
// nombre entier de périodes : la tuile se répète sans couture.
export const sandRipple = (() => {
  const t = canvasTex(512, 512, (x) => {
    const r = seeded(41)
    x.fillStyle = '#f7f1e4'; x.fillRect(0, 0, 512, 512)
    for (let i = 0; i < 18; i++) {
      const px = r() * 512, py = r() * 512, rad = 60 + r() * 70
      const g = x.createRadialGradient(px, py, 0, px, py, rad)
      const c = r() < 0.5 ? '255,250,236' : '204,176,134'
      g.addColorStop(0, `rgba(${c},.22)`); g.addColorStop(1, `rgba(${c},0)`)
      x.fillStyle = g
      for (const dx of [-512, 0, 512]) for (const dy of [-512, 0, 512]) { x.beginPath(); x.arc(px + dx, py + dy, rad, 0, TAU); x.fill() }
    }
    for (let k = 0; k < 8; k++) {
      const y0 = k * 64, ph = k * 1.3
      for (const dx of [-512, 0, 512]) for (const dy of [-512, 0, 512]) {
        x.save(); x.translate(dx, dy)
        x.strokeStyle = 'rgba(150,112,70,.2)'; x.lineWidth = 3
        x.beginPath()
        for (let u = 0; u <= 512; u += 8) { const v = y0 + u * 0.75 + Math.sin((u / 512) * TAU * 6 + ph) * 4; u ? x.lineTo(u, v) : x.moveTo(u, v) }
        x.stroke()
        x.strokeStyle = 'rgba(255,252,240,.5)'; x.lineWidth = 2.4
        x.beginPath()
        for (let u = 0; u <= 512; u += 8) { const v = y0 + 6 + u * 0.75 + Math.sin((u / 512) * TAU * 6 + ph) * 4; u ? x.lineTo(u, v) : x.moveTo(u, v) }
        x.stroke()
        x.restore()
      }
    }
    for (let i = 0; i < 2600; i++) { x.fillStyle = r() < 0.5 ? `rgba(255,248,230,${r() * 0.3})` : `rgba(140,104,64,${r() * 0.14})`; x.fillRect(r() * 512, r() * 512, 1 + r() * 1.4, 1 + r() * 1.2) }
  })
  t.wrapS = t.wrapT = RepeatWrapping
  return t
})()
