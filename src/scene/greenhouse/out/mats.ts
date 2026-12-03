import { AdditiveBlending, SpriteMaterial } from 'three'
import { far } from '../../materials'
import { farFoliage } from '../../nature/materials'
import { canvasTex, seeded } from '../../paint'
import { skyFade } from '../../outdoor'
import { glowTex } from '../../textures'

// Les matériaux du dehors de la serre, partagés par toutes les pièces du parc : un matériau = un tracé (le décor immobile est fusionné par matériau).

export const GROUND = -0.5
export const F = { c: [0, 0] as [number, number], r0: 9, r1: 16.5 }

/** Le gazon : des bandes de tonte très douces (deux verts voisins) et un grain de touffes ; peu de contraste, sinon ça scintille. */
const lawnTex = canvasTex(256, 256, (x) => {
  const r = seeded(11)
  x.fillStyle = '#e9f0e0'; x.fillRect(0, 0, 256, 256)
  for (let i = 0; i < 4; i++) { x.fillStyle = i % 2 ? 'rgba(255,255,230,.06)' : 'rgba(30,70,30,.05)'; x.fillRect(0, i * 64, 256, 64) }
  for (let i = 0; i < 700; i++) {
    x.fillStyle = r() < 0.5 ? 'rgba(40,90,40,.12)' : 'rgba(255,255,220,.14)'
    x.beginPath(); x.ellipse(r() * 256, r() * 256, 2 + r() * 3, 1 + r() * 1.5, r() * 6, 0, 6.3); x.fill()
  }
}, [7, 7])

export const M = {
  grass: skyFade(far(0x78a55f, { map: lawnTex, roughness: 0.9, clearcoat: 0.04 }), F),
  gravel: skyFade(far(0xb9ae98, { roughness: 0.85, clearcoat: 0.08 }), F),
  /** Les formes molles à couleurs de sommets : arbres, haies, buis, monticules des massifs. */
  crown: skyFade(far(0xffffff, { vertexColors: true, roughness: 0.88 }), F),
  hedge: skyFade(farFoliage(0x3f7a4e), F),
  hedgeLight: skyFade(farFoliage(0x5e9a58), F),
  tree: [skyFade(farFoliage(0x4f8a52), F), skyFade(farFoliage(0x6aa458), F), skyFade(farFoliage(0x3a7048), F), skyFade(farFoliage(0x8bb85a), F), skyFade(farFoliage(0x2f6244), F)],
  bloomA: skyFade(far(0xe8849f, { roughness: 0.7 }), F),
  bloomB: skyFade(far(0xf2d46a, { roughness: 0.7 }), F),
  bloomC: skyFade(far(0xf6f0e6, { roughness: 0.7 }), F),
  bloomD: skyFade(far(0xb48ad8, { roughness: 0.7 }), F),
  soil: skyFade(far(0x6b5040, { roughness: 0.95 }), F),
  trunk: skyFade(far(0x6a5040, { roughness: 0.85 }), F),
  stone: skyFade(far(0xd8cfba, { roughness: 0.75 }), F),
  stoneLight: skyFade(far(0xe6dcc6, { roughness: 0.7 }), F),
  white: skyFade(far(0xece6d8, { roughness: 0.55 }), F),
  roof: skyFade(far(0x7aa8a0, { roughness: 0.5, clearcoat: 0.2 }), F),
  lantern: skyFade(far(0xfff0c8, { roughness: 0.4, emissive: 0xffc870, emissiveIntensity: 0.1 }), F),
  iron: skyFade(far(0x26332e, { roughness: 0.45, clearcoat: 0.5 }), F),
  gold: skyFade(far(0xd9a84a, { roughness: 0.3 }), F),
  glow: new SpriteMaterial({ map: glowTex, color: 0xffd490, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending }),
}
