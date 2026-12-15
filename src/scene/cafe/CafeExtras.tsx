import { useEffect, useMemo } from 'react'
import { CanvasTexture, Float32BufferAttribute, LatheGeometry, Vector2 } from 'three'
import { TAU } from '../../math'
import { M } from '../materials'
import { Part, SPH, cyl, rbox } from '../parts'
import { Fern } from '../nature/Fern'
import { Vessel, innerR } from '../igloo/Vessel'
import { makeCanvas } from '../textures'
import { K } from './materials'
import { preloadGlb, useGlb } from '../glb'
import { METAL, useBaked } from './decorMat'

const turned = (pts: [number, number][], seg = 24) => new LatheGeometry(pts.map(([r, y]) => new Vector2(r, y)), seg)

// ---- Un tapis rond de laine tissée sous la table ronde : anneaux bordeaux, crème, marine, moutarde, et une frise de losanges.
function kilimTexture() {
  const [c, x] = makeCanvas(512, 512)
  const R = 256
  const ring = (r0: number, r1: number, col: string) => {
    x.fillStyle = col
    x.beginPath(); x.arc(R, R, r1, 0, TAU); x.arc(R, R, r0, 0, TAU, true); x.fill('evenodd')
  }
  x.fillStyle = '#8e2f3a'; x.beginPath(); x.arc(R, R, R, 0, TAU); x.fill()
  ring(236, 248, '#f3e8d6')
  ring(214, 224, '#25365e')
  ring(150, 160, '#d9a441')
  ring(100, 108, '#f3e8d6')
  // la frise de losanges entre deux anneaux
  for (let i = 0; i < 24; i++) {
    const a = (i / 24) * TAU, r = 187
    x.save(); x.translate(R + Math.cos(a) * r, R + Math.sin(a) * r); x.rotate(a + Math.PI / 4)
    x.fillStyle = i % 2 ? '#f3e8d6' : '#d9a441'
    x.fillRect(-9, -9, 18, 18)
    x.fillStyle = '#25365e'; x.fillRect(-3.5, -3.5, 7, 7)
    x.restore()
  }
  // le médaillon : une étoile à huit branches
  x.fillStyle = '#25365e'
  x.beginPath()
  for (let i = 0; i < 16; i++) { const a = (i / 16) * TAU, d = i % 2 ? 34 : 82; x.lineTo(R + Math.cos(a) * d, R + Math.sin(a) * d) }
  x.closePath(); x.fill()
  x.fillStyle = '#f3e8d6'
  x.beginPath(); x.arc(R, R, 22, 0, TAU); x.fill()
  x.fillStyle = '#8e2f3a'
  x.beginPath(); x.arc(R, R, 10, 0, TAU); x.fill()
  // le grain du tissage
  x.globalAlpha = 0.07; x.fillStyle = '#000'
  for (let y = 0; y < 512; y += 4) x.fillRect(0, y, 512, 1)
  const t = new CanvasTexture(c)
  t.anisotropy = 4
  return t
}
const kilim = M.cream.clone()
kilim.map = kilimTexture()
kilim.color.set(0xffffff)
kilim.roughness = 0.95
kilim.clearcoat = 0
// la galette, son jonc et sa frange viennent de Blender (kilim.py) : blancs, le dessin vient de la texture, dont les UV se calculent ci-dessous
kilim.vertexColors = true
const KR = 0.98
preloadGlb('cafe', ['kilim', 'trolley'])

/** Le tapis rond sous la table ronde du devant. Posé à 1,4 cm : sous le tartan (3,6 cm), au-dessus du chevron. */
export function RoundKilim() {
  const geo = useGlb('cafe', 'kilim')
  // les UV, comme ceux du disque d'origine : le centre de la texture au centre du tapis ; la frange, au-delà du bord, prend la teinte crème
  // du dernier anneau, et le jonc la couleur du bord
  const g = useMemo(() => {
    const c = geo.clone()
    const p = c.attributes.position, uv = new Float32Array(p.count * 2)
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i), z = p.getZ(i), r = Math.hypot(x, z) / KR
      const k = r > 1.015 ? 0.945 / r : Math.min(1, 0.999 / Math.max(r, 1e-6))
      uv[i * 2] = (x * k / KR + 1) / 2
      uv[i * 2 + 1] = (1 - z * k / KR) / 2
    }
    c.setAttribute('uv', new Float32BufferAttribute(uv, 2))
    return c
  }, [geo])
  useEffect(() => () => g.dispose(), [g])
  return <Part geo={g} m={kilim} p={[1.1, 0, 1.3]} castShadow={false} />
}

// ---- Le chariot à thé : plateau et claie de noyer, montants de laiton, poignée, grandes roues, théière, cloche à gâteau, tasses.
const TEAPOT = turned([[0.001, 0], [0.05, 0], [0.075, 0.025], [0.085, 0.06], [0.07, 0.095], [0.04, 0.11], [0.03, 0.12], [0.001, 0.12]], 22)
const DOME = turned([[0.14, 0.0], [0.145, 0.012], [0.13, 0.07], [0.09, 0.14], [0.04, 0.18], [0.001, 0.19]], 24)
const CUP = turned([[0.001, 0], [0.02, 0], [0.034, 0.012], [0.04, 0.04], [0.042, 0.054]], 18)
const Cup = ({ p, rot = 0 }: { p: [number, number, number]; rot?: number }) => (
  <group position={p} rotation-y={rot}>
    <Part geo={cyl(0.058, 0.05, 0.01, 18)} m={K.cream} castShadow={false} />
    <Part geo={CUP} m={K.cream} p={[0, 0.008, 0]} castShadow={false} />
    <Part m={K.cream} p={[0.05, 0.035, 0]} castShadow={false}>
      <torusGeometry args={[0.018, 0.006, 6, 12, Math.PI]} />
    </Part>
    <Part geo={cyl(0.034, 0.034, 0.004, 14)} m={K.tea} p={[0, 0.054, 0]} castShadow={false} />
  </group>
)

