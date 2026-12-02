import { BufferGeometry, Float32BufferAttribute } from 'three'

/**
 * Un tissu jeté sur une barre (une serviette sur un séchoir) : une bande de largeur `w` qui monte devant (`front` de long), passe
 * par-dessus la barre de rayon `R`, et retombe derrière (`back` de long). Des plis ondulent le long de x, d'autant plus creusés que
 * le tissu est loin de la barre. Le profil est en (y, z) ; la barre est à l'origine, son axe le long de x. Matériau à double face.
 */
export function drape(w: number, front: number, back: number, R = 0.03, fold = 0.014, waves = 4, n = 22, m = 16) {
  const g = new BufferGeometry(), pos: number[] = [], uv: number[] = [], idx: number[] = []
  // le profil : de l'ourlet de devant (bas) à l'ourlet de derrière, paramétré par la distance parcourue
  const pts: [number, number, number][] = []
  const rr = R + 0.004, arc = Math.PI * rr
  const total = front + arc + back
  for (let j = 0; j <= m; j++) {
    const s = (j / m) * total
    let y: number, z: number, d: number
    if (s < front) { y = -front + s; z = rr; d = 1 - s / front }
    else if (s < front + arc) { const a = ((s - front) / arc) * Math.PI; y = Math.sin(a) * rr; z = Math.cos(a) * rr; d = 0 }
    else { const t = s - front - arc; y = -t; z = -rr; d = t / back }
    pts.push([y, z, d])
  }
  for (let i = 0; i <= n; i++) {
    const x = (i / n - 0.5) * w
    for (let j = 0; j <= m; j++) {
      const [y, z0, d] = pts[j]
      // les plis : plus profonds vers l'ourlet, et qui s'éloignent de la barre vers l'extérieur
      const side = z0 >= 0 ? 1 : -1
      const z = z0 + side * d * fold * (0.55 + 0.45 * Math.sin((i / n) * Math.PI * 2 * waves + j * 0.15)) * Math.sin((i / n) * Math.PI * waves)
      pos.push(x, y, z)
      uv.push(i / n, j / m)
    }
  }
  for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) {
    const a = i * (m + 1) + j, b = a + 1, c = a + m + 1, d2 = c + 1
    idx.push(a, c, b, b, c, d2)
  }
  g.setAttribute('position', new Float32BufferAttribute(pos, 3))
  g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
  g.setIndex(idx)
  g.computeVertexNormals()
  return g
}
