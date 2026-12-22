import { useMemo } from 'react'
import { PlaneGeometry } from 'three'
import { Steam } from '../objects/Steam'
import { Part, cyl, noRay, rbox } from '../parts'
import { useBaked } from './baked'
import { Static } from '../Static'
import { A } from './materials'
import { IN } from './layout'

/** Le rideau de l'office : une étoffe qui pend d'un rail, des plis réguliers (l'étoffe avance et recule de 6 cm), plus larges en bas. */
function curtain(w: number, h: number, seed: number) {
  const g = new PlaneGeometry(w, h, 40, 6), p = g.attributes.position, uv = g.attributes.uv
  for (let i = 0; i < p.count; i++) {
    const u = p.getX(i) / w + 0.5, v = p.getY(i) / h + 0.5
    p.setZ(i, Math.sin(u * Math.PI * 2 * 5 + seed) * 0.055 * (0.45 + 0.55 * (1 - v)) + Math.sin(u * 23 + seed) * 0.008)
    uv.setXY(i, u * 3, v)
  }
  g.computeVertexNormals()
  return g
}

/** Un plan peint de la cloison : le côté des toilettes, l'office, l'affiche de la route. Tout est en coordonnées de la cloison (x = -3 + 0,x). */
function Poster() {
  return (
    <group position={[IN + 0.012, 1.95, -1.6]} rotation-y={Math.PI / 2}>
      <Part geo={rbox(0.7, 0.92, 0.03, 0.02)} m={A.frame} castShadow={false} />
      <mesh material={A.poster} position={[0, 0, 0.017]}>
        <planeGeometry args={[0.6, 0.8]} />
      </mesh>
    </group>
  )
}

/**
 * Le poste de l'office et le chariot de service : un seul modèle Blender en coordonnées du monde (scripts/blender/airplane/galley.py :
 * le meuble à deux baies de chariot, le plan d'acier, la cafetière, les gobelets, le panier, le thermos, les plateaux ; le chariot garé
 * dans l'allée, ses verseuses, son panier et sa boîte de thés). La vapeur de la cafetière et des verseuses reste ici.
 */
function Galley() {
  const [geo, m] = useBaked('galley', { roughness: 0.42, clearcoat: 0.45 })
  return (
    <>
      <Static>
        <Part geo={geo} m={m} />
        {/* le nom de la compagnie sur la porte du chariot, sous la poignée */}
        <mesh material={A.trolleyName} position={[TROLLEY[0], 0.44, TROLLEY[2] + 0.236]}>
          <planeGeometry args={[0.72, 0.18]} />
        </mesh>
      </Static>
      <Steam at={[IN + 0.36, 1.5, -1.62 - 0.85]} every={1.4} />
      <Steam at={[TROLLEY[0] - 0.36, 1.4, TROLLEY[2] - 0.04]} every={1.6} />
    </>
  )
}

/** Le sol sous le centre du chariot (galley.py le pose là). */
const TROLLEY = [-1.3, 0, 0.55] as const

/**
 * La cloison arrière, côté gauche : le poste de l'office (en bas, derrière les sièges) et le chariot, l'affiche de la route, le rideau de l'office
 * qui ferme le bout du couloir (un rail, des anneaux, une lueur chaude dans l'entrebâillement), la porte des toilettes avec son voyant.
 */
export function Bulkhead() {
  const c1 = useMemo(() => curtain(0.78, 2.7, 0.5), []), c2 = useMemo(() => curtain(0.5, 2.7, 2.2), [])
  return (
    <>
      <Galley />
      <Poster />
      <Static>
        {/* le rideau : deux pans, un rail, des anneaux ; la lueur de l'office entre les deux */}
        <group position={[IN + 0.12, 1.43, 0.55]} rotation-y={Math.PI / 2}>
          <mesh geometry={c1} material={A.curtain} position={[-0.32, 0, 0]} castShadow receiveShadow />
          <mesh geometry={c2} material={A.curtain} position={[0.42, 0, 0]} castShadow receiveShadow />
        </group>
        <mesh position={[IN + 0.02, 1.43, 0.55 - 0.02]} rotation-y={Math.PI / 2} raycast={noRay}>
          <planeGeometry args={[0.16, 2.7]} />
          <meshBasicMaterial color={0xffe6b8} />
        </mesh>
        <Part geo={cyl(0.014, 0.014, 1.5, 8)} m={A.aluminium} p={[IN + 0.12, 2.82, 0.55]} rotation-x={Math.PI / 2} castShadow={false} />
        {[-0.65, -0.45, -0.25, -0.05, 0.1, 0.3, 0.5, 0.65].map((dz) => <Part key={dz} m={A.aluminium} p={[IN + 0.12, 2.8, 0.55 + dz]} rotation-y={Math.PI / 2} castShadow={false}><torusGeometry args={[0.03, 0.006, 5, 12]} /></Part>)}
        <Part geo={rbox(0.05, 0.05, 1.6, 0.015)} m={A.aluminium} p={[IN + 0.1, 2.88, 0.55]} castShadow={false} />
        {/* la porte des toilettes : un vantail ivoire, son pictogramme, la poignée creuse, le voyant « libre » au-dessus */}
        <Part geo={rbox(0.06, 2.3, 1.0, 0.03)} m={A.binPlain} p={[IN + 0.03, 1.2, 2.2]} />
        <mesh material={A.lavDoor} position={[IN + 0.065, 1.52, 2.2]} rotation-y={Math.PI / 2}>
          <planeGeometry args={[0.92, 1.38]} />
        </mesh>
        <mesh material={A.vacant} position={[IN + 0.065, 2.52, 2.2]} rotation-y={Math.PI / 2}>
          <planeGeometry args={[0.22, 0.22]} />
        </mesh>
        <Part geo={rbox(0.03, 0.06, 0.3, 0.012)} m={A.aluminium} p={[IN + 0.09, 1.0, 1.9]} castShadow={false} />
      </Static>
    </>
  )
}
