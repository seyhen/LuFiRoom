import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, SphereGeometry, type Group } from 'three'
import { smooth, seeded } from '../../math'
import { mood, reduceMotion } from '../anim'
import { far } from '../materials'
import { skyFade } from '../outdoor'
import { Batch, type Item, type V3 } from '../parts'
import { C } from './isle'
import { S } from './skyLayout'

// Des cumulus d'été qui dérivent lentement derrière l'île : un ventre plat et rosé, des dômes crème de tailles très différentes qui se
// chevauchent (la silhouette vient des gros volumes, pas de la mousse), trois ou quatre gros bourrelets enfoncés dans chaque dôme.
// Ils passent de gauche à droite à l'écran, très lentement, et reviennent par l'autre côté hors du cadre. Immobiles avec `prefers-reduced-motion`.

const BALL = new SphereGeometry(1, 20, 13)
const TOP = 0xfff6ee, SIDE = 0xffeadf, UNDER = 0xf1cfcf

/** Un cumulus de largeur 1 (x vers la droite de l'écran, y en haut) : un ventre, des dômes, des bourrelets. */
function cumulus(seed: number): Item[] {
  const r = seeded(seed), out: Item[] = []
  out.push({ p: [0, -0.1, 0], s: [1.05, 0.2, 0.55], c: UNDER })
  const domes: [number, number, number][] = [[-0.55, 0.06, 0.34], [-0.22, 0.2, 0.45], [0.18, 0.26, 0.5], [0.55, 0.1, 0.36], [0.02, 0.48, 0.3]]
  for (const [x, y, rad] of domes) {
    const k = 0.9 + r() * 0.2
    out.push({ p: [x, y, 0], s: [rad * k, rad * 0.8 * k, rad * 0.8], c: y > 0.4 ? TOP : SIDE })
    for (let i = 0; i < 3; i++) {
      const a = 0.3 + (i / 2) * 2.5 + r() * 0.4, br = rad * (0.5 + r() * 0.12)
      out.push({ p: [x + Math.cos(a) * rad * 0.62, y + Math.sin(a) * rad * 0.5, (r() - 0.4) * 0.12], s: [br, br * 0.85, br * 0.9], c: TOP })
    }
  }
  return out
}

const SPAN = 56
/** [hauteur à l'écran, profondeur (négatif : derrière), échelle, vitesse, départ] */
const CLOUDS: [number, number, number, number, number][] = [
  [8.3, -9, 3.6, 0.1, -9], [6.6, -8, 2.5, 0.075, 6], [9.6, -10, 2.8, 0.06, 15], [5.6, -9, 2.0, 0.085, -20], [7.4, -10, 3.1, 0.05, 25],
]

/** Les nuages de la plage : un matériau mat dont la teinte suit le jour, la nuit et le temps (réglée à chaque image). */
export function Cumulus() {
  const items = useMemo(() => CLOUDS.map((_, i) => cumulus(i * 7 + 3)), [])
  const mat = useMemo(() => skyFade(far(0xffffff, { roughness: 0.95, emissive: 0xffe9dd, emissiveIntensity: 0.2 }), { c: [C.x, C.z], r0: 13, r1: 26 }), [])
  useEffect(() => () => mat.dispose(), [mat])
  const g = useRef<(Group | null)[]>([]), x = useRef(CLOUDS.map((c) => c[4]))
  const tint = useRef({ day: new Color(0xfff2e8), night: new Color(0x8f94d0), grey: new Color(0xb7b4c4), c: new Color(), e: new Color(), eDay: new Color(0xffe3d4), eNight: new Color(0x5d63ad) })
  useFrame((_, dt) => {
    const T = tint.current, n = smooth(mood.night), bad = Math.min(1, mood.rain * 0.8 + mood.storm * 0.4 + mood.snow * 0.4)
    T.c.copy(T.day).lerp(T.night, n).lerp(T.grey, bad * 0.7)
    mat.color.copy(T.c)
    mat.emissive.copy(T.eDay).lerp(T.eNight, n)
    mat.emissiveIntensity = 0.2 * (1 - bad * 0.5)
    CLOUDS.forEach(([sy, dz, , sp], i) => {
      if (!reduceMotion) x.current[i] += Math.min(dt, 0.05) * sp
      const sx = ((((x.current[i] + SPAN / 2) % SPAN) + SPAN) % SPAN) - SPAN / 2
      g.current[i]?.position.set(...S(sx, sy, dz))
    })
  })
  return (
    <>
      {CLOUDS.map(([sy, dz, s, , x0], i) => (
        <group key={i} ref={(o) => void (g.current[i] = o)} position={S(x0, sy, dz) as V3} rotation-y={Math.PI / 4} scale={s}>
          <Batch geo={BALL} m={mat} items={items[i]} />
        </group>
      ))}
    </>
  )
}
