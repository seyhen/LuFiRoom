import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { PlaneGeometry, type Group, type Mesh } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { smooth } from '../../math'
import { WX, clearOf, dn, hex, rgb, weathered, whiteout } from '../paint'
import { snowTop } from '../snowTop'
import { Part, SPH, SPH_LO } from '../parts'
import { mood, useSquash } from '../anim'
import { useToy } from './models'
import { R } from './materials'

// [x, z, largeur, profondeur, hauteur, graine des fenêtres] : la rangée proche derrière le parapet du fond, trois tours à gauche, puis la rangée
// lointaine. Les masses, piliers, corniches et couronnes viennent de Blender (scripts/blender/roof/skyline.py, mêmes nombres) ; ici, les fenêtres.
const TOWERS: [number, number, number, number, number, number][] = [
  [-2.55, -3.85, 1.3, 0.6, 3.1, 0], [-1.4, -3.9, 0.9, 0.6, 3.9, 1], [-0.4, -3.8, 1.05, 0.55, 2.5, 2],
  [0.6, -3.95, 0.85, 0.6, 4.2, 3], [1.6, -3.8, 1.05, 0.55, 2.2, 4], [2.45, -3.85, 1.1, 0.6, 3.3, 5],
  [-3.85, -0.25, 0.6, 1.15, 2.5, 20], [-3.85, 1.05, 0.6, 1.1, 1.85, 21], [-3.85, 2.3, 0.6, 1.2, 2.9, 22],
  [-2.1, -4.75, 1.3, 0.5, 4.6, 10], [-0.95, -4.8, 0.9, 0.5, 5.1, 11], [1.25, -4.75, 1.1, 0.5, 4.8, 12], [1.95, -4.7, 0.9, 0.5, 3.9, 13],
]

/** Un plan de fenêtres à la taille de la façade : la grille garde la même échelle partout (un étage ≈ 0.1). */
function windowsGeo(w: number, h: number, seed: number) {
  const g = new PlaneGeometry(w - 0.12, h - 0.2)
  const uv = g.attributes.uv
  for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (w / 0.55) + seed * 0.37, uv.getY(i) * (h / 0.62) + seed * 0.21)
  return g
}

/** Toutes les fenêtres de la ville en un seul maillage (transparentes : `<Static>` ne les fusionnerait pas). */
const windows = mergeGeometries(TOWERS.flatMap(([x, z, w, d, h, seed]) => [
  windowsGeo(w, h, seed).translate(x, h / 2 - 0.05, z + d / 2 + 0.005),
  windowsGeo(d, h, seed + 3).rotateY(Math.PI / 2).translate(x + w / 2 + 0.005, h / 2 - 0.05, z),
]))!

/**
 * La ville autour du toit : deux rangées de tours derrière le parapet du fond, d'autres à gauche. Leurs fenêtres s'allument
 * le soir, la flèche clignote en rouge, la lune se lève. On la touche pour entendre la ville.
 */
// Sous la neige, les toits, corniches et gradins blanchissent (voir snowTop.ts, et `R.city` dans materials.ts) ; les façades restent nues.
snowTop(R.far)
const FAR_TINT = hex('#' + R.far.color.getHexString())

export function Skyline() {
  const g = useRef<Group>(null!), beacon = useRef<Mesh>(null!), moon = useRef<Mesh>(null!)
  useSquash('city', g)
  useFrame(({ clock }) => {
    const n = smooth(mood.night), w = { n, r: smooth(mood.rain), s: smooth(mood.snow), st: smooth(mood.storm) }
    R.windows.emissiveIntensity = 0.08 + n * 1.0
    // la lune se cache derrière la pluie, l'orage ou la neige
    R.moon.opacity = n * clearOf(w) ** 2
    // les tours du fond : plus sombres sous l'orage, effacées dans le blanc par la tempête de neige
    R.far.color.setStyle(rgb(weathered(FAR_TINT, { ...w, n: 0 }, 1)))
    const wo = whiteout(w)
    if (wo > 0) R.far.emissive.setStyle(rgb(dn(WX.haze, n))).multiplyScalar(wo * 0.12)
    else R.far.emissive.setRGB(0, 0, 0)
    beacon.current.visible = Math.sin(clock.elapsedTime * 2.2) > 0.3
  })
  return (
    <>
      <mesh ref={moon} geometry={SPH} material={R.moon} scale={0.34} position={[1.2, 6.1, -4.6]} />
      {/* Le groupe se pose au pied de la ville (milieu de la rangée du fond) : le rebond de clic l'agrandit autour de ce point, pas autour de l'origine du monde. */}
      <group ref={g} position={[0, 0, -5]} userData={{ id: 'city' }}>
        <group position={[0, 0, 5]}>
          <Part geo={useToy('skyline')} m={R.city} castShadow={false} />
          <Part geo={useToy('skyline_far')} m={R.far} castShadow={false} />
          <mesh geometry={windows} material={R.windows} />
          <mesh ref={beacon} geometry={SPH_LO} material={R.beacon} scale={0.05} position={[0.6, 5.87, -3.95]} />
        </group>
      </group>
    </>
  )
}
