import { useLayoutEffect, useMemo, useRef } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import { AdditiveBlending, CanvasTexture, MeshBasicMaterial, Object3D, type Group, type Mesh, type InstancedMesh, type OrthographicCamera } from 'three'
import { TAU, smooth } from '../../../math'
import { mood, reduceMotion } from '../../anim'
import { canvasTex, clearOf, seeded } from '../../paint'
import { noRay } from '../../parts'
import { LIVE } from '../../Static'
import { glowTex, makeCanvas } from '../../textures'
import { LOOK } from './layout'

// Le ciel qu'on voit entre le désert et le haut de l'écran : la nuit un croissant de lune et son halo, la voie lactée (une bande de poussière d'étoiles
// et de nébuleuses douces qui traverse le haut), des étoiles qui scintillent ; le jour un soleil pâle et sa couronne. Des plans qui regardent la caméra,
// sans test de profondeur : on les pose dans les zones du ciel que le désert laisse libres (au-dessus des falaises et des dunes lointaines, loin des murs
// de la pièce). Coordonnées d'écran (x vers la droite, y vers le haut, z vers la caméra) dans un groupe posé au point que regarde la caméra. Les étoiles fines
// du sol fondu (`stars` de `skyFade`) restent ; la pluie, l'orage et la neige voilent tout (`clearOf`).

const moonTex = (() => {
  const [c, x] = makeCanvas(256, 256)
  x.fillStyle = '#f4efd8'
  x.beginPath(); x.arc(128, 128, 100, 0, TAU); x.fill()
  // le côté sombre est ôté par un disque décalé : un croissant épais, aux pointes rondes
  x.globalCompositeOperation = 'destination-out'
  x.beginPath(); x.arc(160, 108, 92, 0, TAU); x.fill()
  x.globalCompositeOperation = 'source-over'
  // le grain de la lune : quelques mers douces dans le croissant
  x.globalCompositeOperation = 'source-atop'
  const r = seeded(5)
  for (let i = 0; i < 14; i++) {
    const px = 40 + r() * 80, py = 60 + r() * 130, rad = 8 + r() * 14
    const g = x.createRadialGradient(px, py, 0, px, py, rad)
    g.addColorStop(0, 'rgba(176,164,140,.45)'); g.addColorStop(1, 'rgba(176,164,140,0)')
    x.fillStyle = g; x.beginPath(); x.arc(px, py, rad, 0, TAU); x.fill()
  }
  return new CanvasTexture(c)
})()

const sunTex = (() => {
  const [c, x] = makeCanvas(256, 256)
  const g = x.createRadialGradient(128, 128, 0, 128, 128, 126)
  g.addColorStop(0, 'rgba(255,252,236,1)'); g.addColorStop(0.2, 'rgba(255,247,222,.95)'); g.addColorStop(0.26, 'rgba(255,238,200,.35)'); g.addColorStop(0.6, 'rgba(255,224,170,.1)'); g.addColorStop(1, 'rgba(255,224,170,0)')
  x.fillStyle = g; x.fillRect(0, 0, 256, 256)
  return new CanvasTexture(c)
})()

