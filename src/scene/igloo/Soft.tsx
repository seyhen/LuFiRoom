import { Color } from 'three'
import { blob, box, cone, ell, pair } from '../blob'
import { skin } from '../materials'
import { Part, SPH, rbox } from '../parts'
import { I } from './materials'

/**
 * Les formes molles de l'igloo, d'une seule peau (`blob`), calculées une fois : le sac d'expédition, le bonnet, les chaussettes,
 * la moufle et l'écharpe du séchoir. Et la caisse à claire-voie (`SlatCrate`) de la banquette de vivres et du thermos.
 */
export const FABRIC = skin({ roughness: 0.88, clearcoat: 0.04, sheen: 0.4 })
const tmp = new Color()

const CANVAS = 0x6f7a52, CANVAS_DARK = 0x5a6643, DIRT = 0x6b5a40, STRAP = 0x6e4228

// le sac : un corps bombé, le rabat qui le coiffe, la poche de devant, deux poches de côté ; du terreau sur le fond
export const PACK = blob(
  [
    box([0, 0.3, 0], [0.2, 0.28, 0.12], 0.09, { color: CANVAS }),
    ell([0, 0.31, 0], [0.225, 0.3, 0.14], { color: CANVAS, k: 0.08 }),
    box([0, 0.55, 0.02], [0.215, 0.075, 0.15], 0.05, { color: CANVAS_DARK, k: 0.03 }),
    ell([0, 0.56, 0.025], [0.225, 0.09, 0.165], { color: CANVAS_DARK, k: 0.05 }),
    box([0, 0.2, 0.15], [0.14, 0.085, 0.045], 0.04, { color: CANVAS, k: 0.03 }),
    pair(box([0.235, 0.2, 0.02], [0.05, 0.1, 0.1], 0.04, { color: CANVAS, k: 0.03 }), 'x'),
  ],
  {
    h: 0.016, k: 0.05,
    paint: (p, c) => {
      if (p.y < 0.1) c.lerp(tmp.setHex(DIRT), Math.min(0.7, (0.1 - p.y) * 7))
      // la couture entre le rabat et le corps, et le tour de la poche
      if (Math.abs(p.y - 0.485) < 0.011 && p.z > 0.02) c.lerp(tmp.setHex(STRAP), 0.5)
      return c
    },
  },
)

/** Le sac d'expédition (voir `Backpack` de Props.tsx), l'origine au sol sous le sac. */
export function Pack() {
  return <mesh geometry={PACK} material={FABRIC} castShadow receiveShadow />
}

// le bonnet de laine bleu, à plat : calotte à rayure rouge, revers côtelé, pompon
const HAT_BLUE = 0x3f6e8a, HAT_CUFF = 0xe9e2d2, HAT_RED = 0xb83a32
export const BEANIE = blob(
  [
    ell([0, -0.02, 0], [0.1, 0.105, 0.042], { color: HAT_BLUE, k: 0.03 }),
    box([0, -0.1, 0.004], [0.108, 0.034, 0.05], 0.03, { color: HAT_CUFF, k: 0.02 }),
    ell([0, 0.1, 0], 0.045, { color: HAT_CUFF, k: 0.02 }),
  ],
  {
    h: 0.008, k: 0.025,
    paint: (p, c) => {
      if (p.y < -0.064) c.lerp(tmp.setHex(0xc9c0aa), Math.max(0, Math.sin(p.x * 150)) * 0.55) // les côtes du revers
      else if (p.y > -0.056 && p.y < -0.036 && p.y < 0.07) c.lerp(tmp.setHex(HAT_RED), 0.9)
      return c
    },
  },
)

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

/**
 * Une caisse à claire-voie : quatre montants, trois lattes par face avec un jour entre elles (l'intérieur sombre se lit entre
 * elles), un couvercle de planches. `top` est la hauteur totale, le pied au sol.
 */
export function SlatCrate({ w, d, top }: { w: number; d: number; top: number }) {
  const n = Math.max(2, Math.round((top - 0.05) / 0.13)), sh = (top - 0.06 - (n - 1) * 0.014) / n
  const rows = Array.from({ length: n }, (_, i) => 0.012 + sh / 2 + i * (sh + 0.014))
  return (
    <>
      <Part geo={rbox(w - 0.06, top - 0.06, d - 0.06, 0.01)} m={I.crateDark} p={[0, (top - 0.06) / 2 + 0.005, 0]} castShadow={false} />
      {[-1, 1].flatMap((sx) => [-1, 1].map((sz) => (
        <Part key={`${sx}${sz}`} geo={rbox(0.05, top - 0.03, 0.05, 0.012)} m={I.crateDark} p={[sx * (w / 2 - 0.03), (top - 0.03) / 2, sz * (d / 2 - 0.03)]} />
      )))}
      {rows.flatMap((y) => [
        ...[-1, 1].map((s) => <Part key={`f${y}${s}`} geo={rbox(w - 0.1, sh, 0.024, 0.008)} m={I.crate} p={[0, y, s * (d / 2 - 0.026)]} />),
        ...[-1, 1].map((s) => <Part key={`s${y}${s}`} geo={rbox(0.024, sh, d - 0.1, 0.008)} m={I.crate} p={[s * (w / 2 - 0.026), y, 0]} />),
      ])}
      <Part geo={rbox(w + 0.02, 0.03, d + 0.02, 0.012)} m={I.crateDark} p={[0, top - 0.015, 0]} castShadow={false} />
      {/* les planches du couvercle, en long, avec leurs clous de laiton */}
      {[-1, 0, 1].map((k) => (
        <Part key={k} geo={rbox(w / 3 - 0.012, 0.012, d + 0.01, 0.004)} m={I.crate} p={[k * (w / 3), top - 0.004, 0]} castShadow={false} />
      ))}
      {[-1, 1].flatMap((sx) => [-1, 1].map((sz) => <Part key={`n${sx}${sz}`} geo={SPH} m={I.brass} scale={0.008} p={[sx * (w / 2 - 0.03), top + 0.003, sz * (d / 2 - 0.025)]} castShadow={false} />))}
    </>
  )
}
