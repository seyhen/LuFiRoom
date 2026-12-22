import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { CanvasTexture, RepeatWrapping, SRGBColorSpace, type Group, type Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { approach } from '../../math'
import { gummy } from '../materials'
import { Part, SPH, cyl, noRay } from '../parts'
import { LIVE, Static } from '../Static'
import { reduceMotion, useSquash } from '../anim'
import { preloadGlb } from '../glb'
import { STONE, useBaked } from './baked'

preloadGlb('onsen', ['waterfall'])
import { makeCanvas } from '../textures'
import { O } from './materials'

const FOAM = gummy(0xf8fdfc, { roughness: 0.5, clearcoat: 0, transparent: true, opacity: 0.85 })
const TOP = 1.9 // le haut de la falaise, d'où l'eau part
const SHELF = 0.95 // le dessus de la tablette où l'eau fait une halte
const BOTTOM = 0.2 // le bas de la chute, dans le bassin
const FOAMS = [-0.3, -0.15, 0, 0.15, 0.3]

/**
 * Les filets de l'eau qui tombe : un fond bleu-vert, des traits blancs verticaux de largeur et de clarté variées (périodes
 * entières en hauteur : pas de raccord), et des bords qui s'effacent (la nappe n'a pas de côtés coupés).
 */
const streaks = (() => {
  const [c, x] = makeCanvas(128, 256)
  x.fillStyle = 'rgba(120,200,224,0.78)'
  x.fillRect(0, 0, 128, 256)
  let seed = 11
  const r = () => ((seed = (seed * 16807) % 2147483647) / 2147483647)
  for (let i = 0; i < 40; i++) {
    const px = 6 + r() * 116, w = 1.5 + r() * 5, a = 0.3 + r() * 0.5, k = 1 + ((r() * 3) | 0), ph = r() * 6.28
    for (let y = 0; y < 256; y += 4) {
      x.fillStyle = `rgba(255,255,255,${a * (0.5 + 0.5 * Math.sin((y / 256) * 6.2832 * k + ph))})`
      x.fillRect(px, y, w, 4)
    }
  }
  x.globalCompositeOperation = 'destination-in'
  const g = x.createLinearGradient(0, 0, 128, 0)
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(0.12, 'rgba(0,0,0,1)'); g.addColorStop(0.88, 'rgba(0,0,0,1)'); g.addColorStop(1, 'rgba(0,0,0,0)')
  x.fillStyle = g
  x.fillRect(0, 0, 128, 256)
  const t = new CanvasTexture(c)
  t.wrapS = t.wrapT = RepeatWrapping
  t.colorSpace = SRGBColorSpace
  return t
})()
const SHEET = gummy(0xffffff, { map: streaks, roughness: 0.1, clearcoat: 1, transparent: true, opacity: 0.9, depthWrite: false })

/**
 * La cascade au fond à gauche, là où se tenait le shishi-odoshi : une falaise de pierre moussue en deux étages. L'eau de la
 * montagne tombe d'abord sur une tablette où elle fait une petite halte, puis se jette dans un bassin de pierre en soulevant de
 * l'écume. Quand le son joue, les filets défilent vite et la nappe s'épaissit, l'écume bat ; au repos tout coule à peine.
 * Phase cumulée image après image : rien ne saute quand on l'arrête.
 */
export function Waterfall({ position }: { position: [number, number, number] }) {
  const g = useRef<Group>(null!), foams = useRef<(Mesh | null)[]>([])
  const st = useRef({ flow: 0.25, phase: 0 })
  const { geo, m } = useBaked('waterfall', STONE)
  useSquash('waterfall', g)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), s = st.current
    s.flow = approach(s.flow, isActive(useStore.getState(), 'waterfall') ? 1 : 0.25, dt * 1.5)
    if (!reduceMotion) s.phase += dt * (0.25 + 0.75 * s.flow)
    streaks.offset.y = s.phase * 0.9
    SHEET.opacity = 0.5 + 0.4 * s.flow
    foams.current.forEach((m, i) => {
      if (!m) return
      const k = 0.7 + 0.3 * Math.sin(s.phase * 7 + i * 1.9)
      m.scale.set(0.07 * k, (0.03 + 0.03 * s.flow) * k, 0.06 * k)
    })
  })
  return (
    <group ref={g} userData={{ id: 'waterfall' }} position={position}>
      {/* la falaise en strates, ses rochers moussus, la tablette, le bassin du pied et la grenouille de pierre : un modèle Blender */}
      <Static>
        <Part geo={geo} m={m} />
        <Part geo={cyl(0.22, 0.22, 0.02, 24)} m={O.water} p={[0, SHELF + 0.01, 0.17]} castShadow={false} />
        <Part geo={cyl(0.42, 0.42, 0.02, 28)} m={O.water} p={[0, 0.165, 0.85]} castShadow={false} />
      </Static>
      {/* les deux nappes : la chute d'en haut, étroite, puis celle d'en bas, plus large */}
      <mesh material={SHEET} position={[0, (TOP + SHELF) / 2, 0.08]} raycast={noRay} userData={LIVE}>
        <planeGeometry args={[0.56, TOP - SHELF]} />
      </mesh>
      <mesh material={SHEET} position={[0, (SHELF + BOTTOM) / 2, 0.43]} raycast={noRay} userData={LIVE}>
        <planeGeometry args={[0.78, SHELF - BOTTOM]} />
      </mesh>
      {/* l'écume : au bord de la mare d'en haut, et au pied de la grande chute dans le bassin */}
      {FOAMS.map((x, i) => (
        <mesh key={x} ref={(m) => { foams.current[i] = m }} userData={LIVE} geometry={SPH} material={FOAM} position={[x * 1.2, BOTTOM + 0.05, 0.5]} raycast={noRay} />
      ))}
    </group>
  )
}
