import { useEffect, useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Static } from '../../Static'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../../parts'
import { Foliage } from '../../nature/Foliage'
import { SkyFadeClock } from '../../outdoor'
import { OutdoorPrecip } from '../../objects/OutdoorPrecip'
import { GlowPoints } from '../../objects/GlowPoints'
import { greenhouse } from '../../../rooms/greenhouse'
import { C, Chateau } from './Chateau'
import { Fountain } from './Fountain'
import { Bandstand, BANDSTAND_LAMP_Y } from './Bandstand'
import { RoseArch, archLeaves, disposeArch } from './Arch'
import { ChimneySmoke, Butterflies } from './Life'
import { BUD, balusterGeo, disposeForms, hedgeGeo, lampCapGeo, lampPostGeo, lanternGeo, moundGeo, oakGeo, pagodaGeo, poplarGeo, urnGeo } from './forms'
import { GROUND, M } from './mats'

// Le dehors de la serre : un parc à l'anglaise, un soir de pluie dans la brume. La serre est au bout du parc : des haies taillées, des buis
// en pagode, de grands arbres (chêne, peuplier) d'une seule peau, des allées de gravier mouillé, des massifs fleuris où rôdent des papillons,
// des lampadaires de fonte qui s'allument, un kiosque à musique, une balustrade de pierre, et au fond le manoir de brique rose, ses cheminées
// qui fument. Tout se fond dans la brume. (Refait le 2026-12-02 : les arbres, les haies et les massifs sont des formes molles d'une seule peau
// à la silhouette marquée, les lampadaires et les urnes sont tournés ; les petites boules de feuillage en tas ont disparu.)

/** [x, z, échelle, forme (0 chêne, 1 peuplier), variante] : sur les côtés (ni devant la pièce, ni devant le château). */
const TREES: [number, number, number, number, number][] = [
  [-9.8, -1.3, 1.0, 0, 0], [-11.0, -5.8, 1.15, 0, 1], [-8.2, -10.6, 0.95, 1, 0], [11.0, -0.6, 0.95, 0, 2], [11.6, -8.4, 1.0, 1, 1], [12.0, -4.6, 0.8, 0, 3],
]
/** Les massifs : [x, z, largeur, profondeur, dominante 0 à 3] ; bancs : [x, z, sens] ; urnes : [x, z]. */
const BEDS: [number, number, number, number, number][] = [[9.1, 2.6, 2.2, 1.4, 0], [-8.6, 4.8, 2.0, 1.3, 1], [-0.6, -9.4, 1.8, 1.8, 2]]
const BENCHES: [number, number, 'x' | 'z'][] = [[0.9, -6.4, 'x'], [8.6, -2.8, 'z']]
const URNS: [number, number][] = [[6.7, -2.6], [-7.4, -3.0]]
/** Les haies : [x, z, longueur, sens] ; boules de buis : [x, z, rayon] ; buis en pagode : [x, z]. */
const HEDGES: [number, number, number, 'x' | 'z'][] = [[-3.6, -5.6, 5.4, 'x'], [5.0, -4.9, 4.4, 'x'], [-4.7, 1.6, 4.6, 'z'], [-4.7, -2.8, 3.0, 'z'], [5.8, 1.6, 3.4, 'z']]
const BALLS: [number, number, number][] = [[-3.5, -4.1, 0.42], [-1.2, -4.1, 0.42], [3.4, -3.8, 0.42], [4.6, 4.6, 0.4], [4.6, -1.2, 0.36], [-7.2, 3.6, 0.5], [7.0, 3.4, 0.5]]
const PAGODAS: [number, number, number][] = [[3.3, 7.9, 1.0], [5.5, 7.9, 1.0], [-6.2, 6.4, 0.9], [-8.9, 6.4, 0.9]]
// la lanterne de devant à droite reste hors de l'axe de la volière (en (4,8 ; 3,2), son mât passait devant elle à l'écran)
const LAMPS: V3[] = [[-3.6, 0, 3.3], [7.4, 0, 1.0], [-2.4, 0, -3.8], [4.6, 0, -3.6]]
const LAMP_TOP = 2.45 // le centre de la lanterne, au-dessus du pied
const KIOSK: V3 = [7.8, GROUND, -7.0]

function Evening() {
  useFrame(() => {
    const n = smooth(mood.night), k = Math.min(1, n + mood.rain * 0.25)
    C.glass.emissiveIntensity = 0.04 + n * 0.95 // les fenêtres du château s'allument le soir
    M.glow.opacity = k * 0.8
    M.lantern.emissiveIntensity = 0.1 + k * 1.1 // les lanternes s'allument (le soir, ou sous la pluie)
  })
  return null
}

/** Les cheminées du manoir qui fument : le bout de deux d'entre elles (voir Chateau.tsx pour leur place). */
const SMOKES: V3[] = [[-0.84, 6.5, -13.9], [3.33, 5.35, -12.8]]

