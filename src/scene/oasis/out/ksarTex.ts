import { RepeatWrapping, type CanvasTexture } from 'three'
import { TAU } from '../../../math'
import { canvasTex, seeded } from '../../paint'

// Le pisé du ksar du fond : un enduit ocre usé, des fenêtres en arc (deux colonnes, une chaude la nuit sur deux), des meurtrières, une frise de
// losanges et de zigzags sous la corniche, des coulées de pluie. Une tuile de 3,2 m sur 3,2 m (u = mètres / 3,2 autour des tours, v = hauteur / 3,2) ;
// la tuile entière se répète. Elle est peinte une fois : la couleur et la lueur de la nuit (`emissiveMap`) viennent du même tracé.

const wrap = (t: CanvasTexture) => {
  t.wrapS = t.wrapT = RepeatWrapping
  return t
}
const W = 512

function paint(glow: boolean): CanvasTexture {
  return wrap(
    canvasTex(W, W, (x) => {
      const r = seeded(131), r2 = seeded(137)
      const Y = (m: number) => W - (m / 3.2) * W, M = (m: number) => (m / 3.2) * W
      x.fillStyle = glow ? '#000' : '#cf9e72'
      x.fillRect(0, 0, W, W)
      if (!glow) {
        // l'enduit : de larges taches claires et sombres, puis le grain
        for (let i = 0; i < 34; i++) {
          const px = r() * W, py = r() * W, rad = 28 + r() * 60
          const g = x.createRadialGradient(px, py, 0, px, py, rad)
          const c = r() < 0.5 ? '240,206,160' : '146,98,64'
          g.addColorStop(0, `rgba(${c},.2)`); g.addColorStop(1, `rgba(${c},0)`)
          x.fillStyle = g
          for (const dx of [-W, 0, W]) { x.save(); x.translate(dx, 0); x.beginPath(); x.arc(px, py, rad, 0, TAU); x.fill(); x.restore() }
        }
        for (let i = 0; i < 1500; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '255,236,200' : '90,56,34'},${r() * 0.1})`; x.fillRect(r() * W, r() * W, 1 + r() * 3, 1 + r() * 2) }
        // les coulées de pluie, sous les fenêtres et la corniche
        for (let i = 0; i < 16; i++) {
          const px = r() * W, h0 = 40 + r() * 90, py = r() * (W - h0)
          const g = x.createLinearGradient(0, py, 0, py + h0)
          g.addColorStop(0, 'rgba(110,70,44,.2)'); g.addColorStop(1, 'rgba(110,70,44,0)')
          x.fillStyle = g; x.fillRect(px, py, 3 + r() * 5, h0)
        }
      }
      // les fenêtres : deux colonnes (à 0,8 m et à 2,4 m), deux rangées ; arc en plein cintre, contour en saillie clair, fond sombre
      const win = (cx: number, base: number, w: number, h: number, lit: boolean) => {
        const left = M(cx) - M(w) / 2, bot = Y(base), top = Y(base + h), rad = M(w) / 2
        const path = (inset: number) => {
          x.beginPath()
          x.moveTo(left + inset, bot - inset)
          x.lineTo(left + inset, top + rad)
          x.arc(left + M(w) / 2, top + rad, rad - inset, Math.PI, 0)
          x.lineTo(left + M(w) - inset, bot - inset)
          x.closePath()
        }
        if (glow) {
          if (lit) { x.fillStyle = '#ffc474'; path(M(0.04)); x.fill() }
          return
        }
        x.fillStyle = '#e6c398'; path(-M(0.03)); x.fill()
        x.fillStyle = '#4a2c1c'; path(M(0.01)); x.fill()
        x.fillStyle = '#26150b'; x.save(); x.translate(M(0.03), M(0.03)); path(M(0.05)); x.fill(); x.restore()
        // le linteau : une barre claire sous l'arc
        x.fillStyle = '#e6c398'; x.fillRect(left - M(0.05), bot, M(w) + M(0.1), M(0.045))
      }
      for (const [col, cx] of [[0, 0.8], [1, 2.4]] as const) {
        for (const [row, base] of [[0, 0.62], [1, 1.72]] as const) {
          const lit = r2() < 0.5 || (col + row) % 2 === 0
          win(cx + (row ? 0.0 : 0.0), base, row ? 0.34 : 0.4, row ? 0.52 : 0.62, lit)
        }
      }
      // les meurtrières entre les rangées : trois fentes fines
      for (const cx of [1.6]) for (const dx of [-0.16, 0, 0.16]) {
        if (glow) continue
        x.fillStyle = '#2a170d'; x.fillRect(M(cx + dx) - 2, Y(1.62), 4, M(0.3))
      }
      // la frise sous la corniche : une bande foncée, des losanges clairs, un zigzag
      if (!glow) {
        x.fillStyle = 'rgba(118,72,44,.62)'; x.fillRect(0, Y(3.1), W, M(0.34))
        x.fillStyle = '#e8cba0'
        for (let u = 0.18; u < 3.2; u += 0.4) {
          const px = M(u), py = Y(2.93)
          x.beginPath(); x.moveTo(px, py - M(0.11)); x.lineTo(px + M(0.1), py); x.lineTo(px, py + M(0.11)); x.lineTo(px - M(0.1), py); x.closePath(); x.fill()
        }
        x.strokeStyle = '#5a361f'; x.lineWidth = 3
        x.beginPath()
        for (let u = 0; u <= 3.21; u += 0.2) { const px = M(u), py = Y(2.74) + ((u / 0.2) % 2 ? 0 : -M(0.07)); u ? x.lineTo(px, py) : x.moveTo(px, py) }
        x.stroke()
      }
    }),
  )
}
export const ksarWallColor = paint(false)
export const ksarWallGlow = paint(true)
