import { CanvasTexture } from 'three'
import { M } from '../materials'
import { Part, rbox, worldUV } from '../parts'
import { makeCanvas } from '../textures'
import { C } from './materials'
import { useBaked } from './models'

// Les deux murs de la cabane, chacun en un seul modèle posé dans le repère de la pièce (scripts/blender/cabin/leftwall.py et backwall.py).
// Restent ici les plans peints (l'estampe, les numéros du calendrier) et l'écharpe, dont le tartan est une texture répétée.

/** Mur de gauche : horloge à coucou, patères (bonnet, moufles, écharpe écossaise), estampe, raquettes à neige, guirlande d'étoiles en papier. */
export function LeftWall() {
  const [geo, m] = useBaked('leftwall', { roughness: 0.6, clearcoat: 0.25 })
  return (
    <>
      <Part geo={geo} m={m} />
      <mesh position={[-2.944, 2.75, 0.8]} rotation-y={Math.PI / 2} material={C.snowPrint} receiveShadow>
        <planeGeometry args={[0.56, 0.72]} />
      </mesh>
      {/* l'écharpe : passée sur la patère, deux pans qui tombent */}
      <group position={[-2.99, 2.35, -0.3]}>
        <Part geo={worldUV(rbox(0.09, 0.09, 0.3, 0.04), 0.5)} m={C.tartan} p={[0.125, 0.045, -0.45]} castShadow={false} />
        <Part geo={worldUV(rbox(0.045, 0.74, 0.15, 0.02), 0.5)} m={C.tartan} p={[0.1, -0.33, -0.54]} rotation-x={0.05} />
        <Part geo={worldUV(rbox(0.045, 0.56, 0.15, 0.02), 0.5)} m={C.tartan} p={[0.14, -0.25, -0.38]} rotation-x={-0.06} />
      </group>
    </>
  )
}

// Les vingt-quatre numéros du calendrier, sur un calque transparent posé devant les poches du modèle (mêmes places : voir backwall.py).
const numbers = (() => {
  const [c, x] = makeCanvas(256, 384)
  x.textAlign = 'center'
  x.textBaseline = 'middle'
  x.font = '800 24px Nunito, sans-serif'
  for (let n = 0; n < 24; n++) {
    const px = 22 + (n % 4) * 56, py = 24 + Math.floor(n / 4) * 58
    x.fillStyle = (n + Math.floor(n / 4)) % 4 === 1 || (n + Math.floor(n / 4)) % 4 === 2 ? '#8a3044' : '#fffaf0'
    x.fillText(String(n + 1), px + 23, py + 26)
  }
  const m = M.cream.clone()
  m.map = new CanvasTexture(c)
  m.color.set(0xffffff)
  m.transparent = true
  m.depthWrite = false
  return m
})()

/** Mur du fond : la couronne, les rideaux de la fenêtre et leur cantonnière à festons, le calendrier de l'Avent à poches gonflées. */
export function BackWall() {
  const [geo, m] = useBaked('backwall', { roughness: 0.68, clearcoat: 0.18 })
  return (
    <>
      <Part geo={geo} m={m} />
      <mesh material={numbers} position={[0.96, 1.52, -2.909]}>
        <planeGeometry args={[0.57, 0.81]} />
      </mesh>
    </>
  )
}
