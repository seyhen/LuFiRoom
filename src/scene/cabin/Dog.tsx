import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { CanvasTexture, type Group } from 'three'
import { isActive, useStore } from '../../state/store'
import { IDLE_PERIOD, INHALE, PERIOD, breath, toBreathStart } from '../../state/snore'
import { approach } from '../../math'
import type { V3 } from '../parts'
import { reduceMotion, useParticles, useSquash } from '../anim'
import { makeCanvas } from '../textures'
import { glowSkin, useVC } from './models'

// Le chien est dessiné dans son propre repère (x vers l'avant, le museau vers +x, y en haut, z sur le flanc visible), puis tourné pour
// regarder vers la caméra. Il est couché sur le ventre, le menton sur les pattes avant, les pattes arrière repliées sur le flanc visible,
// la queue enroulée devant elles. Le sol est à y = 0.
const AT: V3 = [0.05, 0.038, 1.0] // posé sur le tapis tressé, devant le fauteuil, en face de la peau de mouton du chat (assez loin du chat et du panier pour que leurs boutons ne se chevauchent pas sur un téléphone)
const TURN = -0.75
// le chien est un gabarit moyen : un peu plus grand que le chat
const SIZE = 1.15
/** Un point du repère du chien (x vers le museau, z sur son flanc visible) dans celui de la pièce. */
const world = (lx: number, lz: number): [number, number] => [AT[0] + SIZE * (lx * Math.cos(TURN) + lz * Math.sin(TURN)), AT[2] + SIZE * (lz * Math.cos(TURN) - lx * Math.sin(TURN))]

// Le pelage luit très doucement de sa propre couleur (celle des sommets) : la nuit, sous la lumière bleue, le poil miel ne vire pas
// au vert (règle « une couleur qui vire la nuit », comme le chat).
const FUR = glowSkin({ roughness: 0.78, clearcoat: 0.08 })

// Le « z » du sommeil : il se détache du museau et monte en s'agrandissant.
const zTex = (() => {
  const [c, x] = makeCanvas(64, 64)
  x.font = '800 46px "Gluten", "Nunito", system-ui, sans-serif'
  x.textAlign = 'center'
  x.textBaseline = 'middle'
  x.lineJoin = 'round'
  x.lineWidth = 8
  x.strokeStyle = '#fff'
  x.strokeText('z', 32, 36)
  x.fillStyle = '#8a9be0'
  x.fillText('z', 32, 36)
  return new CanvasTexture(c)
})()

/**
 * Le chien qui dort sur le tapis tressé, entre le fauteuil et le panier de tricot : un golden au poil de miel, couché sur le ventre, le menton sur les pattes,
 * les yeux fermés, un collier canneberge et sa plaque de laiton, la queue enroulée. Son flanc monte et descend avec le ronflement
 * (`state/snore.ts`) : une phase qu'on additionne image après image, recalée en douceur sur chaque souffle du son (`pulses.snore`) ; il
 * respire plus doucement et plus lentement quand le son est éteint. Des « z » montent de son museau à chaque expiration (pas avec
 * `prefers-reduced-motion`, où le flanc respire moins fort). Son corps vient de Blender (scripts/blender/cabin/dog.py) ; sa balle rouge, restée
 * contre son museau, est dans FloorThings.
 */
export function Dog() {
  const geo = useVC('dog')
  const g = useRef<Group>(null!), body = useRef<Group>(null!)
  const zs = useParticles()
  // phase : en tours de souffle ; amp : amplitude, qui glisse vers sa cible ; fix : correction en cours ; seen : dernier souffle du son vu
  const st = useRef({ phase: 0, amp: 0.035, fix: 0, seen: useStore.getState().pulses.snore ?? 0, prev: 0 })
  useSquash('dog', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = useStore.getState(), a = st.current, snoring = isActive(s, 'dog')
    FUR.emissiveIntensity = 0.05 + 0.09 * (s.night ? 1 : 0)
    // la phase avance au rythme du son quand il joue, plus lentement sinon ; au début de chaque souffle du son, on se recale en douceur
    a.phase += dt / (snoring ? PERIOD : IDLE_PERIOD)
    const beat = s.pulses.snore ?? 0
    if (beat !== a.seen) {
      a.seen = beat
      if (snoring) a.fix = toBreathStart(a.phase)
    }
    const step = a.fix * Math.min(1, dt * 4)
    a.phase += step
    a.fix -= step
    a.amp = approach(a.amp, (snoring ? 0.07 : 0.035) * (reduceMotion ? 0.6 : 1), dt * 0.03)
    const k = a.amp * breath(a.phase)
    body.current.scale.set(1 + k * 0.3, 1 + k, 1 + k * 0.5)
    // un « z » à chaque début d'expiration
    const frac = a.phase - Math.floor(a.phase)
    if (snoring && !reduceMotion && a.prev < INHALE && frac >= INHALE) {
      const [wx, wz] = world(0.72, 0.06)
      zs.emit(zTex, wx, AT[1] + 0.24, wz, { size: 0.17, life: 3.2, vy: 0.2, sway: 0.07, grow: 0.9, peak: 0.9 })
    }
    a.prev = frac
  })
  return (
    <>
      <group ref={g} userData={{ id: 'dog' }} position={AT} rotation-y={TURN}>
        <group scale={SIZE}>
          <group ref={body}>
            <mesh geometry={geo} material={FUR} castShadow receiveShadow />
          </group>
        </group>
      </group>
      <group ref={zs.group} />
    </>
  )
}
