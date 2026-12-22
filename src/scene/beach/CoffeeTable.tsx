import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { PointLight } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { Part, cyl, rbox } from '../parts'
import { Candle } from '../objects/Candle'
import { B } from './materials'
import { Vessel, innerR } from '../igloo/Vessel'
import { V, WICKER, WOODY, useBeachGeo, useBeachModel } from './models'

// La table basse (plateau de bois flotté, pieds tournés, entretoise de corde), le coin de repos (pouf de maille, coussins de sol) et tout ce
// qui est posé sur la table (bol de coquillages, livre, lunettes, citron, dessous de verre) viennent de Blender (coffeetable.py, lounge.py,
// tabletop.py) ; les verres et la bougie, transparents ou animés, restent ici.

/** Une citronnade dans un grand verre, sa paille et sa rondelle. */
function Lemonade({ p }: { p: [number, number, number] }) {
  const [x, y, z] = p
  return (
    <>
      {/* le verre est ouvert : la citronnade s'arrête sous le bord, deux glaçons flottent dessus */}
      <Vessel p={[x, y, z]} rt={0.05} rb={0.045} h={0.17} m={B.glass} inner={B.glassIn} t={0.004} />
      <Part geo={cyl(innerR(0.05, 0.045, 0.17, 0.13, 0.004), innerR(0.05, 0.045, 0.17, 0, 0.004), 0.125, 16)} m={B.lemonade} p={[x, y + 0.0675, z]} castShadow={false} />
      {[[-0.015, 0.01], [0.018, -0.012]].map(([dx, dz], i) => (
        <Part key={i} geo={rbox(0.025, 0.02, 0.025, 0.006)} m={B.glass} p={[x + dx, y + 0.13, z + dz]} rotation-y={i} castShadow={false} />
      ))}
      <Part geo={cyl(0.006, 0.006, 0.22, 6)} m={B.coral} p={[x + 0.015, y + 0.17, z]} rotation-z={-0.25} castShadow={false} />
      <Part geo={cyl(0.03, 0.03, 0.008, 14)} m={B.butter} p={[x - 0.05, y + 0.165, z]} rotation-z={1.2} castShadow={false} />
    </>
  )
}

/** Tapis de jute rond, table basse en bois flotté : un bol de coquillages, deux citronnades, un livre, une bougie. */
export function CoffeeTable() {
  const [tableGeo, tableMat] = useBeachModel('coffeetable', WOODY)
  const [loungeGeo, loungeMat] = useBeachModel('lounge', WICKER)
  const top = useBeachGeo('tabletop')
  return (
    <>
      <mesh material={B.jute} position={[0.35, 0.012, 0.05]} rotation-x={-Math.PI / 2} receiveShadow>
        <circleGeometry args={[1.3, 48]} />
      </mesh>
      {/* le bord du tapis, roulé en cordon, et un rang de jute plus sombre en dedans */}
      <Part m={B.jute} p={[0.35, 0.02, 0.05]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[1.29, 0.022, 6, 64]} />
      </Part>
      <Part m={B.rope} p={[0.35, 0.016, 0.05]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[1.05, 0.012, 5, 64]} />
      </Part>
      <group position={[0.35, 0, 0.05]}>
        {/* le plateau, les pieds et l'entretoise de corde : un seul modèle */}
        <Part geo={tableGeo} m={tableMat} />
        <Part geo={top} m={V.deco} castShadow={false} />
        <Candle position={[-0.4, 0.392, 0.13]} holder="jar" height={0.1} radius={0.035} />
        <Lemonade p={[0.2, 0.416, -0.13]} />
        <Lemonade p={[0.33, 0.416, 0.06]} />
      </group>
      <CandleGlow />
      {/* un pouf corail, un gros coussin de sol */}
      <Part geo={loungeGeo} m={loungeMat} />
    </>
  )
}

/** La lueur des bougies sur la table basse, le soir : une flaque de lumière dorée au milieu de la pièce. */
function CandleGlow() {
  const l = useRef<PointLight>(null!)
  useFrame(({ clock }) => void (l.current.intensity = smooth(mood.night) * (1.1 + Math.sin(clock.elapsedTime * 7) * 0.06) * Math.PI)) // × π : voir materials.ts
  return <pointLight ref={l} color={0xffb36a} intensity={0} distance={6.5} decay={1.4} position={[0.1, 0.9, 0.15]} />
}
