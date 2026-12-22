import { preloadGlb } from '../glb'
import { Part } from '../parts'
import { useVerts } from './baked'
import { B } from './materials'

// Un attrape-rêves au mur de gauche, sous les polaroïds (modèle Blender, scripts/blender/bedroom/wallbits.py) : un cerceau enrubanné, une toile
// en fleur, un croissant de lune au centre, un nœud lilas, cinq plumes et leurs perles. Rien ne bouge : c'est un décor.
// Repère : le centre du cerceau, plaqué contre le mur (qui est en x = -2,995) ; le cerceau regarde vers +x.
preloadGlb('bedroom', ['dreamcatcher'])

/** L'attrape-rêves (cerceau, toile, lune, plumes). */
export function Dreamcatcher() {
  return <Part geo={useVerts('dreamcatcher')} m={B.plush} p={[-2.955, 2.04, 1.75]} rotation-y={Math.PI / 2} castShadow={false} />
}
