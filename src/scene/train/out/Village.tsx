import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { ExtrudeGeometry, LatheGeometry, Shape, Vector2 } from 'three'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { far } from '../../materials'
import { Static } from '../../Static'
import { Part, cyl, rbox, type V3 } from '../../parts'
import { skyFade } from '../../outdoor'
import { snowTop } from '../../snowTop'

// Le village de montagne au flanc des collines : une église à clocher à bulbe (le repère qu'on reconnaît de loin dans les Alpes),
// des chalets aux grands toits de bois qui descendent la pente, leurs fenêtres à volets qui s'allument le soir. Il défile avec les
// collines (40 % de la vitesse du train) ; chaque motif de 30 m en a un.

const F = { c: [0, 0] as [number, number], r0: 9, r1: 16, sx: 4.2, sz: 1.3 }
const V = {
  wall: [skyFade(far(0xe9d9bc, { roughness: 0.85 }), F), skyFade(far(0xd8b894, { roughness: 0.85 }), F)],
  timber: skyFade(far(0x7a553c, { roughness: 0.8 }), F),
  roof: skyFade(snowTop(far(0x6a4a3c, { roughness: 0.75 }), 1, 0.3, 0.7), F),
  slate: skyFade(snowTop(far(0x5d6478, { roughness: 0.6 }), 1, 0.3, 0.7), F),
  shutter: skyFade(far(0x4f7f62, { roughness: 0.7 }), F),
  glass: skyFade(far(0xffe2a8, { roughness: 0.3, emissive: 0xffbe6a, emissiveIntensity: 0.1 }), F),
  gold: skyFade(far(0xe4b95a, { roughness: 0.35, metalness: 0.2 }), F),
  stone: skyFade(far(0xb9b2a8, { roughness: 0.85 }), F),
}

/** Le soir (et sous la pluie), les fenêtres du village s'allument. */
function Evening() {
  useFrame(() => {
    V.glass.emissiveIntensity = 0.1 + Math.min(1, smooth(mood.night) + mood.rain * 0.3 + mood.storm * 0.4) * 1.5
  })
  return null
}

/** Un toit à deux pans qui déborde : un prisme (triangle extrudé le long de z), faîtage le long de z. */
const gable = (w: number, d: number, rh: number) => {
  const s = new Shape()
  s.moveTo(-w / 2, 0); s.lineTo(w / 2, 0); s.lineTo(0, rh); s.closePath()
  const g = new ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelThickness: 0.015, bevelSize: 0.015, bevelSegments: 1 })
  g.translate(0, 0, -d / 2)
  return g
}
/** Le bulbe du clocher : une forme tournée qui se pince, s'évase, puis file en pointe. */
const onion = () => new LatheGeometry([[0.001, 0], [0.13, 0.0], [0.17, 0.05], [0.2, 0.13], [0.19, 0.22], [0.13, 0.32], [0.06, 0.43], [0.025, 0.56], [0.001, 0.68]].map(([x, y]) => new Vector2(x, y)), 14)

interface House { x: number; z: number; w: number; d: number; h: number; ry: number; wall: number }
const HOUSES: House[] = [
  { x: 17.6, z: -8.2, w: 0.82, d: 0.62, h: 0.5, ry: 0.1, wall: 0 },
  { x: 18.9, z: -10.0, w: 0.72, d: 0.58, h: 0.46, ry: -0.2, wall: 1 },
  { x: 23.0, z: -8.5, w: 0.92, d: 0.66, h: 0.54, ry: 0.15, wall: 1 },
  { x: 24.5, z: -10.5, w: 0.76, d: 0.6, h: 0.5, ry: 0.0, wall: 0 },
  { x: 16.6, z: -10.8, w: 0.7, d: 0.55, h: 0.44, ry: 0.3, wall: 1 },
  { x: 26.0, z: -8.9, w: 0.7, d: 0.6, h: 0.46, ry: -0.1, wall: 0 },
  { x: 21.0, z: -11.9, w: 0.84, d: 0.62, h: 0.5, ry: 0.1, wall: 1 },
]
/** Où se pose le village : x (dans le motif) et z de l'église. */
export const VILLAGE = { x0: 15.4, x1: 27.4, z0: -12.9, z1: -7.3 }
const CHURCH = { x: 21.0, z: -9.5 }

