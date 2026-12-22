import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color } from 'three'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { preloadGlb } from '../../glb'
import { Part } from '../../parts'
import { Static } from '../../Static'
import { useVerts } from '../baked'
import { CLOUD, CLOUD_LOOK, K } from './materials'
import { Rainbow } from './Rainbow'
import { Plushies, Balloons, garland } from './Toys'
import { Islet } from './Islet'
import { Precip } from './Precip'
import { Drifters } from './Drifters'

// Les nuages (le banc qui porte la chambre, les bancs de côté, ceux du fond et la guirlande) sont un seul modèle Blender, fondu en peaux
// lisses (scripts/blender/bedroom/sky.py) : trois fois moins de triangles que les boules d'avant, et plus d'intersections visibles.
preloadGlb('bedroom', ['clouds'])
const RIM_DAY = new Color(0xfff2e2), RIM_NIGHT = new Color(0xb7b2ff), UNDER_DAY = new Color(0xdcd2f2), UNDER_NIGHT = new Color(0xc4bcec)
const GLOW = [K.balloonPink, K.balloonMint, K.balloonButter]
for (const m of GLOW) m.emissive.copy(m.color)

/**
 * Le dehors de la chambre : elle flotte sur un banc de nuages au milieu d'un ciel doux, avec une lune et des étoiles en peluche,
 * une guirlande de petits nuages, un arc-en-ciel discret, des ballons, et l'îlot du village que la fenêtre montre au loin.
 * La pluie et la neige tombent autour (jamais dans la chambre) ; la nuit, tout se teinte d'indigo et de petites lueurs scintillent.
 */
export function Surroundings() {
  const clouds = useVerts('clouds'), geos = useMemo(garland, [])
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
    K.toy.emissiveIntensity = 0.05 + n * 0.24
    for (const m of GLOW) m.emissiveIntensity = 0.04 + n * 0.22
  })
  return (
    <>
      <Static>
        <Part geo={clouds} m={K.cloud} castShadow={false} />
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
