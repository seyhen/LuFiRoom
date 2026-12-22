import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import type { Group, Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { TAU, approach } from '../../math'
import { M, gummy } from '../materials'
import { preloadGlb } from '../glb'
import { Part, SPH, rbox, type V3 } from '../parts'
import { reduceMotion, useSquash } from '../anim'
import { B } from './materials'
import { useVerts } from './baked'

// La tête est assez basse pour que le battant gauche de la fenêtre, ouvert, passe au-dessus de la grille (bas de la fenêtre : y = 2,1).
const HEAD_Y = 0.4, R = 0.25
preloadGlb('bedroom', ['fan_base', 'fan_head', 'fan_blades'])

// La vitesse du ventilateur : une seule, moyenne (22 rad/s ; 5 avec `prefers-reduced-motion`).
const SPIN = 22, SPIN_CALM = 5
// Les trois touches du socle (décor, comme sur un vrai ventilateur rétro) : celle du milieu, la vitesse moyenne, est enfoncée quand il tourne.
// Le témoin ambre s'allume avec lui. Les deux rubans noués à la grille s'envolent avec le vent.
const SPEED_KEY = 1
const KEY_UP = 0.076, KEY_DOWN = 0.064
const KEY = rbox(0.055, 0.03, 0.04, 0.012)
// les touches sont à l'avant du socle, du côté de la caméra : faible à gauche, fort à droite (à l'écran)
const KEYS_AT = 0.55, KEYS_GAP = 0.42
// un ruban noué : la bande et son nœud, en un seul maillage (un tracé de moins que deux)
const RIBBON = mergeGeometries([rbox(0.03, 0.2, 0.004, 0.0015).clone().translate(0, -0.1, 0), SPH.clone().scale(0.016, 0.016, 0.016).translate(0, 0.004, 0)])!
const PILOT = gummy(0xd9b078, { emissive: 0xffa631, emissiveIntensity: 0, roughness: 0.4 })
const RIBBONS = [{ x: -0.07, m: B.blushDeep, ph: 0 }, { x: 0.075, m: B.mintSoft, ph: 2.1 }]

/**
 * Ventilateur de bureau rétro : socle à trois touches (celle du milieu est enfoncée quand il tourne) et son témoin, pied à rotule,
 * moteur bombé, cage à barreaux courbes et sa marguerite, deux rubans noués à la grille, pales en pétales. Les pales tournent à 22 rad/s, la tête oscille et les
 * rubans s'envolent ; avec `prefers-reduced-motion`, elles tournent doucement (5 rad/s), la tête reste fixe et les rubans ne battent plus.
 */
export function Fan({ position = [0.98, 1.35, -2.45] }: { position?: V3 }) {
  const base = useVerts('fan_base'), cage = useVerts('fan_head'), helix = useVerts('fan_blades')
  const g = useRef<Group>(null!), head = useRef<Group>(null!), blades = useRef<Group>(null!)
  const keys = useRef<(Mesh | null)[]>([]), ribbons = useRef<(Group | null)[]>([])
  const spin = useRef({ speed: 0, angle: 0, swivel: 0, flutter: 0, lamp: 0, press: [0, 0, 0] })
  useSquash('fan', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = spin.current, st = useStore.getState()
    const on = isActive(st, 'fan')
    s.speed = approach(s.speed, on ? (reduceMotion ? SPIN_CALM : SPIN) : 0, dt * 14)
    const k = s.speed / SPIN // 0 à l'arrêt, 1 en marche
    s.angle = (s.angle + s.speed * dt) % TAU
    // la tête balaie au rythme des pales ; elle reste fixe si l'on préfère moins de mouvement
    s.swivel += dt * 0.55 * (s.speed / SPIN)
    blades.current.rotation.z = s.angle
    head.current.rotation.y = -0.45 + (reduceMotion ? 0 : Math.sin(s.swivel) * 0.4)
    // les touches : celle du milieu descend, les autres restent en haut
    for (let i = 0; i < 3; i++) {
      s.press[i] = approach(s.press[i], on && i === SPEED_KEY ? 1 : 0, dt * 9)
      const key = keys.current[i]
      if (key) {
        key.position.y = KEY_UP + (KEY_DOWN - KEY_UP) * s.press[i]
        const down = s.press[i] > 0.5 ? M.butterDeep : M.cream
        if (key.material !== down) key.material = down
      }
    }
    s.lamp = approach(s.lamp, on ? 1 : 0, dt * 5)
    PILOT.emissiveIntensity = s.lamp * 1.3
    // les rubans : tirés vers l'avant par le vent (la phase s'additionne image après image), qui retombent à l'arrêt
    s.flutter = (s.flutter + dt * (3 + 9 * k)) % TAU
    ribbons.current.forEach((r, i) => {
      if (!r) return
      const ph = s.flutter + RIBBONS[i].ph, wave = reduceMotion ? 0 : Math.sin(ph) * (0.05 + 0.18 * k)
      r.rotation.x = -(0.04 + 1.0 * k + wave)
      r.rotation.z = reduceMotion ? 0 : Math.sin(ph * 0.7 + 1) * 0.14 * k
    })
  })
  return (
    <group ref={g} userData={{ id: 'fan' }} position={position}>
      {/* trois modèles Blender (scripts/blender/bedroom/fan.py), un par partie qui bouge : le socle et son fil, la tête (moteur et cage), l'hélice */}
      <Part geo={base} m={B.vinyl} />
      {[0, 1, 2].map((i) => (
        <group key={i} rotation-y={KEYS_AT + (i - 1) * KEYS_GAP}>
          <mesh ref={(el) => void (keys.current[i] = el)} geometry={KEY} material={M.cream} position={[0, KEY_UP, 0.143]} />
        </group>
      ))}
      <mesh geometry={SPH} material={PILOT} scale={0.019} position={[Math.sin(KEYS_AT) * 0.075, 0.096, Math.cos(KEYS_AT) * 0.075]} />
      <group ref={head} position={[0, HEAD_Y, 0]} rotation-y={-0.45}>
        <Part geo={cage} m={B.vinyl} />
        <group ref={blades} position={[0, 0, 0.035]}>
          <Part geo={helix} m={B.vinyl} />
        </group>
        {/* deux rubans noués au haut de la grille, devant les pales : le vent les soulève */}
        {RIBBONS.map(({ x, m }, i) => (
          <group key={i} ref={(el) => void (ribbons.current[i] = el)} position={[x, R - 0.004, 0.085]}>
            <mesh geometry={RIBBON} material={m} />
          </group>
        ))}
      </group>
    </group>
  )
}
