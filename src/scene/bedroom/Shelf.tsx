import { M } from '../materials'
import { Part, cyl, rbox } from '../parts'
import { preloadGlb } from '../glb'
import { Candles } from '../objects/Candles'
import { Vines } from '../nature/Vines'
import { B } from './materials'
import { WOOD, useBaked } from './baked'

preloadGlb('bedroom', ['shelf'])

const CANDLE = [{ p: [-0.93, 2.34, -2.8] as [number, number, number], h: 0.15, r: 0.065 }]

/** Étagère sur équerres (modelée dans Blender, scripts/blender/bedroom/shelf.py) : livres, cadre photo, bougie, pot d'où retombe une plante. Trois cadres au mur au-dessus. */
export function Shelf() {
  const shelf = useBaked('shelf', WOOD)
  return (
    <>
      {/* la planche, ses équerres, les six livres avec leurs filets, le serre-livres et les trois cadres du mur viennent de Blender */}
      <Part geo={shelf.geo} m={shelf.m} />
      {/* petit cadre photo debout */}
      <group position={[-1.13, 2.34, -2.86]} rotation-y={0.2}>
        <Part geo={rbox(0.22, 0.28, 0.03, 0.015)} m={M.plum} p={[0, 0.15, 0]} rotation-x={-0.1} />
        <mesh position={[0, 0.151, 0.0175]} rotation-x={-0.1} material={B.moonPrint}>
          <planeGeometry args={[0.175, 0.225]} />
        </mesh>
        {/* la béquille du cadre, derrière */}
        <Part geo={rbox(0.03, 0.2, 0.012, 0.005)} m={M.plum} p={[0, 0.1, -0.05]} rotation-x={0.35} castShadow={false} />
      </group>
      {/* le pothos : le pot au bord de la planche (le bord avant est à z = -2,66), les tiges pendent dans le vide, devant */}
      <Part geo={cyl(0.09, 0.075, 0.15, 18)} m={M.terracotta} p={[-0.75, 2.415, -2.73]} />
      <Vines p={[-0.75, 2.48, -2.73]} strands={[[-0.07, 0.12, 0.75], [0.0, 0.13, 0.5], [0.07, 0.12, 0.9]]} m={M.leaf} m2={B.leafDeep} size={0.085} crown={7} seed={4} />
      <Candles items={CANDLE} />
      {/* au mur : trois images peintes, juste devant les cadres du modèle */}
      <mesh position={[-1.3, 3.42, -2.935]} material={B.sunset} receiveShadow>
        <planeGeometry args={[0.78, 0.98]} />
      </mesh>
      <mesh position={[-2.4, 3.3, -2.945]} material={B.moonPrint} receiveShadow>
        <planeGeometry args={[0.4, 0.52]} />
      </mesh>
      <mesh position={[-2.62, 2.5, -2.945]} material={B.leafPrint} receiveShadow>
        <planeGeometry args={[0.35, 0.45]} />
      </mesh>
    </>
  )
}
