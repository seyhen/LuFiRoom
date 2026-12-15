import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { SphereGeometry, type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach, rand } from '../../math'
import { M } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { useParticles, useSquash } from '../anim'
import { mistTex } from '../textures'
import { Static } from '../Static'
import { K } from './materials'
import { preloadGlb } from '../glb'
import { useBar } from './barSkin'

preloadGlb('cafe', ['counter', 'espresso'])

const dome = new SphereGeometry(0.2, 28, 14, 0, TAU, 0, Math.PI / 2)
const POS = [-1.85, 1.08, -2.62] as const

const Mug = ({ p, m = M.mug }: { p: [number, number, number]; m?: typeof M.mug }) => (
  <>
    <Part geo={cyl(0.06, 0.052, 0.1, 18)} m={m} p={p} />
    <Part m={m} p={[p[0] + 0.065, p[1] + 0.01, p[2]]}>
      <torusGeometry args={[0.032, 0.011, 8, 14]} />
    </Part>
  </>
)

/** Comptoir de noyer et de marbre, barre de laiton, machine à café (qui chauffe, fume et fait son bruit quand on la touche), tasses et gâteaux. */
export function Counter() {
  // le comptoir et la machine viennent de Blender (scripts/blender/cafe/counter.py et espresso.py)
  const [BODY, waxed] = useBar('counter'), [MACHINE, steel] = useBar('espresso', 'shiny')
  const g = useRef<Group>(null!)
  const steam = useParticles(), since = useRef(0), heat = useRef(0)
  useSquash('espresso', g)
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), on = isActive(useStore.getState(), 'espresso')
    heat.current = approach(heat.current, on ? 1 : 0, dt * 2)
    K.led.emissiveIntensity = 0.1 + heat.current * (0.9 + Math.sin(clock.elapsedTime * 6) * 0.15)
    since.current += dt
    if (on && since.current > 0.28) {
      since.current = 0
      // De la vapeur à la buse, un peu au-dessus de la tasse en dessous.
      steam.emit(mistTex, POS[0] + 0.48 + rand(-0.02, 0.02), POS[1] + 0.14, POS[2] + 0.26, { size: 0.16, life: 1.7, vy: 0.4, sway: 0.05, grow: 1.6, peak: 0.55, soft: true })
      if (Math.random() < 0.4) steam.emit(mistTex, POS[0] + rand(-0.03, 0.03), POS[1] + 0.23, POS[2] + 0.34, { size: 0.12, life: 1.9, vy: 0.3, sway: 0.04, grow: 1.4, peak: 0.4, soft: true })
    }
  })
  return (
    <>
      {/* le comptoir : noyer, panneaux de chêne, marbre, barre de laiton, pied à gâteaux, clochette */}
      <Part geo={BODY} m={waxed} p={[-1.3, 0, -2.6]} />
      {/* la machine */}
      <group ref={g} userData={{ id: 'espresso' }} position={POS as unknown as [number, number, number]}>
        <Static>
         <group scale={1.15}>
          <Part geo={MACHINE} m={steel} />
          {/* le manomètre (anneau chromé dans le modèle) : son cadran, et deux voyants sur la plaque crème */}
          <Part geo={cyl(0.05, 0.05, 0.012, 20)} m={M.dial} p={[0, 0.3, 0.27]} rotation-x={Math.PI / 2} />
          <Part geo={cyl(0.022, 0.022, 0.03, 14)} m={K.led} p={[0.13, 0.3, 0.262]} rotation-x={Math.PI / 2} />
          <Part geo={cyl(0.022, 0.022, 0.03, 14)} m={M.leaf} p={[-0.13, 0.3, 0.262]} rotation-x={Math.PI / 2} />
          <Mug p={[0, 0.115, 0.3]} m={M.pink} />
          {[-0.28, 0.28].map((x) => (
            <Mug key={x} p={[x, 0.555, 0]} m={x < 0 ? M.tealLight : M.mug} />
          ))}
         </group>
        </Static>
      </group>
      <group ref={steam.group} />
      {/* sur le comptoir : une cloche de verre avec des scones, des tasses (le pied à gâteaux est dans le modèle) */}
      <Part geo={dome} m={M.glass} p={[-1.1, 1.15, -2.35]} />
      {[[-0.06, 0.02], [0.07, -0.04], [0, -0.1]].map(([dx, dz], i) => (
        <Part key={i} geo={SPH} m={K.scone} scale={[0.085, 0.055, 0.085]} p={[-1.1 + dx, 1.19, -2.35 + dz]} />
      ))}
      <group position={[-0.45, 1.15, -2.2]} scale={1.2}>
        <Mug p={[0, 0, 0]} m={M.butter} />
      </group>
      {/* la boîte de shortbread en tartan (son couvercle de laiton est dans le modèle) */}
      <Part geo={cyl(0.093, 0.093, 0.12, 24)} m={K.stewartSmall} p={[-2.4, 1.14, -2.3]} />
    </>
  )
}
