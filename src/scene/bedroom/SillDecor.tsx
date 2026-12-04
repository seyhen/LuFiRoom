import { Color, LatheGeometry, Vector2 } from 'three'
import { M, skin } from '../materials'
import { Part, SPH, cyl } from '../parts'
import { blob, cone, ell } from '../blob'
import { B } from './materials'

// Sur le rebord de la fenêtre (dessus à y = 2,12, de x = 0,2 à 2,6) : un cactus en pot, une bouteille avec une fleur, un petit chat de
// céramique. Rien ne bouge : c'est le décor qui se regarde de près.
const SILL_Y = 2.12, Z = -2.9
const turned = (pts: [number, number][], seg = 28) => {
  const g = new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)
  g.computeVertexNormals()
  return g
}

// le pot de terre cuite : pied étroit, ventre, lèvre
const POT = turned([[0.001, 0], [0.05, 0], [0.06, 0.02], [0.068, 0.07], [0.075, 0.095], [0.07, 0.105], [0.064, 0.1], [0.06, 0.09], [0.001, 0.09]])
// le cactus : un fût rond à côtes, deux bras, une fleur rose
const rib = new Color(0x4f9a6b), tip = new Color(0xa6d8b5), bloom = new Color(0xf59bb5)
const CACTUS = blob(
  [
    ell([0, 0.1, 0], [0.05, 0.1, 0.05], { color: 0x5fae7d, k: 0.03 }),
    cone([0.03, 0.09, 0], [0.09, 0.12, 0], 0.024, 0.022, { color: 0x5fae7d, k: 0.03 }),
    cone([0.09, 0.12, 0], [0.095, 0.19, 0], 0.022, 0.02, { color: 0x5fae7d, k: 0.02 }),
    cone([-0.03, 0.06, 0], [-0.08, 0.09, 0], 0.022, 0.02, { color: 0x5fae7d, k: 0.03 }),
    cone([-0.08, 0.09, 0], [-0.085, 0.14, 0], 0.02, 0.019, { color: 0x5fae7d, k: 0.02 }),
    ell([0, 0.205, 0], [0.026, 0.02, 0.026], { color: 0xf59bb5, k: 0.02 }),
  ],
  {
    h: 0.011,
    k: 0.03,
    paint: (p, c) => {
      if (p.y > 0.195 && Math.hypot(p.x, p.z) < 0.04) return c.copy(bloom)
      // les côtes : des bandes verticales plus sombres autour du fût
      const a = Math.atan2(p.z, p.x - (p.x > 0.05 ? 0.09 : 0))
      return c.lerp(rib, 0.35 * (0.5 + 0.5 * Math.cos(a * 7))).lerp(tip, Math.max(0, (p.y - 0.17) * 3))
    },
  },
)

// la bouteille de verre teinté sarcelle : panse, épaule, long col, bague
const BOTTLE = turned([[0.001, 0], [0.04, 0], [0.047, 0.015], [0.05, 0.06], [0.045, 0.11], [0.03, 0.15], [0.017, 0.18], [0.015, 0.23], [0.02, 0.24], [0.02, 0.255], [0.014, 0.256], [0.013, 0.24]], 24)
const bottleGlass = skin({ roughness: 0.15, clearcoat: 1, clearcoatRoughness: 0.05, sheen: 0, transparent: true, opacity: 0.55, depthWrite: false })
const WATER = turned([[0.001, 0.005], [0.036, 0.005], [0.044, 0.02], [0.046, 0.065], [0.001, 0.065]], 20)

// le chat de céramique, assis, blanc crème, joue rose et collier : une seule peau lisse
const cat = blob(
  [
    ell([0, 0.055, 0], [0.05, 0.06, 0.045], { color: 0xfff7ef, k: 0.03 }),
    ell([0, 0.135, 0.004], [0.04, 0.036, 0.036], { color: 0xfff7ef, k: 0.03 }),
    cone([-0.03, 0.15, 0], [-0.04, 0.19, 0], 0.016, 0.004, { color: 0xfff7ef, k: 0.02 }),
    cone([0.03, 0.15, 0], [0.04, 0.19, 0], 0.016, 0.004, { color: 0xfff7ef, k: 0.02 }),
    cone([-0.01, 0.07, -0.04], [-0.04, 0.03, -0.075], 0.012, 0.008, { color: 0xfff7ef, k: 0.02 }),
    ell([0.0, 0.1, 0.03], [0.045, 0.006, 0.01], { color: 0xf59bb5, k: 0.01 }),
  ],
  { h: 0.0095, k: 0.02, paint: (p, c) => (p.y > 0.12 && p.z > 0.025 && Math.abs(p.x) > 0.018 && Math.abs(p.x) < 0.034 && p.y < 0.14 ? c.lerp(new Color(0xf59bb5), 0.7) : c) },
)
const glaze = skin({ roughness: 0.2, clearcoat: 0.9, clearcoatRoughness: 0.1, sheen: 0 })

/** Le rebord de la fenêtre : cactus en pot de terre cuite, bouteille avec une fleur, chat de céramique. */
export function SillDecor() {
  return (
    <>
      {/* cactus et sa soucoupe */}
      <group position={[0.62, SILL_Y, Z + 0.03]}>
        <Part geo={cyl(0.07, 0.07, 0.01, 24)} m={M.terracotta} p={[0, 0.005, 0]} castShadow={false} />
        <Part geo={POT} m={M.terracotta} p={[0, 0.01, 0]} />
        <Part geo={cyl(0.058, 0.058, 0.01, 20)} m={B.soil} p={[0, 0.092, 0]} castShadow={false} />
        <Part geo={CACTUS} m={B.plush} p={[0, 0.095, 0]} castShadow={false} />
      </group>
      {/* bouteille et fleur */}
      <group position={[1.1, SILL_Y, Z - 0.02]}>
        <Part geo={BOTTLE} m={bottleGlass} castShadow={false} />
        <Part geo={WATER} m={B.rainGlass} castShadow={false} />
        <Part geo={cyl(0.004, 0.004, 0.2, 6)} m={B.leafDeep} p={[0.004, 0.2, 0]} rotation-z={-0.08} castShadow={false} />
        <Part geo={SPH} m={M.pink} scale={[0.035, 0.03, 0.035]} p={[0.018, 0.305, 0]} castShadow={false} />
        <Part geo={SPH} m={M.butter} scale={0.012} p={[0.018, 0.32, 0]} castShadow={false} />
        <Part geo={SPH} m={B.leafPale} scale={[0.03, 0.006, 0.014]} p={[-0.025, 0.2, 0.01]} rotation-z={0.5} castShadow={false} />
      </group>
      {/* chat de céramique */}
      <Part geo={cat} m={glaze} p={[1.9, SILL_Y, Z + 0.02]} rotation-y={-0.4} castShadow={false} />
    </>
  )
}
