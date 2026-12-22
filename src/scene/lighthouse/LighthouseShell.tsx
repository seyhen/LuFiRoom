import { Part, rbox, worldUV } from '../parts'
import { holedWall } from '../walls'
import { L } from './materials'
import { useBaked } from './models'

/** Le hublot rond du mur du fond : centre et rayon (c'est un trou rond, percé dans l'épaisseur du mur). */
export const PORT = { x: 1.35, y: 2.55, r: 0.85 }

/**
 * La pièce du gardien, au sommet de l'îlot : un socle de roche, un plancher de chêne grisé, des murs d'enduit blanc cassé
 * sur un lambris bleu marine, et un grand hublot de laiton dans le mur du fond (la mer est derrière, voir SeaView).
 */
export function LighthouseShell() {
  const islet = useBaked('islet', { roughness: 0.8, clearcoat: 0.08 })
  return (
    <>
      <Part geo={rbox(6.86, 0.55, 6.86, 0.2)} m={L.rock} p={[-0.07, -0.44, -0.07]} />
      <Part geo={rbox(6.54, 0.24, 6.54, 0.08)} m={L.rockDark} p={[-0.07, -0.12, -0.07]} />
      {/* l'aiguille de granit sous la pièce, ses blocs, son varech : Blender (scripts/blender/lighthouse/islet.py) */}
      <Part geo={islet.geo} m={islet.m} />
      <mesh material={L.floor} position={[-0.07, 0.002, -0.07]} rotation-x={-Math.PI / 2} receiveShadow>
        <planeGeometry args={[6.44, 6.44]} />
      </mesh>
      {/* mur du fond, percé du hublot ; mur de gauche plein */}
      <Part geo={holedWall([{ x0: PORT.x - PORT.r, x1: PORT.x + PORT.r, y0: PORT.y - PORT.r, y1: PORT.y + PORT.r, r: PORT.r }])} m={L.plaster} p={[0, 0, -3.26]} />
      <Part geo={worldUV(rbox(0.34, 4.35, 6.54, 0.08), 1)} m={L.plaster} p={[-3.17, 2.125, -0.07]} />
      {/* lambris bleu marine, filet crème et plinthe */}
      <Part geo={worldUV(rbox(6.4, 1.3, 0.06, 0.02), 1)} m={L.wainscot} p={[-0.07, 0.68, -2.97]} castShadow={false} />
      <Part geo={worldUV(rbox(0.06, 1.3, 6.4, 0.02), 1)} m={L.wainscot} p={[-2.97, 0.68, -0.07]} castShadow={false} />
      <Part geo={rbox(6.44, 0.08, 0.1, 0.03)} m={L.cream} p={[-0.07, 1.36, -2.95]} castShadow={false} />
      <Part geo={rbox(0.1, 0.08, 6.44, 0.03)} m={L.cream} p={[-2.95, 1.36, -0.07]} castShadow={false} />
      <Part geo={rbox(6.44, 0.16, 0.09, 0.03)} m={L.navyDark} p={[-0.07, 0.08, -2.95]} castShadow={false} />
      <Part geo={rbox(0.09, 0.16, 6.44, 0.03)} m={L.navyDark} p={[-2.95, 0.08, -0.07]} castShadow={false} />
      {/* le cadre du hublot (anneau de laiton boulonné, charnière) est dans le modèle `backwall` (voir WallDecor) */}
    </>
  )
}