export function TeaTrolley() {
  const Y = 0.8
  // plateau et claie de noyer, galerie de laiton, montants, poignée tournée et son torchon, roues à rayons, roulettes : Blender (trolley.py)
  const [FRAME, lacquer] = useBaked('trolley', METAL)
  return (
    <group position={[-0.95, 0, 2.3]} rotation-y={0.22}>
      <Part geo={FRAME} m={lacquer} />
      {/* sur le plateau : la théière, la cloche à gâteau, deux tasses sur leurs soucoupes */}
      <group position={[-0.2, Y + 0.02, 0.02]}>
        <Part geo={TEAPOT} m={K.teal} />
        <Part geo={SPH} m={K.brass} scale={0.016} p={[0, 0.138, 0]} castShadow={false} />
        <Part m={K.teal} p={[0.115, 0.075, 0]} rotation-z={-0.9} castShadow={false}>
          <cylinderGeometry args={[0.012, 0.022, 0.08, 8]} />
        </Part>
        <Part m={K.teal} p={[-0.095, 0.065, 0]} rotation-y={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.04, 0.009, 6, 14, Math.PI]} />
        </Part>
      </group>
      <group position={[0.2, Y + 0.02, -0.05]}>
        <Part geo={cyl(0.15, 0.15, 0.012, 22)} m={K.cream} castShadow={false} />
        <Part geo={cyl(0.02, 0.02, 0.04, 8)} m={K.cream} p={[0, 0.026, 0]} castShadow={false} />
        <Part geo={cyl(0.13, 0.13, 0.03, 22)} m={K.scone} p={[0, 0.058, 0]} castShadow={false} />
        <Part geo={cyl(0.122, 0.122, 0.006, 22)} m={K.cream} p={[0, 0.076, 0]} castShadow={false} />
        {[0, 2.1, 4.2].map((a) => <Part key={a} geo={SPH} m={K.berry} scale={0.016} p={[Math.cos(a) * 0.07, 0.088, Math.sin(a) * 0.07]} castShadow={false} />)}
        <Part geo={DOME} m={M.glass} p={[0, 0.03, 0]} castShadow={false} />
      </group>
      <Cup p={[-0.02, Y + 0.02, 0.15]} rot={0.4} />
      <Cup p={[-0.32, Y + 0.02, -0.15]} rot={-0.6} />
      {/* sur la claie : une pile de livres de couleurs, un panier à serviettes, une bouilloire de cuivre */}
      {[[0.3, 0, K.burgundy, 0.27, 0.16], [0.3, 0.032, K.navy, 0.25, 0.15], [0.3, 0.062, K.mustard, 0.26, 0.17], [0.3, 0.092, M.pink, 0.22, 0.14]].map(([x, y, m, w, d], i) => (
        <Part key={i} geo={rbox(w as number, 0.03, d as number, 0.008)} m={m as typeof K.navy} p={[x as number, 0.32 + (y as number) + 0.015, 0.02]} rotation-y={i * 0.09 - 0.1} castShadow={false} />
      ))}
      <group position={[-0.15, 0.315, 0.0]}>
        <Part geo={cyl(0.1, 0.085, 0.14, 16)} m={K.wickerInner} p={[0, 0.07, 0]} />
        <Part geo={cyl(0.09, 0.09, 0.01, 16)} m={K.wool} p={[0, 0.14, 0]} castShadow={false} />
      </group>
    </group>
  )
}

// ---- Une fougère dans un cache-pot de laiton, sur trois pieds, au coin avant gauche de la salle.
export function BrassFern() {
  return (
    <group position={[-2.55, 0, 2.5]}>
      {[0, 1, 2].map((i) => {
        const a = (i / 3) * TAU + 0.4
        return <Part key={i} geo={cyl(0.012, 0.016, 0.22, 6)} m={K.iron} p={[Math.cos(a) * 0.14, 0.11, Math.sin(a) * 0.14]} castShadow={false} />
      })}
      <Vessel p={[0, 0.2, 0]} rt={0.23} rb={0.17} h={0.3} m={K.brass} inner={K.brassInner} t={0.012} />
      <Part geo={cyl(innerR(0.23, 0.17, 0.3, 0.26, 0.012), innerR(0.23, 0.17, 0.3, 0.0, 0.012), 0.26, 18)} m={K.soil} p={[0, 0.34, 0]} castShadow={false} />
      <Part m={K.brass} p={[0, 0.36, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.235, 0.012, 6, 28]} />
      </Part>
      <Fern p={[0, 0.5, 0]} size={0.62} n={9} m={K.leafV} m2={K.leafVDark} />
    </group>
  )
}
