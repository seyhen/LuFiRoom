import { Color, ExtrudeGeometry, Shape } from 'three'
import { blob, box, ell } from '../blob'
import { skin } from '../materials'
import { M } from '../materials'
import { Batch, Part, SPH_MID, cyl, rbox, worldUV, type Item } from '../parts'
import { C } from './materials'

// Le plaid jeté sur le dossier (repère du fauteuil : le dossier va de z = 0,21 à 0,47, son dessus est à y = 1,15). Sa section est
// une bande de 3 cm qui suit le dossier : elle monte devant, s'arrondit par-dessus en gardant un pli, et retombe derrière plus bas.
// La section est extrudée sur la largeur du plaid (x), avec un biseau pour des bords doux.
const PLAID = (() => {
  // la ligne médiane du tissu (z, y), de l'avant (bas) vers l'arrière (bas)
  const mid: [number, number][] = [[0.185, 0.92], [0.19, 1.04], [0.2, 1.13], [0.25, 1.185], [0.33, 1.2], [0.41, 1.19], [0.47, 1.15], [0.505, 1.06], [0.515, 0.9], [0.51, 0.72], [0.52, 0.6]]
  const th = 0.013, top: [number, number][] = [], bot: [number, number][] = []
  mid.forEach(([z, y], i) => {
    const [z0, y0] = mid[Math.max(0, i - 1)], [z1, y1] = mid[Math.min(mid.length - 1, i + 1)]
    const tz = z1 - z0, ty = y1 - y0, l = Math.hypot(tz, ty)
    const nz = ty / l, ny = -tz / l // la normale qui pointe vers le dossier
    top.push([z - nz * th, y - ny * th])
    bot.push([z + nz * th, y + ny * th])
  })
  const s = new Shape()
  s.moveTo(top[0][0], top[0][1])
  top.slice(1).forEach(([z, y]) => s.lineTo(z, y))
  bot.reverse().forEach(([z, y]) => s.lineTo(z, y))
  s.closePath()
  const g = new ExtrudeGeometry(s, { depth: 0.6, bevelEnabled: true, bevelThickness: 0.01, bevelSize: 0.01, bevelSegments: 2, curveSegments: 4 })
  // la forme est dans le plan (z, y) : on la couche pour que l'extrusion suive x, centrée
  g.rotateY(-Math.PI / 2)
  g.translate(0.3, 0, 0)
  // des plis : la partie qui pend ondule sur la largeur (plus le tissu descend, plus le pli se creuse), l'ourlet n'est pas droit
  const p = g.attributes.position
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = Math.max(0, Math.min(1, (1.1 - y) / 0.45))
    if (z > 0.45) p.setXYZ(i, x, y + 0.012 * k * Math.cos(x * 9), z + 0.024 * k * (0.5 + 0.5 * Math.sin(x * 16 + 0.6)))
  }
  g.computeVertexNormals()
  return worldUV(g, 0.5)
})()

// Le fauteuil en velours, d'une seule peau molle (blob) : une assise gonflée, un dossier haut arrondi en chapeau, deux accoudoirs rembourrés qui
// roulent vers l'avant. Le velours fonce dans les creux (en bas, entre l'assise et les bras). Repère : le pied du fauteuil.
const CRAN = 0xc94560, CRAN_DEEP = 0xa8344f
const deepC = new Color(CRAN_DEEP)
const BODY = blob(
  [
    box([0, 0.34, 0], [0.5, 0.15, 0.47], 0.14, { color: CRAN }),
    ell([0, 0.52, -0.02], [0.38, 0.1, 0.36], { color: 0xdb6a82, k: 0.08 }),
    // le dossier, un peu penché en arrière, au sommet bombé
    box([0, 0.78, 0.34], [0.5, 0.39, 0.13], 0.12, { rot: [-0.08, 0, 0], color: CRAN }),
    ell([0, 1.12, 0.35], [0.46, 0.1, 0.12], { color: CRAN, k: 0.07 }),
    ...[-1, 1].flatMap((s) => [
      box([s * 0.5, 0.54, -0.02], [0.1, 0.23, 0.47], 0.09, { color: CRAN }),
      ell([s * 0.5, 0.78, -0.12], [0.115, 0.08, 0.35], { color: CRAN, k: 0.06 }),
      ell([s * 0.5, 0.74, -0.46], [0.11, 0.1, 0.07], { color: CRAN, k: 0.05 }),
    ]),
  ],
  { h: 0.02, k: 0.06, paint: (p, c) => c.lerp(deepC, Math.max(0, Math.min(1, (0.3 - p.y) / 0.3)) * 0.5) },
)
const velvet = skin({ roughness: 0.78, clearcoat: 0.05 })
// les boutons du capitonnage, en losange sur le dossier (côté pièce : -z)
const BUTTONS: Item[] = [[-0.22, 0.95], [0.22, 0.95], [0, 0.78], [-0.22, 0.61], [0.22, 0.61]].map(([x, y]) => ({ p: [x, y, 0.205], s: [0.03, 0.03, 0.018], c: CRAN_DEEP }))

/** Fauteuil canneberge tourné vers la cheminée : plaid écossais sur le dossier (côté pièce), coussin en tricot. */
export function Armchair() {
  return (
    <group position={[0.55, 0, -0.15]} rotation-y={Math.PI / 4} scale={1.15}>
      {[[-0.34, -0.3], [0.34, -0.3], [-0.34, 0.3], [0.34, 0.3]].map(([x, z]) => (
        <Part key={`${x}${z}`} geo={cyl(0.05, 0.04, 0.2, 10)} m={M.toffee} p={[x, 0.1, z]} />
      ))}
      <Part geo={BODY} m={velvet} />
      <Batch geo={SPH_MID} m={C.cranberry} items={BUTTONS} />
      <Part geo={worldUV(rbox(0.42, 0.34, 0.14, 0.07), 0.4)} m={C.knit} p={[-0.22, 0.78, 0.2]} rotation-z={0.2} />
      {/* plaid jeté sur le dossier : il épouse le dessus et retombe derrière, avec ses franges */}
      <group position={[0.12, 0, 0]} rotation-z={0.04}>
        <Part geo={PLAID} m={C.tartan} />
        {Array.from({ length: 9 }, (_, i) => (
          <Part key={i} geo={cyl(0.008, 0.006, 0.05, 5)} m={C.cranberryLight} p={[-0.27 + i * 0.0675, 0.575, 0.52]} castShadow={false} />
        ))}
      </group>
    </group>
  )
}
