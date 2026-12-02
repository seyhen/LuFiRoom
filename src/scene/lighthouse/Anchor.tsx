import { ExtrudeGeometry, Shape } from 'three'
import { Part, SPH } from '../parts'
import { L } from './materials'
import { lathe } from './turned'

// Une ancre à jas, appuyée à plat contre le mur de gauche : les bras forment un U épais (un croissant extrudé) qui se relève en pattes à
// flukes triangulaires, le fût effilé monte du croisement, le jas (la barre transversale) coiffe le haut sous l'organeau.
// Repère : l'ancre est dessinée dans le plan xy, face vers +z ; le groupe parent la tourne vers +x, face à la caméra.
const CY = 0.4, RO = 0.36, RI = 0.28
const crescent = (() => {
  const sh = new Shape(), a0 = Math.PI + 0.12, a1 = Math.PI * 2 - 0.12, n = 22
  for (let i = 0; i <= n; i++) {
    const a = a0 + ((a1 - a0) * i) / n, x = Math.cos(a) * RO, y = CY + Math.sin(a) * RO
    i ? sh.lineTo(x, y) : sh.moveTo(x, y)
  }
  for (let i = n; i >= 0; i--) {
    const a = a0 + ((a1 - a0) * i) / n
    sh.lineTo(Math.cos(a) * RI, CY + Math.sin(a) * RI)
  }
  const g = new ExtrudeGeometry(sh, { depth: 0.04, bevelEnabled: true, bevelThickness: 0.012, bevelSize: 0.012, bevelSegments: 2, curveSegments: 4 })
  g.translate(0, 0, -0.02)
  return g
})()
// une fluke : une feuille pointue au bout de chaque bras, qui regarde vers l'extérieur et le haut
const fluke = (() => {
  const sh = new Shape()
  sh.moveTo(-0.06, 0)
  sh.quadraticCurveTo(-0.1, 0.1, 0, 0.2)
  sh.quadraticCurveTo(0.1, 0.1, 0.06, 0)
  sh.closePath()
  const g = new ExtrudeGeometry(sh, { depth: 0.03, bevelEnabled: true, bevelThickness: 0.01, bevelSize: 0.01, bevelSegments: 2, curveSegments: 6 })
  g.translate(0, 0, -0.015)
  return g
})()
const SHANK = lathe([[0.04, 0.0], [0.034, 0.2], [0.027, 0.6], [0.025, 0.95], [0.03, 1.05]], 12)

export function Anchor() {
  const tip = (s: number) => [s * Math.cos(0.12) * -RO * -1, CY - Math.sin(0.12) * RO] as const
  return (
    <>
      <Part geo={crescent} m={L.rust} />
      {[-1, 1].map((s) => {
        const [x, y] = tip(s)
        // la fluke part du bout du bras, penchée de 0,5 rad vers l'extérieur
        return <Part key={s} geo={fluke} m={L.rust} p={[x - s * 0.02, y - 0.03, 0]} rotation-z={-s * 0.7} />
      })}
      <Part geo={SHANK} m={L.rust} p={[0, CY - RO + 0.02, 0]} />
      {/* le croisement des bras : une boule renflée sous le fût */}
      <Part geo={SPH} m={L.rust} scale={[0.07, 0.06, 0.04]} p={[0, CY - RO + 0.03, 0]} castShadow={false} />
      {/* le jas, perpendiculaire, avec ses boules aux bouts ; l'organeau en haut ; trois tours de cordage sur le fût */}
      <Part geo={SHANK} m={L.rustDark} p={[0, 1.04, 0]} rotation-x={Math.PI / 2} scale={[0.55, 0.38, 0.55]} castShadow={false} />
      {[-1, 1].map((s) => (
        <Part key={s} geo={SPH} m={L.rustDark} scale={0.032} p={[0, 1.04, s * 0.2]} castShadow={false} />
      ))}
      <Part m={L.rustDark} p={[0, 1.31, 0]} castShadow={false}>
        <torusGeometry args={[0.075, 0.016, 6, 18]} />
      </Part>
      {[0.78, 0.84, 0.9].map((y) => (
        <Part key={y} m={L.rope} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.032, 0.012, 5, 12]} />
        </Part>
      ))}
    </>
  )
}
