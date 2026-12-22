import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { MeshBasicMaterial, Object3D, SphereGeometry, type Group, type InstancedMesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach, rand } from '../../math'
import { Part, cyl, noRay, rbox } from '../parts'
import { useBaked, METAL } from './baked'
import { reduceMotion, useSquash } from '../anim'
import { DOT, S } from './materials'
import { LIVE, Static } from '../Static'
import { gummy } from '../materials'

/** Le tube de ballast : son pied au sol, contre le mur du fond, à droite du hublot. */
export const TANK = { x: 2.45, z: -2.5, h: 2.55 }
const N = 16
/** Hauteur d'eau dans le tube, depuis le chapeau du bas : on voit la surface et la bulle d'air au-dessus. */
const WATER = 1.62
const surfaceMat = gummy(0xb8f4ff, { roughness: 0.05, clearcoat: 1, transparent: true, opacity: 0.85, emissive: 0x4fc8e8, emissiveIntensity: 0.35, depthWrite: false })
const dot = new SphereGeometry(1, 10, 8)
const dummy = new Object3D()
const bubbleMat = new MeshBasicMaterial({ color: 0xeaffff, transparent: true, opacity: 0.75, depthWrite: false })

/**
 * Le tube de ballast : une colonne de verre pleine d'eau turquoise entre deux chapeaux de laiton, tenue par quatre tirants, et sa
 * vanne à volant rouge sur un tuyau de cuivre. Tourner le volant fait monter des chapelets de bulles ; le niveau frémit.
 */
export function ValveTank() {
  const g = useRef<Group>(null!), wheel = useRef<Group>(null!), water = useRef<Group>(null!), bubbles = useRef<InstancedMesh>(null!)
  const k = useRef(0), spin = useRef(0)
  useSquash('valve', g)
  const model = useBaked('valvetank', METAL)
  const items = useMemo(() => Array.from({ length: N }, (_, i) => ({ y: rand(0, 1), v: rand(0.18, 0.34), s: rand(0.018, 0.045), a: rand(0, TAU), r: rand(0.02, 0.17), w: rand(1.2, 2.6), d: i })), [])
  useFrame(({ clock }, delta) => {
    const dt = Math.min(delta, 0.05), t = clock.elapsedTime, on = isActive(useStore.getState(), 'valve')
    k.current = approach(k.current, on ? 1 : 0, dt * 1.4)
    if (!reduceMotion) spin.current += dt * k.current * 2.2
    wheel.current.rotation.y = spin.current
    water.current.scale.y = 1 + (reduceMotion ? 0 : Math.sin(t * 1.3) * 0.006 * (0.3 + k.current))
    const vis = k.current
    items.forEach((b, i) => {
      if (!reduceMotion) b.y = (b.y + b.v * dt * (0.4 + vis)) % 1
      const y = 0.5 + b.y * (WATER - 0.2) // les bulles restent sous la surface
      dummy.position.set(Math.cos(b.a + t * b.w * 0.3) * b.r * (0.4 + b.y * 0.6), y, Math.sin(b.a + t * b.w * 0.3) * b.r * (0.4 + b.y * 0.6))
      // un chapelet à la fois : seules les premières bulles montent au calme
      const show = i < 3 ? 0.35 + vis * 0.65 : vis
      dummy.scale.setScalar(b.s * show * (0.6 + b.y * 0.6))
      dummy.updateMatrix()
      bubbles.current.setMatrixAt(i, dummy.matrix)
    })
    bubbles.current.instanceMatrix.needsUpdate = true
  })
  const wh = TANK.h
  return (
    <group ref={g} userData={{ id: 'valve' }} position={[TANK.x, 0, TANK.z]}>
      <Static>
      {/* le socle, les chapeaux, les tirants, la jauge, le tuyau et la vanne : le modèle (scripts/blender/submarine/valvetank.py) */}
      <Part geo={model.geo} m={model.m} />
      {/* l'eau et la vitre : l'eau est dessous, la vitre un peu plus large ; l'eau ne monte pas jusqu'en haut, sa surface claire
          (un ménisque et un liseré) se voit sous la bulle d'air, ce qui la distingue d'un verre vide */}
      <group ref={water} position={[0, 0.37, 0]} userData={LIVE}>
        <Part geo={cyl(0.265, 0.265, WATER, 28)} m={S.ballast} p={[0, WATER / 2, 0]} castShadow={false} />
        <Part geo={cyl(0.262, 0.262, 0.012, 28)} m={surfaceMat} p={[0, WATER + 0.008, 0]} castShadow={false} />
        <Part m={surfaceMat} p={[0, WATER + 0.004, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.262, 0.012, 6, 32]} />
        </Part>
      </group>
      <Part geo={cyl(0.29, 0.29, wh - 0.5, 28)} m={S.tube} p={[0, 0.37 + (wh - 0.5) / 2, 0]} castShadow={false} />
      {/* les bulles qui montent dans l'eau */}
      <instancedMesh ref={bubbles} args={[dot, bubbleMat, N]} frustumCulled={false} raycast={noRay} renderOrder={2} />
      {/* le volant rouge (il tourne) */}
      <group ref={wheel} position={[0, 0.82, 0.74]} userData={LIVE}>
        <Part m={S.red} rotation-x={Math.PI / 2}>
          <torusGeometry args={[0.2, 0.025, 10, 32]} />
        </Part>
        {[0, 1, 2, 3, 4].map((i) => (
          <Part key={i} geo={rbox(0.4, 0.02, 0.025, 0.008)} m={S.red} rotation-y={(i / 5) * Math.PI} castShadow={false} />
        ))}
        <Part geo={cyl(0.04, 0.04, 0.05, 12)} m={S.brass} p={[0, 0.02, 0]} castShadow={false} />
        {/* la poignée du volant */}
        <Part geo={cyl(0.012, 0.012, 0.09, 6)} m={S.brassDull} p={[0.19, 0.05, 0]} castShadow={false} />
        <Part geo={DOT} m={S.brass} scale={0.028} p={[0.19, 0.1, 0]} castShadow={false} />
      </group>
      </Static>
    </group>
  )
}
