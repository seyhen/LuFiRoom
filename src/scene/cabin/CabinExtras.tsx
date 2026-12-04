import { BoxGeometry, CanvasTexture, ExtrudeGeometry, Path, Shape } from 'three'
import { TAU } from '../../math'
import { M } from '../materials'
import { Batch, Part, SPH, cyl, rbox, worldUV, type Item } from '../parts'
import { makeCanvas } from '../textures'
import { C } from './materials'

// Une boîte à angles vifs (12 triangles) pour les petites pièces dont le congé ne se verrait pas : repères, aiguilles, sangles.
const boxes = new Map<string, BoxGeometry>()
const sbox = (w: number, h: number, d: number) => {
  const k = `${w},${h},${d}`
  let g = boxes.get(k)
  if (!g) boxes.set(k, (g = new BoxGeometry(w, h, d)))
  return g
}

// ---- Le calendrier de l'Avent : une toile de feutre canneberge, vingt-quatre poches numérotées, de quatre couleurs.
function adventTexture() {
  const [c, x] = makeCanvas(256, 384)
  x.fillStyle = '#b8475d'
  x.fillRect(0, 0, 256, 384)
  x.strokeStyle = '#f6e6d2'
  x.lineWidth = 3
  x.setLineDash([8, 6])
  x.strokeRect(9, 9, 238, 366)
  x.setLineDash([])
  const cols = ['#2f7d6d', '#f4c75a', '#fff1dc', '#6aa5c9']
  for (let n = 0; n < 24; n++) {
    const px = 22 + (n % 4) * 56, py = 24 + Math.floor(n / 4) * 58
    x.fillStyle = cols[(n + Math.floor(n / 4)) % 4]
    x.beginPath(); x.roundRect(px, py, 46, 44, [4, 4, 12, 12]); x.fill()
    x.fillStyle = 'rgba(0,0,0,.14)'
    x.fillRect(px, py, 46, 5)
    x.fillStyle = n % 4 === 1 ? '#7a3040' : '#fffaf0'
    x.font = 'bold 20px Nunito, sans-serif'
    x.textAlign = 'center'
    x.textBaseline = 'middle'
    x.fillText(String(n + 1), px + 23, py + 26)
  }
  return new CanvasTexture(c)
}
const adventTex = adventTexture()
const advent = M.cream.clone()
advent.map = adventTex
advent.color.set(0xffffff)

/** Sous la fenêtre, à gauche du coffre : le calendrier de l'Avent, ses deux baguettes de bois et sa ganse au clou. */
export function AdventCalendar() {
  return (
    <group position={[0.96, 1.52, -2.965]}>
      <Part geo={rbox(0.6, 0.84, 0.04, 0.02)} m={C.felt} />
      <mesh material={advent} position={[0, 0, 0.0215]} receiveShadow>
        <planeGeometry args={[0.57, 0.81]} />
      </mesh>
      {[0.44, -0.44].map((y) => (
        <Part key={y} geo={cyl(0.017, 0.017, 0.7, 8)} m={C.beam} p={[0, y, 0.025]} rotation-z={Math.PI / 2} castShadow={false} />
      ))}
      {[-0.35, 0.35].map((x) => (
        <Part key={x} geo={SPH} m={C.gold} scale={0.025} p={[x, 0.44, 0.025]} castShadow={false} />
      ))}
      {/* la ganse de laine et son clou */}
      {[-1, 1].map((s) => (
        <Part key={s} geo={cyl(0.006, 0.006, 0.3, 5)} m={C.wool} p={[s * 0.15, 0.6, 0.03]} rotation-z={-s * 0.65} castShadow={false} />
      ))}
      <Part geo={cyl(0.012, 0.012, 0.06, 8)} m={C.gold} p={[0, 0.72, 0.02]} rotation-x={Math.PI / 2} castShadow={false} />
    </group>
  )
}

