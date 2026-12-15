import { Color } from 'three'
import { blob, cone, ell } from '../blob'
import { skin } from '../materials'
import { Part, SPH } from '../parts'
import { T } from './materials'

/**
 * Les bottes de caoutchouc, d'une seule peau (`blob`), calculées une fois au chargement de la pièce. (Les coussins de sol et le pouf
 * sont devenus un modèle Blender, `cushions`, voir `Props.tsx`.)
 */
const rubber = skin({ roughness: 0.35, clearcoat: 0.7, sheen: 0 })

const mud = new Color(0x6b5136)

// la botte : jambe qui s'évase au bord, cou-de-pied, bout renforcé, talon, semelle crème épaisse ; de la boue sèche sur la semelle
const GREEN_BOOT = 0x5f8f4a, BOOT_CAP = 0x4f7a3c, SOLE = 0xefe0b4
const BOOT = blob(
  [
    cone([0, 0.13, 0], [0, 0.36, 0], 0.056, 0.064, { color: GREEN_BOOT, k: 0.03 }),
    cone([0, 0.35, 0], [0, 0.375, 0], 0.07, 0.07, { color: BOOT_CAP, k: 0.01 }),
    ell([0.0, 0.12, 0], [0.07, 0.07, 0.065], { color: GREEN_BOOT, k: 0.03 }),
    ell([0.07, 0.065, 0], [0.13, 0.055, 0.062], { color: GREEN_BOOT, k: 0.03 }),
    ell([0.15, 0.052, 0], [0.07, 0.048, 0.058], { color: BOOT_CAP, k: 0.02 }),
    ell([-0.045, 0.05, 0], [0.05, 0.05, 0.056], { color: GREEN_BOOT, k: 0.03 }),
    ell([0.04, 0.02, 0], [0.17, 0.024, 0.07], { color: SOLE, k: 0.01 }),
    ell([0, 0.41, 0], [0.047, 0.06, 0.047], { op: 'sub', k: 0.02 }),
  ],
  {
    h: 0.009, k: 0.03,
    paint: (p, c) => {
      if (p.y < 0.04) c.lerp(mud, Math.min(0.75, (0.04 - p.y) / 0.03 * 0.75))
      return c
    },
  },
)

/** Une botte de caoutchouc vert, debout : une chaussette de laine moutarde dépasse du bord. */
export function Boot({ sock = false }: { sock?: boolean }) {
  return (
    <>
      <mesh geometry={BOOT} material={rubber} castShadow receiveShadow />
      {sock && (
        <>
          <Part m={T.cushion3} p={[0, 0.382, 0]} rotation-x={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.045, 0.017, 8, 20]} />
          </Part>
          <Part geo={SPH} m={T.cushion3} scale={[0.04, 0.03, 0.035]} p={[0.012, 0.4, 0.004]} castShadow={false} />
        </>
      )}
    </>
  )
}
