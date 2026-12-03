import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { BoxGeometry, type BufferGeometry } from 'three'
import { mood, reduceMotion, useParticles } from '../../anim'
import { Part, cyl, rbox, worldUV } from '../../parts'
import { mistTex } from '../../textures'
import { Buttes } from './Mesa'
import { groundY } from './ground'
import { arch, dome, tower, type TowerSpec } from './ksarGeo'
import { O } from './materials'

// Le ksar du fond : un village fortifié de pisé, pâle et lointain (fondu large, pour les coins du haut des grands écrans). Un donjon à parapet creux et
// sa tourelle, quatre tours qui s'effilent (carrés arrondis tournés au tour, `ksarGeo.ts`), un minaret blanchi à dôme derrière, des maisons étagées à toit
// plat, une enceinte basse crénelée et sa porte en arc. Fenêtres en arc et frise de losanges peintes (`ksarTex.ts`), rondins de palmier qui dépassent sous les
// corniches, créneaux en dents ; un filet de fumée monte d'un four. La nuit, quelques fenêtres s'allument (`emissiveMap`). Au sol, rien ne flotte : chaque
// bâtiment s'enfonce de 0,4 dans le sable (le pied de la tour s'évase et se poudre de sable).

const AT: [number, number] = [-11.2, 3.4]
const RY = 0.74
const MERLON = new BoxGeometry(0.3, 0.3, 0.3)

interface B extends TowerSpec {
  /** Position locale (dans le repère du village) et hauteur du pied au-dessus du sol local. */
  x: number
  z: number
  y?: number
  /** Rondins sous la corniche sur les faces vues, créneaux en dents sur le parapet. */
  beams?: boolean
  teeth?: boolean
  /** Un dôme blanchi au sommet (le minaret). */
  lantern?: boolean
}

const BUILDINGS: B[] = [
  // le donjon et sa tourelle
  { x: 0, z: 0, rx: 1.9, rz: 1.45, h: 2.8, taper: 0.92, p: 8, tone: 0xfff0e4, beams: true },
  { x: 0.5, z: -0.2, y: 2.84, rx: 0.78, rz: 0.7, h: 0.95, taper: 0.9, p: 6, tone: 0xf8e6d4, beams: false },
  // quatre tours qui s'effilent
  { x: -2.8, z: 0.6, rx: 0.98, rz: 0.98, h: 4.8, taper: 0.76, p: 4.6, tone: 0xffffff, teeth: true },
  { x: 3.1, z: -0.5, rx: 0.86, rz: 0.86, h: 4.0, taper: 0.78, p: 4.6, tone: 0xffeedf, teeth: true },
  { x: -5.0, z: -1.2, rx: 0.98, rz: 0.98, h: 3.2, taper: 0.8, p: 4.6, tone: 0xf6e2d0, teeth: true },
  { x: 3.9, z: 3.0, rx: 0.8, rz: 0.8, h: 3.0, taper: 0.8, p: 4.6, tone: 0xffffff, teeth: true },
  // les maisons étagées et un grenier rond
  { x: 1.3, z: 2.5, rx: 1.25, rz: 0.92, h: 1.9, taper: 0.95, p: 8, tone: 0xf8e8d8, beams: true },
  { x: -1.6, z: -2.6, rx: 1.35, rz: 0.88, h: 2.3, taper: 0.95, p: 8, tone: 0xf2dcc8, beams: true },
  { x: -3.8, z: 2.6, rx: 0.78, rz: 0.78, h: 2.2, taper: 0.86, p: 2.4, tone: 0xfff2e6, parapet: 0, beams: false },
  // le minaret, derrière : fin et haut, dôme blanc
  { x: 1.4, z: -3.5, rx: 0.46, rz: 0.46, h: 6.0, taper: 0.8, p: 4, tone: 0xfff6ea, parapet: 0.0, beams: false, lantern: true },
]

