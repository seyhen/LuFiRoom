import { MeshBasicMaterial } from 'three'
import type { BufferGeometry } from 'three'
import { SPH_LO, cyl, noRay, rbox, type V3 } from '../parts'

/** Invisible à l'écran, présent dans la carte d'ombre. */
const GHOST = new MeshBasicMaterial({ colorWrite: false, depthWrite: false })

// Les ombres des deux grands ensembles (leftset, floorset) : quelques volumes simples, un peu plus petits que les objets, à la place de leurs
// 60 000 triangles qui seraient dessinés une seconde fois. [géométrie, place, échelle, tour (x, y, z)]
const CASTERS: [BufferGeometry, V3, V3, V3?][] = [
  [rbox(0.66, 0.46, 0.46, 0.03, 1), [-2.45, 0.24, 1.55], [1, 1, 1]],
  [SPH_LO, [-2.72, 0.95, 2.55], [0.03, 0.88, 0.24], [0, 0, -0.18]],
  [rbox(0.24, 0.035, 1.5, 0.01, 1), [-2.83, 1.95, -0.3], [1, 1, 1]],
  [cyl(0.23, 0.23, 0.06, 16), [-1.25, 0.52, -2.55], [1, 1, 1]],
  [cyl(0.03, 0.035, 0.5, 6), [-1.25, 0.25, -2.36], [1, 1, 1]],
  [cyl(0.03, 0.035, 0.5, 6), [-1.42, 0.25, -2.65], [1, 1, 1]],
  [cyl(0.03, 0.035, 0.5, 6), [-1.08, 0.25, -2.65], [1, 1, 1]],
  [cyl(0.24, 0.19, 0.36, 16), [2.45, 0.19, -2.3], [1, 1, 0.7], [0, 0.75, 0]],
  [cyl(0.13, 0.15, 0.38, 14), [-1.35, 0.2, 2.6], [1, 1, 1]],
  [cyl(0.27, 0.22, 0.24, 16), [0.25, 0.13, 2.85], [1, 1, 1]],
  [SPH_LO, [1.0, 0.21, 2.65], [0.2, 0.2, 0.2]],
]

export function ShadowCasters() {
  return (
    <>
      {CASTERS.map(([geo, p, s, r], i) => (
        <mesh key={i} geometry={geo} material={GHOST} position={p} scale={s} rotation={r ?? [0, 0, 0]} castShadow raycast={noRay} />
      ))}
    </>
  )
}
