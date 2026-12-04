import { BackSide, CatmullRomCurve3, DoubleSide, Shape, ShapeGeometry, TubeGeometry, Vector3, type BufferGeometry } from 'three'
import { TAU } from '../../math'
import { blob, cone, ell } from '../blob'
import { gummy, skin } from '../materials'
import { Part, SPH_LO, SPH_MID, cyl, rbox } from '../parts'
import { Vessel } from '../igloo/Vessel'
import { L } from './materials'
import { lathe } from './turned'

// ——— matières propres à ces ajouts ———
const dbl = (m: typeof L.red) => {
  const c = m.clone()
  c.side = DoubleSide
  return c
}
/** Les fanions : rouge, crème, marine, jaune de ciré, bleu de mug ; une seule face visible chacune (double face, sans ombre). */
const FLAG_MATS = [dbl(L.red), dbl(L.cream), dbl(L.navy), dbl(L.oilskin), dbl(L.mugBlue)]
const glassFloat = gummy(0x7cc4a8, { roughness: 0.1, clearcoat: 1, clearcoatRoughness: 0.05, transparent: true, opacity: 0.8 })
const canvas = gummy(0xd8c49a, { roughness: 0.9, clearcoat: 0.03 })
const galv = gummy(0x9aa6b0, { roughness: 0.35, clearcoat: 0.6 })
const galvIn = galv.clone()
galvIn.side = BackSide
const fishMat = skin({ roughness: 0.35, clearcoat: 0.8 })
const lanternGlass = gummy(0xffd890, { roughness: 0.1, clearcoat: 1, transparent: true, opacity: 0.55, emissive: 0xffa24a, emissiveIntensity: 0.15, depthWrite: false })

// ——— géométries ———
// un fanion triangulaire, un rectangulaire, un à queue d'hirondelle (dans le plan xy, pendus par le haut)
function flagShape(kind: number): BufferGeometry {
  const s = new Shape()
  const w = 0.075, h = 0.19
  if (kind === 0) { s.moveTo(-w, 0); s.lineTo(w, 0); s.lineTo(0, -h) }
  else if (kind === 1) { s.moveTo(-w, 0); s.lineTo(w, 0); s.lineTo(w, -0.15); s.lineTo(-w, -0.15) }
  else { s.moveTo(-w, 0); s.lineTo(w, 0); s.lineTo(w, -0.17); s.lineTo(0, -0.1); s.lineTo(-w, -0.17) }
  return new ShapeGeometry(s)
}
const FLAG_GEO = [flagShape(0), flagShape(1), flagShape(2)]
// le chapeau d'une lanterne de tempête, son pied, ses pans de cage : tournés
const LANT_BASE = lathe([[0, 0], [0.075, 0], [0.085, 0.012], [0.08, 0.03], [0, 0.03]], 16)
const LANT_CAP = lathe([[0.085, 0], [0.083, 0.012], [0.062, 0.04], [0.03, 0.07], [0.012, 0.085], [0.02, 0.095], [0.0, 0.11]], 16)

/** Une corde tendue entre deux points avec un creux : un tube fin dont on lit les points pour accrocher les fanions. */
function swag(a: Vector3, b: Vector3, sag: number, n = 20) {
  const mid = a.clone().lerp(b, 0.5)
  mid.y -= sag * 1.6
  const curve = new CatmullRomCurve3([a, mid, b])
  return { geo: new TubeGeometry(curve, n, 0.006, 5), at: (t: number) => curve.getPoint(t) }
}
const BUNT = swag(new Vector3(-2.93, 4.02, 0.7), new Vector3(-2.93, 4.02, 3.0), 0.12)

/** La guirlande de fanions de signaux, au haut du mur de gauche, au-dessus de l'escalier : douze pavillons de cinq couleurs. */
function Bunting() {
  const n = 12
  return (
    <>
      <Part geo={BUNT.geo} m={L.ropeDark} castShadow={false} />
      {Array.from({ length: n }, (_, i) => {
        const t = (i + 0.7) / (n + 0.4)
        const p = BUNT.at(t)
        return (
          <mesh key={i} geometry={FLAG_GEO[i % 3]} material={FLAG_MATS[(i * 2) % 5]} position={[p.x + 0.012, p.y - 0.004, p.z]} rotation={[0, Math.PI / 2, (i % 2 ? 0.07 : -0.05)]} />
        )
      })}
      {/* les deux pitons de laiton où la corde est nouée */}
      {[0.7, 3.0].map((z) => (
        <Part key={z} geo={SPH_LO} m={L.brassDull} scale={[0.03, 0.03, 0.03]} p={[-2.95, 4.03, z]} castShadow={false} />
      ))}
    </>
  )
}

