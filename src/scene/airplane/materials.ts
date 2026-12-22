import { AdditiveBlending, DoubleSide, MeshBasicMaterial, PlaneGeometry, RepeatWrapping } from 'three'
import { gummy } from '../materials'
import { carpetTex, curtainTex, doorTex, binTex, fadeTex, lavTex, mapTex, posterTex, runnerTex, signTex, trolleyNameTex, wallTex } from './textures'

const wall = wallTex.clone()
wall.repeat.set(1 / 2.4, 1 / 4.35)
wall.offset.set(2.9 / 2.4, 0.05 / 4.35)
const carpet = carpetTex.clone()
carpet.repeat.set(6.42 / 0.6, 6.42 / 0.6)
const runner = runnerTex.clone()
runner.repeat.set(6.4 / 0.6, 1.3 / 0.6)
wall.wrapS = wall.wrapT = RepeatWrapping
const bin = binTex.clone()
bin.wrapS = bin.wrapT = RepeatWrapping

/** Un plan dont les UV suivent le monde (u en mètres sur 2,4, v de 0 à 1 sur la hauteur) : la face des coffres garde ses portes de 1,2 partout. */
export function facePlane(w: number, h: number, x0: number) {
  const g = new PlaneGeometry(w, h), uv = g.attributes.uv, p = g.attributes.position
  for (let i = 0; i < uv.count; i++) uv.setXY(i, (x0 + p.getX(i) + w / 2) / 2.4, p.getY(i) / h + 0.5)
  return g
}

/**
 * La cabine : plastique ivoire des panneaux, bleu nuit des sièges et du soubassement, aluminium brossé, laiton doux des détails,
 * housses de coton ivoire, un polaire lilas, un masque rose, un menthe pour l'oreiller de voyage. Les lumières qui comptent le soir :
 * la lecture (ambre), les bandeaux de la cabine (indigo), les pastilles du couloir et les écriteaux.
 */
export const A = {
  // la coque
  slab: gummy(0x39435f, { roughness: 0.7, clearcoat: 0.08 }),
  slabTrim: gummy(0xcfd5e2, { roughness: 0.45, clearcoat: 0.3 }),
  wall: gummy(0xffffff, { map: wall, roughness: 0.82, clearcoat: 0.08 }),
  reveal: gummy(0xe9e4d8, { roughness: 0.5, clearcoat: 0.35 }),
  carpet: gummy(0xffffff, { map: carpet, roughness: 0.95, clearcoat: 0 }),
  runner: gummy(0xffffff, { map: runner, roughness: 0.95, clearcoat: 0 }),
  aluminium: gummy(0xcbd1da, { roughness: 0.3, metalness: 0.55, clearcoat: 0.6 }),
  // les coffres, les panneaux de service
  bin: gummy(0xffffff, { map: bin, roughness: 0.55, clearcoat: 0.35 }),
  binPlain: gummy(0xe6e1d6, { roughness: 0.55, clearcoat: 0.35 }),
  binDark: gummy(0xa9a395, { roughness: 0.6, clearcoat: 0.2 }),
  /** Le dedans d'un coffre ouvert : un gris chaud dans l'ombre. */
  binIn: gummy(0x6e6a62, { roughness: 0.9, clearcoat: 0 }),
  lens: gummy(0xfff4dc, { roughness: 0.2, clearcoat: 0.9, emissive: 0xffc878, emissiveIntensity: 0.08 }),
  // le bandeau de lumière indirecte et ses halos (la couleur et l'intensité suivent le jour et la nuit : Cove.tsx)
  led: new MeshBasicMaterial({ color: 0xfff0d8 }),
  ledGlow: new MeshBasicMaterial({ map: fadeTex(), color: 0xfff0d8, transparent: true, opacity: 0.2, depthWrite: false, blending: AdditiveBlending, side: DoubleSide }),
  // les écriteaux
  exit: new MeshBasicMaterial({ map: signTex(0) }),
  beltSign: new MeshBasicMaterial({ map: signTex(1) }),
  vacant: new MeshBasicMaterial({ map: signTex(2) }),
  noSmoke: new MeshBasicMaterial({ map: signTex(3) }),
  // la cloison arrière, le chariot, les portes
  curtain: gummy(0xffffff, { map: curtainTex, roughness: 0.92, clearcoat: 0, side: DoubleSide }),
  lavDoor: gummy(0xffffff, { map: lavTex, roughness: 0.5, clearcoat: 0.4 }),
  door: gummy(0xffffff, { map: doorTex, roughness: 0.5, clearcoat: 0.4 }),
  rubber: gummy(0x2b2d36, { roughness: 0.8, clearcoat: 0.05 }),
  poster: gummy(0xffffff, { map: posterTex, roughness: 0.6, clearcoat: 0.3 }),
  trolleyName: gummy(0xffffff, { map: trolleyNameTex, roughness: 0.5, transparent: true, depthWrite: false }),
  frame: gummy(0x31407c, { roughness: 0.45, clearcoat: 0.5 }),
  // le hublot
  glass: gummy(0xcfe4ff, { roughness: 0.05, clearcoat: 1, transparent: true, opacity: 0.14, depthWrite: false, side: DoubleSide }),
  shade: gummy(0xf0ecdf, { roughness: 0.5, clearcoat: 0.4 }),
  // la table, le plateau, la tablette
  table: gummy(0xdad6cc, { roughness: 0.45, clearcoat: 0.5 }),
  tableEdge: gummy(0x8f98ad, { roughness: 0.4, clearcoat: 0.5 }),
  tomato: gummy(0xe8604a, { roughness: 0.35, clearcoat: 0.6 }),
  screen: new MeshBasicMaterial({ map: mapTex }),
  planeIcon: new MeshBasicMaterial({ color: 0xfff4d8 }),
  // le couchage
  pillowBag: gummy(0xf4f8fb, { roughness: 0.2, clearcoat: 0.9, transparent: true, opacity: 0.72, depthWrite: false }),
  // les bagages et le livre
  pouch: gummy(0xf4d27c, { roughness: 0.8, clearcoat: 0.1 }),
  // le violoncelle
  string: gummy(0xe6dcc0, { roughness: 0.3, metalness: 0.6, clearcoat: 0.5, emissive: 0xffe2a0, emissiveIntensity: 0 }),
  // les lumières et les halos
  beam: new MeshBasicMaterial({ map: fadeTex(), color: 0xffd9a0, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending, side: DoubleSide }),
  floorLight: new MeshBasicMaterial({ color: 0xcfe0ff }),
}
