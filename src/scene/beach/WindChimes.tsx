import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { Part } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { V, useBeachGeo } from './models'

// Cinq tubes et une coquille au bout de chaque fil : [x, longueur du tube] ; le modèle fait 0,73 du fil à la coquille.
const TUBES = [[-0.18, 0.42], [-0.09, 0.52], [0, 0.6], [0.09, 0.5], [0.18, 0.4]] as const

/** Carillon de bois flotté et de tubes, pendu au linteau de la grande porte : il se balance dans la brise et tinte (modèles : chimes_top.py, _chime.py). */
export function WindChimes() {
  const g = useRef<Group>(null!), tubes = useRef<Group[]>([]), gust = useRef(0)
  const top = useBeachGeo('chimes_top'), a = useBeachGeo('chime_a'), b = useBeachGeo('chime_b')
  useSquash('chimes', g)
  useFrame(({ clock }, delta) => {
    gust.current = approach(gust.current, isActive(useStore.getState(), 'chimes') ? 1 : 0.15, Math.min(delta, 0.05) * 1.5)
    if (reduceMotion) return
    const t = clock.elapsedTime, k = gust.current
    // Les tubes se balancent ensemble (même phase) et chacun s'écarte à peine du mouvement commun : écart entre voisins
    // < 0,05 rad, moins que le jeu entre deux tubes, ils se frôlent sans se traverser.
    const common = Math.sin(t * 2.1) * 0.14 * k
    tubes.current.forEach((tube, i) => {
      tube.rotation.z = common + Math.sin(t * 3.3 + i * 1.9) * 0.022 * k
      tube.rotation.x = Math.sin(t * 1.7 + i * 2) * 0.12 * k
    })
    g.current.rotation.z = Math.sin(t * 0.8) * 0.04 * k
  })
  return (
    <group position={[1.85, 3.52, -2.95]}>
      <group ref={g} userData={{ id: 'chimes' }} position={[0, -0.18, 0]}>
        <Part geo={top} m={V.deco} castShadow={false} />
        {TUBES.map(([x, len], i) => (
          <group key={x} ref={(el) => void (el && (tubes.current[i] = el))} position={[x, -0.02, 0]}>
            <Part geo={i % 2 ? b : a} m={V.deco} castShadow={false} scale={(len + 0.18) / 0.73} />
          </group>
        ))}
      </group>
    </group>
  )
}