/** Un pied de bâtiment : la hauteur du sol à son centre, un peu plus bas que le sol de l'angle le plus bas (pas de fente sous la tour). */
function base(b: B) {
  const c = Math.cos(RY), s = Math.sin(RY)
  const wx = AT[0] + b.x * c + b.z * s, wz = AT[1] - b.x * s + b.z * c
  return { wx, wz, wy: groundY(wx, wz) }
}

const MINARET_DOME = dome(0.36, 0.95)

function Building({ b, geo }: { b: B; geo: BufferGeometry }) {
  const dm = MINARET_DOME
  const beams = useMemo(() => {
    if (!b.beams) return []
    const out: { x: number; z: number; ax: 'x' | 'z' }[] = []
    // sous la corniche, sur la face +z (vers nous) et la face +x : des rondins tous les 0,5
    for (let k = -b.rx + 0.3; k < b.rx - 0.2; k += 0.5) out.push({ x: k * 0.98, z: b.rz * 1.0, ax: 'z' })
    for (let k = -b.rz + 0.3; k < b.rz - 0.2; k += 0.5) out.push({ x: b.rx * 1.0, z: k * 0.98, ax: 'x' })
    return out
  }, [b])
  const teeth = useMemo(() => {
    if (!b.teeth) return []
    const top = (b.taper ?? 0.82) * 1.08 - 0.08
    return Array.from({ length: 12 }, (_, i) => {
      const a = (i / 12) * Math.PI * 2 + 0.26
      // sur la superellipse du parapet, un peu en retrait de la paroi
      const k = (Math.abs(Math.cos(a)) ** (b.p ?? 4.5) + Math.abs(Math.sin(a)) ** (b.p ?? 4.5)) ** (-1 / (b.p ?? 4.5))
      return [Math.cos(a) * k * b.rx * top, Math.sin(a) * k * b.rz * top, a] as const
    })
  }, [b])
  const { wx, wz, wy } = base(b)
  return (
    <group position={[wx, wy + (b.y ?? 0), wz]} rotation-y={RY}>
      <Part geo={geo} m={O.ksarWall} castShadow={false} />
      {beams.map((q, i) => (
        <Part key={i} geo={cyl(0.045, 0.045, 0.36, 6)} m={O.barkFar} p={[q.x + (q.ax === 'x' ? 0.1 : 0), b.h - 0.34, q.z + (q.ax === 'z' ? 0.1 : 0)]} rotation-z={q.ax === 'x' ? Math.PI / 2 : 0} rotation-x={q.ax === 'z' ? Math.PI / 2 : 0} castShadow={false} />
      ))}
      {b.lantern && (
        <>
          <Part geo={cyl(0.3, 0.34, 0.5, 14)} m={O.ksar} p={[0, b.h + 0.28, 0]} castShadow={false} />
          <Part geo={dm} m={O.chalk} p={[0, b.h + 0.52, 0]} castShadow={false} />
        </>
      )}
      {teeth.map(([px, pz, a], i) => (
        <Part key={`t${i}`} geo={MERLON} m={O.ksarCap} p={[px, b.h + 0.16, pz]} rotation-y={-a} castShadow={false} />
      ))}
    </group>
  )
}

