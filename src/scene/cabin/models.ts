import { useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { Color, Float32BufferAttribute, NoColorSpace, type BufferGeometry, type MeshPhysicalMaterial, type MeshPhysicalMaterialParameters } from 'three'
import { smooth } from '../../math'
import { skin } from '../materials'
import { mood } from '../anim'
import { preloadGlb, useGlb, useGlbSkin, useNightGlow } from '../glb'

// Les modèles Blender de la cabane (scripts/blender/cabin/*.py → public/models/cabin/*.glb, voir docs/BLENDER.md). Deux familles :
// - les modèles à texture cuite (`useBaked`) : couleur, occlusion et normal map dans l'image, un matériau par modèle, un tracé ;
// - les modèles en couleurs de sommets (`useVC`) : ils partagent `C.vc` dedans et `O.vc` / `O.vcWide` dehors, `<Static>` les fond en un tracé.
export const BAKED = ['armchair', 'pouf', 'tree', 'gifts', 'chest', 'logbasket', 'knitbasket', 'bootbench', 'fireplace', 'mantel', 'leftwall', 'backwall', 'turntable', 'tabletop', 'floor']
export const VERTEX = ['rug', 'sheepskin', 'dog', 'shell', 'fir_a', 'fir_b', 'fir_far', 'birch', 'snowman', 'sled', 'bench', 'lamppost', 'shovel', 'owl_stump', 'owl_body', 'owl_head', 'xmas_gifts', 'stump', 'branch', 'brambles', 'stake', 'rail', 'post', 'woodshed', 'chalet']
preloadGlb('cabin', [...BAKED, ...VERTEX])

// Un matériau par modèle, gardé en cache pour la vie de l'application, comme ceux de materials.ts : ni fuite au retour dans la pièce, ni refait.
const mats = new Map<string, MeshPhysicalMaterial>()

/**
 * Un modèle aux textures cuites : sa géométrie et sa matière. `o` règle le vernis et le reflet de velours, `lift` éclaircit la texture
 * (l'occlusion cuite l'assombrit). L'image est en hex bruts, comme les couleurs de sommets : elle n'est pas décodée comme du sRGB, sinon
 * le bois et le velours sortent bruns et saturés. La nuit, le modèle luit un peu de sa propre texture.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, lift = 1.04, night = 0.15) {
  const { geo, map, normalMap } = useGlbSkin('cabin', name)
  const m = useMemo(() => {
    let m = mats.get(name)
    if (!m) {
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      m = skin({ map, normalMap, vertexColors: false, sheen: 0, color: new Color(lift, lift, lift), emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0.06, ...o })
      mats.set(name, m)
    }
    return m
  }, [name, map, normalMap]) // eslint-disable-line react-hooks/exhaustive-deps
  useNightGlow(m, 0.06, night)
  return [geo, m] as const
}

const vcs = new Map<BufferGeometry, BufferGeometry>()
/**
 * La géométrie d'un modèle en couleurs de sommets. Une copie qui porte des UV vides et des couleurs en trois flottants : `<Static>` ne
 * fusionne que des maillages aux mêmes attributs.
 */
export function useVC(name: string) {
  const src = useGlb('cabin', name)
  let g = vcs.get(src)
  if (!g) {
    g = src.clone()
    if (!g.attributes.uv) g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2))
    const c = g.attributes.color
    if (c && c.itemSize !== 3) {
      const rgb = new Float32Array(c.count * 3)
      for (let i = 0; i < c.count; i++) rgb.set([c.getX(i), c.getY(i), c.getZ(i)], i * 3)
      g.setAttribute('color', new Float32BufferAttribute(rgb, 3))
    }
    vcs.set(src, g)
  }
  return g
}

/** Un matériau à couleurs de sommets qui luit de sa propre couleur (`emissive` blanc × couleur du sommet) : la nuit, il ne vire pas au bleu. */
export function glowSkin(o: MeshPhysicalMaterialParameters) {
  const m = skin({ sheen: 0, emissive: 0xffffff, emissiveIntensity: 0.05, ...o })
  m.onBeforeCompile = (sh) => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n#ifdef USE_COLOR\n\ttotalEmissiveRadiance *= vColor.rgb;\n#endif')
  }
  m.customProgramCacheKey = () => 'cabin-vc-glow'
  return m
}

/** Le tapis, la peau de mouton, la neige des murs et les bouts de rondins : une seule matière mate, un seul tracé. */
export const VC = glowSkin({ roughness: 0.82, clearcoat: 0.08 })
export function VCGlow() {
  useFrame(() => void (VC.emissiveIntensity = 0.04 + smooth(mood.night) * 0.1))
  return null
}

/** Les réglages de matière des familles d'objets. */
export const VELVET = { roughness: 0.78, clearcoat: 0.05, sheen: 0.8, sheenRoughness: 0.55 }
export const WOOL_M = { roughness: 0.9, clearcoat: 0.03, sheen: 0.6, sheenRoughness: 0.6 }
export const WOOD_M = { roughness: 0.55, clearcoat: 0.3 }
export const GLOSS_M = { roughness: 0.4, clearcoat: 0.6 }
export const STONE_M = { roughness: 0.62, clearcoat: 0.1 }
