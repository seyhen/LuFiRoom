import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { DoubleSide, Euler, InstancedMesh, Matrix4, MeshBasicMaterial, PlaneGeometry, Quaternion, Vector3, Color } from 'three'
import { TAU, rand } from '../../../math'
import { mood, reduceMotion, useParticles } from '../../anim'
import { LIVE } from '../../Static'
import { noRay, type V3 } from '../../parts'
import { canvasTex } from '../../paint'
import { skyFade } from '../../outdoor'
import { mistTex } from '../../textures'
import { F } from './mats'

// La vie lente du parc : la fumée des cheminées du manoir (un filet gris clair qui monte et se laisse porter) et, par beau temps le jour,
// quelques papillons qui rôdent autour des massifs (un seul tracé pour tous ; rien du tout avec `prefers-reduced-motion`).

/** Un filet de fumée au bout d'une cheminée : de grosses volutes très pâles, une toutes les deux secondes, qui s'étalent en montant. */
export function ChimneySmoke({ at, every = 2.1 }: { at: V3; every?: number }) {
  const puffs = useParticles(), since = useRef(rand(0, every))
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    if (since.current > every) {
      since.current = 0
      // plus de fumée quand il fait froid ou qu'il pleut (le soir, on a allumé le feu)
      puffs.emit(mistTex, at[0] + rand(-0.04, 0.04), at[1], at[2] + rand(-0.04, 0.04), { size: 0.6, life: 7, vy: 0.3, sway: 0.2, grow: 2.4, peak: 0.34 + 0.12 * Math.max(mood.night, mood.rain), color: 0xdfe4ea, soft: true })
    }
  })
  return <group ref={puffs.group} />
}

/** L'aile d'un papillon : deux lobes (haut grand, bas petit), nervure et bordure sombre ; blanche (la teinte vient de l'instance). */
const wingTex = canvasTex(64, 64, (x) => {
  x.clearRect(0, 0, 64, 64)
  x.fillStyle = '#ffffff'
  x.beginPath(); x.ellipse(24, 22, 24, 17, -0.45, 0, TAU); x.fill()
  x.beginPath(); x.ellipse(20, 44, 14, 11, 0.5, 0, TAU); x.fill()
  x.strokeStyle = 'rgba(40,30,40,.55)'; x.lineWidth = 3
  x.beginPath(); x.ellipse(24, 22, 23, 16, -0.45, 0.2, TAU - 0.4); x.stroke()
  x.lineWidth = 1.6; x.beginPath(); x.moveTo(2, 34); x.lineTo(34, 18); x.moveTo(2, 34); x.lineTo(30, 46); x.stroke()
})
const WING = (() => { const g = new PlaneGeometry(0.34, 0.34); g.translate(0.17, 0, -0.04); return g })()
const TINTS = [0xfff3c8, 0xf2a0bc, 0xffffff, 0xc8b0f0, 0xffd870, 0xf8f4e8]
/** Les papillons : [x, y, z du centre de leur ronde, rayon]. Tous près d'un massif, au ras des fleurs. */
const HOMES: [number, number, number, number][] = [[9.1, 0.35, 2.6, 1.1], [-8.6, 0.35, 4.8, 1.0], [-0.6, 0.35, -9.4, 1.1], [7.4, 0.5, -3.4, 0.9], [-7.4, 0.5, -2.8, 0.9], [8.9, 0.4, 3.2, 0.9]]

export function Butterflies() {
  const mesh = useRef<InstancedMesh>(null!)
  const mat = useMemo(() => skyFade(new MeshBasicMaterial({ map: wingTex, alphaTest: 0.45, side: DoubleSide }), F), [])
  const st = useRef(HOMES.map((_, i) => ({ a: i * 1.7, b: i * 0.9, flap: i * 2.1, hx: 0, hz: 0, head: 0 })))
  const tmp = useMemo(() => ({ m: new Matrix4(), q: new Quaternion(), e: new Euler(0, 0, 0, 'YZX'), p: new Vector3(), s: new Vector3(1, 1, 1), c: new Color() }), [])
  useFrame((_, delta) => {
    const m = mesh.current
    if (!m) return
    const show = !reduceMotion && mood.night < 0.45 && mood.rain < 0.25 && mood.snow < 0.2 && mood.storm < 0.2
    m.visible = show
    if (!show) return
    const dt = Math.min(delta, 0.05)
    HOMES.forEach(([x, y, z, r], i) => {
      const s = st.current[i]
      s.a += dt * (0.5 + 0.07 * (i % 3)) // la phase s'additionne image après image : la fréquence ne saute jamais
      s.b += dt * (0.83 + 0.05 * (i % 2))
      s.flap += dt * (15 + (i % 3))
      const px = x + Math.cos(s.a) * r + Math.cos(s.b * 1.9) * 0.25, pz = z + Math.sin(s.a * 1.3) * r * 0.8 + Math.sin(s.b) * 0.2
      const py = y + 0.18 * Math.sin(s.b * 2.3) + 0.1 * Math.sin(s.a * 3)
      const dx = px - s.hx, dz = pz - s.hz
      if (dx * dx + dz * dz > 1e-8) s.head = Math.atan2(dx, dz) // cap : l'avant du papillon va dans le sens du déplacement
      const head = s.head
      s.hx = px; s.hz = pz
      const ang = 0.15 + 0.85 * Math.abs(Math.sin(s.flap))
      tmp.p.set(px, py, pz)
      for (let k = 0; k < 2; k++) {
        const side = k ? -1 : 1
        tmp.e.set(-Math.PI / 2, head, side * ang)
        tmp.q.setFromEuler(tmp.e)
        tmp.s.set(side, 1, 1)
        tmp.m.compose(tmp.p, tmp.q, tmp.s)
        m.setMatrixAt(i * 2 + k, tmp.m)
        m.setColorAt(i * 2 + k, tmp.c.setHex(TINTS[i % TINTS.length]))
      }
    })
    m.instanceMatrix.needsUpdate = true
    if (m.instanceColor) m.instanceColor.needsUpdate = true
  })
  return (
    <group userData={LIVE}>
      <instancedMesh ref={mesh} args={[WING, mat, HOMES.length * 2]} frustumCulled={false} raycast={noRay} visible={false} />
    </group>
  )
}
