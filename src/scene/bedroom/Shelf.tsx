import { PlaneGeometry } from 'three'
import { Part } from '../parts'
import { preloadGlb } from '../glb'
import { Candles } from '../objects/Candles'
import { B } from './materials'
import { WOOD, useBaked, useVerts } from './baked'

preloadGlb('bedroom', ['shelf', 'pothos'])

// la photo du cadre debout, penchée comme lui
const PHOTO = new PlaneGeometry(0.175, 0.225).translate(0, 0.16, 0.0195).rotateX(-0.1)
const CANDLE = [{ p: [-0.93, 2.34, -2.8] as [number, number, number], h: 0.15, r: 0.065 }]

/** Étagère sur équerres (modelée dans Blender, scripts/blender/bedroom/shelf.py) : livres, cadre photo, bougie, pot d'où retombe une plante. Trois cadres au mur au-dessus. */
export function Shelf() {
  const shelf = useBaked('shelf', WOOD), pothos = useVerts('pothos')
  return (
    <>
      {/* la planche, ses équerres, les six livres avec leurs filets, le serre-livres et les trois cadres du mur viennent de Blender */}
      <Part geo={shelf.geo} m={shelf.m} />
      {/* le pothos dans sa tasse et le cadre photo debout (scripts/blender/bedroom/wallbits.py) ; la photo est un plan */}
      <Part geo={pothos} m={B.plush} castShadow={false} />
      <mesh position={[-1.13, 2.34, -2.86]} rotation-y={0.2} geometry={PHOTO} material={B.moonPrint} />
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
