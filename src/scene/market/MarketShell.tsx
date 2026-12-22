import { Part, WIN, backWall, cyl, rbox, worldUV } from '../parts'
import { holedWall } from '../walls'
import { DOOR } from './Izakaya'
import { K } from './materials'
import { useBaked } from './baked'

/**
 * La ruelle : un socle de béton sale, des pavés luisants de pluie, une façade de brique fumée percée d'une grande baie sur le
 * boulevard (cadre d'acier et petit store rayé), un rideau de fer ondulé à gauche, des climatiseurs, des tuyaux, des câbles qui
 * pendent, des affiches décollées.
 */
export function MarketShell() {
  const [geo, m] = useBaked('facade', { roughness: 0.45, clearcoat: 0.4 })
  return (
    <>
      {/* le socle : béton, deux assises, des tuyaux d'évacuation qui sortent du flanc */}
      <Part geo={rbox(6.86, 0.55, 6.86, 0.2)} m={K.plaster} p={[-0.07, -0.37, -0.07]} />
      <Part geo={rbox(6.6, 0.3, 6.6, 0.1)} m={K.iron} p={[-0.07, -0.78, -0.07]} />
      <Part geo={rbox(6.9, 0.05, 6.9, 0.02)} m={K.rust} p={[-0.07, -0.1, -0.07]} castShadow={false} />
      <Part geo={cyl(0.1, 0.1, 0.5, 14)} m={K.steelDark} p={[3.5, -0.5, 1.4]} rotation-z={Math.PI / 2} />
      <Part geo={cyl(0.13, 0.13, 0.06, 14)} m={K.rust} p={[3.28, -0.5, 1.4]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.08, 0.08, 0.4, 14)} m={K.steelDark} p={[-1.2, -0.52, 3.6]} rotation-x={Math.PI / 2} />
      {/* le pavé */}
      <Part geo={worldUV(rbox(6.44, 0.1, 6.44, 0.03), 1.4)} m={K.paving} p={[-0.07, -0.05, -0.07]} castShadow={false} />
      {/* façade du fond (brique, baie) et mur de gauche (rideau de fer) */}
      <Part geo={worldUV(backWall, 2.4)} m={K.tin} p={[0, 0, -3.26]} />
      <Part geo={worldUV(holedWall([{ x0: -DOOR.z1, x1: -DOOR.z0, y0: 0, y1: DOOR.top, r: 0.1 }]), 1.6)} m={K.yakisugi} p={[-3.26, 0, 0]} rotation-y={Math.PI / 2} />
      {/* soubassement de pierre sombre sous la brique, plinthe */}
      <Part geo={worldUV(rbox(6.4, 0.5, 0.07, 0.025), 1)} m={K.iron} p={[-0.07, 0.25, -2.97]} castShadow={false} />
      <Part geo={worldUV(rbox(0.07, 0.5, 6.4, 0.025), 1)} m={K.iron} p={[-2.97, 0.25, -0.07]} castShadow={false} />
      {/* le cadre de la baie, l'appui, l'armature et la bande du store, les climatiseurs, les tuyaux, le compteur, les câbles, les corniches,
          les caissons des néons et le poteau électrique : modèle Blender `facade` ; la vitre et la toile rayée restent peintes */}
      <Part geo={geo} m={m} />
      <mesh material={K.glass} position={[(WIN.x0 + WIN.x1) / 2, (WIN.y0 + WIN.y1) / 2, -3.075]}>
        <planeGeometry args={[WIN.x1 - WIN.x0, WIN.y1 - WIN.y0]} />
      </mesh>
      <group position={[(WIN.x0 + WIN.x1) / 2, WIN.y1 + 0.2, -2.98]} rotation-x={0.5}>
        <Part geo={worldUV(rbox(2.9, 0.04, 0.55, 0.015), 1)} m={K.stripe} p={[0, 0, 0.27]} castShadow={false} />
      </group>
      {/* les affiches de cinéma collées sur la brique, une qui se décolle */}
      {([[1.55, 1.5, 0.04, 0], [2.15, 1.45, -0.05, 1], [2.68, 1.3, 0.03, 2]] as const).map(([x, y, rz, i]) => (
        <group key={i} position={[x, y, -2.95]} rotation-z={rz}>
          <mesh material={K.posters[i]} position={[0, 0, 0.004]}>
            <planeGeometry args={[0.48, 0.72]} />
          </mesh>
        </group>
      ))}
    </>
  )
}
