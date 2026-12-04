import { CatmullRomCurve3, LatheGeometry, TubeGeometry, Vector2, Vector3 } from 'three'
import { Part, SPH, SPH_MID, cyl, rbox, type V3 } from '../parts'
import { D } from './materials'
import { ARCH, LEFT_H } from './Shell'

// Les ajouts de la passe 3 : le cadre de l'arche du fond, la natte de jonc du devant (le narguilé, la darbouka, la tawla), un tas de
// bois au bord de la mare, le mors du dromadaire accroché au mur, le plateau de laiton, les piments, les herbes et l'ail qui sèchent
// aux poutres. Tout est dans le `<Static>` de la scène : les matières déjà fusionnées ne coûtent aucun tracé de plus.

const IN = -3.0
const lathe = (pts: [number, number][], seg = 24) => new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)

// le narguilé : le vase de verre émaillé (pied, panse, épaule, col), le bol de terre, le flexible qui retombe sur la natte
const HK_BASE = lathe([[0.001, 0], [0.065, 0], [0.092, 0.03], [0.108, 0.09], [0.094, 0.155], [0.05, 0.205], [0.032, 0.235], [0.036, 0.25], [0.028, 0.25], [0.001, 0.23]])
const HK_BOWL = lathe([[0.001, 0], [0.02, 0], [0.034, 0.03], [0.05, 0.072], [0.054, 0.078], [0.046, 0.076], [0.03, 0.044], [0.001, 0.025]], 18)
const HOSE = new TubeGeometry(
  new CatmullRomCurve3([[0.03, 0.4, 0], [0.13, 0.41, 0.05], [0.22, 0.26, 0.11], [0.27, 0.07, 0.15], [0.34, 0.02, 0.25], [0.3, 0.02, 0.37], [0.18, 0.02, 0.4], [0.1, 0.02, 0.31]].map(([x, y, z]) => new Vector3(x, y, z))),
  44, 0.013, 8,
)
// la darbouka : un pied évasé, un col étroit, la coupe large sur laquelle on frappe
const DARBUKA = lathe([[0.06, 0], [0.063, 0.012], [0.042, 0.03], [0.03, 0.09], [0.034, 0.15], [0.06, 0.22], [0.105, 0.28], [0.119, 0.3], [0.12, 0.314], [0.1, 0.3]], 28)

/** Le cadre de l'arche du fond : une bande d'enduit clair en claveaux, une clef de voûte, deux montants. */
function ArchFrame() {
  const cx = (ARCH.x0 + ARCH.x1) / 2, R = (ARCH.x1 - ARCH.x0) / 2, spring = ARCH.top - R, r = R + 0.06, N = 15, z = IN + 0.018
  return (
    <>
      {Array.from({ length: N }, (_, i) => {
        if (i === (N - 1) / 2) return null
        const a = ((i + 0.5) / N) * Math.PI
        return <Part key={i} geo={rbox(0.2, 0.12, 0.04, 0.02)} m={D.plaster} p={[cx + Math.cos(a) * r, spring + Math.sin(a) * r, z]} rotation-z={a + Math.PI / 2} castShadow={false} />
      })}
      <Part geo={rbox(0.24, 0.2, 0.06, 0.03)} m={D.beamEnd} p={[cx, spring + r + 0.01, z + 0.006]} castShadow={false} />
      {[ARCH.x0 - 0.06, ARCH.x1 + 0.06].map((x) => <Part key={x} geo={rbox(0.12, spring - 0.34, 0.04, 0.02)} m={D.plaster} p={[x, (spring + 0.34) / 2, z]} castShadow={false} />)}
    </>
  )
}

