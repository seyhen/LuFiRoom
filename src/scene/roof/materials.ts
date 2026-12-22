import { MeshBasicMaterial, MeshStandardMaterial, type Material } from 'three'
import { M, gummy, skin } from '../materials'
import { snowTop } from '../snowTop'
import { brickTex, deckTex, facadeGlowTex, facadeTex } from './textures'

const wallBricks = (rx: number, ry: number) => {
  const t = brickTex.clone()
  t.repeat.set(rx, ry)
  return t
}
const deck = deckTex.clone()
deck.repeat.set(6.4, 6.4)

/** L'émission prend la couleur des sommets : la nuit, le modèle luit de sa propre teinte au lieu de virer au blanc ou au bleu de lune. */
export function vertexGlow<T extends Material>(m: T): T {
  const prev = m.onBeforeCompile, key = m.customProgramCacheKey()
  m.onBeforeCompile = (sh, r) => {
    prev.call(m, sh, r)
    sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n#ifdef USE_COLOR\n\ttotalEmissiveRadiance *= vColor.rgb;\n#endif')
  }
  m.customProgramCacheKey = () => key + '|roof-vertex-glow'
  return m
}

/**
 * Le toit : brique de Brooklyn, teck, acier noir, et les couleurs chaudes d'un soir d'été (moutarde, rouille, bleu canard).
 * La ville autour reste bleue et lointaine ; ses fenêtres s'allument la nuit.
 */
export const R = {
  /** Tous les modèles Blender en couleurs de sommets de la terrasse (models.ts, `useToy`). */
  toy: vertexGlow(skin({ roughness: 0.55, clearcoat: 0.3, sheen: 0.15, emissive: 0xffffff, emissiveIntensity: 0.05 })),
  /** Les petites tours derrière les parapets (modèle `skyline`) ; la neige s'y pose. */
  city: vertexGlow(snowTop(skin({ roughness: 0.72, clearcoat: 0.08, sheen: 0, emissive: 0xffffff, emissiveIntensity: 0.03 }))),
  base: gummy(0x9a5444, { roughness: 0.8, clearcoat: 0.05 }),
  cornice: gummy(0xd8c8b0, { roughness: 0.6 }),
  tar: gummy(0x4a4448, { roughness: 0.9, clearcoat: 0 }),
  deck: gummy(0xffffff, { map: deck, roughness: 0.75, clearcoat: 0.1 }),
  brick: gummy(0xa85a48, { roughness: 0.85, clearcoat: 0.05 }),
  brickBack: new MeshStandardMaterial({ map: wallBricks(6.5, 1), roughness: 0.9 }),
  brickSide: new MeshStandardMaterial({ map: wallBricks(6.5, 1), roughness: 0.9 }),
  brickShed: new MeshStandardMaterial({ map: wallBricks(1.9, 2.6), roughness: 0.9 }),
  steel: gummy(0x2e2c34, { roughness: 0.45, clearcoat: 0.4 }),
  cushion: gummy(0xefe4cf, { roughness: 0.85, clearcoat: 0.05 }),
  rust: gummy(0xb4573a, { roughness: 0.7 }),
  ember: new MeshStandardMaterial({ color: 0x2a1a16, emissive: 0xff5a1e, emissiveIntensity: 0, roughness: 0.8 }),
  rope: gummy(0xe8e0d0, { roughness: 0.9, clearcoat: 0 }),
  /** Les pigeons d'une seule peau (scene/blob.ts) : plumage, col irisé, bec et pattes en couleurs de sommets ; les yeux (billes orange, pupille, reflet). */
  pigeonSkin: skin({ roughness: 0.55, clearcoat: 0.4 }),
  pigeonBead: gummy(0xffffff, { vertexColors: true, roughness: 0.12, clearcoat: 1 }),
  wine: gummy(0x7a1f30, { transparent: true, opacity: 0.85, roughness: 0.1, clearcoat: 1 }),
  /** Étiquette crème d'une bouteille, capsule dorée. */
  label: gummy(0xf3e6c8, { roughness: 0.7, clearcoat: 0.1 }),
  bulb: M.bulb,
  far: gummy(0xa9b2c8, { roughness: 0.8 }),
  windows: new MeshStandardMaterial({ map: facadeTex, emissiveMap: facadeGlowTex, emissive: 0xffffff, emissiveIntensity: 0, transparent: true, roughness: 0.6 }),
  beacon: new MeshBasicMaterial({ color: 0xff4a4a }),
  moon: new MeshBasicMaterial({ color: 0xfaf4e0, transparent: true, opacity: 0 }),
}