/** La corniche, les corbeaux et les pilastres : le plâtre des deux murs n'était qu'un grand plan. */
function Mouldings() {
  const backCorbels = [-2.55, -1.15, 0.5, 2.0, 3.05]
  const leftCorbels = [-2.6, -1.4, -0.25]
  return (
    <>
      {/* la corniche : un cavet, un filet, un bandeau, sur les deux murs */}
      <Part geo={rbox(6.4, 0.13, 0.12, 0.04)} m={L.cream} p={[-0.11, 4.17, -2.94]} castShadow={false} />
      <Part geo={rbox(6.4, 0.05, 0.19, 0.02)} m={L.cream} p={[-0.11, 4.26, -2.9]} castShadow={false} />
      <Part geo={rbox(6.3, 0.04, 0.16, 0.015)} m={L.oakPale} p={[-0.11, 4.11, -2.93]} castShadow={false} />
      <Part geo={rbox(0.12, 0.13, 6.5, 0.04)} m={L.cream} p={[-2.94, 4.17, -0.07]} castShadow={false} />
      <Part geo={rbox(0.19, 0.05, 6.5, 0.02)} m={L.cream} p={[-2.9, 4.26, -0.07]} castShadow={false} />
      <Part geo={rbox(0.16, 0.04, 6.4, 0.015)} m={L.oakPale} p={[-2.93, 4.11, -0.07]} castShadow={false} />
      {/* le lambris a des panneaux : une traverse médiane et des montants, de la couleur de la plinthe */}
      <Part geo={rbox(6.4, 0.05, 0.04, 0.015)} m={L.navyDark} p={[-0.07, 0.72, -2.935]} castShadow={false} />
      <Part geo={rbox(0.04, 0.05, 6.4, 0.015)} m={L.navyDark} p={[-2.935, 0.72, -0.07]} castShadow={false} />
      {/* les corbeaux de chêne qui portent la corniche, une petite boule au bout */}
      {backCorbels.map((x) => (
        <group key={x} position={[x, 3.95, -2.92]}>
          <Part geo={rbox(0.1, 0.24, 0.1, 0.02)} m={L.oakDark} castShadow={false} />
          <Part geo={rbox(0.14, 0.05, 0.14, 0.015)} m={L.oak} p={[0, -0.14, 0.01]} castShadow={false} />
        </group>
      ))}
      {leftCorbels.map((z) => (
        <group key={z} position={[-2.92, 3.95, z]}>
          <Part geo={rbox(0.1, 0.24, 0.1, 0.02)} m={L.oakDark} castShadow={false} />
          <Part geo={rbox(0.14, 0.05, 0.14, 0.015)} m={L.oak} p={[0.01, -0.14, 0]} castShadow={false} />
        </group>
      ))}
      {/* le pilastre d'angle : fût, base moulurée, chapiteau, deux bagues de laiton */}
      <group position={[-2.9, 0, -2.9]}>
        <Part geo={rbox(0.2, 4.0, 0.2, 0.035)} m={L.cream} p={[0, 2.16, 0]} />
        <Part geo={rbox(0.27, 0.22, 0.27, 0.04)} m={L.oakDark} p={[0, 0.2, 0]} castShadow={false} />
        <Part geo={rbox(0.25, 0.1, 0.25, 0.03)} m={L.oak} p={[0, 0.33, 0]} castShadow={false} />
        <Part geo={rbox(0.27, 0.12, 0.27, 0.04)} m={L.oak} p={[0, 3.96, 0]} castShadow={false} />
        {[1.6, 2.6].map((y) => (
          <Part key={y} geo={rbox(0.23, 0.04, 0.23, 0.012)} m={L.brass} p={[0, y, 0]} castShadow={false} />
        ))}
      </group>
      {/* un montant de chêne entre le baromètre et le hublot, sur toute la hauteur au-dessus du lambris */}
      <group position={[0.2, 0, -2.92]}>
        <Part geo={rbox(0.13, 2.3, 0.06, 0.02)} m={L.oakDark} p={[0, 3.0, 0]} castShadow={false} />
        <Part geo={rbox(0.17, 0.08, 0.08, 0.02)} m={L.oak} p={[0, 4.05, 0]} castShadow={false} />
        {[2.3, 3.2].map((y) => (
          <Part key={y} geo={rbox(0.17, 0.035, 0.075, 0.01)} m={L.brassDull} p={[0, y, 0]} castShadow={false} />
        ))}
      </group>
    </>
  )
}