/** Le narguilé : vase émaillé à col de laiton, tige à nœuds, plateau de cendres, bol de terre et braises, flexible qui serpente sur la natte avec son embout. */
function Hookah({ position, ry = 0, scale = 1 }: { position: V3; ry?: number; scale?: number }) {
  return (
    <group position={position} rotation-y={ry} scale={scale}>
      <Part geo={HK_BASE} m={D.glaze} />
      {[0.04, 0.14].map((y, i) => <Part key={y} m={D.brass} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[i ? 0.098 : 0.083, 0.006, 6, 28]} /></Part>)}
      <Part m={D.brass} p={[0, 0.25, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.032, 0.008, 6, 16]} /></Part>
      <Part geo={cyl(0.015, 0.02, 0.3, 10)} m={D.brass} p={[0, 0.39, 0]} castShadow={false} />
      {[0.31, 0.36, 0.47].map((y) => <Part key={y} geo={SPH_MID} m={D.brassDull} scale={[0.032, 0.02, 0.032]} p={[0, y, 0]} castShadow={false} />)}
      <Part geo={cyl(0.1, 0.092, 0.012, 24)} m={D.brassDull} p={[0, 0.43, 0]} castShadow={false} />
      <Part m={D.brass} p={[0, 0.436, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.1, 0.007, 6, 28]} /></Part>
      <Part geo={HK_BOWL} m={D.clayDark} p={[0, 0.54, 0]} castShadow={false} />
      {[[0.015, 0], [-0.02, 0.012], [0.0, -0.022]].map(([x, z], i) => <Part key={i} geo={SPH_MID} m={i ? D.coal : D.copper} scale={0.017} p={[x, 0.605, z]} castShadow={false} />)}
      <Part geo={cyl(0.009, 0.009, 0.07, 6)} m={D.brass} p={[0.05, 0.4, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={HOSE} m={D.leatherDark} castShadow={false} />
      <Part geo={cyl(0.012, 0.016, 0.1, 8)} m={D.woodDark} p={[0.075, 0.025, 0.28]} rotation={[Math.PI / 2, 0, 0.7]} castShadow={false} />
      <Part geo={cyl(0.017, 0.017, 0.02, 8)} m={D.brass} p={[0.1, 0.025, 0.31]} rotation={[Math.PI / 2, 0, 0.7]} castShadow={false} />
    </group>
  )
}

/** La darbouka debout : le corps de laiton à deux frises de cuivre, la peau crème tendue, le cercle d'acier et ses six tendeurs. */
function Darbuka({ position }: { position: V3 }) {
  return (
    <group position={position} scale={1.25}>
      <Part geo={DARBUKA} m={D.brassDull} />
      {[[0.115, 0.047], [0.2, 0.06]].map(([y, r]) => <Part key={y} m={D.copper} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[r, 0.008, 6, 24]} /></Part>)}
      <Part geo={cyl(0.116, 0.116, 0.008, 28)} m={D.leatherCream} p={[0, 0.322, 0]} castShadow={false} />
      <Part m={D.silver} p={[0, 0.322, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.122, 0.0085, 6, 28]} /></Part>
      {Array.from({ length: 6 }, (_, i) => {
        const a = (i / 6) * Math.PI * 2 + 0.3
        return <Part key={i} geo={SPH_MID} m={D.silver} scale={[0.013, 0.02, 0.013]} p={[Math.cos(a) * 0.126, 0.296, Math.sin(a) * 0.126]} castShadow={false} />
      })}
    </group>
  )
}

/** Le plateau de tawla ouvert : un cadre de bois, les pointes peintes, une barre au milieu, les pions (crème et terre cuite) en piles, deux dés. */
function Tawla({ position, ry = 0 }: { position: V3; ry?: number }) {
  const stack = (x: number, z: number, n: number, m: typeof D.sugar, key: string) =>
    Array.from({ length: n }, (_, i) => <Part key={`${key}${i}`} geo={cyl(0.021, 0.021, 0.011, 14)} m={m} p={[x, 0.0355 + i * 0.0115, z]} castShadow={false} />)
  return (
    <group position={position} rotation-y={ry}>
      <Part geo={rbox(0.5, 0.032, 0.32, 0.012)} m={D.wood} p={[0, 0.016, 0]} castShadow={false} />
      <mesh material={D.tawla} position={[0, 0.0335, 0]} rotation-x={-Math.PI / 2} raycast={() => {}}>
        <planeGeometry args={[0.46, 0.288]} />
      </mesh>
      {[-0.1, 0.1].map((z) => <Part key={z} geo={rbox(0.03, 0.012, 0.03, 0.005)} m={D.brass} p={[0.0, 0.03, z * 1.4]} castShadow={false} />)}
      {stack(-0.2, -0.105, 4, D.sugar, 'a')}
      {stack(0.09, 0.105, 3, D.sugar, 'b')}
      {stack(0.2, -0.105, 4, D.clayDark, 'c')}
      {stack(-0.12, 0.105, 3, D.clayDark, 'd')}
      {stack(-0.045, 0.0, 1, D.sugar, 'e')}
      {[[0.07, -0.02, 0.4], [0.1, 0.03, -0.3]].map(([x, z, r], i) => <Part key={i} geo={rbox(0.017, 0.017, 0.017, 0.004)} m={D.sugar} p={[x, 0.043, z]} rotation-y={r} castShadow={false} />)}
    </group>
  )
}

/** La natte de jonc du devant à gauche, avec ce qu'on pose dessus : le narguilé, la darbouka, la tawla. */
function MatCorner() {
  return (
    <>
      <mesh material={D.reedMat} position={[-1.75, 0.0125, 2.55]} rotation-x={-Math.PI / 2} receiveShadow raycast={() => {}}>
        <planeGeometry args={[2.1, 1.0]} />
      </mesh>
      <Hookah position={[-2.45, 0.0125, 2.4]} ry={0.5} scale={1.15} />
      <Darbuka position={[-1.55, 0.0125, 2.62]} />
      <Tawla position={[-1.0, 0.0125, 2.55]} ry={0.12} />
    </>
  )
}

