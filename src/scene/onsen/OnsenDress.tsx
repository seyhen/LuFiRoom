import { BackSide, BoxGeometry, CatmullRomCurve3, DoubleSide, TubeGeometry, Vector3 } from 'three'
import { TAU } from '../../math'
import { Part, SPH, SPH_LO, SPH_MID, cyl, rbox } from '../parts'
import { gummy } from '../materials'
import { Rock } from '../nature/Rock'
import { O } from './materials'
import { lathe } from './turned'

const DECK = 0.42

/** Une boîte à arêtes vives (12 triangles) pour les lattes et les filets minces, où un congé de 2 mm ne se voit pas (la `rbox` en coûte 108). */
const boxes = new Map<string, BoxGeometry>()
const bx = (w: number, h: number, d: number) => {
  const k = `${w},${h},${d}`
  let g = boxes.get(k)
  if (!g) boxes.set(k, (g = new BoxGeometry(w, h, d)))
  return g
}

// Les matières propres à ces détails : tuile gris ardoise, cuivre de la chaîne de pluie, paille de la barrique, émail bleu, laque rouge.
const slate = gummy(0x4c4858, { roughness: 0.45, clearcoat: 0.5 })
const copper = gummy(0xb9774a, { roughness: 0.3, clearcoat: 0.8, side: DoubleSide })
const straw = gummy(0xb09256, { roughness: 0.85, clearcoat: 0.04 })
const strawDark = gummy(0x7a6234, { roughness: 0.85, clearcoat: 0.04 })
const glazeBlue = gummy(0x2f5f8a, { roughness: 0.25, clearcoat: 1, clearcoatRoughness: 0.1 })
const lacquerRed = gummy(0xb02a2a, { roughness: 0.28, clearcoat: 0.9 })
const jizoStone = gummy(0xa8a49a, { roughness: 0.8, clearcoat: 0.05 })
const hinokiIn = O.hinoki.clone()
hinokiIn.side = BackSide

// ——— profils tournés ———
// le bassin de pierre sous la chaîne de pluie : un fût évasé, un bord roulé, une cuvette creusée
const BASIN = lathe([[0, 0], [0.17, 0], [0.22, 0.03], [0.255, 0.1], [0.265, 0.17], [0.25, 0.19], [0.225, 0.185], [0.21, 0.16], [0.19, 0.12], [0, 0.11]], 30)
// la tasse de la chaîne : une coupelle évasée, creuse (matériau à double face)
const CUP = lathe([[0.012, 0], [0.026, 0.008], [0.044, 0.05], [0.05, 0.075], [0.044, 0.075], [0.036, 0.05], [0.02, 0.016]], 14)
// la barrique de saké : ventre bombé, deux épaules, un couvercle de hinoki
const BARREL = lathe([[0, 0], [0.22, 0], [0.245, 0.03], [0.275, 0.14], [0.285, 0.28], [0.275, 0.42], [0.25, 0.53], [0.23, 0.56], [0, 0.56]], 28)
// le tokkuri (flacon de saké) : un col étroit, une panse
const TOKKURI = lathe([[0, 0], [0.034, 0], [0.04, 0.012], [0.046, 0.04], [0.044, 0.07], [0.028, 0.095], [0.02, 0.115], [0.022, 0.135], [0.028, 0.142], [0.02, 0.146], [0, 0.145]], 14)
// le pot du bonsaï : un bac ovale et bas, pied débordant, bord roulé
const BONSAI_POT = lathe([[0, 0], [0.1, 0], [0.12, 0.012], [0.15, 0.04], [0.158, 0.075], [0.15, 0.09], [0.14, 0.088], [0.135, 0.07], [0, 0.07]], 24)
// le jizō : un corps de robe en cloche, une collerette ; sa tête est une sphère ; son bonnet un dôme
const JIZO_BODY = lathe([[0, 0], [0.16, 0], [0.165, 0.03], [0.15, 0.1], [0.125, 0.2], [0.105, 0.29], [0.1, 0.36], [0.085, 0.4], [0, 0.4]], 24)
const JIZO_BIB = lathe([[0.108, 0.37], [0.125, 0.33], [0.14, 0.26], [0.135, 0.22], [0.12, 0.22], [0.112, 0.27], [0.1, 0.34]], 24)
const JIZO_HAT = lathe([[0.1, 0], [0.098, 0.02], [0.082, 0.06], [0.05, 0.095], [0.0, 0.108]], 20)
// la pierre de pas devant le jizō et la coupe d'offrande
const SAKE_CUP = lathe([[0, 0], [0.018, 0], [0.03, 0.02], [0.033, 0.034], [0.029, 0.034], [0.022, 0.018], [0, 0.012]], 12)
// le pied de l'andon : un socle tourné
const ANDON_FOOT = lathe([[0, 0], [0.13, 0], [0.14, 0.012], [0.135, 0.03], [0.1, 0.045], [0.0, 0.045]], 18)

