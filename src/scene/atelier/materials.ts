import { MeshStandardMaterial, type MeshPhysicalMaterialParameters } from 'three'
import { M, gummy, skin } from '../materials'
import { corkTex, parquetTex, plasterTex, screenTex, sketchTex, watercolorTex } from './textures'

const wallPlaster = plasterTex.clone()
wallPlaster.repeat.set(1, 1 / 4.4)
const leftPlaster = plasterTex.clone()
leftPlaster.repeat.set(4, 3)
const floor = parquetTex.clone()
floor.repeat.set(4.5, 4.5)

/** Un gummy en couleurs de sommets qui luit doucement de sa propre couleur : la nuit, la lune ne la fait pas virer. */
function vertexGlow(o: MeshPhysicalMaterialParameters) {
  const m = skin({ emissive: 0xffffff, emissiveIntensity: 0.05, ...o })
  m.onBeforeCompile = (sh) => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n#ifdef USE_COLOR\n\ttotalEmissiveRadiance *= vColor.rgb;\n#endif')
  }
  m.customProgramCacheKey = () => 'atelier-vertex-glow'
  return m
}

/**
 * L'atelier sous les toits : enduit crème, vieux chêne, acier noir de la verrière, et des couleurs d'illustratrice
 * (sauge, ocre, terre cuite, bleu de Prusse, rose poudré).
 */
export const A = {
  /** Tous les modèles Blender en couleurs de sommets (voir `useShape`) : un seul matériau, donc un seul tracé. */
  prop: vertexGlow({ roughness: 0.55, clearcoat: 0.3, sheen: 0.15 }),
  /** Le laiton du bol chantant, le rotin du lustre et l'abat-jour (qui luisent le soir). */
  bowl: vertexGlow({ roughness: 0.28, clearcoat: 0.9, sheen: 0, emissiveIntensity: 0.06 }),
  rattan: vertexGlow({ roughness: 0.8, clearcoat: 0.05 }),
  abatjour: vertexGlow({ roughness: 0.85, clearcoat: 0.02 }),
  stone: gummy(0xe6dbc8, { roughness: 0.75, clearcoat: 0.05 }),
  zinc: gummy(0x8f9aa8, { roughness: 0.4, clearcoat: 0.6 }),
  slab: gummy(0xb08a62, { roughness: 0.7 }),
  floor: gummy(0xffffff, { map: floor, roughness: 0.5, clearcoat: 0.35, clearcoatRoughness: 0.4 }),
  wall: gummy(0xffffff, { map: wallPlaster, roughness: 0.9, clearcoat: 0.02 }),
  plaster: new MeshStandardMaterial({ map: leftPlaster, roughness: 0.92 }),
  steel: gummy(0x26262c, { roughness: 0.4, clearcoat: 0.5 }),
  white: gummy(0xf6f2ea, { roughness: 0.5 }),
  ochreDeep: gummy(0xb8842e, { roughness: 0.6, clearcoat: 0.3 }),
  terracotta: gummy(0xc7703e, { roughness: 0.6 }),
  blush: gummy(0xf0c4bc, { roughness: 0.6 }),
  cream: gummy(0xf6ead6, { roughness: 0.55 }),
  sketch: new MeshStandardMaterial({ map: sketchTex, roughness: 0.9 }),
  cork: new MeshStandardMaterial({ map: corkTex, roughness: 0.95 }),
  screen: new MeshStandardMaterial({ map: screenTex, emissiveMap: screenTex, emissive: 0xffffff, emissiveIntensity: 0.55, roughness: 0.2 }),
  painting: new MeshStandardMaterial({ map: watercolorTex, roughness: 0.9 }),
  vinyl: gummy(0x1a181e, { roughness: 0.25, clearcoat: 0.9 }),
  label: gummy(0xe0586e),
  glass: M.glass,
  brass: M.brass,
  bulb: M.bulb,
  ink: M.ink,
}
