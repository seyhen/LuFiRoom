import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { BufferGeometry, Group } from 'three'
import { rand } from '../../math'
import { blob, ell } from '../blob'
import { gummy } from '../materials'
import type { V3 } from '../parts'
import { LIVE, Static } from '../Static'
import { reduceMotion } from '../anim'
import { useBaked, GLOSSY } from './models'

/**
 * Les deux pelages : rose bonbon, et bleu glacier. Le corps, la tête, le ventre et le masque crème (yeux, bec, joues roses posés dessus), la
 * calotte de pelage au sommet du crâne, la queue et la houppette sont un modèle Blender (scripts/blender/igloo/penguin.py, un par pelage) ;
 * les ailerons (qui battent) et les pieds palmés restent ici.
 */
const COATS = { pink: 0xf29ac0, blue: 0x6fa8e6 }
const BEAK = 0xf7a23a
// les ailerons : le pelage seul
const WINGS = {
  pink: gummy(COATS.pink, { roughness: 0.42, clearcoat: 0.65, emissive: COATS.pink, emissiveIntensity: 0.14 }),
  blue: gummy(COATS.blue, { roughness: 0.42, clearcoat: 0.65, emissive: COATS.blue, emissiveIntensity: 0.1 }),
}
const beakMat = gummy(BEAK, { roughness: 0.35, clearcoat: 0.8 })

/** Un aileron effilé au bout rond, accroché à l'épaule (en haut) ; plat, mince en x. Le même pour les deux côtés. */
function wingBlob(color: number): BufferGeometry {
  return blob(
    [
      ell([0, -0.03, 0], [0.017, 0.055, 0.034], { color }),
      ell([0.003, -0.09, 0.002], [0.015, 0.07, 0.03], { color, k: 0.04 }),
      ell([0.007, -0.15, 0.004], [0.011, 0.05, 0.017], { color, k: 0.04 }),
    ],
    { h: 0.01, k: 0.04 },
  )
}

/** Un pied palmé : une semelle et trois doigts reliés, à plat sur la neige. */
function footBlob(): BufferGeometry {
  return blob(
    [
      ell([0, 0.013, 0.012], [0.036, 0.013, 0.03], { color: BEAK }),
      ell([-0.03, 0.013, 0.05], [0.014, 0.011, 0.027], { rot: [0, 0.4, 0], color: BEAK, k: 0.02 }),
      ell([0, 0.013, 0.062], [0.014, 0.011, 0.03], { color: BEAK, k: 0.02 }),
      ell([0.03, 0.013, 0.05], [0.014, 0.011, 0.027], { rot: [0, -0.4, 0], color: BEAK, k: 0.02 }),
    ],
    { h: 0.01, k: 0.02 },
  )
}

// ce qui se calcule une fois pour les deux manchots
const shared: { wing?: BufferGeometry; foot?: BufferGeometry } = {}

/**
 * Un manchot tout rond, pour le plaisir des yeux (pas de son) : une seule peau de gomme pour le corps en œuf, la grosse tête fondue
 * dedans, le ventre crème modelé, le masque crème qui couvre tout le visage, les joues roses et le petit bec orange arrondi ; des
 * ailerons effilés et des pieds palmés ; de grands yeux brillants. Il se dandine d'un pied sur l'autre, hoche la tête vers ce
 * qu'il regarde (il se penche un peu en avant, un peu en arrière), et bat des ailerons de loin en loin.
 */
export function Penguin({ position, coat, ry = 0, s = 1 }: { position: V3; coat: keyof typeof COATS; ry?: number; s?: number }) {
  const body = useRef<Group>(null!), wings = useRef<Group[]>([])
  const st = useRef({ ph: rand(0, 6), flap: 0, next: rand(4, 10) })
  const g = useMemo(() => ({ wing: shared.wing ??= wingBlob(0xffffff), foot: shared.foot ??= footBlob() }), [])
  const [geo, m] = useBaked(coat === 'pink' ? 'penguin_pink' : 'penguin_blue', GLOSSY, 1, coat === 'pink' ? 0.2 : 0.12)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), k = st.current
    if (reduceMotion) return
    k.ph += dt * 2.2
    k.next -= dt
    if (k.next <= 0) {
      k.flap = 1
      k.next = rand(6, 14)
    }
    k.flap = Math.max(0, k.flap - dt * 0.9)
    // le dandinement, et le hochement : toute la peau se penche un peu en avant, un peu en arrière
    body.current.rotation.z = Math.sin(k.ph) * 0.06
    body.current.rotation.x = 0.03 + Math.sin(k.ph * 0.5) * 0.05
    body.current.position.y = Math.abs(Math.sin(k.ph)) * 0.008
    const f = Math.sin(k.flap * Math.PI * 6) * k.flap * 0.6
    wings.current.forEach((w, i) => (w.rotation.z = (i ? 1 : -1) * (0.14 + Math.max(0, f))))
  })
  return (
    <group position={position} rotation-y={ry} scale={s} userData={LIVE}>
      {/* les pieds palmés, posés sur la neige (ils ne bougent pas) */}
      <Static>
        {[-0.07, 0.07].map((x) => (
          <mesh key={x} geometry={g.foot} material={beakMat} position={[x, 0, 0.0]} castShadow={false} receiveShadow />
        ))}
      </Static>
      <group ref={body}>
        <Static>
          <mesh geometry={geo} material={m} castShadow receiveShadow />
        </Static>
        {/* les ailerons, attachés à l'épaule */}
        {[-1, 1].map((sd, i) => (
          <group key={sd} ref={(el) => void (el && (wings.current[i] = el))} position={[sd * 0.17, 0.35, 0.005]}>
            <mesh geometry={g.wing} material={WINGS[coat]} castShadow receiveShadow />
          </group>
        ))}
      </group>
    </group>
  )
}
