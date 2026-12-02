import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, SphereGeometry } from 'three'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Batch, Part } from '../../parts'
import { Static } from '../../Static'
import { cloudBumps, cloudItems } from './clouds'
import { CLOUD, CLOUD_LOOK, K } from './materials'
import { Rainbow } from './Rainbow'
import { Plushies, Balloons, garland } from './Toys'
import { Islet } from './Islet'
import { Precip } from './Precip'
import { Drifters } from './Drifters'

// Une boule de nuage lisse (22 × 15 pans : à 10 × 7, les facettes se voyaient sur les plus grosses, au premier plan).
const LUMP = new SphereGeometry(1, 22, 15)
// les petites bosses du chou-fleur : moins de pans (elles sont petites et nombreuses)
const BUMP = new SphereGeometry(1, 16, 11)
const RIM_DAY = new Color(0xfff2e2), RIM_NIGHT = new Color(0xb7b2ff), UNDER_DAY = new Color(0xdcd2f2), UNDER_NIGHT = new Color(0xc4bcec)
const GLOW = [K.hill, K.under, K.wall, K.roofRose, K.roofMint, K.leaf, K.door, K.balloonPink, K.balloonMint, K.balloonButter]
for (const m of GLOW) m.emissive.copy(m.color)

/**
 * Le dehors de la chambre : elle flotte sur un banc de nuages au milieu d'un ciel doux, avec une lune et des étoiles en peluche,
 * une guirlande de petits nuages, un arc-en-ciel discret, des ballons, et l'îlot du village que la fenêtre montre au loin.
 * La pluie et la neige tombent autour (jamais dans la chambre) ; la nuit, tout se teinte d'indigo et de petites lueurs scintillent.
 */
export function Surroundings() {
  const { items, bumps, geos } = useMemo(() => {
    const g = garland(), base = cloudItems()
    return { items: [...base, ...g.flags], bumps: cloudBumps([...base, ...g.flags]), geos: g.geos }
  }, [])
  useFrame(() => {
    const n = smooth(mood.night), r = Math.max(mood.rain, mood.snow * 0.5)
    const c = K.cloud.color
    c.copy(CLOUD.day).lerp(CLOUD.rain, r * 0.9).lerp(CLOUD.storm, mood.storm * 0.8).lerp(CLOUD.night, n)
    K.cloud.emissive.copy(CLOUD.emDay).lerp(CLOUD.emNight, n)
    K.cloud.emissiveIntensity = 0.08 - r * 0.03 + n * 0.08
    // le liseré : crème doré le jour, lilas froid la nuit, presque éteint sous la pluie ; le dessous lilas fonce un peu la nuit
    CLOUD_LOOK.uCloudRim.value.copy(RIM_DAY).lerp(RIM_NIGHT, n)
    CLOUD_LOOK.uCloudRimK.value = (0.16 - n * 0.06) * (1 - r * 0.7)
    CLOUD_LOOK.uCloudUnder.value.copy(UNDER_DAY).lerp(UNDER_NIGHT, n)
    // l'arc-en-ciel : tendre le jour, une lueur la nuit, effacé sous l'orage et la neige
    K.rainbow.opacity = 0.9 * (1 - n * 0.65) * (1 - mood.storm) * (1 - Math.min(1, mood.snow * 1.3)) * (1 - r * 0.15)
    K.win.emissiveIntensity = n * 0.95
    // la nuit, ce qui est loin garde un peu de sa couleur (la lune l'éclaire) : un léger éclat propre
    for (const m of GLOW) m.emissiveIntensity = 0.04 + n * 0.22
  })
  return (
    <>
      <Static>
        <Batch geo={LUMP} m={K.cloud} items={items} />
        <Batch geo={BUMP} m={K.cloud} items={bumps} />
        {geos.map((g, i) => <Part key={i} geo={g} m={K.thread} castShadow={false} receiveShadow={false} />)}
        <Islet />
      </Static>
      <Rainbow />
      <Plushies />
      <Balloons />
      <Precip />
      <Drifters />
    </>
  )
}