/** Le trophée du gardien au-dessus du hublot : un gros bar d'argent, monté sur une planche de chêne, plaque de laiton. */
const FISH = blob(
  [
    ell([0, 0, 0], [0.34, 0.085, 0.045], { color: 0x8fb0c8, k: 0.04 }),
    ell([0.03, -0.045, 0.0], [0.26, 0.05, 0.04], { color: 0xf0e8d0, k: 0.04 }),
    ell([-0.02, 0.1, 0], [0.13, 0.05, 0.02], { color: 0x4f7a98, k: 0.03 }),
    ell([-0.04, -0.12, 0], [0.07, 0.04, 0.02], { color: 0x4f7a98, k: 0.03 }),
    cone([-0.32, 0, 0], [-0.46, 0.02, 0], 0.03, 0.075, { color: 0x4f7a98, k: 0.03 }),
    ell([-0.47, 0.0, 0], [0.02, 0.11, 0.02], { color: 0x4f7a98, k: 0.02 }),
    ell([0.3, 0.0, 0], [0.05, 0.05, 0.045], { color: 0x8fb0c8, k: 0.03 }),
    ell([0.27, 0.025, 0.04], 0.016, { color: 0x1c2430, k: 0.01 }),
    ell([0.15, 0.0, 0.04], [0.025, 0.07, 0.022], { color: 0x6e90a8, k: 0.02 }),
  ],
  { h: 0.016, k: 0.03 },
)
function Trophy() {
  return (
    <group position={[1.35, 3.92, -2.95]}>
      <Part geo={rbox(1.1, 0.4, 0.045, 0.02)} m={L.oakDark} />
      <Part geo={rbox(1.0, 0.3, 0.02, 0.012)} m={L.oakPale} p={[0, 0, 0.03]} castShadow={false} />
      <Part geo={FISH} m={fishMat} p={[0.05, 0.0, 0.05]} />
      <Part geo={rbox(0.2, 0.06, 0.012, 0.004)} m={L.brass} p={[0.33, -0.2, 0.03]} castShadow={false} />
    </group>
  )
}

/** Une longue-vue de laiton sur trépied de chêne, braquée vers le hublot. */
function Spyglass() {
  const R = 0.3, H = 1.12, t = Math.atan(R / H), len = Math.hypot(R, H)
  return (
    <group position={[1.0, 0, -2.4]}>
      {[0.5, 0.5 + TAU / 3, 0.5 + (TAU * 2) / 3].map((a, i) => (
        <Part key={i} geo={cyl(0.016, 0.02, len, 8)} m={L.oakDark} p={[Math.cos(a) * R * 0.5, H / 2, Math.sin(a) * R * 0.5]} rotation={[-Math.sin(a) * t, 0, Math.cos(a) * t]} castShadow={false} />
      ))}
      <Part geo={cyl(0.05, 0.05, 0.05, 14)} m={L.brass} p={[0, H + 0.02, 0]} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.18, 8)} m={L.brassDull} p={[0, H + 0.09, 0]} castShadow={false} />
      {/* le tube : trois tirages, un manchon de cuir, la bonnette */}
      <group position={[0, H + 0.2, 0]} rotation-x={-0.95}>
        <Part geo={cyl(0.04, 0.04, 0.34, 16)} m={L.brass} p={[0, 0.05, 0]} />
        <Part geo={cyl(0.052, 0.052, 0.2, 16)} m={L.leather} p={[0, 0.0, 0]} />
        <Part geo={cyl(0.034, 0.034, 0.3, 14)} m={L.brassDull} p={[0, 0.3, 0]} castShadow={false} />
        <Part geo={cyl(0.06, 0.05, 0.1, 16)} m={L.brass} p={[0, 0.5, 0]} castShadow={false} />
        <Part geo={cyl(0.052, 0.052, 0.012, 16)} m={L.glass} p={[0, 0.553, 0]} castShadow={false} />
        <Part geo={cyl(0.022, 0.026, 0.1, 12)} m={L.iron} p={[0, -0.18, 0]} castShadow={false} />
        <Part geo={cyl(0.03, 0.03, 0.02, 12)} m={L.brass} p={[0, -0.24, 0]} castShadow={false} />
      </group>
    </group>
  )
}

