import { useEffect, useLayoutEffect, useMemo, useRef } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import { Object3D, PlaneGeometry, type Group, type InstancedMesh, type Mesh } from 'three'
import { smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { clearOf, seeded } from '../../paint'
import { noRay } from '../../parts'
import { LIVE } from '../../Static'
import { O } from './materials'
import { LOOK } from './layout'

/**
 * Où sont la lune (et le soleil le jour) et l'aurore, en coordonnées d'écran (x vers la droite, y vers le haut, z vers la caméra) :
 * le groupe qui les porte est posé au point que regarde la caméra et tourné comme elle. Passer par `S` (déjà en coordonnées du monde)
 * dans ce groupe tourné appliquait la rotation deux fois : la lune et l'aurore tombaient hors de l'écran, à gauche (2026-11-27).
 */
const MOON: [number, number, number] = [-3.5, 4.3, -12] // sous la barre des pièces, au-dessus du mur de gauche (1440 px)

/** Les rideaux de l'aurore : où, quelle taille, quelle matière, à quelle vitesse ils ondulent et de combien (1440 px : le haut gauche, le haut droit, le haut du centre). */
const CURTAINS = [
  { pos: [-8.4, 3.9, -12] as const, w: 9, h: 3.6, m: 'aurora', speed: 0.22, amp: 0.34, seed: 0 },
  { pos: [-10.6, 6.0, -13] as const, w: 7.5, h: 2.8, m: 'aurora2', speed: 0.17, amp: 0.3, seed: 2.1 },
  { pos: [-1.8, 7.6, -13] as const, w: 7, h: 2.4, m: 'aurora2', speed: 0.2, amp: 0.28, seed: 4.2 },
  { pos: [8.6, 5.2, -13] as const, w: 7.5, h: 2.8, m: 'aurora', speed: 0.19, amp: 0.3, seed: 5.5 },
] as const

/**
 * Un rideau d'aurore : un plan face à la caméra dont les colonnes ondulent côte à côte (une houle dont la phase s'additionne image après image),
 * le pied un peu plus que la tête. Les sommets sont réécrits à chaque image : 74 points, rien.
 */
function Curtain({ pos, w, h, m, speed, amp, seed }: (typeof CURTAINS)[number]) {
  const geo = useMemo(() => new PlaneGeometry(w, h, 36, 1), [w, h])
  const base = useMemo(() => Float32Array.from(geo.attributes.position.array), [geo])
  useEffect(() => () => geo.dispose(), [geo])
  const ph = useRef(seed)
  useFrame((_, dt) => {
    if (!reduceMotion) ph.current += Math.min(dt, 0.05) * speed
    const p = geo.attributes.position
    for (let i = 0; i < p.count; i++) {
      const bx = base[i * 3], by = base[i * 3 + 1], u = bx / w + 0.5, v = by / h + 0.5
      const wave = Math.sin(u * 7 + ph.current) * amp + Math.sin(u * 17 - ph.current * 1.4) * amp * 0.3
      p.setX(i, bx + wave * (1 - 0.5 * v))
      p.setY(i, by + Math.sin(u * 9 + ph.current * 0.8) * 0.14 * (1 - v))
    }
    p.needsUpdate = true
  })
  return <mesh geometry={geo} material={O[m]} position={pos as unknown as [number, number, number]} raycast={noRay} renderOrder={-3} />
}

/** Les étoiles qui scintillent (en plus de celles, fines, du ciel) : des croix de lumière dans les zones du ciel qui restent libres, loin des murs de la cabine. */
const STARS = (() => {
  const r = seeded(11), out: { x: number; y: number; s: number; sp: number }[] = []
  const zone = (x0: number, x1: number, y0: number, y1: number, n: number) => {
    for (let i = 0; i < n; i++) out.push({ x: x0 + r() * (x1 - x0), y: y0 + r() * (y1 - y0), s: 0.3 + r() * 0.34, sp: 0.5 + r() * 0.9 })
  }
  zone(-13.5, -6.5, 2.2, 8, 7)
  zone(6.8, 13.5, 2.6, 8, 6)
  zone(-5.5, 5.5, 7.0, 13, 8)
  return out
})()

function TwinkleStars() {
  const mesh = useRef<InstancedMesh>(null!), ph = useRef(STARS.map((_, i) => i * 1.7))
  const o = useMemo(() => new Object3D(), [])
  useFrame((_, dt) => {
    STARS.forEach((s, i) => {
      if (!reduceMotion) ph.current[i] += Math.min(dt, 0.05) * s.sp
      // un scintillement doux : l'étoile enfle et se resserre, jamais éteinte tout à fait
      const k = s.s * (0.62 + 0.38 * Math.sin(ph.current[i]) ** 2)
      o.position.set(s.x, s.y, -13)
      o.scale.set(k, k, 1)
      o.updateMatrix()
      mesh.current.setMatrixAt(i, o.matrix)
    })
    mesh.current.instanceMatrix.needsUpdate = true
  })
  return (
    <instancedMesh ref={mesh} args={[undefined, undefined, STARS.length]} material={O.spark} raycast={noRay} renderOrder={-3} frustumCulled={false}>
      <planeGeometry args={[1, 1]} />
    </instancedMesh>
  )
}

/**
 * Un autre avion, très loin, qui croise le ciel du haut de l'écran : ses feux (rouge à gauche, vert à droite, un strobe blanc qui clignote)
 * glissent de gauche à droite en trois minutes et reviennent hors du cadre. Seulement la nuit ; immobile (et éteint) avec `prefers-reduced-motion`.
 */
function FarPlane() {
  const g = useRef<Group>(null!), strobe = useRef<Mesh>(null!)
  const x = useRef(-18), ph = useRef(0)
  useFrame((_, dt) => {
    if (reduceMotion) return
    const d = Math.min(dt, 0.05)
    x.current += d * 0.2
    if (x.current > 18) x.current = -18
    ph.current += d * 5.4
    g.current.position.set(x.current, 7.3 + Math.sin(x.current * 0.12) * 0.25, -13)
    strobe.current.scale.setScalar(0.6 + 1.6 * Math.max(0, Math.sin(ph.current)) ** 14)
  })
  if (reduceMotion) return null
  return (
    <group ref={g} position={[-18, 7.3, -13]}>
      <mesh material={O.farRed} position={[-0.2, 0, 0]} raycast={noRay} renderOrder={-2}><planeGeometry args={[0.2, 0.2]} /></mesh>
      <mesh material={O.farGreen} position={[0.2, 0, 0]} raycast={noRay} renderOrder={-2}><planeGeometry args={[0.2, 0.2]} /></mesh>
      <mesh ref={strobe} material={O.farWhite} position={[0, 0.02, 0]} raycast={noRay} renderOrder={-2}><planeGeometry args={[0.26, 0.26]} /></mesh>
    </group>
  )
}

/**
 * Le ciel qu'on voit loin derrière : la lune (ou le soleil le jour), son halo et l'anneau de glace qui l'entoure, en haut à gauche de l'écran, au-dessus
 * des nuages qui s'y fondent ; l'aurore, quatre rideaux verts et violets qui ondulent, du haut gauche au haut droit ; des étoiles qui scintillent, et
 * les feux d'un autre avion qui passe très loin. Ce sont des plans qui regardent la caméra, dessinés sans test de profondeur (la mer de nuages
 * couvre tout le haut de l'écran) : on les pose loin des murs de la cabine. Les étoiles fines sont celles de la mer de nuages (`skyFade` avec `stars`).
 * La pluie, l'orage et la neige voilent tout (`clearOf`).
 */
export function Sky() {
  const camera = useThree((s) => s.camera)
  const g = useRef<Group>(null!)
  useLayoutEffect(() => {
    g.current.quaternion.copy(camera.quaternion)
  }, [camera])
  useFrame(() => {
    const n = smooth(mood.night), clear = clearOf({ n, r: mood.rain, s: mood.snow, st: mood.storm })
    O.moon.opacity = n * clear
    O.sun.opacity = (1 - n) * clear
    O.halo.opacity = 0.55 * clear
    O.halo.color.setRGB(0.74 + (1 - n) * 0.26, 0.8 + (1 - n) * 0.15, 1 - (1 - n) * 0.3)
    O.moonRing.opacity = n * clear * 0.5
    O.aurora.opacity = n * clear * 0.85
    O.aurora2.opacity = n * clear * 0.6
    O.spark.opacity = n * clear * 0.95
    O.farRed.opacity = O.farGreen.opacity = O.farWhite.opacity = n * clear
  })
  return (
    <group ref={g} position={LOOK} userData={LIVE}>
      <group position={MOON}>
        <mesh material={O.halo} scale={5.4} raycast={noRay} renderOrder={-2}>
          <planeGeometry args={[1, 1]} />
        </mesh>
        <mesh material={O.moonRing} scale={4.6} raycast={noRay} renderOrder={-2}>
          <planeGeometry args={[1, 1]} />
        </mesh>
        <mesh material={O.moon} raycast={noRay} renderOrder={-1}>
          <circleGeometry args={[0.72, 36]} />
        </mesh>
        <mesh material={O.sun} raycast={noRay} renderOrder={-1}>
          <circleGeometry args={[0.6, 36]} />
        </mesh>
      </group>
      {CURTAINS.map((c, i) => <Curtain key={i} {...c} />)}
      <TwinkleStars />
      <FarPlane />
    </group>
  )
}
