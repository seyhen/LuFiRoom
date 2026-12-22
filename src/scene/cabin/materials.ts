import { MeshBasicMaterial, MeshStandardMaterial } from 'three'
import { gummy } from '../materials'
import { knitTex } from '../textures'
import { floorTex, labelTex, snowPrintTex, tartanTex, vinylTex, wallTex } from './textures'

/** Matériaux propres à la cabane (les pastels communs sont dans ../materials). */
export const C = {
  wall: gummy(0xffffff, { map: wallTex, roughness: 0.8, clearcoat: 0.12 }),
  floor: gummy(0xffffff, { map: floorTex, roughness: 0.55, clearcoat: 0.4 }),
  // La neige garde une pointe de bleu sous la lumière chaude : il fait froid dehors.
  /** Le socle sous la neige. */
  base: gummy(0xd3e1f6, { roughness: 0.6 }),
  beam: gummy(0xb9794f),
  /** Bois coupé : le bout des bûches. */
  cut: gummy(0xf0c897, { roughness: 0.6, clearcoat: 0.2 }),
  /** La bûche du dessus rougeoie quand le feu brûle (voir Fireplace). */
  charred: gummy(0x4a3a3f, { roughness: 0.8, clearcoat: 0.1, emissive: 0xff5a1f, emissiveIntensity: 0 }),
  wool: gummy(0xfffaf3, { roughness: 0.85, clearcoat: 0.05 }),
  cranberry: gummy(0xd25c72),
  cranberryLight: gummy(0xe98c9b),
  gold: gummy(0xf4c75a, { emissive: 0xffb43d, emissiveIntensity: 0.2, roughness: 0.3, clearcoat: 0.9 }),
  tartan: gummy(0xffffff, { map: tartanTex, roughness: 0.75, clearcoat: 0.1 }),
  knit: gummy(0xffffff, { map: knitTex, roughness: 0.85, clearcoat: 0.05 }),
  snowPrint: new MeshStandardMaterial({ map: snowPrintTex, roughness: 0.8 }),
  // Le tourne-disque : bras de laiton, disque noir à étiquette canneberge.
  brass: gummy(0xe9b948, { roughness: 0.28, clearcoat: 0.9 }),
  vinylEdge: gummy(0x1a1620, { roughness: 0.3, clearcoat: 0.9 }),
  vinyl: gummy(0xffffff, { map: vinylTex, roughness: 0.3, clearcoat: 0.9 }),
  label: gummy(0xffffff, { map: labelTex, roughness: 0.5 }),
  /** Voyant du tourne-disque : ambre quand il joue, brun éteint sinon (voir Turntable). */
  led: new MeshBasicMaterial({ color: 0x5a3a2a }),
  // Ce qui brille de soi-même : pas de lumière à calculer.
  flame: new MeshBasicMaterial({ color: 0xff8a3d, transparent: true, opacity: 0.92 }),
  flameCore: new MeshBasicMaterial({ color: 0xffd36b, transparent: true, opacity: 0.95 }),
  /** Ampoules (sapin, guirlande du manteau), teintes une à une. */
  bulb: new MeshBasicMaterial({ color: 0xffffff }),
  snow: new MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.9 }),
}
