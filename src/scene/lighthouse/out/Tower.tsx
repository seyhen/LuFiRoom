import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BufferAttribute, CylinderGeometry, NoColorSpace, type Group } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { LIVE, Static } from '../../Static'
import { Part, cyl, noRay, rbox } from '../../parts'
import { useGlbSkin } from '../../glb'
import { S, bakedOut } from './materials'
import { SEA } from './Sea'
import { isletGeo } from './Stacks'

let islet: ReturnType<typeof isletGeo> | undefined

/** Le phare, sur son îlot derrière à droite : le pied de la tour, sa hauteur. */
export const TOWER = { x: 6.6, z: -5.4, y: SEA + 0.55, h: 6.0 }

/**
 * Le phare sur son îlot : la tour blanche à deux bandes rouges qui s'affine vers le haut, sa porte et ses fenêtres (allumées la
 * nuit), la galerie et son garde-corps, la lanterne de verre, la coupole rouge et sa girouette (modèle Blender, `tower`). La nuit (et par gros temps), deux
 * faisceaux tournent lentement autour de la lanterne.
 */
export function Lighthouse() {
  const beams = useRef<Group>(null!)
  const tower = useGlbSkin('lighthouse', 'tower')
  const towerM = useMemo(() => {
    // pas de gestion des couleurs : le cuit est en hex bruts (voir models.ts)
    if (tower.map && tower.map.colorSpace !== NoColorSpace) { tower.map.colorSpace = NoColorSpace; tower.map.needsUpdate = true }
    return bakedOut(tower.map, tower.normalMap)
  }, [tower.map, tower.normalMap])
  useEffect(() => () => towerM.dispose(), [towerM])
  const { x, z, y, h } = TOWER
  // trois cônes emboîtés (large et pâle, moyen, étroit et vif) : le faisceau a un cœur et des bords qui s'estompent, au lieu d'un cône plein
  // à bord net ; le dégradé de `S.beam` l'éteint au large. Le bout étroit est à la lanterne, le large au loin.
  const beamGeos = useMemo(() => [[1.45, 0.2, 7], [0.95, 0.15, 6.4], [0.5, 0.1, 5.8]].map(([r1, r0, len]) => {
    const g = new CylinderGeometry(r1, r0, len, 20, 10, true)
    // le bord du cône au large est à zéro exactement (couleur noire, additif : rien ne s'ajoute) : sans cela, une fine ligne d'ellipse
    // restait visible au bout large, vue de côté de nuit
    const pos = g.attributes.position, col = new Float32Array(pos.count * 3)
    for (let i = 0; i < pos.count; i++) {
      const t = pos.getY(i) / len + 0.5 // 0 à la lanterne, 1 au large
      const f = Math.max(0, Math.min(1, (1 - t) / 0.3)), k = f * f * (3 - 2 * f)
      col.set([k, k, k], i * 3)
    }
    g.setAttribute('color', new BufferAttribute(col, 3))
    g.translate(0, len / 2 + 0.3, 0)
    g.rotateZ(-Math.PI / 2)
    return g
  }), [])
  useFrame((_, dt) => {
    const k = Math.min(1, smooth(mood.night) + mood.storm * 0.6 + mood.rain * 0.3)
    S.beam.opacity = k * 0.22
    S.glow.opacity = k * 0.95
    S.lamp.emissiveIntensity = 0.2 + k * 1.8
    S.window.emissiveIntensity = smooth(mood.night) * 1.2
    if (!reduceMotion) beams.current.rotation.y += Math.min(dt, 0.05) * 0.55
  })
  const top = y + h
  return (
    <group>
      <Static>
        {/* l'îlot : un seul volume de granit, un tertre d'herbe sous la tour (une forme calculée une fois) */}
        <Part geo={(islet ??= isletGeo(0.1))} m={S.islet} p={[x, SEA, z]} rotation-y={0.4} castShadow={false} />
        {/* la tour, ses bandes, la porte, les chambranles, la galerie et la lanterne (la vitre) : Blender, scripts/blender/lighthouse/tower.py */}
        <Part geo={tower.geo} m={towerM} p={[x, y, z]} />
        {/* les vitres des deux fenêtres, dans leurs chambranles : elles s'allument la nuit */}
        <group position={[x, y, z]} rotation-y={Math.PI / 4}>
          {[2.1, 3.9].map((wy) => (
            <Part key={wy} geo={rbox(0.22, 0.36, 0.06, 0.03)} m={S.window} p={[0, wy, 0.97 - (wy / h) * 0.33]} castShadow={false} />
          ))}
        </group>
        {/* la vitre de la lanterne : elle luit à la nuit (S.lamp) */}
        <Part geo={cyl(0.52, 0.52, 0.7, 24)} m={S.lamp} p={[x, top + 0.83, z]} />
      </Static>
      <sprite position={[x, top + 0.85, z]} scale={2.6} material={S.glow} raycast={noRay} renderOrder={4} />
      <group ref={beams} position={[x, top + 0.85, z]} userData={LIVE}>
        {beamGeos.map((g, i) => (
          <group key={i}>
            <mesh geometry={g} material={S.beam} renderOrder={5} raycast={noRay} />
            <mesh geometry={g} material={S.beam} rotation-y={Math.PI} renderOrder={5} raycast={noRay} />
          </group>
        ))}
      </group>
    </group>
  )
}