/** Un tas de bois au bord de la mare : six rondins de palmier en pyramide, leurs bouts clairs, une ficelle. */
function Woodpile({ position, ry = 0 }: { position: V3; ry?: number }) {
  const logs: [number, number, number][] = [[-0.125, 0.058, 0.01], [0.0, 0.058, -0.01], [0.125, 0.058, 0.02], [-0.062, 0.158, 0.0], [0.062, 0.158, 0.01], [0.0, 0.258, -0.01]]
  return (
    <group position={position} rotation-y={ry}>
      {logs.map(([x, y, dz], i) => (
        <group key={i} position={[x, y, dz]}>
          <Part geo={cyl(0.055 + (i % 2) * 0.005, 0.059, 0.52, 10)} m={D.beam} rotation-x={Math.PI / 2} />
          {[-1, 1].map((s) => <Part key={s} geo={cyl(0.05, 0.05, 0.008, 10)} m={D.beamEnd} p={[0, 0, s * 0.262]} rotation-x={Math.PI / 2} castShadow={false} />)}
        </group>
      ))}
      {/* le lien : une ficelle qui fait le tour du tas, un nœud */}
      <Part geo={rbox(0.4, 0.014, 0.014, 0.005)} m={D.rope} p={[0, 0.11, 0.2]} castShadow={false} />
      <Part geo={rbox(0.014, 0.3, 0.014, 0.005)} m={D.rope} p={[-0.2, 0.15, 0.2]} castShadow={false} />
      <Part geo={rbox(0.014, 0.3, 0.014, 0.005)} m={D.rope} p={[0.2, 0.15, 0.2]} castShadow={false} />
      {/* quelques brindilles appuyées au tas */}
      {[0, 1, 2, 3].map((i) => <Part key={i} geo={cyl(0.007, 0.01, 0.32, 5)} m={D.beam} p={[0.26 + i * 0.012, 0.15, -0.1 + i * 0.07]} rotation-z={-0.35 - i * 0.04} castShadow={false} />)}
    </group>
  )
}

