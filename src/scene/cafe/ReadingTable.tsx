import { CanvasTexture, CatmullRomCurve3, TubeGeometry, Vector3 } from 'three'
import { blob, ell } from '../blob'
import { turned } from './soft'
import { M, gummy } from '../materials'
import { Part, SPH, cyl, rbox } from '../parts'
import { TAU } from '../../math'
import { makeCanvas } from '../textures'
import { Vessel, innerR } from '../igloo/Vessel'
import { Candle } from '../objects/Candle'
import { K } from './materials'

// Une page imprimée : un titre de chapitre, une lettrine, des lignes de texte grises (lisibles comme du texte, pas comme du bruit).
const page = (() => {
  const [c, x] = makeCanvas(128, 176)
  x.fillStyle = '#fbf3e4'; x.fillRect(0, 0, 128, 176)
  x.fillStyle = '#7a2e3a'; x.fillRect(14, 16, 22, 22)
  x.fillStyle = '#5b5560'
  x.fillRect(42, 20, 60, 6)
  for (let i = 0; i < 13; i++) {
    const y = 46 + i * 9.5, w = i === 12 ? 52 : 100 - ((i * 37) % 11)
    x.globalAlpha = 0.55
    x.fillRect(14, y, w, 3.5)
  }
  x.globalAlpha = 1
  return gummy(0xffffff, { map: new CanvasTexture(c), roughness: 0.8, clearcoat: 0.05 })
})()
// La chaise de bistrot en bois courbé : le pied tourné, l'assise de bois moulurée, son coussin matelassé (creusé au milieu, liseré), le dossier en
// cerceau avec son anneau, et un jonc qui relie les pieds.
const CLEG = turned([[0.001, 0], [0.014, 0], [0.019, 0.02], [0.016, 0.1], [0.018, 0.3], [0.024, 0.44], [0.026, 0.48], [0.001, 0.48]], 8)
const SEATBOARD = turned([[0.001, 0], [0.2, 0], [0.225, 0.012], [0.228, 0.03], [0.21, 0.045], [0.001, 0.045]], 24)
const PAD = blob(
  [ell([0, 0, 0], [0.19, 0.035, 0.19], { color: 0xffffff }), ell([0, 0.035, 0], [0.07, 0.02, 0.07], { op: 'sub', k: 0.04 })],
  { h: 0.016, k: 0.04 },
)
import { Steam } from '../objects/Steam'

// Le plateau de marbre au chant moulé, la ceinture de fonte dessous, la colonne tournée au milieu, les pieds en volute.
const MARBLE = turned([[0.001, 0], [0.43, 0], [0.465, 0.01], [0.478, 0.025], [0.468, 0.042], [0.44, 0.05], [0.001, 0.05]], 40)
const APRON = turned([[0.001, 0.03], [0.26, 0.03], [0.3, 0.045], [0.3, 0.055], [0.001, 0.055]], 24)
const COLUMN = turned([[0.001, 0], [0.07, 0], [0.085, 0.02], [0.05, 0.07], [0.04, 0.16], [0.07, 0.24], [0.04, 0.3], [0.036, 0.46], [0.065, 0.54], [0.04, 0.6], [0.05, 0.66], [0.15, 0.72], [0.001, 0.755]], 18)
const IRON_LEG = new TubeGeometry(new CatmullRomCurve3([[0.05, 0.2, 0], [0.12, 0.14, 0], [0.22, 0.07, 0], [0.3, 0.04, 0], [0.34, 0.036, 0]].map(([x, y, z]) => new Vector3(x, y, z))), 14, 0.025, 8, false)
const SAUCER = turned([[0.001, 0], [0.04, 0], [0.065, 0.006], [0.08, 0.016], [0.082, 0.022], [0.075, 0.012], [0.001, 0.008]], 20)
const TEAPOT = turned([[0.001, 0], [0.04, 0], [0.058, 0.02], [0.07, 0.06], [0.06, 0.1], [0.04, 0.12], [0.034, 0.128], [0.03, 0.14], [0.001, 0.14]], 20)
const SPOUT = new TubeGeometry(new CatmullRomCurve3([[0.05, 0.05, 0], [0.09, 0.07, 0], [0.12, 0.11, 0], [0.135, 0.14, 0]].map(([x, y, z]) => new Vector3(x, y, z))), 10, 0.011, 6, false)

// Le coussin prend la matière de la chaise (rose, beurre) : sans couleur de sommet, pour fusionner avec les autres pièces de même matière.
PAD.deleteAttribute('color')

/** Chaise de bistrot en bois courbé, dossier rond. */
export function BistroChair({ position, rotation = 0, seat = M.pink }: { position: [number, number, number]; rotation?: number; seat?: typeof M.pink }) {
  return (
    <group position={position} rotation-y={rotation}>
      {[[-0.15, -0.15], [0.15, -0.15], [-0.15, 0.15], [0.15, 0.15]].map(([x, z]) => (
        // les pieds s'écartent vers le bas (le haut penche vers le centre) : vérifié de face
        <Part key={`${x}${z}`} geo={CLEG} m={K.walnut} p={[x * 1.2, 0, z * 1.2]} rotation={[-z * 0.45, 0, x * 0.45]} />
      ))}
      {/* le jonc qui relie les pieds, un peu au-dessus du sol */}
      <Part m={K.walnut} p={[0, 0.17, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.155, 0.011, 6, 22]} />
      </Part>
      <Part geo={SEATBOARD} m={K.walnut} p={[0, 0.465, 0]} />
      <Part geo={PAD} m={seat} p={[0, 0.535, 0]} castShadow={false} />
      {[-0.13, 0.13].map((x) => (
        <Part key={x} geo={cyl(0.016, 0.018, 0.46, 8)} m={K.walnut} p={[x, 0.75, -0.19]} />
      ))}
      <Part m={K.walnut} p={[0, 0.98, -0.19]} rotation-x={Math.PI / 2}>
        <torusGeometry args={[0.13, 0.02, 8, 18, Math.PI]} />
      </Part>
      {/* l'anneau de bois courbé au milieu du dossier, et la traverse du bas */}
      <Part m={K.walnut} p={[0, 0.84, -0.19]} castShadow={false}>
        <torusGeometry args={[0.07, 0.012, 6, 18]} />
      </Part>
      <Part geo={cyl(0.012, 0.012, 0.26, 6)} m={K.walnut} p={[0, 0.58, -0.19]} rotation-z={Math.PI / 2} castShadow={false} />
    </group>
  )
}

