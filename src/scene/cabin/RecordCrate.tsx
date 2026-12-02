import { Batch, Part, rbox, cyl, type Item } from '../parts'
import { C } from './materials'

// Devant le coffre, à sa droite, à 0,2 de lui (et non collée contre) : on y choisit le prochain disque. Une vraie caisse de bois : quatre
// montants, trois lattes par côté (le fond et la gauche), deux lattes basses devant et à droite (côtés caméra) pour voir les pochettes se tenir
// debout dedans, une poignée découpée sur chaque petit côté. Un disque noir à étiquette canneberge est appuyé contre la façade.
const X = 2.85, Z = -1.78
const W = 0.5, D = 0.68, Y0 = 0.07

// Pochettes debout, rangées contre la paroi du fond, un peu penchées : canneberge, crème, sapin, or, ciel, rose, bois.
const COVERS = [0xd25c72, 0xfff1dc, 0x2f7d6d, 0xf4c75a, 0x7fb4d6, 0xf3afc6, 0xb9794f, 0xd25c72]
const SLEEVES: Item[] = COVERS.map((c, i) => ({ p: [X - 0.02, 0.27, Z - 0.28 + i * 0.075], s: [0.3, 0.34, 0.014], r: [i % 3 === 0 ? 0.1 : -0.07, 0, 0], c }))
// Les lattes : tons de bois qui alternent un peu.
const TONE = [0xffffff, 0xe6cdb8, 0xf4e0cf]
const SLATS: Item[] = [
  // le fond (3 lattes, hautes) et le côté gauche (3 lattes)
  ...[0, 1, 2].map((i): Item => ({ p: [X, Y0 + 0.05 + i * 0.1, Z - D / 2], s: [W + 0.03, 0.088, 0.024], c: TONE[i] })),
  ...[0, 1, 2].map((i): Item => ({ p: [X - W / 2, Y0 + 0.05 + i * 0.1, Z], s: [0.024, 0.088, D], c: TONE[(i + 1) % 3] })),
  // devant et à droite : deux lattes basses
  ...[0, 1].map((i): Item => ({ p: [X, Y0 + 0.05 + i * 0.1, Z + D / 2], s: [W + 0.03, 0.088, 0.024], c: TONE[(i + 2) % 3] })),
  ...[0, 1].map((i): Item => ({ p: [X + W / 2, Y0 + 0.05 + i * 0.1, Z], s: [0.024, 0.088, D], c: TONE[i] })),
]
const POSTS: Item[] = [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sz]) => ({ p: [X + sx * (W / 2 + 0.005), Y0 + (sz < 0 ? 0.16 : 0.11), Z + sz * (D / 2 + 0.005)], s: [0.04, sz < 0 ? 0.34 : 0.24, 0.04] }))

/** Une caisse de disques à côté du coffre, pour choisir le prochain. */
export function RecordCrate() {
  return (
    <>
      <Part geo={rbox(W, 0.04, D, 0.015)} m={C.beam} p={[X, 0.05, Z]} />
      {/* deux patins sous la caisse, pour qu'elle ne traîne pas au sol */}
      {[-1, 1].map((sd) => (
        <Part key={sd} geo={rbox(0.05, 0.03, D + 0.02, 0.012)} m={C.log} p={[X + sd * 0.18, 0.015, Z]} castShadow={false} />
      ))}
      <Batch geo={rbox(1, 1, 1, 0.06, 1)} m={C.log} items={SLATS} shadow />
      <Batch geo={rbox(1, 1, 1, 0.06, 1)} m={C.beam} items={POSTS} shadow />
      {/* les poignées découpées des petits côtés (le côté caméra à droite) */}
      <Part geo={rbox(0.014, 0.035, 0.16, 0.012)} m={C.soot} p={[X + W / 2 + 0.014, Y0 + 0.14, Z]} castShadow={false} />
      <Batch geo={rbox(1, 1, 1, 0.2)} m={C.paper} items={SLEEVES} shadow />
      {/* le disque noir appuyé contre la façade : galette, étiquette canneberge, trou */}
      <group position={[X + 0.03, 0.17, Z + D / 2 + 0.17]} rotation={[-0.32, 0.2, 0]}>
        <Part geo={cyl(0.15, 0.15, 0.006, 28)} m={C.vinylEdge} rotation-x={Math.PI / 2} castShadow={false} />
        <Part geo={cyl(0.05, 0.05, 0.008, 18)} m={C.cranberry} rotation-x={Math.PI / 2} castShadow={false} />
      </group>
    </>
  )
}
