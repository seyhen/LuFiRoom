import { MeshBasicMaterial } from 'three'
import { Part, rbox, worldUV } from '../parts'
import { useBaked, METAL } from './baked'
import { holedWall } from '../walls'
import { S } from './materials'

/** La lumière des petits hublots de service de la coque. */
const portGlow = new MeshBasicMaterial({ color: 0x7fe6d8 })

/** Le hublot rond du mur du fond : centre et rayon (un trou rond percé dans l'épaisseur du mur). */
export const PORT = { x: 0.45, y: 2.45, r: 0.95 }

/**
 * La coque : un plancher de tôle larmée, des murs de cuivre vert-de-gris rivetés sur un lambris d'acajou, des membrures
 * baguées de laiton, deux tuyaux de cuivre sous le plafond, et un grand hublot boulonné dans le mur du fond (l'abysse est
 * derrière, voir DeepView). Dessous, les ballasts, la quille et une rangée de petits hublots allumés.
 */
export function SubShell() {
  const hull = useBaked('hull', METAL)
  return (
    <>
      {/* le socle : la coque, ses ballasts, sa quille, sa rambarde (scripts/blender/submarine/hull.py) ; ici restent les vitres allumées
          des petits hublots de service, face avant (+z) et face de droite (+x) */}
      <Part geo={hull.geo} m={hull.m} />
      {[-2.4, -1.2, 0, 1.2, 2.4].map((t) => (
        <group key={t}>
          <mesh position={[t, -0.45, 3.372]} material={portGlow}>
            <circleGeometry args={[0.13, 20]} />
          </mesh>
          <mesh position={[3.372, -0.45, t]} rotation-y={Math.PI / 2} material={portGlow}>
            <circleGeometry args={[0.13, 20]} />
          </mesh>
        </group>
      ))}
      {/* le plancher */}
      <Part geo={worldUV(rbox(6.44, 0.1, 6.44, 0.03), 1.5)} m={S.deck} p={[-0.07, -0.05, -0.07]} />
      {/* mur du fond, percé du hublot ; mur de gauche plein, en tôles */}
      <Part geo={worldUV(holedWall([{ x0: PORT.x - PORT.r, x1: PORT.x + PORT.r, y0: PORT.y - PORT.r, y1: PORT.y + PORT.r, r: PORT.r }]), 2)} m={S.plates} p={[0, 0, -3.26]} />
      <Part geo={worldUV(rbox(0.34, 4.35, 6.54, 0.08), 2)} m={S.plates} p={[-3.17, 2.125, -0.07]} />
      {/* l'habillage des murs (lambris, membrures, corniche, tuyaux, cadre du hublot…) est le modèle `trim` (voir Decor) */}
    </>
  )
}
