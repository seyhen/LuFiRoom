import { useLayoutEffect, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Object3D, type Group, type InstancedMesh, type Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part, SPH, cyl, rbox } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { LIVE } from '../Static'
import { A } from './materials'
import { useAtelierModel } from './models'
import { useShape } from './shape'
import { DraftLamp } from './DraftingTable'
import { useBeat } from '../objects/useBeat'

const X = -2.6, Z = -1.1, TOP = 0.76
const KEYS = Array.from({ length: 4 * 12 }, (_, i) => [(i % 12) - 5.5, ((i / 12) | 0) - 1.5] as const)
const keyGeo = rbox(0.034, 0.02, 0.034, 0.008)
const dummy = new Object3D()

/** Le clavier mécanique aux touches pastel : elles s'enfoncent une à une quand on écrit. */
function Keyboard() {
  const g = useRef<Group>(null!), keys = useRef<InstancedMesh>(null!), pressed = useRef(-1)
  useSquash('keyboard', g)
  const place = (i: number, down: boolean) => {
    const [c, r] = KEYS[i]
    dummy.position.set(r * 0.042 - 0.022, down ? 0.034 : 0.044, c * 0.042)
    dummy.updateMatrix()
    keys.current.setMatrixAt(i, dummy.matrix)
  }
  useLayoutEffect(() => {
    KEYS.forEach((_, i) => place(i, false))
    keys.current.instanceMatrix.needsUpdate = true
  }, [])
  useFrame(({ clock }) => {
    if (reduceMotion) return
    const on = isActive(useStore.getState(), 'keyboard'), t = clock.elapsedTime
    const k = on && Math.sin(t * 0.7) > -0.6 ? Math.floor(t * 9) % KEYS.length : -1
    const next = k < 0 ? -1 : (k * 17) % KEYS.length
    if (next === pressed.current) return
    if (pressed.current >= 0) place(pressed.current, false)
    if (next >= 0) place(next, true)
    pressed.current = next
    keys.current.instanceMatrix.needsUpdate = true
  })
  return (
    <group ref={g} userData={{ id: 'keyboard' }} position={[X + 0.2, TOP + 0.008, Z]}>
      {/* le boîtier, la barre d'espace et les grandes touches (côté chaise, +x), le câble : un modèle de Blender ; les touches s'enfoncent */}
      <Part geo={useShape('keyboard')} m={A.prop} />
      <instancedMesh ref={keys} args={[keyGeo, A.blush, KEYS.length]} castShadow />
    </group>
  )
}

/**
 * Le bureau contre le mur : le caisson à tiroirs, l'écran, la souris, le carnet, le café, le cactus, le casque, la corbeille et la chaise de bois
 * courbé sont un seul modèle (scripts/blender/atelier/desk.py) ; l'image de l'écran, le liège, le clavier et la lampe restent ici.
 */
export function Desk() {
  const desk = useAtelierModel('desk')
  return (
    <>
      <group position={[X, 0, Z]}>
        <Part geo={desk.geo} m={desk.m} />
        <mesh material={A.screen} position={[-0.146, TOP + 0.39, 0]} rotation-y={Math.PI / 2}>
          <planeGeometry args={[0.6, 0.36]} />
        </mesh>
      </group>
      <Keyboard />
      {/* la lampe d'architecte, au fond du bureau côté mur : son bras passe par-dessus le carnet */}
      <DraftLamp position={[X - 0.25, TOP, Z - 0.745]} rotationY={Math.PI} />
      {/* le tableau de liège au-dessus : son cadre et ses punaises sont dans `leftwall` */}
      <mesh material={A.cork} position={[-2.955, 1.95, Z]} rotation-y={Math.PI / 2} receiveShadow>
        <planeGeometry args={[1.42, 0.92]} />
      </mesh>
    </>
  )
}

// Le bras de lecture : pivot à l'arrière droite du socle ; au repos il pointe vers l'avant, sur son support, hors du disque ; quand
// la musique joue il tourne de ARM_ON et sa tête se pose sur le sillon, à 13 cm de l'axe du plateau.
const ARM_L = 0.26, ARM_ON = -0.65, ARM_OFF = 0, ARM_Y = 0.155

