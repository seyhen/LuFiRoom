import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, MeshBasicMaterial, type Sprite } from 'three'
import { smooth } from '../../math'
import { canvasTex } from '../paint'
import { noRay } from '../parts'
import { mood, reduceMotion, useParticles } from '../anim'
import { glowTex, mistTex } from '../textures'
import { LIVE } from '../Static'

/** L'enseigne de néon d'un diner, sur le toit d'en face : « DINER » en rose, une tasse qui fume en bleu. */
const neonTex = canvasTex(512, 160, (x) => {
  x.clearRect(0, 0, 512, 160)
  x.lineCap = 'round'; x.lineJoin = 'round'
  const tube = (draw: () => void, col: string) => {
    x.shadowColor = col; x.shadowBlur = 18; x.strokeStyle = col; x.lineWidth = 9; draw(); x.stroke()
    x.shadowBlur = 0; x.strokeStyle = '#fff'; x.lineWidth = 3; draw(); x.stroke()
  }
  x.font = 'italic bold 92px Georgia, serif'
  tube(() => { x.beginPath(); x.strokeText('Diner', 150, 110); x.beginPath() }, '#ff6fae')
  x.shadowColor = '#ff6fae'; x.shadowBlur = 20; x.strokeStyle = '#ff6fae'; x.lineWidth = 6; x.strokeText('Diner', 150, 110)
  x.shadowBlur = 0; x.strokeStyle = '#ffe6f2'; x.lineWidth = 2; x.strokeText('Diner', 150, 110)
  tube(() => { x.beginPath(); x.moveTo(40, 70); x.lineTo(48, 130); x.lineTo(100, 130); x.lineTo(108, 70); x.closePath() }, '#6fd8ff')
  tube(() => { x.beginPath(); x.arc(112, 95, 16, -1.2, 1.2) }, '#6fd8ff')
  tube(() => { x.beginPath(); x.moveTo(62, 58); x.bezierCurveTo(54, 44, 70, 36, 62, 20); x.moveTo(84, 58); x.bezierCurveTo(76, 44, 92, 36, 84, 20) }, '#6fd8ff')
})
const neonMat = new MeshBasicMaterial({ map: neonTex, transparent: true, depthWrite: false, blending: AdditiveBlending, opacity: 0.2 })

/** Les tubes de l'enseigne, sur la tour de droite de la rangée proche (panneau, cadre et charpente : modèle `roofside`, Extras.tsx). Elle s'allume le soir et grésille. */
export function NeonSign() {
  const glow = useRef<Sprite>(null!)
  useFrame(({ clock }) => {
    const n = smooth(mood.night), t = clock.elapsedTime
    const buzz = reduceMotion ? 1 : (Math.sin(t * 0.9) > 0.985 ? 0.3 : 1) * (0.94 + Math.sin(t * 60) * 0.06)
    neonMat.opacity = (0.25 + n * 0.75) * buzz
    glow.current.material.opacity = n * 0.45 * buzz
  })
  return (
    <group position={[2.3, 3.55, -3.45]} scale={1.5}>
      <mesh material={neonMat} position={[0, 0.48, 0.006]} userData={LIVE} raycast={noRay}>
        <planeGeometry args={[1.4, 0.44]} />
      </mesh>
      <sprite ref={glow} scale={[2.4, 1.2, 1]} position={[0, 0.48, 0.05]} raycast={noRay}>
        <spriteMaterial map={glowTex} color={0xff7ab8} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
    </group>
  )
}

/** La vapeur de la souche d'aération de la tour du milieu, dans le soir. */
export function Vent() {
  const puffs = useParticles(), since = useRef(0)
  useFrame((_, delta) => {
    if (reduceMotion) return
    since.current += Math.min(delta, 0.05)
    if (since.current > 0.6) {
      since.current = 0
      puffs.emit(mistTex, -0.7 + Math.random() * 0.05, 2.95, -3.72, { size: 0.35, life: 3.5, vy: 0.25, sway: 0.12, grow: 1.5, peak: 0.4, soft: true })
    }
  })
  return <group ref={puffs.group} />
}
