import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { BufferGeometry, Group } from 'three'
import { approach } from '../../math'
import { isActive, useStore } from '../../state/store'
import { reduceMotion, useSquash } from '../anim'
import { Part, type V3 } from '../parts'
import { Static } from '../Static'
import { D } from './materials'
import { WOODY, useBaked } from './baked'
import { crownFronds, mergeFronds } from './palmGeo'

/** Le palmier de la pièce : le pied, la hauteur du tronc et son décalage au sommet (il penche vers la mare et vers nous). */
export const PALM = { at: [2.75, 0, -2.5] as V3, h: 3.3, lean: [-0.15, 0.55] as [number, number] }
const CROWN: V3 = [PALM.lean[0], PALM.h, PALM.lean[1]]
const MATS = [D.frond, D.frond2, D.frond]

/**
 * Le palmier dattier (objet « palmier » : les palmes dans la brise) : un tronc élancé aux écailles d'écorce, évasé au pied, une couronne de
 * quatorze palmes pennées (les dressées au centre, les arquées autour) que le vent balance en trois paquets, des bases de palmes en
 * collerette, des palmes mortes qui pendent, trois régimes de dattes ; au pied, un tertre de sable, des pierres, un rejet, deux palmes
 * tombées. Quand les palmes bruissent, les paquets se balancent plus large et plus vite. `PALM.at` est le pied.
 */
export function DatePalm() {
  const g = useRef<Group>(null!), clusters = useRef<(Group | null)[]>([])
  const st = useRef({ on: 0, ph: 0 })
  const [palmGeo, palmMat] = useBaked('palm', WOODY, 1.1)
  const parts = useMemo<BufferGeometry[]>(() => {
    const list = crownFronds(3, 14, 1)
    return [0, 1, 2].map((c) => mergeFronds(list.filter((_, i) => i % 3 === c).map((f) => f.m)))
  }, [])
  useEffect(() => () => parts.forEach((p) => p.dispose()), [parts])
  useSquash('datepalm', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.on = approach(s.on, reduceMotion ? 0 : isActive(useStore.getState(), 'datepalm') ? 1 : 0, dt * 0.5)
    s.ph += dt * (0.7 + s.on * 0.9)
    const a = reduceMotion ? 0 : 0.012 + s.on * 0.05
    clusters.current.forEach((c, i) => {
      if (!c) return
      c.rotation.set(Math.cos(s.ph * 0.83 + i * 2.1) * a * 0.8, 0, Math.sin(s.ph + i * 1.7) * a)
    })
  })
  return (
    <group ref={g} userData={{ id: 'datepalm' }} position={PALM.at}>
      <Static>
        {/* le modèle Blender `palm` : le tronc écaillé, la collerette, les régimes de dattes, les palmes mortes, le tertre, les pierres, le rejet, les palmes tombées */}
        <Part geo={palmGeo} m={palmMat} />
      </Static>
      {/* la couronne : trois paquets de palmes, chacun pivote sur le cœur (le vent les balance séparément) */}
      <group position={CROWN}>
        {parts.map((p, i) => (
          <group key={i} ref={(c) => { clusters.current[i] = c }}>
            <mesh geometry={p} material={MATS[i]} castShadow receiveShadow />
          </group>
        ))}
      </group>
    </group>
  )
}
