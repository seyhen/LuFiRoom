import { CanvasTexture, RepeatWrapping } from 'three'
import { TAU } from '../../math'
import { makeCanvas } from '../textures'

// Textures de la cabane, dessinées en canvas : rondins des murs, lames du sol, tartan, braise, disque et son étiquette, estampe.

// Tirage fixe : le décor est le même à chaque visite.
let seed = 7
const rnd = () => ((seed = (seed * 16807) % 2147483647) - 1) / 2147483646

function tiled(c: HTMLCanvasElement, rx = 1, ry = 1) {
  const t = new CanvasTexture(c)
  t.wrapS = t.wrapT = RepeatWrapping
  t.repeat.set(rx, ry)
  t.anisotropy = 4
  return t
}

/** Murs : rondins couleur miel, posés à l'horizontale, joints crème. Quatre rondins par tuile de 1.35 unité. */
function wallTexture() {
  const S = 512, h = S / 4
  const [c, x] = makeCanvas(S, S)
  const tones = [['#f0c99c', '#dcaa7a', '#bd885d'], ['#ecc496', '#d7a374', '#b98359'], ['#f2cda2', '#e0b082', '#c38e63'], ['#e9bf91', '#d4a06f', '#b67f56']]
  // trait qui se prolonge de l'autre côté de la tuile
  const streak = (X: number, Y: number, W: number, H: number) => {
    x.fillRect(X, Y, W, H)
    if (X + W > S) x.fillRect(X - S, Y, W, H)
  }
  x.fillStyle = '#f4e3c9'
  x.fillRect(0, 0, S, S)
  tones.forEach(([top, mid, low], i) => {
    const y0 = i * h + 8, y1 = (i + 1) * h - 6
    const g = x.createLinearGradient(0, y0, 0, y1)
    g.addColorStop(0, top); g.addColorStop(0.5, mid); g.addColorStop(1, low)
    x.fillStyle = g
    x.fillRect(0, y0, S, y1 - y0)
    for (let k = 0; k < 9; k++) {
      x.fillStyle = k % 2 ? 'rgba(255,240,214,.18)' : 'rgba(120,68,40,.13)'
      streak(rnd() * S, y0 + 10 + rnd() * (y1 - y0 - 22), 90 + rnd() * 240, 2)
    }
    // un nœud dans le bois
    const kx = 40 + rnd() * (S - 80), ky = (y0 + y1) / 2 + (rnd() - 0.5) * 30
    x.strokeStyle = 'rgba(120,68,40,.3)'; x.lineWidth = 2.5
    x.beginPath(); x.ellipse(kx, ky, 11, 6, 0, 0, TAU); x.stroke()
    x.fillStyle = 'rgba(120,68,40,.22)'
    x.beginPath(); x.ellipse(kx, ky, 4, 2.5, 0, 0, TAU); x.fill()
    // ombre sous le rondin
    x.fillStyle = 'rgba(110,62,38,.32)'
    x.fillRect(0, y1, S, 2)
  })
  return tiled(c, 1 / 1.35, 1 / 1.35)
}

/** Sol : huit larges lames de chêne miel, de deux unités de long, aux joints bien marqués (se répète : voir `worldUV`). */
function floorTexture() {
  const [c, x] = makeCanvas(512, 512)
  const tones = ['#c08a5c', '#c9955f', '#b9814f', '#cf9d68', '#c28b58']
  const rows = 8, h = 512 / rows
  for (let r = 0; r < rows; r++) {
    let px = -rnd() * 220
    while (px < 512) {
      const w = 190 + rnd() * 170
      const tone = tones[(rnd() * tones.length) | 0]
      for (const X of [px, px - 512]) {
        const g = x.createLinearGradient(0, r * h, 0, (r + 1) * h)
        g.addColorStop(0, tone); g.addColorStop(1, 'rgba(120,70,40,.18)')
        x.fillStyle = tone
        x.fillRect(X, r * h, w, h)
        x.fillStyle = g
        x.fillRect(X, r * h, w, h)
        x.fillStyle = 'rgba(70,38,26,.34)'
        x.fillRect(X, r * h, 2.5, h)
        for (let k = 0; k < 4; k++) {
          x.fillStyle = k % 2 ? 'rgba(255,230,205,.13)' : 'rgba(110,60,35,.10)'
          x.fillRect(X + 6 + rnd() * 20, r * h + 6 + rnd() * (h - 12), w * (0.3 + rnd() * 0.6), 1.6)
        }
      }
      px += w
    }
    x.fillStyle = 'rgba(70,38,26,.32)'
    x.fillRect(0, r * h, 512, 2.5)
  }
  return tiled(c)
}

/** Tartan rouge et vert, filets crème et beurre (plaid du fauteuil). Une tuile par demi-unité, avec `worldUV`. */
function tartanTexture() {
  const S = 128
  const [c, x] = makeCanvas(S, S)
  x.fillStyle = '#cf5b6f'
  x.fillRect(0, 0, S, S)
  const band = (at: number, w: number, col: string) => {
    x.fillStyle = col
    x.fillRect(at, 0, w, S)
    x.fillRect(0, at, S, w)
  }
  band(10, 34, 'rgba(46,100,80,.5)')
  band(72, 12, 'rgba(46,100,80,.42)')
  band(56, 4, 'rgba(255,242,220,.75)')
  band(102, 3, 'rgba(246,208,113,.8)')
  band(118, 6, 'rgba(90,30,45,.3)')
  return tiled(c)
}

