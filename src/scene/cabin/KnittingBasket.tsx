import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { Part, SPH, cyl } from '../parts'
import { WOOD_M, useBaked } from './models'
import { reduceMotion, useSquash } from '../anim'
import { C } from './materials'

// Le panier est ouvert (Vessel) : on voit dedans un tricot plié au fond, et les pelotes posées dessus, qui dépassent du bord.
const FOLD_Y = 0.12

/** Le panier à tricot, à côté du pouf : son pied au sol. */
export const KNIT = { x: -0.35, z: 2.35 }

/**
 * À côté du pouf, le panier à tricot (ouvert : on voit dedans) : une pelote canneberge qui se dévide, deux autres pelotes sur un
 * tricot plié, l'écharpe commencée qui passe par-dessus le bord et pend dehors, et deux longues aiguilles de bois. Quand le son joue, les aiguilles s'entrecroisent lentement, maille après maille, et la
 * pelote roule un peu sur elle-même ; à l'arrêt elles se posent en croix, la pelote immobile.
 */
export function KnittingBasket() {
  const g = useRef<Group>(null!), a = useRef<Group>(null!), b = useRef<Group>(null!), ball = useRef<Group>(null!), st = useRef({ k: 0, ph: 0 })
  const [basket, basketSkin] = useBaked('knitbasket', { ...WOOD_M, roughness: 0.7, clearcoat: 0.15 })
  useSquash('knit', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current, on = isActive(useStore.getState(), 'knit')
    s.k = approach(s.k, on ? 1 : 0, dt * 1.2)
    if (!reduceMotion) s.ph += dt * 2.6 * s.k // la phase s'ajoute image après image
    const w = Math.sin(s.ph) * 0.2 * s.k, v = Math.sin(s.ph * 0.5 + 1) * 0.07 * s.k
    // chaque aiguille bascule en sens inverse de l'autre autour de son point d'appui : elles se croisent puis se séparent
    a.current.rotation.set(-0.35 + v, 0, -0.5 + w)
    b.current.rotation.set(0.2 - v, 0, 0.55 + w)
    ball.current.rotation.set(0, s.ph * 0.35, Math.sin(s.ph * 0.5) * 0.12 * s.k)
  })
  return (
    <group ref={g} userData={{ id: 'knit' }} position={[KNIT.x, 0, KNIT.z]} rotation-y={0.5}>
      <group scale={1.5}>
      {/* le panier ouvert, son tricot plié, deux pelotes, l'écharpe commencée et ses franges : le modèle de Blender (scripts/blender/cabin/knitbasket.py) */}
      <Part geo={basket} m={basketSkin} />
      {/* la pelote qui se dévide : deux bandes de fil la font lire quand elle tourne */}
      <group ref={ball} position={[0.0, FOLD_Y + 0.09, 0.08]}>
        <Part geo={SPH} m={C.cranberry} scale={0.09} />
        {[0, 1].map((i) => (
          <Part key={i} m={C.cranberryLight} rotation={[Math.PI / 2 - 0.5 + i * 1.0, 0, i * 0.7]} castShadow={false}>
            <torusGeometry args={[0.09, 0.008, 6, 24]} />
          </Part>
        ))}
      </group>
      {/* les deux aiguilles, plantées dans le panier : ils se croisent au-dessus du bord */}
      <group ref={a} position={[-0.08, 0.2, 0.02]}>
        <Part geo={cyl(0.014, 0.01, 0.46, 8)} m={C.cut} p={[0, 0.23, 0]} castShadow={false} />
        <Part geo={SPH} m={C.gold} scale={0.017} p={[0, 0.47, 0]} castShadow={false} />
      </group>
      <group ref={b} position={[0.08, 0.2, 0.02]}>
        <Part geo={cyl(0.014, 0.01, 0.46, 8)} m={C.cut} p={[0, 0.23, 0]} castShadow={false} />
        <Part geo={SPH} m={C.gold} scale={0.017} p={[0, 0.47, 0]} castShadow={false} />
      </group>
      </group>
    </group>
  )
}
