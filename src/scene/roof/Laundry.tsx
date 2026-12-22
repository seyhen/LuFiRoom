import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { CatmullRomCurve3, TubeGeometry, Vector3, type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { Part, noRay } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { R } from './materials'
import { useToy } from './models'

// Le fil : de z = -1,925 à 1,925 dans le repère de l'objet (les mêmes nombres que scripts/blender/roof/laundry.py).
const AT: [number, number, number] = [2.85, 0, 0.175], H = 1.925, TOP = 2.0, SAG = 0.12
const lineY = (z: number) => TOP - SAG * Math.sin((Math.PI * (z + H)) / (2 * H))
const rope = new TubeGeometry(new CatmullRomCurve3(Array.from({ length: 21 }, (_, i) => { const z = -H + (2 * H * i) / 20; return new Vector3(0, lineY(z), z) })), 40, 0.012, 5, false)
/** Où s'arrête chaque pièce de linge le long du fil (drap, tee-shirt, serviette, jean, chaussettes) : chacune a sa phase, son ampleur, sa hauteur. */
const ITEMS: [number, number, number, number][] = [[-0.8, 0, 1, 0.98], [0.05, 1.7, 0.85, 0.6], [0.8, 3.1, 0.9, 0.74], [1.26, 4.4, 0.5, 0.74], [1.385, 5.6, 0.45, 0.28], [1.5, 6.9, 0.45, 0.28], [1.615, 8.3, 0.45, 0.28], [9, 9.6, 0.45, 0.28]]

/** Le linge (un seul modèle, `wash`) : chaque pièce ondule depuis le fil, plus fort en bas, et claque au vent quand il souffle. */
function Wash({ wind }: { wind: { current: number } }) {
  const src = useToy('wash')
  const { geo, rest, info } = useMemo(() => {
    const geo = src.clone(), p = geo.attributes.position, n = geo.attributes.normal
    const info = new Float32Array(p.count * 5)
    for (let i = 0; i < p.count; i++) {
      const z = p.getZ(i), [, ph, amp, h] = ITEMS.find(([z1]) => z < z1)!
      info.set([Math.min(1.1, Math.max(0, (lineY(z) - 0.03 - p.getY(i)) / h)), z * 3.4 + ph, amp, h, n.getX(i) < 0 ? -1 : 1], i * 5)
    }
    return { geo, info, rest: { p: Float32Array.from(p.array), n: Float32Array.from(n.array) } }
  }, [src])
  // La phase s'additionne image après image : multiplier le temps par une fréquence qui change ferait sauter le tissu.
  const phase = useRef(0), t = useRef(0)
  useFrame((_, delta) => {
    if (reduceMotion) return
    const dt = Math.min(delta, 0.05), k = wind.current, p = geo.attributes.position, n = geo.attributes.normal
    phase.current += dt * (1.5 + k * 3)
    t.current += dt * 4
    const A = 0.03 + k * 0.27
    for (let i = 0; i < p.count; i++) {
      const v = info[i * 5], a = info[i * 5 + 2], h = info[i * 5 + 3], w = phase.current + info[i * 5 + 1] - v * 1.4, s = Math.sin(w), c = Math.cos(w)
      p.setX(i, rest.p[i * 3] + a * (v * A * s + v * v * k * 0.13))
      p.setY(i, rest.p[i * 3 + 1] + a * v * k * 0.06 * (0.6 + Math.sin(t.current + info[i * 5 + 1] * 1.5)))
      // la normale suit la pente de l'onde (dérivée de x le long du fil et vers le bas) ; les pinces et les chants gardent la leur
      const nx = rest.n[i * 3], dz = a * v * A * c * 3.4, dv = (a * (A * s - v * A * c * 1.4 + 2 * v * k * 0.13)) / h
      const side = Math.abs(nx) > 0.6 ? info[i * 5 + 4] : 0
      if (side) { const l = 1 / Math.hypot(1, dz, dv); n.setXYZ(i, side * l, side * dv * l, -side * dz * l) }
    }
    p.needsUpdate = n.needsUpdate = true
  })
  return <mesh geometry={geo} material={R.toy} castShadow receiveShadow raycast={noRay} />
}

/** La corde à linge entre deux poteaux en T, sa corbeille d'osier (modèle `linerack`) et le linge du jour. Touchée, elle fait souffler le vent. */
export function Laundry() {
  const g = useRef<Group>(null!), wind = useRef(0), rack = useToy('linerack')
  useSquash('laundry', g)
  useFrame((_, delta) => {
    wind.current = approach(wind.current, isActive(useStore.getState(), 'laundry') ? 1 : 0, Math.min(delta, 0.05) * 0.7)
  })
  return (
    // Le rebond du clic agrandit le groupe autour de son origine : au pied du fil, pas à l'origine du monde (le linge glissait de 0,3).
    <group ref={g} userData={{ id: 'laundry' }} position={AT}>
      <Part geo={rack} m={R.toy} />
      <mesh geometry={rope} material={R.rope} raycast={noRay} />
      <Wash wind={wind} />
    </group>
  )
}