/** Une lanterne de tempête de laiton sur une potence, au haut du mur de gauche, côté escalier : pas de lumière, un verre chaud. */
function WallLantern() {
  return (
    <group position={[-2.97, 2.45, 2.8]}>
      {/* la platine et la potence en col de cygne */}
      <Part geo={rbox(0.04, 0.2, 0.12, 0.012)} m={L.iron} castShadow={false} />
      <Part geo={rbox(0.3, 0.035, 0.035, 0.01)} m={L.iron} p={[0.15, 0.06, 0]} castShadow={false} />
      <Part m={L.iron} p={[0.3, 0.015, 0]} rotation-y={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.04, 0.012, 6, 14, Math.PI]} />
      </Part>
      <group position={[0.3, -0.3, 0]}>
        <Part geo={LANT_BASE} m={L.iron} />
        <Part geo={cyl(0.07, 0.07, 0.19, 14)} m={lanternGlass} p={[0, 0.125, 0]} castShadow={false} />
        {[0, 1, 2, 3].map((i) => {
          const a = (i / 4) * TAU + Math.PI / 4
          return <Part key={i} geo={cyl(0.007, 0.007, 0.21, 6)} m={L.iron} p={[Math.cos(a) * 0.075, 0.125, Math.sin(a) * 0.075]} castShadow={false} />
        })}
        <Part geo={SPH_MID} m={L.brass} scale={[0.026, 0.05, 0.026]} p={[0, 0.07, 0]} castShadow={false} />
        <Part geo={LANT_CAP} m={L.brass} p={[0, 0.22, 0]} />
        <Part m={L.iron} p={[0, 0.33, 0]} castShadow={false}>
          <torusGeometry args={[0.04, 0.007, 6, 14]} />
        </Part>
      </group>
    </group>
  )
}