/** La voie lactée : une bande 4 : 1, étroite et dense au milieu, des poussières violettes et bleues, des nuages d'étoiles et des étoiles isolées. */
const milkyTex = canvasTex(1024, 256, (x) => {
  const r = seeded(23)
  // les nébuleuses : de grosses taches douces le long de l'axe
  for (let i = 0; i < 38; i++) {
    const t = r(), px = t * 1024, py = 128 + (r() - 0.5) * 70 * Math.sin(t * Math.PI), rad = 40 + r() * 70
    const g = x.createRadialGradient(px, py, 0, px, py, rad)
    const col = r() < 0.5 ? '140,150,255' : r() < 0.5 ? '210,160,255' : '255,210,190'
    g.addColorStop(0, `rgba(${col},.2)`); g.addColorStop(1, `rgba(${col},0)`)
    x.fillStyle = g; x.beginPath(); x.arc(px, py, rad, 0, TAU); x.fill()
  }
  // des poussières sombres en travers (le trait noir de la voie lactée)
  x.globalCompositeOperation = 'destination-out'
  for (let i = 0; i < 9; i++) {
    const px = r() * 1024, py = 128 + (r() - 0.5) * 30, rad = 14 + r() * 26
    const g = x.createRadialGradient(px, py, 0, px, py, rad)
    g.addColorStop(0, 'rgba(0,0,0,.5)'); g.addColorStop(1, 'rgba(0,0,0,0)')
    x.fillStyle = g; x.beginPath(); x.arc(px, py, rad, 0, TAU); x.fill()
  }
  x.globalCompositeOperation = 'source-over'
  // les étoiles : milliers de points, serrés au milieu de la bande
  for (let i = 0; i < 2600; i++) {
    const t = r(), dy = (r() + r() + r() - 1.5) * 52 * Math.sin(Math.min(1, t * 1.2 + 0.1) * Math.PI)
    x.fillStyle = `rgba(255,248,235,${0.2 + r() * 0.7})`
    x.fillRect(t * 1024, 128 + dy, r() < 0.06 ? 2 : 1, r() < 0.06 ? 2 : 1)
  }
  // les bords s'effacent
  x.globalCompositeOperation = 'destination-in'
  const v = x.createLinearGradient(0, 0, 0, 256)
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(0.35, 'rgba(0,0,0,1)'); v.addColorStop(0.65, 'rgba(0,0,0,1)'); v.addColorStop(1, 'rgba(0,0,0,0)')
  x.fillStyle = v; x.fillRect(0, 0, 1024, 256)
  const h = x.createLinearGradient(0, 0, 1024, 0)
  h.addColorStop(0, 'rgba(0,0,0,0)'); h.addColorStop(0.15, 'rgba(0,0,0,1)'); h.addColorStop(0.85, 'rgba(0,0,0,1)'); h.addColorStop(1, 'rgba(0,0,0,0)')
  x.fillStyle = h; x.fillRect(0, 0, 1024, 256)
})

const sparkTex = (() => {
  const [c, x] = makeCanvas(128, 128)
  const g = x.createRadialGradient(64, 64, 0, 64, 64, 28)
  g.addColorStop(0, 'rgba(255,250,235,1)'); g.addColorStop(0.3, 'rgba(255,244,220,.5)'); g.addColorStop(1, 'rgba(255,244,220,0)')
  x.fillStyle = g; x.fillRect(0, 0, 128, 128)
  for (const [w, h, horiz] of [[120, 5, true], [5, 120, false]] as const) {
    const lg = horiz ? x.createLinearGradient(4, 0, 124, 0) : x.createLinearGradient(0, 4, 0, 124)
    lg.addColorStop(0, 'rgba(255,248,230,0)'); lg.addColorStop(0.5, 'rgba(255,248,230,.85)'); lg.addColorStop(1, 'rgba(255,248,230,0)')
    x.fillStyle = lg; x.fillRect(64 - w / 2, 64 - h / 2, w, h)
  }
  return new CanvasTexture(c)
})()

// Avec test de profondeur (mais sans l'écrire) : les astres sont à z = -13 de l'écran, derrière les palmiers, les falaises et le ksar (qui les cachent) et devant le
// sol fondu dans le ciel des coins (ses points les plus lointains sont à plus de 16 de la pièce).
const flat = (map: CanvasTexture, o: { blending?: typeof AdditiveBlending } = {}) =>
  new MeshBasicMaterial({ map, transparent: true, opacity: 0, depthTest: true, depthWrite: false, fog: false, ...o })
const M = {
  moon: flat(moonTex),
  halo: flat(glowTex, { blending: AdditiveBlending }),
  sun: flat(sunTex, { blending: AdditiveBlending }),
  milky: flat(milkyTex, { blending: AdditiveBlending }),
  spark: flat(sparkTex, { blending: AdditiveBlending }),
}

