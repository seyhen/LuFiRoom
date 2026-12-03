import { AdditiveBlending, DoubleSide, MeshBasicMaterial, MeshStandardMaterial, SpriteMaterial } from 'three'
import { snowTop } from '../../snowTop'
import { far } from '../../materials'
import { skyFade } from '../../outdoor'
import { farFoliage, farLeafy, farStone } from '../../nature/materials'
import { glowTex } from '../../textures'
import { barkTex, ksarColor, ksarGlow, waterTex } from '../textures'
import { ksarWallColor, ksarWallGlow } from './ksarTex'
import { sandRipple } from './sandRipple'

// Les matériaux du dehors de l'oasis : des dunes d'or qui se fondent dans le ciel bleu du jour (indigo la nuit), un bosquet, un village
// de terre. Peu de matériaux, partagés ; le sol porte aussi les étoiles de la nuit (`stars` de skyFade : il couvre le haut de l'écran).
const near = <T extends Parameters<typeof skyFade>[0]>(m: T) => skyFade(m, { c: [0, 0], r0: 9, r1: 16.5 })
/** Le dehors lointain des grands écrans (les coins du haut sont à 13 à 18 du centre) : fondu large. */
const wide = <T extends Parameters<typeof skyFade>[0]>(m: T) => skyFade(m, { c: [0, 0], r0: 9.5, r1: 17.5 })

export const O = {
  ground: skyFade(snowTop(far(0xffffff, { vertexColors: true, map: sandRipple, roughness: 0.96 }), 0.95), { c: [0, 0], r0: 8.5, r1: 16.5, stars: 1 }),
  bark: near(far(0xffffff, { map: barkTex, roughness: 0.95 })),
  barkFar: wide(far(0xffffff, { map: barkTex, roughness: 0.95 })),
  frond: near(snowTop(farLeafy(0x6a8a38), 0.6)),
  frond2: near(snowTop(farLeafy(0x86a246), 0.6)),
  frondFar: wide(snowTop(farLeafy(0x7a9a46), 0.6)),
  dry: near(far(0x9a8446, { roughness: 0.9 })),
  shrub: near(snowTop(farFoliage(0x7c8a4e), 0.6)),
  shrubDark: near(snowTop(farFoliage(0x5e7a40), 0.6)),
  /** Les buissons d'épines et l'herbe sèche des dunes (jaune de paille, plus pâle que les tamaris du bosquet). */
  thorn: near(snowTop(farFoliage(0xa09050), 0.6)),
  dryGrass: near(snowTop(farLeafy(0xc4aa5e), 0.6)),
  grass: near(snowTop(farLeafy(0x7a9a3a), 0.6)),
  stone: near(snowTop(farStone(0xc0a078), 0.8)),
  stoneRed: wide(snowTop(farStone(0xc08a58), 0.8)),
  stoneDark: wide(snowTop(farStone(0x8a5e48), 0.8)),
  cliff: wide(snowTop(far(0xffffff, { vertexColors: true, roughness: 0.94 }), 0.7)),
  ksar: wide(new MeshStandardMaterial({ color: 0xffffff, map: ksarColor, emissive: 0xffffff, emissiveMap: ksarGlow, emissiveIntensity: 0.0, roughness: 0.94 })),
  /** Le pisé des tours et des maisons : la tuile de fenêtres et de frises (ksarTex), la teinte de chaque bâtiment dans ses sommets. */
  ksarWall: wide(new MeshStandardMaterial({ color: 0xffffff, vertexColors: true, map: ksarWallColor, emissive: 0xffffff, emissiveMap: ksarWallGlow, emissiveIntensity: 0.0, roughness: 0.94 })),
  chalk: wide(far(0xf1e6d2, { roughness: 0.92 })),
  ksarCap: wide(far(0xb98258, { roughness: 0.95 })),
  ksarDark: wide(far(0x6a4630, { roughness: 0.95 })),
  water: near(far(0x2d9a9a, { map: waterTex, roughness: 0.1 })),
  camel: near(far(0xc9a070, { roughness: 0.9 })),
  camelDark: near(far(0x8a6a44, { roughness: 0.9 })),
  /** La caravane du fond (une seule peau, la couleur dans les sommets). */
  caravan: wide(far(0xffffff, { vertexColors: true, roughness: 0.92 })),
  camelFar: wide(far(0x9a7a52, { roughness: 0.9 })),
  blanket: near(far(0xb5532c, { roughness: 0.92 })),
  cloth: near(far(0xffffff, { vertexColors: true, roughness: 0.92, side: DoubleSide })),
  blanketIndigo: near(far(0x2a417d, { roughness: 0.92 })),
  saddle: near(far(0x6a3e22, { roughness: 0.8 })),
  rope: near(far(0xd8c69a, { roughness: 0.9 })),
  /** Le cuivre des clochettes du dromadaire. */
  bellBrass: near(far(0xb87428, { roughness: 0.3, metalness: 0.5, emissive: 0x5a3008, emissiveIntensity: 0.1 })),
  /** Les pompons de laine du harnais. */
  pompomRed: near(far(0xc0402a, { roughness: 0.95 })),
  pompomBlue: near(far(0x2a417d, { roughness: 0.95 })),
  bellDark: near(far(0x6a4a24, { roughness: 0.6 })),
  glow: new SpriteMaterial({ map: glowTex, color: 0xffc070, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending }),
  ember: new MeshBasicMaterial({ color: 0xff7a2a }),
}