// le tronc d'un bonsaï : un tube qui part penché, revient, s'élance
const TRUNK = new TubeGeometry(
  new CatmullRomCurve3([new Vector3(0, 0, 0), new Vector3(0.025, 0.07, 0.01), new Vector3(-0.015, 0.13, 0.0), new Vector3(0.03, 0.19, -0.01), new Vector3(0.05, 0.25, 0)]),
  16, 0.022, 8,
)
const BRANCH = new TubeGeometry(new CatmullRomCurve3([new Vector3(0, 0, 0), new Vector3(-0.07, 0.025, 0.0), new Vector3(-0.14, 0.01, 0.02)]), 10, 0.011, 6)

// ——— la couverture ———

/** Dans le repère de l'avant-toit (`rotation-z` -0,32, pente vers +x) : faîtière, tuiles d'about, bord de planche et frontons. */
function RoofDress() {
  const ends = [-3.06, 3.06]
  return (
    <group position={[-2.35, 3.38, 0.15]} rotation-z={-0.32}>
      {/* la planche de rive sous la lèvre du toit, et les deux rives des pignons */}
      <Part geo={rbox(0.045, 0.15, 6.3, 0.015)} m={O.cedar} p={[0.82, -0.04, 0]} castShadow={false} />
      {ends.map((z) => (
        <Part key={z} geo={rbox(1.64, 0.17, 0.05, 0.016)} m={O.cedar} p={[0, 0.0, z + Math.sign(z) * 0.07]} castShadow={false} />
      ))}
      {/* les tuiles d'about (nokigawara) : un disque ardoise et son bouton de crème, tous les 0,2 le long du bord */}
      {Array.from({ length: 31 }, (_, i) => {
        const z = -3.0 + i * 0.2
        return (
          <group key={i} position={[0.835, 0.045, z]}>
            <Part geo={cyl(0.058, 0.058, 0.026, 14)} m={slate} rotation-z={Math.PI / 2} castShadow={false} />
            <Part geo={cyl(0.02, 0.02, 0.016, 8)} m={O.ceramic} p={[0.012, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          </group>
        )
      })}
      {/* le faîtage : un cordon de tuiles rondes sur deux assises de tuiles plates */}
      <Part geo={rbox(0.26, 0.05, 6.25, 0.016)} m={slate} p={[-0.68, 0.08, 0]} castShadow={false} />
      <Part geo={rbox(0.18, 0.045, 6.2, 0.016)} m={O.tiles} p={[-0.7, 0.125, 0]} castShadow={false} />
      <Part geo={cyl(0.075, 0.075, 6.22, 14)} m={slate} p={[-0.7, 0.19, 0]} rotation-x={Math.PI / 2} />
      {/* un onigawara à chaque bout du faîtage : un bloc, et la volute qui se redresse */}
      {ends.map((z) => (
        <group key={z} position={[-0.7, 0.19, z + Math.sign(z) * 0.0]}>
          <Part geo={rbox(0.2, 0.17, 0.17, 0.05)} m={slate} p={[0, 0.06, 0]} castShadow={false} />
          <Part geo={SPH_MID} m={O.ceramic} scale={[0.07, 0.085, 0.07]} p={[0, 0.18, Math.sign(z) * 0.0]} castShadow={false} />
          <Part geo={SPH_LO} m={slate} scale={[0.05, 0.06, 0.05]} p={[0, 0.27, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

/** Sur la face de l'aile : seuil, linteau de frise, barreaux de la frise de papier, ex-voto accrochés au poteau du fond. */
function WingDress() {
  return (
    <>
      {/* le seuil de hinoki sous les shōji (le rail de la porte coulissante) et le linteau au-dessus */}
      <Part geo={rbox(0.1, 0.05, 6.3, 0.012)} m={O.hinoki} p={[-2.955, 0.5, 0]} castShadow={false} />
      <Part geo={rbox(0.09, 0.07, 6.3, 0.012)} m={O.cedar} p={[-2.96, 2.59, 0]} castShadow={false} />
      {/* un chambranle plus clair au pied de chaque shōji (les panneaux bas) */}
      {[-1.5, -0.5, 0.5, 1.5].map((z) => (
        <Part key={z} geo={bx(0.03, 0.2, 0.9)} m={O.hinoki} p={[-2.985, 0.65, z]} castShadow={false} />
      ))}
      {/* la frise de papier de riz : une tringle au milieu et des barreaux entre les poteaux */}
      <Part geo={bx(0.03, 0.03, 6.3)} m={O.cedar} p={[-2.985, 2.95, 0]} castShadow={false} />
      {[-2.5, -1.5, -0.5, 0.5, 1.5, 2.5].map((z) => (
        <Part key={z} geo={bx(0.03, 0.62, 0.03)} m={O.cedar} p={[-2.985, 2.95, z]} castShadow={false} />
      ))}
      {/* l'entrait au-dessus de la frise */}
      <Part geo={rbox(0.12, 0.12, 6.3, 0.02)} m={O.cedar} p={[-2.96, 3.28, 0]} castShadow={false} />
      {/* les ex-voto (ema) sur le mur plein du fond : une tringle de bambou, quatre plaquettes, un cordon et une tache de couleur chacune */}
      <group position={[-3.0, 2.05, -2.95]}>
        <Part geo={cyl(0.012, 0.012, 0.7, 8)} m={O.bambooDry} rotation-x={Math.PI / 2} castShadow={false} />
        {[[-0.26, O.red], [-0.09, O.indigo], [0.09, O.celadon], [0.26, O.red]].map(([z, m], i) => (
          <group key={i} position={[0.015, -0.14 - (i % 2) * 0.03, z as number]}>
            <Part geo={cyl(0.003, 0.003, 0.1, 4)} m={O.ink} p={[0, 0.07, 0]} castShadow={false} />
            <Part geo={bx(0.012, 0.15, 0.13)} m={O.hinoki} castShadow={false} />
            <Part geo={bx(0.014, 0.03, 0.16)} m={O.cedar} p={[0.001, 0.088, 0]} rotation-x={0} castShadow={false} />
            <Part geo={SPH_LO} m={m as typeof O.red} scale={[0.004, 0.04, 0.04]} p={[0.008, -0.01, 0]} castShadow={false} />
          </group>
        ))}
      </group>
    </>
  )
}

/** Deux grilles d'aération à lattes (yukadashi) dans le soubassement de l'engawa, côté cour : un cadre de hinoki, un fond sombre, quatre lattes. */
function Vents() {
  return (
    <>
      {[-1.15, 1.55].map((z) => (
        <group key={z} position={[-1.985, 0.2, z]}>
          <Part geo={bx(0.02, 0.24, 0.56)} m={O.hinoki} castShadow={false} />
          <Part geo={bx(0.024, 0.19, 0.5)} m={O.ink} castShadow={false} />
          {[-0.066, -0.022, 0.022, 0.066].map((y) => (
            <Part key={y} geo={bx(0.03, 0.016, 0.5)} m={O.hinoki} p={[0.004, y, 0]} castShadow={false} />
          ))}
        </group>
      ))}
    </>
  )
}

/** Le plancher de l'engawa : les joints entre les lames, dans le sens de la longueur. */
function DeckBoards() {
  return (
    <>
      {[-2.83, -2.66, -2.49, -2.32, -2.15].map((x) => (
        <Part key={x} geo={bx(0.011, 0.004, 5.7)} m={O.cedar} p={[x, DECK + 0.008, 0.18]} castShadow={false} />
      ))}
    </>
  )
}

// ——— les objets ———

/** L'andon : une lanterne de papier sur pied, quatre montants de cèdre, un chapeau à pans. Elle s'allume le soir (`lanternGlow`). */
function Andon() {
  return (
    <group position={[-2.5, DECK, 1.32]} rotation-y={0.2}>
      <Part geo={ANDON_FOOT} m={O.cedar} />
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([x, z], i) => (
        <Part key={i} geo={cyl(0.013, 0.013, 0.46, 8)} m={O.cedar} p={[x * 0.1, 0.275, z * 0.1]} castShadow={false} />
      ))}
      {/* le papier : quatre faces, les barreaux fins qui le tiennent */}
      <Part geo={rbox(0.2, 0.4, 0.2, 0.01)} m={O.lanternGlow} p={[0, 0.265, 0]} />
      {[0.12, 0.265, 0.41].map((y) => (
        <Part key={y} geo={rbox(0.225, 0.016, 0.225, 0.006)} m={O.cedar} p={[0, y, 0]} castShadow={false} />
      ))}
      {[-0.1, 0.1].map((x) => (
        <Part key={x} geo={rbox(0.012, 0.4, 0.222, 0.004)} m={O.cedar} p={[x, 0.265, 0]} castShadow={false} />
      ))}
      {/* le chapeau : une dalle, une dalle plus étroite, un bouton */}
      <Part geo={rbox(0.3, 0.035, 0.3, 0.012)} m={O.cedar} p={[0, 0.5, 0]} />
      <Part geo={rbox(0.2, 0.035, 0.2, 0.012)} m={O.cedar} p={[0, 0.532, 0]} castShadow={false} />
      <Part geo={SPH_LO} m={O.hinoki} scale={0.03} p={[0, 0.575, 0]} castShadow={false} />
    </group>
  )
}

/** Un bonsaï de pin sur l'engawa, dans un bac émaillé bleu : un tronc qui serpente, une branche basse, trois nuages. */
function Bonsai() {
  return (
    <group position={[-2.52, DECK, -2.42]} rotation-y={0.5}>
      <Part geo={rbox(0.36, 0.014, 0.28, 0.006)} m={O.hinoki} p={[0, 0.007, 0]} castShadow={false} />
      <Part geo={BONSAI_POT} m={glazeBlue} p={[0, 0.014, 0]} scale={[1, 1, 0.78]} />
      <Part geo={cyl(0.13, 0.13, 0.008, 22)} m={O.mossDark} p={[0, 0.088, 0]} scale={[1, 1, 0.78]} castShadow={false} />
      <group position={[0, 0.09, 0]}>
        <Part geo={TRUNK} m={O.bark} />
        <Part geo={BRANCH} m={O.bark} p={[0.01, 0.12, 0]} castShadow={false} />
        {[[0.05, 0.25, 0, 0.14, 0.06, 0.12, O.pineF], [-0.16, 0.12, 0.02, 0.1, 0.05, 0.09, O.pineDeep], [-0.02, 0.19, -0.05, 0.09, 0.045, 0.08, O.pineF]].map(([x, y, z, w, h, d, m], i) => (
          <Part key={i} geo={SPH_MID} m={m as typeof O.pineF} scale={[w as number, h as number, d as number]} p={[x as number, y as number, z as number]} castShadow={false} />
        ))}
      </group>
    </group>
  )
}

/** La barrique de saké enveloppée de paille (komodaru), cerclée de cordes, son couvercle et son étiquette de papier ; le maillet et deux godets. */
function SakeBarrel() {
  return (
    <group position={[2.0, 0, 2.48]} rotation-y={-0.2}>
      <Part geo={BARREL} m={straw} />
      {/* les cordes de paille tressée, quatre cerclages */}
      {[0.07, 0.22, 0.38, 0.5].map((y) => {
        const r = y < 0.1 ? 0.236 : y < 0.3 ? 0.282 + (y - 0.22) * 0.1 : y < 0.45 ? 0.287 : 0.255
        return (
          <Part key={y} m={strawDark} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[r, 0.013, 6, 30]} />
          </Part>
        )
      })}
      {/* le couvercle de hinoki et son anneau de laque */}
      <Part geo={cyl(0.225, 0.225, 0.014, 26)} m={O.hinoki} p={[0, 0.567, 0]} castShadow={false} />
      <Part m={lacquerRed} p={[0, 0.576, 0]} rotation-x={Math.PI / 2} castShadow={false}>
        <torusGeometry args={[0.2, 0.008, 6, 28]} />
      </Part>
      {/* l'étiquette de papier, à l'avant (vers +z du tonneau), et son sceau rouge */}
      <Part geo={rbox(0.2, 0.27, 0.016, 0.006)} m={O.paper} p={[0, 0.3, 0.283]} rotation-x={-0.03} castShadow={false} />
      <Part geo={cyl(0.052, 0.052, 0.01, 18)} m={lacquerRed} p={[0, 0.34, 0.294]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={rbox(0.15, 0.012, 0.01, 0.003)} m={O.ink} p={[0, 0.2, 0.293]} castShadow={false} />
      <Part geo={rbox(0.15, 0.012, 0.01, 0.003)} m={O.ink} p={[0, 0.17, 0.293]} castShadow={false} />
      {/* le maillet de bois (kizuchi) posé sur le couvercle */}
      <group position={[0.02, 0.6, -0.02]} rotation-y={0.9}>
        <Part geo={cyl(0.04, 0.04, 0.16, 12)} m={O.deck} p={[0.1, 0, 0]} rotation-z={Math.PI / 2} />
        <Part geo={cyl(0.011, 0.011, 0.22, 8)} m={O.hinoki} p={[-0.04, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      </group>
      {/* deux godets de bois carrés (masu), devant, au sol */}
      {[[0.38, 0.25, 0.3], [0.5, 0.12, -0.4]].map(([x, z, r], i) => (
        <group key={i} position={[x, 0, z]} rotation-y={r}>
          <Part geo={rbox(0.1, 0.07, 0.1, 0.008)} m={O.hinoki} p={[0, 0.035, 0]} castShadow={false} />
          <Part geo={rbox(0.075, 0.01, 0.075, 0.003)} m={lacquerRed} p={[0, 0.072, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

/** Un jizō de pierre sur son socle, la bavette et le bonnet rouges, une offrande de saké devant, derrière le bassin. */
function Jizo() {
  return (
    <group position={[-1.2, 0, 2.88]} rotation-y={0.7}>
      <Rock v={3} p={[0, 0, 0]} s={[0.3, 0.1, 0.26]} ry={0.2} m={O.stone[3]} moss={O.mossDark} />
      <group position={[0, 0.09, 0]}>
        <Part geo={JIZO_BODY} m={jizoStone} />
        <Part geo={JIZO_BIB} m={lacquerRed} castShadow={false} />
        <Part geo={SPH} m={jizoStone} scale={[0.092, 0.095, 0.09]} p={[0, 0.47, 0]} />
        <Part geo={JIZO_HAT} m={lacquerRed} p={[0, 0.49, 0]} castShadow={false} />
        {/* les mains jointes, l'étole, les yeux fermés, un sourire */}
        <Part geo={SPH_MID} m={jizoStone} scale={[0.04, 0.05, 0.03]} p={[0, 0.28, 0.1]} castShadow={false} />
        {[-1, 1].map((s) => (
          <Part key={s} geo={SPH_LO} m={O.ink} scale={[0.02, 0.005, 0.005]} p={[s * 0.034, 0.47, 0.086]} castShadow={false} />
        ))}
        <Part geo={SPH_LO} m={O.faceLight} scale={[0.016, 0.004, 0.005]} p={[0, 0.437, 0.088]} castShadow={false} />
      </group>
      {/* l'offrande : un godet de saké, un galet, une petite pomme rouge */}
      <Part geo={SAKE_CUP} m={O.ceramic} p={[0.2, 0.02, 0.26]} castShadow={false} />
      <Part geo={SPH_MID} m={lacquerRed} scale={[0.035, 0.03, 0.035]} p={[-0.2, 0.05, 0.26]} castShadow={false} />
      <Part geo={SPH_MID} m={O.stone[0]} scale={[0.04, 0.025, 0.035]} p={[-0.05, 0.03, 0.3]} castShadow={false} />
    </group>
  )
}

/** Une chaîne de pluie en cuivre (kusari-doi) pendue au coin de l'avant-toit, qui verse dans un bassin de pierre sur un lit de galets. */
function RainChain() {
  const x = -1.58, z = 0.75, top = 3.1, n = 14
  return (
    <group position={[x, 0, z]}>
      {/* le crochet sous la lèvre du toit, le fil, les coupelles qui descendent */}
      <Part geo={cyl(0.008, 0.008, top - 0.3, 6)} m={O.iron} p={[0, 0.3 + (top - 0.3) / 2, 0]} castShadow={false} />
      <Part geo={SPH_LO} m={copper} scale={[0.04, 0.02, 0.04]} p={[0, top, 0]} castShadow={false} />
      {Array.from({ length: n }, (_, i) => (
        <Part key={i} geo={CUP} m={copper} p={[0, 0.34 + i * ((top - 0.55) / n), 0]} castShadow={false} />
      ))}
      {/* le bassin de pierre, son eau, des galets autour, un nénuphar de mousse */}
      <Part geo={BASIN} m={O.stone[1]} p={[0, 0, 0]} />
      <Part geo={cyl(0.19, 0.19, 0.01, 24)} m={O.water} p={[0, 0.13, 0]} castShadow={false} />
      {Array.from({ length: 9 }, (_, i) => {
        const a = (i / 9) * TAU + 0.3, r = 0.33 + (i % 3) * 0.03
        return <Part key={i} geo={SPH_MID} m={O.pebble} scale={[0.045 + (i % 2) * 0.02, 0.028, 0.04]} p={[Math.cos(a) * r, 0.02, Math.sin(a) * r]} castShadow={false} />
      })}
    </group>
  )
}

/** Un banc bas de hinoki au bord de la cour, son plateau de saké : un flacon et deux coupelles. */
function Bench() {
  return (
    <group position={[0.1, 0, 2.93]} rotation-y={0.04}>
      <Part geo={rbox(1.05, 0.05, 0.32, 0.018)} m={O.hinoki} p={[0, 0.27, 0]} />
      <Part geo={rbox(1.0, 0.04, 0.025, 0.01)} m={O.deck} p={[0, 0.235, 0.14]} castShadow={false} />
      {[-0.43, 0.43].map((x) => (
        <group key={x}>
          <Part geo={rbox(0.05, 0.25, 0.28, 0.012)} m={O.deck} p={[x, 0.125, 0]} />
        </group>
      ))}
      <Part geo={rbox(0.84, 0.03, 0.03, 0.01)} m={O.deck} p={[0, 0.1, 0]} castShadow={false} />
      {/* le plateau rond de saké */}
      <group position={[0.12, 0.295, 0]}>
        <Part geo={cyl(0.12, 0.12, 0.012, 22)} m={lacquerRed} p={[0, 0.006, 0]} castShadow={false} />
        <Part geo={TOKKURI} m={O.ceramic} p={[-0.03, 0.012, 0]} castShadow={false} />
        {[0.07, 0.015].map((x, i) => (
          <Part key={i} geo={SAKE_CUP} m={O.celadon} p={[x + 0.04, 0.012, i ? 0.07 : -0.06]} castShadow={false} />
        ))}
      </group>
      {/* un coussin plié sur le banc */}
      <Part geo={rbox(0.28, 0.05, 0.22, 0.02)} m={O.indigo} p={[-0.33, 0.322, 0]} rotation-y={0.2} castShadow={false} />
    </group>
  )
}

/** Le louche de bambou (hishaku) posée en travers du seau de hinoki, près du bassin. */
function Ladle() {
  return (
    <group position={[-0.45, 0.255, 1.0]} rotation-y={0.4}>
      <Part geo={cyl(0.011, 0.011, 0.5, 8)} m={O.bambooDry} p={[0.1, 0, 0]} rotation-z={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.04, 0.036, 0.075, 14)} m={O.bamboo} p={[-0.17, 0.005, 0]} castShadow={false} />
    </group>
  )
}

/** Tout ce qui habille l'onsen : couverture ouvragée, aile du ryokan, plancher, et sept petites scènes. */
export function OnsenDress() {
  return (
    <>
      <RoofDress />
      <WingDress />
      <DeckBoards />
      <Vents />
      <Andon />
      <Bonsai />
      <SakeBarrel />
      <Jizo />
      <RainChain />
      <Bench />
      <Ladle />
    </>
  )
}