/** Le mors du dromadaire, pendu à une cheville du mur du fond : deux sangles de cuir, l'anneau de laiton, le museau à pompons, les glands. */
function Bridle({ position }: { position: V3 }) {
  return (
    <group position={position} scale={1.3}>
      <Part geo={cyl(0.018, 0.018, 0.14, 8)} m={D.woodDark} p={[0, 0, 0.07]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={SPH_MID} m={D.woodDark} scale={0.03} p={[0, 0, 0.14]} castShadow={false} />
      {[-1, 1].map((s) => <Part key={s} geo={rbox(0.03, 0.46, 0.012, 0.005)} m={D.leather} p={[s * 0.07, -0.24, 0.12]} rotation-z={s * -0.16} castShadow={false} />)}
      <Part m={D.leatherDark} p={[0, -0.12, 0.125]} castShadow={false}><torusGeometry args={[0.075, 0.012, 6, 20, Math.PI]} /></Part>
      <Part m={D.leather} p={[0, -0.35, 0.115]} castShadow={false}><torusGeometry args={[0.1, 0.014, 6, 24]} /></Part>
      <Part m={D.brass} p={[0, -0.47, 0.115]} castShadow={false}><torusGeometry args={[0.032, 0.007, 6, 14]} /></Part>
      {[-0.07, 0.0, 0.07].map((x, i) => <Part key={x} geo={SPH_MID} m={D.cushionPlain} scale={[0.028, 0.03, 0.028]} p={[x, -0.22 - i * 0.02, 0.135]} castShadow={false} />)}
      {[-0.1, 0.1].map((x) => (
        <group key={x} position={[x, -0.43, 0.115]}>
          <Part geo={cyl(0.003, 0.003, 0.06, 4)} m={D.rope} p={[0, 0.03, 0]} castShadow={false} />
          <Part geo={SPH_MID} m={D.tassel} scale={[0.022, 0.034, 0.022]} p={[0, -0.025, 0]} castShadow={false} />
          <Part geo={SPH_MID} m={D.brass} scale={0.02} p={[0, -0.07, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

/** Un grand plateau de laiton repoussé, accroché au mur de gauche : bord roulé, trois frises en cercles, un bouton central, une cordelette. */
function WallPlate({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={cyl(0.28, 0.27, 0.018, 40)} m={D.brassDull} rotation-z={Math.PI / 2} />
      <Part m={D.brass} rotation-y={Math.PI / 2} castShadow={false}><torusGeometry args={[0.278, 0.012, 8, 40]} /></Part>
      {[0.23, 0.16, 0.09].map((r, i) => <Part key={r} m={i % 2 ? D.copper : D.brass} p={[0.011, 0, 0]} rotation-y={Math.PI / 2} castShadow={false}><torusGeometry args={[r, 0.006, 6, 36]} /></Part>)}
      {Array.from({ length: 16 }, (_, i) => {
        const a = (i / 16) * Math.PI * 2
        return <Part key={i} geo={SPH_MID} m={D.brass} scale={[0.006, 0.014, 0.014]} p={[0.011, Math.cos(a) * 0.195, Math.sin(a) * 0.195]} castShadow={false} />
      })}
      <Part geo={SPH} m={D.brass} scale={[0.014, 0.04, 0.04]} p={[0.012, 0, 0]} castShadow={false} />
      <Part geo={cyl(0.009, 0.009, 0.05, 6)} m={D.woodDark} p={[-0.03, 0.31, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      {[-1, 1].map((s) => <Part key={s} geo={cyl(0.004, 0.004, 0.2, 4)} m={D.rope} p={[-0.012, 0.19, s * 0.03]} rotation-x={s * -0.28} castShadow={false} />)}
    </group>
  )
}

/** Un chapelet de piments rouges pendu à une poutre du mur de gauche (douze piments tête-bêche sur une ficelle). */
function Chilies({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={cyl(0.004, 0.004, 0.44, 4)} m={D.rope} p={[0, -0.22, 0]} castShadow={false} />
      {Array.from({ length: 12 }, (_, i) => {
        const s = i % 2 ? 1 : -1
        return (
          <group key={i} position={[s * 0.02, -0.05 - i * 0.033, s * 0.012]} rotation-z={s * 0.22}>
            <Part geo={SPH} m={D.chili} scale={[0.014, 0.05, 0.014]} p={[0, -0.03, 0]} castShadow={false} />
            <Part geo={SPH_MID} m={D.herb} scale={[0.011, 0.01, 0.011]} p={[0, 0.02, 0]} castShadow={false} />
          </group>
        )
      })}
    </group>
  )
}

/** Un bouquet d'herbes qui sèchent la tête en bas (une touffe de feuilles ficelée, trois brins) et une tresse d'ail. */
function Herbs({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={cyl(0.004, 0.004, 0.1, 4)} m={D.rope} p={[0, -0.05, 0]} castShadow={false} />
      {[[0, 0.12], [0.03, -0.1], [-0.03, 0.05]].map(([dx, rz], i) => (
        <Part key={i} m={i === 1 ? D.reedDry : D.herb} p={[dx, -0.24, i * 0.01]} rotation-z={rz} castShadow={false}><coneGeometry args={[0.065 - i * 0.008, 0.26, 10]} /></Part>
      ))}
      <Part m={D.rope} p={[0, -0.12, 0]} rotation-x={Math.PI / 2} castShadow={false}><torusGeometry args={[0.022, 0.006, 5, 12]} /></Part>
    </group>
  )
}

function GarlicBraid({ position }: { position: V3 }) {
  return (
    <group position={position}>
      <Part geo={cyl(0.004, 0.004, 0.08, 4)} m={D.rope} p={[0, -0.04, 0]} castShadow={false} />
      <Part geo={cyl(0.012, 0.012, 0.3, 6)} m={D.rope} p={[0, -0.2, 0]} castShadow={false} />
      {Array.from({ length: 7 }, (_, i) => {
        const s = i % 2 ? 1 : -1
        return (
          <group key={i} position={[s * 0.026, -0.1 - i * 0.04, s * 0.01]}>
            <Part geo={SPH} m={D.garlic} scale={[0.034, 0.028, 0.034]} castShadow={false} />
            <Part m={D.garlic} p={[0, 0.03, 0]} castShadow={false}><coneGeometry args={[0.01, 0.03, 6]} /></Part>
          </group>
        )
      })}
    </group>
  )
}

export function OasisExtras() {
  return (
    <>
      <ArchFrame />
      <MatCorner />
      <Woodpile position={[2.5, 0, 0.72]} ry={0.2} />
      <Bridle position={[-0.12, 2.05, IN + 0.01]} />
      <WallPlate position={[IN + 0.045, 1.5, -0.4]} />
      <Chilies position={[IN + 0.3, LEFT_H - 0.42, 1.05]} />
      <Herbs position={[IN + 0.3, LEFT_H - 0.42, 0.15]} />
      <GarlicBraid position={[IN + 0.3, LEFT_H - 0.42, 2.92]} />
    </>
  )
}
