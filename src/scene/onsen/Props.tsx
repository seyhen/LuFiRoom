import { BackSide, DoubleSide, CatmullRomCurve3, TorusGeometry, TubeGeometry, Vector3 } from 'three'
import { TAU } from '../../math'
import { Part, SPH, cyl, rbox } from '../parts'
import { blob, box, ell } from '../blob'
import { gummy, skin } from '../materials'
import { lathe } from './turned'
import { drape } from './cloth'
import { Vessel } from '../igloo/Vessel'
import { Steam } from '../objects/Steam'
import { O } from './materials'
import { FLAT_ROCKS, Rock } from '../nature/Rock'

const DECK = 0.42
const hinokiIn = O.hinoki.clone()
hinokiIn.side = BackSide

// La bouilloire de fonte (tetsubin) : une panse basse et ronde, une épaule, un col, un couvercle bombé à bouton ; le bec est un tube courbe.
const KETTLE = lathe([[0.05, 0], [0.1, 0.012], [0.132, 0.045], [0.14, 0.085], [0.122, 0.12], [0.088, 0.142], [0.07, 0.15], [0.068, 0.158]], 28)
const KETTLE_LID = lathe([[0.07, 0.15], [0.074, 0.158], [0.056, 0.176], [0.028, 0.186], [0.012, 0.19], [0.016, 0.2], [0.0, 0.208]], 20)
const SPOUT = new TubeGeometry(new CatmullRomCurve3([new Vector3(0.1, 0.07, 0), new Vector3(0.17, 0.1, 0), new Vector3(0.21, 0.16, 0), new Vector3(0.2, 0.2, 0)]), 14, 0.016, 8)
// la poignée arquée (tsuru) : un demi-tore en bambou tressé
const HANDLE = new TorusGeometry(0.12, 0.009, 6, 20, Math.PI)
// le plateau de thé : une dalle laquée à bords relevés
const tray = gummy(0x4a2a22, { roughness: 0.3, clearcoat: 0.9, clearcoatRoughness: 0.15 })
const TEACUP_IN = O.celadon.clone()
TEACUP_IN.side = BackSide
const CERAMIC_IN = O.ceramic.clone()
CERAMIC_IN.side = BackSide
const teaLiquid = gummy(0x8aa84a, { roughness: 0.2, clearcoat: 0.9 })
// le zabuton (coussin de sol) : un matelas carré à coins ronds et une couture, bouton noué au centre ; le yukata plié, la ceinture et la
// serviette, trois étages d'étoffe pliée
const ZABUTON = blob(
  [
    box([0, 0.04, 0], [0.3, 0.04, 0.3], 0.04, { color: 0x2f3f6e }),
    ell([0, 0.065, 0], [0.26, 0.03, 0.26], { color: 0x3a4c80, k: 0.05 }),
    ell([0, 0.075, 0], 0.03, { color: 0x2f3f6e, op: 'sub', k: 0.03 }),
  ],
  { h: 0.022, k: 0.03 },
)
const FOLDED = blob(
  [
    box([0, 0.032, 0], [0.26, 0.032, 0.2], 0.026, { color: 0x6f86c4 }),
    box([0, 0.088, 0.0], [0.24, 0.026, 0.19], 0.022, { color: 0xf4efe6, k: 0.03 }),
    box([0, 0.12, 0.01], [0.2, 0.016, 0.17], 0.014, { color: 0xc23a3a, k: 0.02 }),
    box([0.0, 0.15, 0.0], [0.17, 0.02, 0.14], 0.016, { color: 0xfbf8f2, k: 0.02 }),
  ],
  { h: 0.017, k: 0.025 },
)
const cloth = skin({ roughness: 0.9, clearcoat: 0.02, sheen: 0.45 })
// la serviette pliée du tabouret
const TOWEL_SEAT = blob([box([0, 0.025, 0], [0.18, 0.025, 0.13], 0.02, { color: 0xfbf8f2 }), box([0, 0.063, 0], [0.17, 0.016, 0.12], 0.014, { color: 0xeae4d8, k: 0.02 })], { h: 0.018, k: 0.02 })
// le tabouret de bain (ofuro isu) : un sablier de hinoki, au dessus creusé
const STOOL = lathe([[0.0, 0], [0.17, 0], [0.18, 0.012], [0.16, 0.05], [0.125, 0.1], [0.118, 0.13], [0.128, 0.17], [0.16, 0.215], [0.18, 0.238], [0.18, 0.25], [0.17, 0.254], [0.12, 0.244], [0.0, 0.24]], 30)
// des serviettes, jetées sur la barre : la blanche, la bleue, la rayée
const TOWEL_W = drape(0.26, 0.4, 0.44, 0.02, 0.016, 3)
const TOWEL_B = drape(0.26, 0.5, 0.42, 0.02, 0.018, 3)
const TOWEL_Y = drape(0.26, 0.36, 0.46, 0.02, 0.014, 4)
const dbl = (m: typeof O.towel) => {
  const c = m.clone()
  c.side = DoubleSide
  return c
}
const towelMats = [dbl(O.towel), dbl(O.indigo), dbl(O.yukata)]
// la serviette roulée sur le panier : un boudin à deux spires
const ROLLED = blob([ell([0, 0.04, 0], [0.17, 0.045, 0.1], { color: 0xfbf8f2, k: 0.04 }), ell([0, 0.075, 0], [0.15, 0.035, 0.08], { color: 0x6f86c4, k: 0.03 }), ell([-0.16, 0.05, 0], [0.025, 0.04, 0.09], { color: 0xfbf8f2, k: 0.03 })], { h: 0.02, k: 0.03 })
const FINIAL = lathe([[0.03, 0], [0.036, 0.015], [0.026, 0.04], [0.03, 0.06], [0.018, 0.085], [0.0, 0.1]], 12)

