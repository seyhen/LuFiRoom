import { Color } from 'three'
import { blob, box, cone, ell } from '../blob'
import { skin } from '../materials'

/**
 * Les formes molles de l'igloo, d'une seule peau (`blob`), calculées une fois : les chaussettes, la moufle et l'écharpe qui se balancent
 * sur le séchoir (le sac d'expédition et le bonnet sont dans le modèle Blender `gear`).
 */
export const FABRIC = skin({ roughness: 0.88, clearcoat: 0.04, sheen: 0.4 })
const tmp = new Color()

// une chaussette de laine pendue : jambe, talon et bout d'une autre couleur, revers
const sock = (body: number, accent: number) =>
  blob(
    [
      cone([0, -0.04, 0], [0, -0.2, 0], 0.036, 0.035, { color: body, k: 0.03 }),
      ell([0.03, -0.245, 0], [0.06, 0.04, 0.034], { color: body, k: 0.04 }),
      ell([-0.018, -0.232, 0], [0.03, 0.045, 0.034], { color: accent, k: 0.03 }),
      ell([0.078, -0.25, 0], [0.034, 0.03, 0.03], { color: accent, k: 0.025 }),
      cone([0, -0.012, 0], [0, -0.052, 0], 0.04, 0.04, { color: accent, k: 0.01 }),
    ],
    { h: 0.008, k: 0.03, paint: (p, c) => (p.y > -0.05 && p.y < -0.012 ? c.lerp(tmp.setHex(0x000000), Math.max(0, Math.sin(p.x * 160)) * 0.12) : c) },
  )
export const SOCKS = { red: sock(0xb83a32, 0xe9e2d2), wool: sock(0xe9e2d2, 0xb83a32) }

// la moufle grise du séchoir : paume bombée, pouce
export const MITT = blob(
  [
    ell([0, -0.14, 0], [0.058, 0.09, 0.028], { color: 0x9a6038, k: 0.03 }),
    cone([-0.035, -0.14, 0], [-0.08, -0.1, 0], 0.02, 0.016, { color: 0x9a6038, k: 0.02 }),
    ell([0, -0.06, 0], [0.05, 0.03, 0.03], { color: 0x9a6038, k: 0.02 }),
  ],
  { h: 0.008, k: 0.03 },
)

// l'écharpe rouge, pliée en deux sur la barre : deux pans rayés de crème
export const SCARF = [0, 1].map((k) =>
  blob([box([0, -0.2 + k * 0.03, 0], [0.056, 0.21 - k * 0.04, 0.009], 0.009, { color: 0xb83a32 })], {
    h: 0.007, k: 0.02,
    paint: (p, c) => (Math.abs(((p.y * 22) % 2) + 2) % 2 < 0.36 ? c.lerp(tmp.setHex(0xe9e2d2), 0.9) : c),
  }),
)