// ---- Des raquettes à neige : un cadre de frêne en goutte d'eau, un tressage de lanières crème, des attaches de cuir.
const racket = (() => {
  const sh = new Shape()
  sh.moveTo(0, 0.35)
  sh.bezierCurveTo(0.19, 0.35, 0.17, 0.0, 0.05, -0.3)
  sh.lineTo(0.014, -0.4)
  sh.lineTo(-0.014, -0.4)
  sh.lineTo(-0.05, -0.3)
  sh.bezierCurveTo(-0.17, 0.0, -0.19, 0.35, 0, 0.35)
  const hole = new Path()
  hole.moveTo(0, 0.318)
  hole.bezierCurveTo(0.155, 0.318, 0.14, 0.0, 0.036, -0.27)
  hole.lineTo(-0.036, -0.27)
  hole.bezierCurveTo(-0.14, 0.0, -0.155, 0.318, 0, 0.318)
  sh.holes.push(hole)
  const g = new ExtrudeGeometry(sh, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.014, bevelSize: 0.012, bevelSegments: 2, curveSegments: 7 })
  g.translate(0, 0, -0.015)
  return g
})()
// Les lanières : une rangée tous les 5 cm, et une diagonale sur deux ; largeur = celle du trou à cette hauteur.
const halfW = (y: number) => (y > 0 ? 0.14 - 0.1 * (y / 0.33) ** 3 : 0.14 * (1 - (-y / 0.3) ** 1.7) + 0.006)
const LACES: Item[] = Array.from({ length: 12 }, (_, i) => {
  const y = 0.28 - i * 0.05, w = Math.max(halfW(y) - 0.01, 0.01)
  return { p: [0, y, 0], s: [0.004, w * 2, 0.004], r: [0, 0, Math.PI / 2] }
})
const DIAG: Item[] = Array.from({ length: 8 }, (_, i) => ({ p: [(i - 3.5) * 0.026, 0.02 - Math.abs(i - 3.5) * 0.012, 0], s: [0.003, 0.5, 0.003], r: [0, 0, (i % 2 ? 1 : -1) * 0.2] }))

function Snowshoe({ p, rot }: { p: [number, number, number]; rot: number }) {
  return (
    <group position={p} rotation-y={Math.PI / 2} rotation-z={rot} scale={1.2}>
      <Part geo={racket} m={C.cut} />
      <Batch geo={cyl(1, 1, 1, 5)} m={C.wool} items={LACES} />
      <Batch geo={cyl(1, 1, 1, 5)} m={C.wool} items={DIAG} />
      {/* l'attache de cuir sous le pied : une sangle en travers et deux pontets */}
      <Part geo={sbox(0.26, 0.045, 0.05)} m={C.beam} p={[0, -0.06, 0.012]} />
      <Part geo={sbox(0.045, 0.2, 0.04)} m={C.beam} p={[0, 0.0, 0.012]} castShadow={false} />
      {[-1, 1].map((s) => (
        <Part key={s} geo={sbox(0.03, 0.07, 0.05)} m={C.iron} p={[s * 0.115, -0.06, 0.012]} castShadow={false} />
      ))}
    </group>
  )
}