/** Sur l'engawa : le plateau de thé (bouilloire de fonte, deux bols, des gâteaux), un coussin, le yukata plié. */
export function TeaTray() {
  return (
    <>
      <group position={[-2.42, DECK, -1.35]}>
        {/* le plateau laqué, ses quatre lèvres */}
        <Part geo={rbox(0.64, 0.03, 0.46, 0.012)} m={tray} p={[0, 0.015, 0]} />
        {[[0, 0.225, 0.62, 0.02], [0, -0.225, 0.62, 0.02], [0.315, 0, 0.02, 0.46], [-0.315, 0, 0.02, 0.46]].map(([x, z, w, d], i) => (
          <Part key={i} geo={rbox(w, 0.022, d, 0.008)} m={O.red} p={[x, 0.038, z]} castShadow={false} />
        ))}
        <group position={[-0.14, 0.03, 0]}>
          {/* la bouilloire : panse, couvercle, bec courbe, anse de bambou, deux rangs de clous */}
          <Part geo={KETTLE} m={O.iron} />
          <Part geo={KETTLE_LID} m={O.iron} castShadow={false} />
          <Part geo={SPOUT} m={O.iron} castShadow={false} />
          <Part geo={HANDLE} m={O.bambooDry} p={[0, 0.15, 0]} rotation-y={Math.PI / 2} castShadow={false} />
          {[0.05, 0.095].map((y, k) => Array.from({ length: 10 }, (_, i) => {
            const a = (i / 10) * TAU + k * 0.3, r = k ? 0.142 : 0.137
            return <Part key={`${k}${i}`} geo={SPH} m={O.ink} scale={0.0075} p={[Math.cos(a) * r, y, Math.sin(a) * r]} castShadow={false} />
          }))}
          <Steam at={[0.2, 0.24, 0]} every={1.4} />
        </group>
        {/* deux bols à thé ouverts, du thé dedans, et l'assiette de gâteaux */}
        {[[0.16, -0.1, 0], [0.22, 0.08, 1]].map(([x, z, i]) => (
          <group key={i} position={[x, 0.03, z]}>
            <Part geo={cyl(0.026, 0.03, 0.012, 14)} m={i ? O.celadon : O.ceramic} p={[0, 0.006, 0]} castShadow={false} />
            <Vessel p={[0, 0.012, 0]} rt={0.05} rb={0.034} h={0.06} m={i ? O.celadon : O.ceramic} inner={i ? TEACUP_IN : CERAMIC_IN} t={0.005} />
            <Part geo={cyl(0.044, 0.044, 0.004, 14)} m={teaLiquid} p={[0, 0.058, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={cyl(0.085, 0.07, 0.014, 18)} m={O.ceramic} p={[0.03, 0.037, 0.14]} castShadow={false} />
        {[[-0.01, 0.13, O.red], [0.05, 0.16, O.paper], [0.06, 0.1, O.celadon]].map(([x, z, m], i) => (
          <Part key={i} geo={SPH} m={m as typeof O.red} scale={[0.03, 0.022, 0.03]} p={[x as number, 0.058, z as number]} castShadow={false} />
        ))}
      </group>
      {/* le coussin, et le yukata plié avec sa ceinture et sa serviette */}
      <Part geo={ZABUTON} m={cloth} p={[-2.45, DECK, -0.62]} rotation-y={0.12} castShadow={false} />
      <Part geo={FOLDED} m={cloth} p={[-2.5, DECK, 0.65]} rotation-y={0.2} castShadow={false} />
    </>
  )
}

/** Le séchoir à serviettes et le panier de bain, sur les dalles devant le bassin : on vient ici pour se baigner. */
export function TowelRack() {
  return (
    <>
      <group position={[2.15, 0, 1.55]} rotation-y={0.12}>
        {[-0.5, 0.5].map((x) => (
          <group key={x}>
            <Part geo={cyl(0.028, 0.034, 1.0, 10)} m={O.hinoki} p={[x, 0.5, 0]} />
            <Part geo={rbox(0.1, 0.035, 0.34, 0.012)} m={O.hinoki} p={[x, 0.018, 0]} castShadow={false} />
            {/* un chapiteau tourné au bout de chaque montant */}
            <Part geo={FINIAL} m={O.hinoki} p={[x, 1.0, 0]} castShadow={false} />
          </group>
        ))}
        <Part geo={cyl(0.02, 0.02, 1.08, 10)} m={O.bambooDry} p={[0, 0.94, 0]} rotation-z={Math.PI / 2} />
        {/* une traverse basse entre les montants */}
        <Part geo={cyl(0.016, 0.016, 1.0, 8)} m={O.hinoki} p={[0, 0.3, 0]} rotation-z={Math.PI / 2} castShadow={false} />
        {/* trois serviettes jetées sur la barre, leurs plis qui ondulent : la blanche, la bleue, la rayée */}
        {[[-0.28, TOWEL_W, 0], [0.04, TOWEL_B, 1], [0.34, TOWEL_Y, 2]].map(([x, geo, k]) => (
          <Part key={k as number} geo={geo as typeof TOWEL_W} m={towelMats[k as number]} p={[x as number, 0.94, 0]} />
        ))}
      </group>
      <group position={[1.0, 0, 2.15]} rotation-y={-0.3}>
        {/* le panier à linge : un fond, deux cercles de bambou et des lattes tressées */}
        <Part geo={cyl(0.21, 0.17, 0.24, 18)} m={O.deck} p={[0, 0.12, 0]} />
        <Part geo={cyl(0.215, 0.215, 0.018, 18)} m={O.hinoki} p={[0, 0.24, 0]} castShadow={false} />
        {[0.06, 0.18].map((y) => (
          <Part key={y} m={O.bambooDry} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.19 + y * 0.18, 0.008, 6, 26]} />
          </Part>
        ))}
        <Part geo={ROLLED} m={cloth} p={[0.02, 0.27, 0.02]} rotation-y={0.4} castShadow={false} />
      </group>
    </>
  )
}

/** Les geta sur la pierre, le seau de hinoki et le petit tabouret au bord du bassin, une serviette pliée. */
export function BathThings() {
  return (
    <>
      {[[-1.68, -0.25], [-1.52, -0.08]].map(([x, z], i) => (
        <group key={i} position={[x, 0.18, z]} rotation-y={0.3}>
          <Part geo={rbox(0.11, 0.025, 0.24, 0.01)} m={O.hinoki} />
          {[-0.06, 0.06].map((dz) => (
            <Part key={dz} geo={rbox(0.1, 0.04, 0.02, 0.005)} m={O.hinoki} p={[0, -0.03, dz]} castShadow={false} />
          ))}
          <Part m={O.red} p={[0, 0.015, -0.05]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.04, 0.006, 4, 10, Math.PI]} />
          </Part>
        </group>
      ))}
      {/* le seau de hinoki (oke), ouvert : ses douelles, deux cercles de fer, l'eau dedans */}
      <group position={[-0.45, 0, 1.0]}>
        <Vessel p={[0, 0, 0]} rt={0.2} rb={0.17} h={0.24} m={O.hinoki} inner={hinokiIn} t={0.014} />
        {Array.from({ length: 14 }, (_, i) => {
          const a = (i / 14) * TAU
          return <Part key={i} geo={rbox(0.008, 0.22, 0.012, 0.003)} m={O.deck} p={[Math.cos(a) * 0.187, 0.12, Math.sin(a) * 0.188]} rotation={[0, -a, -Math.atan2(0.03, 0.24)]} castShadow={false} />
        })}
        {[[0.05, 0.176], [0.19, 0.194]].map(([y, r]) => (
          <Part key={y} m={O.iron} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[r, 0.011, 6, 28]} />
          </Part>
        ))}
        <Part geo={cyl(0.17, 0.17, 0.01, 22)} m={O.water} p={[0, 0.18, 0]} castShadow={false} />
      </group>
      <group position={[-1.0, 0, 1.1]} rotation-y={0.3}>
        <Part geo={STOOL} m={O.hinoki} />
        {/* la serviette pliée sur l'assise creuse (le creux est à 0,24) */}
        <Part geo={TOWEL_SEAT} m={cloth} p={[0, 0.236, 0]} rotation-y={0.2} castShadow={false} />
      </group>
      {/* les pas japonais, de l'engawa au bassin */}
      {[[-1.05, -0.05, 0.3], [-0.55, -0.35, 0.25]].map(([x, z, s], i) => (
        <Rock key={i} v={FLAT_ROCKS[i]} p={[x, 0, z]} s={[s, 0.07, s * 0.8]} ry={i * 1.3 + 0.4} m={O.stone[i]} />
      ))}
    </>
  )
}