/** Braise qui s'envole : un point orange à cœur clair. */
function emberTexture() {
  const [c, x] = makeCanvas(32, 32)
  const g = x.createRadialGradient(16, 16, 0, 16, 16, 15)
  g.addColorStop(0, 'rgba(255,240,190,1)'); g.addColorStop(0.35, 'rgba(255,160,70,.9)'); g.addColorStop(1, 'rgba(255,110,40,0)')
  x.fillStyle = g
  x.fillRect(0, 0, 32, 32)
  return new CanvasTexture(c)
}

/** Disque noir : sillons fins, quelques pistes plus sombres, deux éventails de reflet (qui tournent avec lui). */
function vinylTexture() {
  const S = 256, o = S / 2
  const [c, x] = makeCanvas(S, S)
  x.fillStyle = '#1a1620'
  x.fillRect(0, 0, S, S)
  for (let r = 20; r < 126; r += 2.2) {
    x.strokeStyle = Math.round(r / 2.2) % 3 ? 'rgba(255,255,255,.055)' : 'rgba(0,0,0,.4)'
    x.lineWidth = 1
    x.beginPath(); x.arc(o, o, r, 0, TAU); x.stroke()
  }
  x.strokeStyle = 'rgba(0,0,0,.75)'; x.lineWidth = 2.6
  for (const r of [52, 77, 98, 117]) { x.beginPath(); x.arc(o, o, r, 0, TAU); x.stroke() }
  for (const a of [0.45, 0.45 + Math.PI]) {
    x.fillStyle = 'rgba(255,240,230,.17)'
    x.beginPath(); x.moveTo(o, o); x.arc(o, o, 126, a, a + 0.42); x.closePath(); x.fill()
    x.fillStyle = 'rgba(255,240,230,.07)'
    x.beginPath(); x.moveTo(o, o); x.arc(o, o, 126, a + 0.42, a + 0.8); x.closePath(); x.fill()
  }
  return new CanvasTexture(c)
}

/** Étiquette du disque : canneberge, filet doré, une étoile. */
function labelTexture() {
  const S = 128, o = S / 2
  const [c, x] = makeCanvas(S, S)
  x.fillStyle = '#d25c72'
  x.fillRect(0, 0, S, S)
  x.strokeStyle = '#f4c75a'; x.lineWidth = 3
  x.beginPath(); x.arc(o, o, 50, 0, TAU); x.stroke()
  x.lineWidth = 1.5
  x.beginPath(); x.arc(o, o, 41, 0, TAU); x.stroke()
  x.fillStyle = '#fff3dc'
  x.beginPath()
  for (let i = 0; i < 10; i++) {
    const a = -Math.PI / 2 + (i * Math.PI) / 5, d = i % 2 ? 9 : 22
    x.lineTo(o + Math.cos(a) * d, o - 14 + Math.sin(a) * d)
  }
  x.closePath(); x.fill()
  x.fillStyle = '#fff3dc'
  x.font = 'italic 700 13px Georgia, serif'
  x.textAlign = 'center'
  x.fillText('NOËL', o, o + 36)
  x.fillStyle = '#3d2c30'
  x.beginPath(); x.arc(o, o, 4, 0, TAU); x.fill()
  return new CanvasTexture(c)
}

/** Une estampe de la forêt sous la neige : ciel de nuit, sapins blancs, une étoile. */
function snowPrintTexture() {
  const [c, x] = makeCanvas(256, 320)
  x.fillStyle = '#fff6ee'
  x.fillRect(0, 0, 256, 320)
  x.save()
  x.beginPath(); x.roundRect(22, 22, 212, 276, 14); x.clip()
  const g = x.createLinearGradient(0, 22, 0, 298)
  g.addColorStop(0, '#26335f'); g.addColorStop(1, '#6a86c0')
  x.fillStyle = g; x.fillRect(0, 0, 256, 320)
  x.fillStyle = '#fff3c8'
  x.beginPath()
  for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + (i * Math.PI) / 5, d = i % 2 ? 6 : 15; x.lineTo(176 + Math.cos(a) * d, 84 + Math.sin(a) * d) }
  x.closePath(); x.fill()
  for (let i = 0; i < 26; i++) { x.fillStyle = 'rgba(255,255,255,.8)'; x.beginPath(); x.arc(30 + ((i * 53) % 190), 40 + ((i * 37) % 150), 1.3 + (i % 3) * 0.5, 0, TAU); x.fill() }
  x.fillStyle = '#f4f8ff'
  x.beginPath(); x.ellipse(70, 310, 150, 54, 0, 0, TAU); x.fill()
  x.beginPath(); x.ellipse(210, 316, 130, 50, 0, 0, TAU); x.fill()
  for (const [px, base, h, col] of [[88, 262, 110, '#2f6b63'], [150, 270, 150, '#255a54'], [196, 258, 96, '#2f6b63']] as const) {
    x.fillStyle = col
    for (let i = 0; i < 3; i++) {
      const w = h * (0.3 - i * 0.07), y0 = base - h * (0.18 + i * 0.28), y1 = y0 - h * 0.44
      x.beginPath(); x.moveTo(px - w, y0); x.lineTo(px, y1); x.lineTo(px + w, y0); x.closePath(); x.fill()
      x.fillStyle = '#f4f8ff'
      x.beginPath(); x.moveTo(px - w * 0.55, y0 - h * 0.12); x.lineTo(px, y1); x.lineTo(px + w * 0.55, y0 - h * 0.12); x.closePath(); x.fill()
      x.fillStyle = col
    }
  }
  x.restore()
  return new CanvasTexture(c)
}

export const snowPrintTex = snowPrintTexture()
export const vinylTex = vinylTexture()
export const labelTex = labelTexture()
export const wallTex = wallTexture()
export const floorTex = floorTexture()
export const tartanTex = tartanTexture()
export const emberTex = emberTexture()