/**
 * Table de lecture, au milieu : plateau de marbre sur pied de fonte, un livre ouvert (on lit le texte), un thé, un scone, une bougie à côté.
 * Quelqu'un vient de se lever : sa chaise est tirée, son pull sur le dossier.
 */
export function ReadingTable() {
  return (
    <group position={[1.1, 0, 1.3]}>
      <Part geo={MARBLE} m={K.marble} p={[0, 0.755, 0]} />
      <Part geo={APRON} m={K.iron} p={[0, 0.698, 0]} castShadow={false} />
      <Part geo={COLUMN} m={K.iron} />
      {/* les trois pieds de fonte, en volute, et leurs patins */}
      {[0, 1, 2].map((i) => (
        <group key={i} rotation-y={(i / 3) * TAU + 0.5}>
          <Part geo={IRON_LEG} m={K.iron} />
          <Part geo={SPH} m={K.iron} scale={[0.06, 0.018, 0.045]} p={[0.34, 0.016, 0]} castShadow={false} />
        </group>
      ))}
      {/* le livre ouvert : couverture bordeaux, deux blocs de pages qui remontent vers le dos, le texte imprimé, le signet */}
      <group position={[-0.1, 0.805, 0.06]} rotation-y={0.5}>
        <Part geo={rbox(0.48, 0.014, 0.32, 0.006)} m={K.burgundy} p={[0, 0.007, 0]} castShadow={false} />
        {[-1, 1].map((s) => (
          <group key={s} position={[s * 0.115, 0.03, 0]} rotation-z={s * -0.07}>
            <Part geo={rbox(0.215, 0.028, 0.295, 0.008)} m={M.cream} castShadow={false} />
            <mesh position={[0, 0.0205, 0]} rotation-x={-Math.PI / 2} material={page}>
              <planeGeometry args={[0.19, 0.27]} />
            </mesh>
          </group>
        ))}
        <Part geo={rbox(0.012, 0.03, 0.3, 0.005)} m={K.burgundy} p={[0, 0.03, 0]} castShadow={false} />
        <Part geo={rbox(0.014, 0.004, 0.12, 0.002)} m={K.mustard} p={[0.02, 0.003, 0.21]} rotation-y={0.15} castShadow={false} />
      </group>
      {/* le thé, le scone à la confiture */}
      <Part geo={SAUCER} m={M.cream} p={[0.22, 0.806, -0.12]} castShadow={false} />
      <Vessel p={[0.22, 0.816, -0.12]} rt={0.05} rb={0.04} h={0.07} m={K.teal} inner={K.cupInner} t={0.008} />
      <Part geo={cyl(innerR(0.05, 0.04, 0.07, 0.055, 0.008), innerR(0.05, 0.04, 0.07, 0.055, 0.008), 0.006, 18)} m={K.tea} p={[0.22, 0.816 + 0.055, -0.12]} castShadow={false} />
      <Part m={K.teal} p={[0.275, 0.855, -0.12]} castShadow={false}>
        <torusGeometry args={[0.022, 0.008, 6, 12]} />
      </Part>
      <Steam at={[0.22, 0.9, -0.12]} />
      <Part geo={SAUCER} m={M.cream} p={[-0.2, 0.806, -0.22]} scale={1.25} castShadow={false} />
      {/* la théière : un ventre rond, un couvercle à bouton, un bec courbe, une anse */}
      <group position={[0.02, 0.806, -0.33]} rotation-y={0.5}>
        <Part geo={TEAPOT} m={K.teal} />
        <Part geo={SPH} m={K.teal} scale={0.014} p={[0, 0.147, 0]} castShadow={false} />
        <Part geo={SPOUT} m={K.teal} castShadow={false} />
        <Part m={K.teal} p={[-0.07, 0.07, 0]} castShadow={false}>
          <torusGeometry args={[0.032, 0.008, 6, 14, Math.PI * 1.5]} />
        </Part>
      </group>
      <Part geo={SPH} m={K.scone} scale={[0.06, 0.04, 0.06]} p={[-0.2, 0.845, -0.22]} />
      <Part geo={SPH} m={K.berry} scale={[0.035, 0.012, 0.035]} p={[-0.2, 0.882, -0.22]} castShadow={false} />
      <Candle position={[0.3, 0.805, 0.2]} holder="jar" height={0.08} radius={0.035} />
      <BistroChair position={[-0.62, 0, -0.38]} rotation={0.95} seat={M.pink} />
      <group>
        <BistroChair position={[0.72, 0, 0.42]} rotation={-2.3} seat={M.butter} />
        {/* le pull vert laissé sur le dossier */}
        <group position={[0.86, 0.94, 0.56]} rotation-y={-2.3}>
          <Part geo={rbox(0.34, 0.12, 0.08, 0.04)} m={K.jumper} />
          <Part geo={rbox(0.08, 0.3, 0.06, 0.03)} m={K.jumper} p={[-0.13, -0.17, 0.02]} rotation-z={0.15} castShadow={false} />
        </group>
      </group>
    </group>
  )
}