/** Au mur de gauche, derrière le sapin : deux raquettes à neige pendues à une cheville de bois, chacune par une ganse de laine. */
export function Snowshoes() {
  return (
    <group>
      <Snowshoe p={[-2.915, 2.0, 2.2]} rot={0.1} />
      <Snowshoe p={[-2.915, 1.96, 2.62]} rot={-0.08} />
      <Part geo={cyl(0.022, 0.022, 0.12, 10)} m={C.beam} p={[-2.94, 2.58, 2.41]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={sbox(0.03, 0.09, 0.14)} m={C.beam} p={[-2.99, 2.58, 2.41]} castShadow={false} />
      {[2.2, 2.62].map((z) => (
        <Part key={z} geo={cyl(0.006, 0.006, 0.17, 5)} m={C.wool} p={[-2.93, 2.45, (z + 2.41) / 2]} rotation-x={((2.41 - z) / 0.17) * 0.9} castShadow={false} />
      ))}
    </group>
  )
}

// ---- Une horloge à coucou : maison de bois, toit de bardeaux, cadran, petite porte, balancier et deux pommes de pin.
const roof = (() => {
  const g = cyl(0.001, 0.25, 0.17, 4).clone()
  g.rotateY(Math.PI / 4)
  return g
})()

export function CuckooClock() {
  return (
    <group position={[-2.935, 2.25, -1.85]} rotation-y={Math.PI / 2} scale={1.3}>
      <Part geo={rbox(0.34, 0.36, 0.15, 0.03)} m={C.beam} />
      {/* planches du devant, bardeaux du toit en deux marches */}
      <Part geo={sbox(0.3, 0.32, 0.02)} m={C.cut} p={[0, 0, 0.078]} castShadow={false} />
      <Part geo={roof} m={C.cranberry} p={[0, 0.265, 0]} scale={[1.05, 1, 0.75]} />
      <Part geo={sbox(0.4, 0.035, 0.24)} m={C.cranberryLight} p={[0, 0.185, 0]} castShadow={false} />
      {/* le cadran : un disque crème, douze repères, deux aiguilles à dix heures dix */}
      <Part geo={cyl(0.105, 0.105, 0.016, 24)} m={C.deckPlate} p={[0, -0.02, 0.093]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part m={C.brass} p={[0, -0.02, 0.1]} castShadow={false}>
        <torusGeometry args={[0.108, 0.01, 8, 24]} />
      </Part>
      {Array.from({ length: 12 }, (_, i) => {
        const a = (i / 12) * TAU
        return <Part key={i} geo={sbox(0.008, i % 3 ? 0.018 : 0.03, 0.006)} m={C.iron} p={[Math.sin(a) * 0.085, -0.02 + Math.cos(a) * 0.085, 0.103]} rotation-z={-a} castShadow={false} />
      })}
      <Part geo={sbox(0.008, 0.07, 0.006)} m={C.iron} p={[-0.02, 0.0, 0.106]} rotation-z={0.9} castShadow={false} />
      <Part geo={sbox(0.008, 0.09, 0.006)} m={C.iron} p={[0.02, 0.005, 0.108]} rotation-z={-0.9} castShadow={false} />
      {/* la porte du coucou, au-dessus du cadran */}
      <Part geo={sbox(0.07, 0.08, 0.02)} m={C.log} p={[0, 0.13, 0.082]} castShadow={false} />
      <Part geo={SPH} m={C.gold} scale={0.012} p={[0.02, 0.13, 0.095]} castShadow={false} />
      {/* balancier, chaînes et pommes de pin */}
      <Part geo={cyl(0.004, 0.004, 0.36, 5)} m={C.brass} p={[0, -0.36, 0.0]} castShadow={false} />
      <Part geo={cyl(0.05, 0.05, 0.012, 16)} m={C.brass} p={[0, -0.54, 0.0]} rotation-x={Math.PI / 2} castShadow={false} />
      {[-0.09, 0.09].map((x, i) => (
        <group key={x}>
          <Part geo={cyl(0.004, 0.004, 0.3 + i * 0.1, 5)} m={C.brass} p={[x, -0.33 - i * 0.05, 0]} castShadow={false} />
          <Part geo={SPH} m={C.bark} scale={[0.04, 0.062, 0.04]} p={[x, -0.5 - i * 0.1, 0]} castShadow={false} />
          <Part geo={SPH} m={C.bark} scale={[0.028, 0.02, 0.028]} p={[x, -0.44 - i * 0.1, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

// ---- Un banc à bottes : planche d'assise, montants, claie du bas où sèchent deux paires de bottes, un plaid plié et un bonnet.
const boot = (() => {
  const sh = new Shape()
  sh.moveTo(-0.075, 0)
  sh.lineTo(0.12, 0)
  sh.bezierCurveTo(0.155, 0, 0.165, 0.035, 0.14, 0.06)
  sh.bezierCurveTo(0.12, 0.09, 0.085, 0.1, 0.055, 0.13)
  sh.lineTo(0.05, 0.3)
  sh.lineTo(-0.062, 0.3)
  sh.lineTo(-0.072, 0.1)
  sh.bezierCurveTo(-0.082, 0.06, -0.082, 0.02, -0.075, 0)
  const g = new ExtrudeGeometry(sh, { depth: 0.06, bevelEnabled: true, bevelThickness: 0.014, bevelSize: 0.014, bevelSegments: 2, curveSegments: 5 })
  g.translate(0, 0, -0.03)
  g.rotateY(-Math.PI / 2)
  return g
})()
const BOOTS: Item[] = [
  { p: [-0.24, 0.17, 0.0], s: 1, r: [0, 0.1, 0], c: 0xd25c72 },
  { p: [-0.12, 0.17, 0.02], s: 1, r: [0, -0.06, 0], c: 0xd25c72 },
  { p: [0.12, 0.17, 0.0], s: 1, r: [0, 0.08, 0], c: 0x3f9474 },
  { p: [0.24, 0.17, -0.02], s: 1, r: [0, -0.12, 0], c: 0x3f9474 },
]
const CUFFS: Item[] = BOOTS.map((b) => ({ p: [b.p[0], b.p[1] + 0.29, b.p[2] - 0.006], s: [0.052, 0.045, 0.052] as [number, number, number] }))
const SOLES: Item[] = BOOTS.map((b) => ({ p: [b.p[0], b.p[1] + 0.008, b.p[2] + 0.028], s: [0.062, 0.026, 0.235] as [number, number, number] }))

export function BootBench() {
  return (
    <group position={[2.35, 0, 2.88]} rotation-y={0}>
      <Part geo={rbox(0.94, 0.06, 0.34, 0.025)} m={C.beam} p={[0, 0.44, 0]} />
      <Part geo={sbox(0.9, 0.025, 0.3)} m={C.beam} p={[0, 0.15, 0]} />
      {[-0.4, 0.4].map((x) => [-0.12, 0.12].map((z) => <Part key={`${x}${z}`} geo={sbox(0.06, 0.44, 0.06)} m={C.log} p={[x, 0.22, z]} />))}
      {/* le plaid plié (deux couches, tartan) et le bonnet à pompon */}
      <Part geo={worldUV(rbox(0.46, 0.05, 0.28, 0.02), 0.5)} m={C.tartan} p={[-0.2, 0.495, 0.0]} rotation-y={0.06} />
      <Part geo={worldUV(rbox(0.4, 0.04, 0.26, 0.018), 0.5)} m={C.tartan} p={[-0.2, 0.54, 0.0]} rotation-y={-0.1} />
      <group position={[0.26, 0.5, 0.02]}>
        <Part geo={SPH} m={C.cranberry} scale={[0.1, 0.075, 0.1]} p={[0, 0.03, 0]} />
        <Part m={C.wool} p={[0, 0.0, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.095, 0.03, 8, 18]} />
        </Part>
        <Part geo={SPH} m={C.wool} scale={0.035} p={[0, 0.11, 0]} castShadow={false} />
      </group>
      {/* sur la claie : les bottes (rangées par deux), leurs revers de laine et leurs semelles */}
      <Batch geo={boot} m={C.tint} items={BOOTS} />
      <Batch geo={cyl(1, 1, 1, 12)} m={C.wool} items={CUFFS} />
      <Batch geo={rbox(1, 1, 1, 0.3)} m={C.cut} items={SOLES} />
    </group>
  )
}

// ---- Une souche de bois en guise de table : un tronc scié, ses cernes dessus, un livre ouvert, une tasse, deux livres.
export function StumpTable() {
  return (
    <group position={[-2.45, 0, -0.62]} rotation-y={0.4}>
      <Part geo={cyl(0.22, 0.26, 0.4, 16)} m={C.bark} p={[0, 0.2, 0]} />
      <Part geo={cyl(0.225, 0.225, 0.012, 20)} m={C.rings} p={[0, 0.404, 0]} />
            <group position={[-0.02, 0.42, 0.0]} rotation-y={0.3}>
        <Part geo={sbox(0.2, 0.012, 0.15)} m={C.cranberry} castShadow={false} />
        {[-1, 1].map((s) => (
          <Part key={s} geo={sbox(0.095, 0.02, 0.135)} m={C.wool} p={[s * 0.05, 0.012, 0]} rotation-z={-s * 0.05} castShadow={false} />
        ))}
      </group>
      <Part geo={sbox(0.16, 0.03, 0.12)} m={C.pine} p={[0.1, 0.43, -0.1]} rotation-y={0.5} castShadow={false} />
      <Part geo={sbox(0.14, 0.025, 0.1)} m={C.gold} p={[0.1, 0.458, -0.1]} rotation-y={0.2} castShadow={false} />
      <Part geo={cyl(0.04, 0.034, 0.075, 14)} m={C.cranberryLight} p={[-0.12, 0.446, -0.1]} />
    </group>
  )
}
