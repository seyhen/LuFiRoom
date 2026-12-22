import { canvasTex } from '../paint'
import { Part, cyl, rbox } from '../parts'
import { T } from './materials'
import { useTrain } from './models'

/** Une affiche de voyage à l'ancienne : un col de montagne, un train, « Les Alpes ». */
const posterTex = canvasTex(256, 360, (x) => {
  const g = x.createLinearGradient(0, 0, 0, 360)
  g.addColorStop(0, '#f6c89a'); g.addColorStop(1, '#f3e6cf')
  x.fillStyle = g; x.fillRect(0, 0, 256, 360)
  x.fillStyle = '#6a8ab8'; x.beginPath(); x.moveTo(0, 230); x.lineTo(70, 120); x.lineTo(120, 180); x.lineTo(180, 90); x.lineTo(256, 210); x.lineTo(256, 260); x.lineTo(0, 260); x.fill()
  x.fillStyle = '#fff'; x.beginPath(); x.moveTo(70, 120); x.lineTo(56, 142); x.lineTo(84, 142); x.fill(); x.beginPath(); x.moveTo(180, 90); x.lineTo(162, 116); x.lineTo(198, 116); x.fill()
  x.fillStyle = '#4f8a5a'; x.fillRect(0, 250, 256, 40)
  x.fillStyle = '#1f2f5a'; x.fillRect(30, 262, 150, 14); x.fillStyle = '#e2b25a'; x.fillRect(30, 268, 150, 2)
  x.fillStyle = '#1f2f5a'; x.font = 'bold 40px Georgia, serif'; x.textAlign = 'center'; x.fillText('LES ALPES', 128, 330)
  x.font = 'italic 16px Georgia, serif'; x.fillText('en voiture-lits', 128, 352)
})

/**
 * Le coin de la commode (sideboard.py) : la commode d'acajou à marqueterie (le gramophone dessus), le bouquet du vase, le cadre doré de
 * l'affiche, la patère et son trench, son écharpe et son chapeau, le porte-parapluies. L'affiche peinte reste ici.
 */
export function Sideboard() {
  const [geo, m] = useTrain('sideboard', 'glossy')
  return (
    <>
      <Part geo={geo} m={m} p={[-2.58, 0, 1.6]} />
      <mesh position={[-2.945, 2.25, 1.55]} rotation-y={Math.PI / 2} receiveShadow>
        <planeGeometry args={[0.72, 1.0]} />
        <meshStandardMaterial map={posterTex} roughness={0.7} />
      </mesh>
    </>
  )
}

/** La plaque de laiton du compartiment, avec son numéro, et le petit lavabo d'angle sous un miroir. */
export function Washstand() {
  const [geo, m] = useTrain('washstand', 'glossy')
  return (
    <>
      <group position={[-1.6, 3.55, -2.97]}>
        <Part geo={rbox(0.36, 0.2, 0.02, 0.01)} m={T.brass} />
        <mesh position={[0, 0, 0.012]}>
          <planeGeometry args={[0.32, 0.16]} />
          <meshStandardMaterial map={plateTex} roughness={0.4} />
        </mesh>
      </group>
      {/* le meuble, le marbre, la cuvette ouverte, le robinet, la serviette, le cadre du miroir (washstand.py) ; l'eau et la glace restent ici */}
      <group position={[-1.6, 0, -2.85]}>
        <Part geo={geo} m={m} />
        <Part geo={cyl(0.137, 0.113, 0.035, 26)} m={T.water} p={[0, 1.0325, 0.02]} castShadow={false} />
        <Part geo={rbox(0.44, 0.56, 0.01, 0.02)} m={T.mirror} p={[0, 1.6, -0.116]} castShadow={false} />
      </group>
    </>
  )
}
const plateTex = canvasTex(128, 64, (x) => {
  x.fillStyle = '#1f2f5a'; x.fillRect(0, 0, 128, 64)
  x.fillStyle = '#e2b25a'; x.font = 'bold 34px Georgia, serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('N° 7', 64, 34)
})
