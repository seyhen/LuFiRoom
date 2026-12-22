import { BackSide, DoubleSide, MeshStandardMaterial } from 'three'
import { M, gummy, skin } from '../materials'
import { boardTex, juteTex, kilimTex, plankTex, weaveTex } from './textures'

// Le mur du fond est une extrusion : ses UV sont ses coordonnées (1 unité de large, 4.4 de haut par tuile).
const wallBoards = boardTex.clone()
wallBoards.repeat.set(1, 1 / 4.4)
wallBoards.offset.set(0, 0.05 / 4.4)
const leftBoards = boardTex.clone()
leftBoards.repeat.set(6.5, 1)
const floorPlanks = plankTex.clone()
floorPlanks.repeat.set(3.2, 3.2)

/**
 * Le bungalow : bois blanchi par le sel, rotin miel, lin, et les couleurs de la plage au soleil couchant (corail, turquoise,
 * verre de mer, beurre). Tout est clair et chaud ; le soir, la lampe de rotin et la lune font le reste.
 */
export const B = {
  base: gummy(0xe9d3a8, { roughness: 0.75, clearcoat: 0.1 }),
  floor: gummy(0xffffff, { map: floorPlanks, roughness: 0.55, clearcoat: 0.3 }),
  slab: gummy(0xd9c2a0, { roughness: 0.7 }),
  wall: gummy(0xffffff, { map: wallBoards, roughness: 0.8, clearcoat: 0.08 }),
  boards: new MeshStandardMaterial({ map: leftBoards, roughness: 0.82 }),
  trim: gummy(0xfaf6ef, { roughness: 0.5 }),
  driftwood: gummy(0xc9b49a, { roughness: 0.7, clearcoat: 0.15 }),
  wood: gummy(0xb98a5e, { roughness: 0.55 }),
  linen: gummy(0xf7f1e6, { roughness: 0.85, clearcoat: 0.05 }),
  coral: gummy(0xf08a76),
  butter: M.butter,
  jute: gummy(0xffffff, { map: juteTex, roughness: 0.9, clearcoat: 0 }),
  kilim: gummy(0xffffff, { map: kilimTex, roughness: 0.92, clearcoat: 0, alphaTest: 0.5 }),
  lemonade: gummy(0xf9e27a, { transparent: true, opacity: 0.85, roughness: 0.1, clearcoat: 1 }),
  glass: M.glass,
  /** Le miroir rond : un verre clair et brillant, un peu bleuté. */
  mirror: gummy(0xcfe6ea, { roughness: 0.06, clearcoat: 1, clearcoatRoughness: 0.03, metalness: 0.35 }),
  /** Le dedans d'un verre ou d'un bocal ouvert (Vessel). */
  glassIn: (() => { const g = M.glass.clone(); g.side = BackSide; return g })(),
  sheer: gummy(0xfffcf6, { transparent: true, opacity: 0.72, roughness: 0.9, clearcoat: 0, side: DoubleSide, depthWrite: false }),
  lampShade: gummy(0xffffff, { map: weaveTex, roughness: 0.7, emissive: 0xffa95e, emissiveIntensity: 0.0 }),
  /** La mouette d'une seule peau (scene/blob.ts) : plumage, bec et pattes en couleurs de sommets ; les yeux (billes, reflet). */
  gullSkin: skin({ roughness: 0.62, clearcoat: 0.15 }),
  gullBead: gummy(0xffffff, { vertexColors: true, roughness: 0.12, clearcoat: 1 }),
  rope: gummy(0xd8c49c, { roughness: 0.9, clearcoat: 0 }),
}
