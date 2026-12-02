import { Part } from '../parts'
import { C } from './materials'
import { turned } from './soft'

// Le tapis tressé, avec son vrai relief : une spirale de nattes (onze bourrelets ronds de 15 cm, comme les bandes dessinées sur la texture)
// qui monte de 2 cm entre deux nattes. Les UV sont ceux du plan (le tapis fait 3,5 de large) : les chevrons de la texture tombent sur les bourrelets.
const R = 1.75, W = (22 / 512) * 3.5, R0 = R - (2 / 512) * 3.5
const pts: [number, number][] = [[0.001, 0], [R, 0], [R, 0.016]]
for (let i = 0; i < 11; i++) {
  for (let j = 0; j <= 6; j++) {
    const t = j / 6
    pts.push([R0 - i * W - t * W, 0.014 + 0.03 * Math.pow(Math.sin(Math.PI * t), 0.55)])
  }
}
pts.push([0.001, 0.03])
const RUG = turned(pts, 96)
{
  const p = RUG.attributes.position, uv = RUG.attributes.uv
  for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / (2 * R) + 0.5, p.getZ(i) / (2 * R) + 0.5)
  uv.needsUpdate = true
}

/** Grand tapis rond tressé au milieu de la pièce, sous le fauteuil : onze nattes bien ourlées, du bord au centre. */
export function BraidedRug() {
  return <Part geo={RUG} m={C.braid} p={[0.2, 0, -0.2]} castShadow={false} />
}