/** Le tourne-disque sur son buffet bas, sous la verrière : le plateau tourne, le bras se pose, l'appareil bat la mesure (la plante grasse et la pochette du bout du buffet sont dans `bay`). */
export function Turntable() {
  const sideboard = useAtelierModel('sideboard'), turn = useAtelierModel('turntable')
  const platter = useRef<Group>(null!), arm = useRef<Group>(null!), led = useRef<Mesh>(null!)
  const { g, notes } = useBeat([2.3, 0.5, -2.6], 0.4, (on, t, pulse) => {
    if (on && !reduceMotion) platter.current.rotation.y = -t * 3.5
    // le bras glisse vers sa place (pas de saut) : approche exponentielle, réglée sur ~60 i/s
    const r = arm.current.rotation
    r.y += ((on ? ARM_ON : ARM_OFF) - r.y) * (reduceMotion ? 1 : 0.06)
    // la tête se lève un peu tant qu'elle n'est pas posée
    arm.current.position.y = ARM_Y + Math.min(1, Math.abs(r.y - (on ? ARM_ON : ARM_OFF)) * 6) * 0.012
    led.current.visible = on
    led.current.scale.setScalar(0.009 * (1 + pulse * 0.4))
  }, 0.03)
  return (
    <>
      {/* le buffet bas (portes coulissantes, bac de disques) : un modèle de Blender */}
      <group position={[2.15, 0, -2.6]}>
        <Part geo={sideboard.geo} m={sideboard.m} />
      </group>
      <group ref={g} userData={{ id: 'radio' }} position={[2.3, 0.5, -2.6]}>
        {/* le coffre de noyer, le plateau d'acier fixe, le support du bras, les boutons : un modèle de Blender */}
        <Part geo={turn.geo} m={turn.m} />
        <group ref={platter} userData={LIVE} position={[-0.06, 0.135, 0]}>
          <Part geo={cyl(0.18, 0.18, 0.01, 32)} m={A.vinyl} castShadow={false} />
          {/* les sillons : deux anneaux un peu plus clairs */}
          {[0.1, 0.145].map((r) => (
            <Part key={r} m={A.steel} p={[0, 0.01, 0]} rotation-x={-Math.PI / 2} castShadow={false}>
              <ringGeometry args={[r, r + 0.006, 40]} />
            </Part>
          ))}
          <Part geo={cyl(0.06, 0.06, 0.012, 20)} m={A.label} p={[0, 0.005, 0]} castShadow={false} />
          <Part geo={rbox(0.05, 0.004, 0.014, 0.002)} m={A.cream} p={[0.025, 0.012, 0]} castShadow={false} />
          <Part geo={cyl(0.006, 0.006, 0.03, 8)} m={A.steel} p={[0, 0.012, 0]} castShadow={false} />
        </group>
        {/* le bras : socle tournant, tube de laiton, contrepoids derrière, coquille et cellule au bout, levier de pose */}
        <group ref={arm} userData={LIVE} position={[0.21, ARM_Y, -0.14]}>
          <Part geo={cyl(0.018, 0.018, 0.04, 12)} m={A.brass} p={[0, -0.005, 0]} castShadow={false} />
          <Part geo={cyl(0.006, 0.006, ARM_L, 8)} m={A.brass} p={[0, 0.012, ARM_L / 2]} rotation-x={Math.PI / 2} castShadow={false} />
          <Part geo={cyl(0.022, 0.022, 0.035, 14)} m={A.steel} p={[0, 0.012, -0.05]} rotation-x={Math.PI / 2} castShadow={false} />
          <group position={[0, 0.012, ARM_L]} rotation-y={0.35}>
            <Part geo={rbox(0.032, 0.012, 0.05, 0.004)} m={A.ink} p={[0, -0.002, 0.012]} castShadow={false} />
            <Part geo={rbox(0.016, 0.014, 0.022, 0.004)} m={A.terracotta} p={[0, -0.019, 0.014]} castShadow={false} />
            <Part geo={cyl(0.003, 0.003, 0.03, 5)} m={A.brass} p={[0.024, 0.0, 0.02]} rotation-z={Math.PI / 2} castShadow={false} />
          </group>
        </group>
        {/* le voyant qui bat la mesure */}
        <mesh ref={led} geometry={SPH} material={A.label} position={[0.12, 0.125, 0.19]} scale={0.009} />
      </group>
      <group ref={notes.group} userData={LIVE} />
    </>
  )
}