/** L'enceinte basse devant (face +z) avec sa porte, et les rampes d'escalier qui montent aux toits. */
function Wall() {
  const arc = useMemo(() => arch(0.82, 1.1), [])
  useEffect(() => () => arc.dispose(), [arc])
  const c = Math.cos(RY), s = Math.sin(RY)
  const at = (x: number, z: number) => [AT[0] + x * c + z * s, AT[1] - x * s + z * c] as const
  const [gx, gz] = at(1.5, 4.5)
  const segs: [number, number][] = [[-0.85, 2.6], [3.0, 1.5]]
  return (
    <>
      {segs.map(([x, w], i) => {
        const [wx, wz] = at(x, 4.5)
        return (
          <group key={i} position={[wx, groundY(wx, wz) - 0.2, wz]} rotation-y={RY}>
            <Part geo={worldUV(rbox(w, 1.45, 0.5, 0.07), 3.2)} m={O.ksar} p={[0, 0.72, 0]} castShadow={false} />
            <Part geo={rbox(w + 0.12, 0.14, 0.62, 0.05)} m={O.ksarCap} p={[0, 1.5, 0]} castShadow={false} />
            {Array.from({ length: Math.floor(w / 0.55) }, (_, k) => -w / 2 + 0.3 + k * 0.55).map((px) => <Part key={px} geo={MERLON} m={O.ksarCap} p={[px, 1.72, 0]} castShadow={false} />)}
          </group>
        )
      })}
      {/* la porte : un massif d'entrée, l'arche sombre dedans (en saillie de 0,03 : elle ne grésille pas sur le mur) */}
      <group position={[gx, groundY(gx, gz) - 0.2, gz]} rotation-y={RY}>
        <Part geo={worldUV(rbox(1.7, 1.9, 0.62, 0.07), 3.2)} m={O.ksar} p={[0, 0.95, 0]} castShadow={false} />
        <Part geo={rbox(1.82, 0.14, 0.72, 0.05)} m={O.ksarCap} p={[0, 1.96, 0]} castShadow={false} />
        <Part geo={arc} m={O.ksarDark} p={[0, 0.2, 0.34]} castShadow={false} />
        <Part geo={arch(1.02, 1.36)} m={O.ksarCap} p={[0, 0.17, 0.325]} castShadow={false} />
      </group>
    </>
  )
}

/** Le marabout : un cube blanchi sous un dôme, loin devant à gauche sur une butte, avec sa petite porte. Posé seul, il dit qu'on est dans un désert habité. */
function Marabout() {
  const g = useMemo(() => ({ dome: dome(0.82) }), [])
  useEffect(() => () => g.dome.dispose(), [g])
  const x = -6.4, z = 8.6, y = groundY(x, z) - 0.12
  return (
    <group position={[x, y, z]} rotation-y={0.78}>
      <Part geo={rbox(1.45, 1.15, 1.45, 0.1)} m={O.chalk} p={[0, 0.58, 0]} castShadow={false} />
      <Part geo={g.dome} m={O.chalk} p={[0, 1.1, 0]} castShadow={false} />
      <Part geo={rbox(0.5, 0.78, 0.04, 0.02)} m={O.ksarDark} p={[0, 0.4, 0.74]} castShadow={false} />
      <Part geo={rbox(0.26, 0.26, 0.04, 0.02)} m={O.ksarDark} p={[0.45, 0.78, 0.74]} castShadow={false} />
    </group>
  )
}

/** Un filet de fumée d'un four du village : des volutes grises qui montent et s'étalent (couleur tenue pour le jour ou la nuit à l'émission). */
function Smoke() {
  const puffs = useParticles(), since = useRef(0)
  const o = useMemo(() => {
    const b = BUILDINGS[0], { wx, wz, wy } = base(b)
    return [wx + 0.9, wy + b.h + 0.8, wz - 0.3] as const
  }, [])
  useFrame((_, dt) => {
    if (reduceMotion) return
    since.current += Math.min(dt, 0.05)
    if (since.current > 1.5) {
      since.current = 0
      puffs.emit(mistTex, o[0] + (Math.random() - 0.5) * 0.06, o[1], o[2], { size: 0.5, life: 8, vy: 0.3, sway: 0.28, grow: 2.4, peak: 0.2, soft: true, color: mood.night > 0.5 ? 0x535a86 : 0xd8c4a8 })
    }
  })
  return <group ref={puffs.group} />
}

export function Far() {
  const geos = useMemo(() => BUILDINGS.map(tower), [])
  useEffect(() => () => geos.forEach((g) => g.dispose()), [geos])
  return (
    <>
      {BUILDINGS.map((b, i) => <Building key={i} b={b} geo={geos[i]} />)}
      <Wall />
      <Marabout />
      <Buttes />
    </>
  )
}

/** La fumée n'est pas immobile : à poser hors du `<Static>`. */
export { Smoke }
