import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { Quaternion, Vector3, type Group, type Mesh } from 'three'
import { clamp, lerp, smooth } from '../../math'
import { Part, cyl, type V3 } from '../parts'
import { Static } from '../Static'
import { I } from './materials'
import { useBaked, WOODY } from './models'

const SEAT = 0.4 // le dessus de la peau de mouton, sur la bûche
// La moufle est posée là, couchée et tournée, à 1,5 fois sa taille (repère partagé par la moufle, l'aiguille et le fil).
const GLOVE = { p: [0, SEAT + 0.005, -0.02] as V3, ry: 0.35, s: 1.5 }
// Les points de couture, le long du bord de la paume (repère de la moufle) : l'aiguille avance d'un point à chaque geste.
// Elles font le tour du bout de la moufle, du côté du pouce jusqu'à la pointe (sur le bord bombé de la paume, voir PALM).
const PALM = { x: 0.05, y: 0.03, rx: 0.15, ry: 0.042, rz: 0.095 }
const STITCHES: V3[] = [1.0, 0.75, 0.5, 0.25, 0, -0.25].map((th) => [PALM.x + PALM.rx * 0.9 * Math.cos(th), PALM.y + PALM.ry * 0.44 + 0.001, PALM.rz * 0.9 * Math.sin(th)] as V3)
const UP = new Vector3(0, 1, 0), q = new Quaternion(), a = new Vector3(), b = new Vector3()

/**
 * La moufle qu'on coud, posée sur un billot couvert d'une peau de mouton, au devant à gauche, près de l'entrée : une moufle de cuir
 * fauve à manchette de fourrure grise, la bobine de fil à côté. Décor : l'aiguille reste plantée dans le cuir, le fil tendu (la couture n'a plus de son : l'igloo a le réchaud et le husky).
 */
export function Mitten({ position }: { position: V3 }) {
  const [geo, m] = useBaked('mitten', WOODY)
  const g = useRef<Group>(null!), needle = useRef<Group>(null!), thread = useRef<Mesh>(null!)
  const st = useRef({ t: 9, i: 2 })
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.t += dt
    const [px, py, pz] = STITCHES[s.i]
    // 0 → 0,15 s : l'aiguille plonge ; 0,15 → 1 s : elle ressort et monte en arc, le fil se tend ; puis elle attend, levée
    const dive = smooth(clamp(s.t / 0.15, 0, 1)), rise = smooth(clamp((s.t - 0.15) / 0.85, 0, 1))
    const resting = s.t > 8 // longtemps sans geste : l'aiguille repose plantée dans le cuir
    const lift = resting ? 0 : rise
    const nx = px + lerp(0, 0.03, lift), ny = py + lerp(0.04 - dive * 0.05, 0.16, lift), nz = pz + lerp(0, 0.09, lift)
    needle.current.position.set(nx, ny, nz)
    needle.current.rotation.set(lerp(0.5, -0.6, lift), 0, lerp(0.25, -0.35, lift))
    // le fil : du point de couture au chas de l'aiguille
    a.set(px, py, pz)
    b.set(0, 0.118, 0).applyEuler(needle.current.rotation).add(needle.current.position)
    const len = a.distanceTo(b)
    thread.current.position.copy(a).add(b).multiplyScalar(0.5)
    thread.current.quaternion.copy(q.setFromUnitVectors(UP, b.sub(a).normalize()))
    thread.current.scale.set(1, Math.max(0.001, len), 1)
  })
  return (
    <group ref={g} position={position}>
      {/* le modèle Blender (mitten.py) : billot, peau de mouton bouclée, moufle et sa couture, ciseaux, bobine, boîte de cire */}
      <Static>
        <Part geo={geo} m={m} />
      </Static>
      {/* l'aiguille (sa pointe à l'origine du groupe, le chas en haut) et son fil, dans le repère de la moufle */}
      <group position={GLOVE.p} rotation-y={GLOVE.ry} scale={GLOVE.s}>
        <group ref={needle}>
          <Part geo={cyl(0.0045, 0.0015, 0.12, 6)} m={I.needle} p={[0, 0.06, 0]} castShadow={false} />
          {/* le chas */}
          <Part m={I.needle} p={[0, 0.123, 0]} castShadow={false}>
            <torusGeometry args={[0.007, 0.0022, 4, 10]} />
          </Part>
        </group>
        <mesh ref={thread} material={I.enamelRim}>
          <cylinderGeometry args={[0.006, 0.006, 1, 5]} />
        </mesh>
      </group>
    </group>
  )
}