function Chalet({ w, d, h, wall }: House) {
  const roof = useMemo(() => gable(d + 0.34, w + 0.3, 0.3), [w, d])
  return (
    <group>
      <Part geo={rbox(w, h, d, 0.03)} m={V.wall[wall]} p={[0, h / 2, 0]} castShadow={false} />
      {/* le pignon boisé et les poutres */}
      <Part geo={rbox(w + 0.02, 0.06, d + 0.02, 0.02)} m={V.timber} p={[0, h * 0.62, 0]} castShadow={false} />
      <Part geo={roof} m={V.roof} p={[0, h - 0.02, 0]} rotation-y={Math.PI / 2} castShadow={false} />
      <Part geo={rbox(0.1, 0.22, 0.1, 0.02)} m={V.stone} p={[-w * 0.25, h + 0.28, -d * 0.1]} castShadow={false} />
      {/* deux fenêtres à volets sur la face +z, une sur la face +x */}
      {[-0.26, 0.26].map((k) => (
        <group key={k} position={[k * w, h * 0.5, d / 2]}>
          <Part geo={rbox(0.2, 0.2, 0.02, 0.01)} m={V.shutter} castShadow={false} />
          <Part geo={rbox(0.11, 0.15, 0.02, 0.006)} m={V.glass} p={[0, 0, 0.012]} castShadow={false} />
        </group>
      ))}
      <group position={[w / 2, h * 0.5, 0]} rotation-y={Math.PI / 2}>
        <Part geo={rbox(0.2, 0.2, 0.02, 0.01)} m={V.shutter} castShadow={false} />
        <Part geo={rbox(0.11, 0.15, 0.02, 0.006)} m={V.glass} p={[0, 0, 0.012]} castShadow={false} />
      </group>
      <Part geo={rbox(0.14, 0.26, 0.02, 0.01)} m={V.timber} p={[0, 0.13, d / 2 + 0.005]} castShadow={false} />
    </group>
  )
}

/** L'église : nef au toit d'ardoise, clocher carré à ouïes, bulbe doré et croix. */
function Church() {
  const nave = useMemo(() => gable(0.74, 1.3, 0.34), [])
  const bulb = useMemo(onion, [])
  const TW = 0.36, TH = 1.15
  return (
    <group scale={1.25}>
      <Part geo={rbox(1.3, 0.6, 0.62, 0.03)} m={V.wall[0]} p={[0, 0.3, 0]} castShadow={false} />
      <Part geo={nave} m={V.slate} p={[0, 0.58, 0]} rotation-y={Math.PI / 2} castShadow={false} />
      {/* les hautes fenêtres de la nef (faces +z) */}
      {[-0.35, 0, 0.35].map((x) => <Part key={x} geo={rbox(0.1, 0.28, 0.02, 0.012)} m={V.glass} p={[x, 0.34, 0.31]} castShadow={false} />)}
      <group position={[0.76, 0, 0]}>
        <Part geo={rbox(TW, TH, TW, 0.03)} m={V.wall[0]} p={[0, TH / 2, 0]} castShadow={false} />
        <Part geo={rbox(TW + 0.05, 0.05, TW + 0.05, 0.02)} m={V.stone} p={[0, TH * 0.78, 0]} castShadow={false} />
        {/* les ouïes du beffroi et le cadran */}
        {[0, 1].map((f) => (
          <group key={f} rotation-y={f * Math.PI / 2}>
            <Part geo={rbox(0.12, 0.22, 0.02, 0.01)} m={V.timber} p={[0, TH * 0.88, TW / 2]} castShadow={false} />
            <Part geo={cyl(0.07, 0.07, 0.02, 14)} m={V.gold} p={[0, TH * 0.6, TW / 2 + 0.005]} rotation-x={Math.PI / 2} castShadow={false} />
          </group>
        ))}
        <Part geo={rbox(TW + 0.04, 0.05, TW + 0.04, 0.02)} m={V.stone} p={[0, TH + 0.02, 0]} castShadow={false} />
        <Part geo={bulb} m={V.gold} p={[0, TH + 0.04, 0]} scale={[1.15, 1, 1.15]} castShadow={false} />
        <Part geo={cyl(0.008, 0.008, 0.16, 5)} m={V.gold} p={[0, TH + 0.78, 0]} castShadow={false} />
        <Part geo={cyl(0.007, 0.007, 0.09, 5)} m={V.gold} p={[0, TH + 0.8, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      </group>
    </group>
  )
}

/** Le village d'un motif : les maisons suivent la pente (`hy` donne la hauteur de la colline). */
export function Village({ hy, offset }: { hy: (x: number, z: number) => number; offset: number }) {
  return (
    <Static>
      <Evening />
      {[0, 1, 2].map((k) => (
        <group key={k} position-x={offset + k * 30}>
          {HOUSES.map((h, i) => (
            <group key={i} position={[h.x, hy(h.x, h.z) - 0.06, h.z]} rotation-y={h.ry}>
              <Chalet {...h} />
            </group>
          ))}
          <group position={[CHURCH.x - 0.6, hy(CHURCH.x, CHURCH.z) - 0.06, CHURCH.z]}>
            <Church />
          </group>
        </group>
      ))}
    </Static>
  )
}
export type { V3 }