export function Surroundings() {
  const lampHeads: V3[] = LAMPS.map(([x, , z]) => [x, LAMP_TOP, z])
  // les formes molles se calculent à la première visite et se libèrent à la dernière (voir `forms.ts`)
  useMemo(() => {
    archLeaves(); oakGeo(0); oakGeo(1); oakGeo(2); oakGeo(3); poplarGeo(0); poplarGeo(1); pagodaGeo()
    HEDGES.forEach(([, , len], i) => hedgeGeo(len, i))
    BEDS.forEach(([, , w, d], i) => moundGeo(w, d, i))
  }, [])
  useEffect(() => () => { disposeForms(); disposeArch() }, [])
  const glowPoints = useMemo(() => [...lampHeads.map(([x, y, z]): V3 => [x, y + GROUND, z]), [KIOSK[0], KIOSK[1] + BANDSTAND_LAMP_Y, KIOSK[2]] as V3], []) // eslint-disable-line react-hooks/exhaustive-deps
  const glowKey = glowPoints.flat().join(',')
  return (
    <>
      <SkyFadeClock room={greenhouse} />
      <Evening />
      <mesh position={[0, GROUND, 0]} rotation-x={-Math.PI / 2} material={M.grass} receiveShadow raycast={noRay}>
        <planeGeometry args={[34, 34]} />
      </mesh>
      <Static>
        {/* les allées de gravier mouillé : devant la serre, le long de sa gauche, puis vers le fond */}
        <Part geo={rbox(2.0, 0.03, 12, 0.012)} m={M.gravel} p={[4.4, GROUND + 0.015, 2.6]} castShadow={false} />
        <Part geo={rbox(13, 0.03, 1.8, 0.012)} m={M.gravel} p={[-1.0, GROUND + 0.015, 5.0]} castShadow={false} />
        <Part geo={rbox(1.8, 0.03, 9, 0.012)} m={M.gravel} p={[-4.8, GROUND + 0.015, -6.2]} castShadow={false} />
        {/* le soubassement du parc autour de la serre : une marge de pierre */}
        <Part geo={rbox(7.2, 0.1, 7.2, 0.04)} m={M.stone} p={[-0.07, GROUND + 0.05, -0.07]} castShadow={false} />
        {/* la balustrade de pierre qui ferme le parterre, derrière à droite : balustres tournés, main courante, soubassement */}
        {Array.from({ length: 7 }, (_, i) => (
          <Part key={i} geo={balusterGeo()} m={M.stone} p={[1.2 + i * 0.7, GROUND + 0.06, -7.4]} castShadow={false} />
        ))}
        <Part geo={rbox(5.0, 0.1, 0.24, 0.03)} m={M.stone} p={[3.5, GROUND + 0.82, -7.4]} castShadow={false} />
        <Part geo={rbox(5.0, 0.07, 0.28, 0.03)} m={M.stone} p={[3.5, GROUND + 0.04, -7.4]} castShadow={false} />
        {[1.0, 5.9].map((x) => <Part key={x} geo={rbox(0.3, 0.9, 0.3, 0.05)} m={M.stoneLight} p={[x, GROUND + 0.45, -7.4]} castShadow={false} />)}
        {[1.0, 5.9].map((x) => <Part key={x + 'c'} geo={SPH} m={M.stoneLight} p={[x, GROUND + 1.0, -7.4]} scale={[0.14, 0.12, 0.14]} castShadow={false} />)}
        {/* les haies taillées (une seule peau : un cœur et une rangée de bosses inégales), les buis en pagode, les boules de buis */}
        {HEDGES.map(([x, z, len, dir], i) => <Part key={i} geo={hedgeGeo(len, i)} m={M.crown} p={[x, GROUND, z]} rotation-y={dir === 'x' ? 0 : Math.PI / 2} castShadow={false} />)}
        {PAGODAS.map(([x, z, k], i) => (
          <group key={i}>
            <Part geo={urnGeo()} m={M.stone} p={[x, GROUND, z]} scale={0.5 * k} castShadow={false} />
            <Part geo={pagodaGeo()} m={M.crown} p={[x, GROUND + 0.26 * k, z]} scale={k} castShadow={false} />
          </group>
        ))}
        {BALLS.map(([x, z, r], i) => (
          <group key={i}>
            <Part geo={cyl(0.12, 0.14, 0.2, 10)} m={M.stone} p={[x, GROUND + 0.1, z]} castShadow={false} />
            <Foliage v={i} p={[x, GROUND + 0.2, z]} s={[r, r, r]} m={M.hedgeLight} style="clipped" shadow={false} />
          </group>
        ))}
        {/* les arbres : chênes (houppier de dix gros volumes) et peupliers (une flamme haute), la peau en couleurs de sommets */}
        {TREES.map(([x, z, k, kind, v], i) => (
          <Part key={i} geo={kind ? poplarGeo(v) : oakGeo(v)} m={M.crown} p={[x, GROUND, z]} scale={k} rotation-y={i * 1.7} castShadow={false} />
        ))}
        {/* les massifs : bordure de pierre, terre, monticule de feuillage, et de grosses fleurs rondes en touffes (rose, jaune, crème, lilas) */}
        {BEDS.map(([x, z, w, d, f], i) => (
          <group key={i}>
            <Part geo={rbox(w, 0.16, d, 0.06)} m={M.stone} p={[x, GROUND + 0.08, z]} castShadow={false} />
            <Part geo={rbox(w - 0.22, 0.04, d - 0.22, 0.015)} m={M.soil} p={[x, GROUND + 0.17, z]} castShadow={false} />
            <Part geo={moundGeo(w, d, i)} m={M.crown} p={[x, GROUND + 0.17, z]} castShadow={false} />
            {Array.from({ length: Math.min(16, Math.max(8, Math.round(w * d * 4))) }, (_, k) => {
              const u = ((k * 0.7549 + i * 0.3) % 1) - 0.5, v = ((k * 0.5698 + 0.17) % 1) - 0.5 // suite R2 : une 2D bien répartie
              const r = 0.1 + 0.03 * ((k * 3) % 3)
              return <Part key={k} geo={BUD} m={[M.bloomA, M.bloomB, M.bloomC, M.bloomD][(k + f) % 4]} p={[x + u * (w - 0.5), GROUND + 0.4 + 0.07 * ((k * 5) % 3), z + v * (d - 0.5)]} scale={[r, r * 0.85, r]} castShadow={false} />
            })}
          </group>
        ))}
        {/* les bancs de pierre, le dossier côté fond */}
        {BENCHES.map(([x, z, dir], i) => (
          <group key={i} position={[x, GROUND, z]} rotation-y={dir === 'x' ? 0 : Math.PI / 2}>
            <Part geo={rbox(1.5, 0.1, 0.46, 0.04)} m={M.stone} p={[0, 0.42, 0]} castShadow={false} />
            <Part geo={rbox(0.14, 0.4, 0.4, 0.04)} m={M.stone} p={[-0.62, 0.2, 0]} castShadow={false} />
            <Part geo={rbox(0.14, 0.4, 0.4, 0.04)} m={M.stone} p={[0.62, 0.2, 0]} castShadow={false} />
            <Part geo={rbox(1.4, 0.34, 0.08, 0.03)} m={M.stone} p={[0, 0.7, -0.2]} castShadow={false} />
            {[-0.6, 0.6].map((dx) => <Part key={dx} geo={rbox(0.1, 0.22, 0.06, 0.02)} m={M.stone} p={[dx, 0.52, -0.2]} castShadow={false} />)}
          </group>
        ))}
        {/* les urnes de pierre tournées sur leur socle, une touffe dedans */}
        {URNS.map(([x, z], i) => (
          <group key={i} position={[x, GROUND, z]}>
            <Part geo={rbox(0.5, 0.3, 0.5, 0.05)} m={M.stone} p={[0, 0.15, 0]} castShadow={false} />
            <Part geo={urnGeo()} m={M.stoneLight} p={[0, 0.3, 0]} scale={1.15} castShadow={false} />
            <Foliage v={i} p={[0, 0.88, 0]} s={[0.3, 0.26, 0.3]} m={i ? M.hedgeLight : M.hedge} style="clipped" shadow={false} />
          </group>
        ))}
        {/* les lampadaires de fonte tournés : pied cannelé, bagues, colonne qui s'effile, lanterne à six pans, toit pointu et bouton */}
        {LAMPS.map(([x, , z], i) => (
          <group key={i} position={[x, GROUND, z]}>
            <Part geo={lampPostGeo()} m={M.iron} castShadow={false} />
            <Part geo={lanternGeo()} m={M.lantern} p={[0, LAMP_TOP, 0]} castShadow={false} />
            <Part geo={lampCapGeo()} m={M.iron} p={[0, LAMP_TOP + 0.15, 0]} castShadow={false} />
            <Part geo={SPH} m={M.gold} p={[0, LAMP_TOP + 0.47, 0]} scale={0.04} castShadow={false} />
          </group>
        ))}
        {/* la treille de roses sur l'allée de devant */}
        <RoseArch at={[-3.0, 0, 5.0]} />
        {/* le kiosque à musique au fond à droite, le manoir tout au fond */}
        <Bandstand at={KIOSK} />
        <Chateau />
      </Static>
      {glowPoints.slice(0, lampHeads.length).map((p, i) => (
        <sprite key={i} position={p} scale={1.6} material={M.glow} raycast={noRay} renderOrder={4} />
      ))}
      <sprite position={glowPoints[glowPoints.length - 1]} scale={1.9} material={M.glow} raycast={noRay} renderOrder={4} />
      {/* la fontaine du parc, à gauche : interactive (son `fountain`), donc hors du <Static> */}
      <Fountain at={[-7.2, GROUND, 0.0]} />
      {SMOKES.map((p, i) => <ChimneySmoke key={i} at={p} every={2.1 + i * 0.5} />)}
      <Butterflies />
      <GlowPoints key={glowKey} points={glowPoints} color={0xffd490} size={0.6} level={() => M.glow.opacity} />
      <OutdoorPrecip ground={GROUND} area={[-13, 13, -12, 12]} />
    </>
  )
}
