import { useMemo, useRef } from 'react'
import { CanvasTexture, MeshBasicMaterial } from 'three'
import { Part } from '../parts'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { makeCanvas } from '../textures'
import { Static } from '../Static'
import { useBaked } from './baked'

/** Le meuble télé : son pied au sol, contre le mur de gauche, tourné vers la caméra. */
export const TV = { x: -2.4, z: 2.55 }
const SW = 96, SH = 72

/**
 * Le vieux poste de télévision, sur son meuble bas : un tube cathodique dans un coffre de bois, deux boutons, des oreilles de
 * lapin. Éteint, l'écran est un verre gris sombre ; allumé, il passe en boucle une émission de nuit (un soleil rose, des collines
 * de pixels, des lignes de balayage), l'image saute sur chaque kick et des notes s'en échappent. C'est l'objet « radio » du marché.
 */
export function TVSet() {
  const { map, mat, ctx } = useMemo(() => {
    const [c, x] = makeCanvas(SW, SH)
    const tex = new CanvasTexture(c)
    return { map: tex, mat: new MeshBasicMaterial({ map: tex, color: 0x20232a }), ctx: x }
  }, [])
  const [geo, m] = useBaked('tv', { roughness: 0.45, clearcoat: 0.6 })
  const lastRef = useRef({ t: -1 }), last = lastRef.current
  const { g, notes } = useBeat([TV.x, 1.2, TV.z], 0.55, (on, t, pulse) => {
    const level = on ? 0.8 + pulse * 0.2 : 0.12
    mat.color.setScalar(level)
    if (on && t - last.t > (reduceMotion ? 1 : 0.09)) {
      last.t = t
      const hue = (t * 14) % 360, glitch = !reduceMotion && Math.sin(t * 1.7) > 0.96
      const sky = ctx.createLinearGradient(0, 0, 0, SH)
      sky.addColorStop(0, `hsl(${(hue + 250) % 360},60%,22%)`); sky.addColorStop(1, `hsl(${(hue + 330) % 360},80%,62%)`)
      ctx.fillStyle = sky; ctx.fillRect(0, 0, SW, SH)
      ctx.fillStyle = `hsl(${(hue + 20) % 360},90%,78%)`; ctx.beginPath(); ctx.arc(SW * 0.62, 34 + Math.sin(t * 0.6) * 3, 12 + pulse * 3, 0, Math.PI * 2); ctx.fill()
      ctx.fillStyle = `hsl(${(hue + 260) % 360},40%,16%)`
      ctx.beginPath(); ctx.moveTo(0, SH); for (let px = 0; px <= SW; px += 8) ctx.lineTo(px, 50 + Math.sin(px * 0.13 + t * 0.4) * 6 + Math.sin(px * 0.31) * 3); ctx.lineTo(SW, SH); ctx.fill()
      if (glitch) { ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fillRect(0, (t * 40) % SH, SW, 3) }
      ctx.fillStyle = 'rgba(0,0,0,.22)'
      for (let py = 0; py < SH; py += 3) ctx.fillRect(0, py, SW, 1)
      map.needsUpdate = true
    } else if (!on && last.t !== -2) {
      last.t = -2
      ctx.fillStyle = '#262a30'; ctx.fillRect(0, 0, SW, SH)
      ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.fillRect(8, 6, 30, 3); ctx.fillRect(8, 6, 3, 18)
      map.needsUpdate = true
    }
  }, 0.03)
  return (
    <>
      <group position={[TV.x, 0, TV.z]} rotation-y={Math.PI / 4}>
        <Static>
        {/* le meuble bas (caisson, tiroir, cassettes, pieds) est dans le modèle `izakaya` */}
        <group position={[0, 0.6, 0]}>
          <group ref={g} userData={{ id: 'radio' }}>
            {/* le coffre, le cadre de l'écran, les boutons, la grille, les oreilles de lapin, le napperon et son chat : modèle Blender `tv` ;
                l'écran peint, seul de son matériau, reste à part */}
            <Part geo={geo} m={m} />
            <mesh material={mat} position={[-0.07, 0.3, 0.302]}>
              <planeGeometry args={[0.46, 0.35]} />
            </mesh>
          </group>
        </group>
        </Static>
      </group>
      <group ref={notes.group} />
    </>
  )
}