/** Le coin de pêche, devant le coffre : une nasse de lattes, une caisse de filets et de flotteurs de verre, un seau et son balai-serpillière. */
function FishingCorner() {
  return (
    <>
      {/* la nasse (casier à homards) : un demi-cylindre de lattes, deux arceaux, un cul d'entonnoir, la bouée de liège */}
      <group position={[2.5, 0.02, 1.5]} rotation-y={0.35}>
        <Part geo={rbox(0.62, 0.04, 0.4, 0.012)} m={L.oakDark} p={[0, 0.02, 0]} />
        {Array.from({ length: 9 }, (_, i) => {
          const a = (i / 8) * Math.PI
          return <Part key={i} geo={cyl(0.009, 0.009, 0.6, 6)} m={L.oak} p={[0, 0.04 + Math.sin(a) * 0.17, Math.cos(a) * 0.19]} rotation-z={Math.PI / 2} castShadow={false} />
        })}
        {[-0.28, 0, 0.28].map((x) => (
          <Part key={x} m={L.oakDark} p={[x, 0.04, 0]} rotation-y={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.19, 0.012, 6, 18, Math.PI]} />
          </Part>
        ))}
        <Part geo={cyl(0.075, 0.12, 0.1, 12)} m={L.ropeDark} p={[0.32, 0.12, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        <Part geo={SPH_MID} m={L.red} scale={[0.07, 0.07, 0.07]} p={[-0.16, 0.26, 0.0]} castShadow={false} />
        <Part geo={cyl(0.006, 0.006, 0.2, 5)} m={L.rope} p={[-0.1, 0.2, 0.0]} rotation-z={0.75} castShadow={false} />
      </group>
      {/* la caisse à claire-voie : quatre montants, trois lattes par face, des filets et trois flotteurs de verre dedans */}
      <group position={[1.85, 0, 2.75]} rotation-y={-0.15}>
        <Part geo={rbox(0.44, 0.28, 0.36, 0.01)} m={L.oakDark} p={[0, 0.14, 0]} castShadow={false} />
        {[-1, 1].map((sx) => [-1, 1].map((sz) => (
          <Part key={`${sx}${sz}`} geo={rbox(0.045, 0.3, 0.045, 0.01)} m={L.oak} p={[sx * 0.205, 0.15, sz * 0.165]} castShadow={false} />
        )))}
        {[0.05, 0.14, 0.23].map((y) => (
          <group key={y}>
            <Part geo={rbox(0.4, 0.05, 0.02, 0.008)} m={L.oak} p={[0, y, 0.18]} castShadow={false} />
            <Part geo={rbox(0.02, 0.05, 0.32, 0.008)} m={L.oak} p={[0.22, y, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={SPH_MID} m={L.rope} scale={[0.18, 0.05, 0.14]} p={[0, 0.27, 0]} castShadow={false} />
        {[[-0.1, 0.1], [0.08, -0.06], [0.1, 0.1]].map(([x, z], i) => (
          <group key={i} position={[x, 0.33, z]}>
            <Part geo={SPH_MID} m={glassFloat} scale={0.065} castShadow={false} />
            <Part m={L.ropeDark} rotation-x={Math.PI / 2} castShadow={false}>
              <torusGeometry args={[0.066, 0.006, 5, 14]} />
            </Part>
          </group>
        ))}
      </group>
      {/* le seau de zinc et la serpillière qui y trempe */}
      <group position={[2.72, 0, 2.55]}>
        <Vessel p={[0, 0, 0]} rt={0.16} rb={0.125} h={0.27} m={galv} inner={galvIn} t={0.008} />
        {[0.05, 0.2].map((y) => (
          <Part key={y} m={galv} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.13 + y * 0.12, 0.007, 5, 22]} />
          </Part>
        ))}
        <Part m={L.iron} p={[0, 0.27, 0]} rotation-y={0.4} castShadow={false}>
          <torusGeometry args={[0.16, 0.006, 5, 16, Math.PI]} />
        </Part>
        <Part geo={cyl(0.145, 0.145, 0.01, 18)} m={L.glass} p={[0, 0.2, 0]} castShadow={false} />
        <group rotation-z={0.14} position={[0.02, 0.06, 0]}>
          <Part geo={cyl(0.012, 0.012, 0.95, 8)} m={L.oakPale} p={[0, 0.47, 0]} castShadow={false} />
          <Part geo={SPH_MID} m={L.rope} scale={[0.07, 0.09, 0.07]} p={[0, 0.07, 0]} castShadow={false} />
        </group>
      </group>
    </>
  )
}

/** Le sac de marin à côté du bureau du journal : un boudin de toile, des ganses, un cordon rouge, une étiquette. */
function Duffel() {
  return (
    <group position={[-1.5, 0.14, 2.88]} rotation-y={0.5}>
      <Part geo={cyl(0.14, 0.14, 0.46, 18)} m={canvas} rotation-z={Math.PI / 2} />
      {[-1, 1].map((s) => (
        <Part key={s} geo={SPH_MID} m={canvas} scale={[0.07, 0.14, 0.14]} p={[s * 0.23, 0, 0]} castShadow={false} />
      ))}
      {[-0.1, 0.1].map((x) => (
        <Part key={x} m={L.navyDark} p={[x, 0, 0]} rotation-y={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.143, 0.011, 6, 22]} />
        </Part>
      ))}
      <Part m={L.red} p={[0, 0.14, 0.0]} rotation-y={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.07, 0.01, 6, 14, Math.PI]} />
      </Part>
      <Part geo={rbox(0.08, 0.1, 0.01, 0.003)} m={L.paper} p={[0.04, 0.02, 0.145]} rotation-x={-0.1} castShadow={false} />
    </group>
  )
}

/** Tout ce qui habille le phare en plus des objets d'origine. */
export function LighthouseDress() {
  return (
    <>
      <Mouldings />
      <Bunting />
      <Trophy />
      <Spyglass />
      <WallLantern />
      <FishingCorner />
      <Duffel />
    </>
  )
}