/**
 * Des étoiles qui scintillent, posées dans le cadre : (u, v) de 0 à 1 d'un coin à l'autre de l'écran (le cadre change avec la taille de la fenêtre, on le lit sur
 * la caméra). Celles qui tombent derrière le désert sont cachées par lui ; restent celles des coins et du haut.
 */
const STARS = (() => {
  const r = seeded(19), out: { u: number; v: number; s: number; sp: number }[] = []
  for (let i = 0; i < 34; i++) out.push({ u: r(), v: 0.35 + r() * 0.65, s: 0.26 + r() * 0.3, sp: 0.5 + r() * 0.9 })
  return out
})()

/** Le cadre visible en coordonnées d'écran : demi-largeur, haut et bas (la caméra orthographique du `Framing`). */
const frame = (cam: OrthographicCamera) => ({ hw: (cam.right - cam.left) / 2, top: cam.top, bot: cam.bottom })

function Twinkle() {
  const mesh = useRef<InstancedMesh>(null!), ph = useRef(STARS.map((_, i) => i * 1.9))
  const o = useMemo(() => new Object3D(), [])
  useFrame(({ camera }, dt) => {
    const { hw, top, bot } = frame(camera as OrthographicCamera)
    STARS.forEach((s, i) => {
      if (!reduceMotion) ph.current[i] += Math.min(dt, 0.05) * s.sp
      const k = s.s * (0.62 + 0.38 * Math.sin(ph.current[i]) ** 2)
      o.position.set((s.u * 2 - 1) * hw, bot + s.v * (top - bot), -13)
      o.scale.set(k, k, 1)
      o.updateMatrix()
      mesh.current.setMatrixAt(i, o.matrix)
    })
    mesh.current.instanceMatrix.needsUpdate = true
  })
  return (
    <instancedMesh ref={mesh} args={[undefined, undefined, STARS.length]} material={M.spark} raycast={noRay} renderOrder={-3} frustumCulled={false}>
      <planeGeometry args={[1, 1]} />
    </instancedMesh>
  )
}

export function Sky() {
  const camera = useThree((s) => s.camera)
  const g = useRef<Group>(null!), astre = useRef<Group>(null!), milky = useRef<Mesh>(null!)
  useLayoutEffect(() => {
    g.current.quaternion.copy(camera.quaternion)
  }, [camera])
  useFrame(({ camera }) => {
    // la lune et le soleil : en haut à droite du cadre (sous la rangée des pièces et les boutons) ; la voie lactée traverse le haut
    const { hw, top } = frame(camera as OrthographicCamera)
    astre.current.position.set(hw * 0.46, top - 1.9, -13)
    milky.current.position.set(-hw * 0.05, top - 0.6, -13.5)
    milky.current.scale.setScalar(Math.max(0.55, Math.min(1.1, hw / 11)))
    const n = smooth(mood.night), clear = clearOf({ n, r: mood.rain, s: mood.snow, st: mood.storm })
    M.moon.opacity = n * clear
    M.halo.opacity = 0.5 * n * clear
    M.sun.opacity = (1 - n) * clear * 0.9
    M.milky.opacity = n * clear * 0.75
    M.spark.opacity = n * clear * 0.95
  })
  return (
    <group ref={g} position={LOOK} userData={LIVE}>
      <group ref={astre}>
        <mesh material={M.halo} scale={4.4} raycast={noRay} renderOrder={-3}><planeGeometry args={[1, 1]} /></mesh>
        <mesh material={M.moon} rotation-z={0.5} raycast={noRay} renderOrder={-2}><planeGeometry args={[1.5, 1.5]} /></mesh>
        <mesh material={M.sun} scale={3.2} raycast={noRay} renderOrder={-2}><planeGeometry args={[1, 1]} /></mesh>
      </group>
      <mesh ref={milky} material={M.milky} rotation-z={-0.32} raycast={noRay} renderOrder={-4}>
        <planeGeometry args={[26, 6.5]} />
      </mesh>
      <Twinkle />
    </group>
  )
}
