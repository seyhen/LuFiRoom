import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, Float32BufferAttribute, NoColorSpace, type BufferGeometry, type Material, type MeshPhysicalMaterial, type MeshPhysicalMaterialParameters } from 'three'
import { smooth } from '../../math'
import { mood } from '../anim'
import { far, skin } from '../materials'
import { preloadGlb, useGlb, useGlbSkin, useNightGlow } from '../glb'
import { skyFade } from '../outdoor'
import { snowTop } from '../snowTop'
import { C } from './isle'
import { sway } from './sway'

// Les modèles Blender de la plage (scripts/blender/beach/*.py → public/models/beach/*.glb, voir docs/BLENDER.md). Deux familles :
// - les meubles et les grands ensembles, à texture cuite (bois, osier, tissu) : `useBeachModel`, une matière par modèle ;
// - tout le reste en couleurs de sommets (ombre et arêtes cuites dedans) : `useBeachGeo`, posé avec une des matières partagées `V`, si
//   bien que `<Static>` fond des dizaines d'objets en un seul tracé et qu'aucune texture n'est chargée.

export const BAKED = ['daybed', 'egg', 'peacock', 'ukulele', 'coffeetable', 'lounge', 'cooler', 'deckchair', 'parasol', 'sandcastle', 'rowboat', 'skiff', 'leftset', 'floorset', 'pier'] as const
export const PLAIN = ['walldecor', 'tabletop', 'lampbase', 'chimes_top', 'chime_a', 'chime_b', 'rainstick', 'kentia', 'monstera', 'pothos', 'palm', 'driftwood', 'shell', 'starfish', 'rocks', 'rocks_moss', 'rocks_sea', 'sail_cream', 'sail_coral', 'isle_jungle', 'isle_atoll', 'isle_stack', 'isle_dry', 'isle_twin', 'isle_bar'] as const
export type BakedName = (typeof BAKED)[number]
export type PlainName = (typeof PLAIN)[number]
preloadGlb('beach', [...BAKED, ...PLAIN])

/** Rotin, osier, tissu et bois d'une même pièce : mat, un peu de velours (le moteur ajoute l'éclat). */
export const WICKER: MeshPhysicalMaterialParameters = { roughness: 0.72, clearcoat: 0.12, sheen: 0.25, sheenRoughness: 0.6 }
export const WOODY: MeshPhysicalMaterialParameters = { roughness: 0.6, clearcoat: 0.2, sheen: 0.05 }

// Un matériau par modèle, gardé pour la vie de l'application comme ceux de materials.ts : ni fuite au retour dans la pièce, ni copie.
const baked = new Map<string, MeshPhysicalMaterial>()

/**
 * Un modèle à texture cuite : sa géométrie (partagée) et sa matière. Le cuit est en hex bruts et le moteur n'a pas de gestion des
 * couleurs : l'image se lit sans conversion (sinon tout sort plus sombre et plus saturé). `lift` rend ce que l'occlusion cuite assombrit.
 * La nuit, le modèle luit de sa propre texture (`useNightGlow`).
 */
export function useBeachModel(name: BakedName, o: MeshPhysicalMaterialParameters = WICKER, lift = 1.12) {
  const { geo, map, normalMap } = useGlbSkin('beach', name)
  const m = useMemo(() => {
    let m = baked.get(name)
    if (!m) {
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      m = skin({ map, normalMap, vertexColors: false, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.03, ...o })
      baked.set(name, m)
    }
    return m
  }, [name, map, normalMap]) // eslint-disable-line react-hooks/exhaustive-deps
  useNightGlow(m, 0.03, 0.13)
  return [geo, m] as const
}

const uGlow = { value: 0.03 }
/** La lueur de nuit des couleurs de sommets : la matière luit de sa propre couleur. S'applique après `snowTop` et `skyFade` (garde ce qu'ils ont mis). */
function glow<T extends Material>(m: T): T {
  const prev = m.onBeforeCompile
  m.onBeforeCompile = (sh, r) => {
    prev?.call(m, sh, r)
    sh.uniforms.uGlow = uGlow
    sh.fragmentShader = sh.fragmentShader
      .replace('void main() {', 'uniform float uGlow;\nvoid main() {')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n        totalEmissiveRadiance += diffuseColor.rgb * uGlow;')
  }
  const key = m.customProgramCacheKey
  m.customProgramCacheKey = () => `${key.call(m)}beachGlow`
  return m
}

const plain = (roughness: number) => far(0xffffff, { vertexColors: true, roughness })
const at = (r0: number, r1: number) => ({ c: [C.x, C.z] as [number, number], r0, r1 })

/** Les matières des modèles en couleurs de sommets : l'intérieur, le sable, les palmiers (vent et neige), les rochers, le large et ses deux fondus. */
export const V = {
  deco: glow(skin({ roughness: 0.6, clearcoat: 0.28, sheen: 0.12 })),
  leaf: glow(skin({ roughness: 0.42, clearcoat: 0.5, sheen: 0.1 })),
  sand: glow(plain(0.62)),
  palm: glow(sway(snowTop(plain(0.5), 0.8), 0.16)),
  rock: glow(snowTop(plain(0.62), 0.9)),
  boat: skyFade(plain(0.6), at(11, 20)),
  isle: skyFade(plain(0.82), at(9.5, 17.5)),
  isleFar: skyFade(plain(0.82), at(12, 22)),
}

/** Fait monter la lueur des modèles avec la nuit. Une seule fois dans la pièce. */
export function PlainGlow() {
  useFrame(() => void (uGlow.value = 0.03 + smooth(mood.night) * 0.13))
  return null
}

const plains = new Map<string, BufferGeometry>()
/** La couronne du palmier (palm.py) : son coeur et la longueur de ses palmes, pour la part de vent de chaque sommet. */
const CROWN = { x: 0.98, y: 4.3, r: 1.95 }

/**
 * La géométrie d'un modèle en couleurs de sommets, prête pour `<Static>` : des UV (vides, il ne fusionne que ce qui en a) et des couleurs
 * ramenées à trois flottants. Pour le palmier, v porte la distance au coeur de la couronne : `sway` s'en sert, le tronc ne bouge pas.
 */
export function useBeachGeo(name: PlainName) {
  const src = useGlb('beach', name)
  let g = plains.get(name)
  if (!g) {
    g = src.clone()
    const p = g.attributes.position, uv = new Float32Array(p.count * 2), c = g.attributes.color
    if (name === 'palm')
      for (let i = 0; i < p.count; i++) {
        const x = p.getX(i), y = p.getY(i), z = p.getZ(i), axis = CROWN.x * Math.max(0, y / CROWN.y) ** 1.8
        const trunk = y < CROWN.y && Math.hypot(x - axis, z) < 0.3
        uv[i * 2 + 1] = trunk ? 0 : Math.min(1, Math.max(0, Math.hypot(x - CROWN.x, y - CROWN.y, z) - 0.2) / CROWN.r)
      }
    g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
    const rgb = new Float32Array(c.count * 3)
    for (let i = 0; i < c.count; i++) { rgb[i * 3] = c.getX(i); rgb[i * 3 + 1] = c.getY(i); rgb[i * 3 + 2] = c.getZ(i) }
    g.setAttribute('color', new Float32BufferAttribute(rgb, 3))
    plains.set(name, g)
  }
  return g
}
