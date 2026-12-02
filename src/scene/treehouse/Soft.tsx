import { Color } from 'three'
import { blob, box, cone, ell } from '../blob'
import { skin } from '../materials'
import { Part, SPH, cyl, type V3 } from '../parts'
import { T } from './materials'

/**
 * Les formes molles de la cabane, d'une seule peau (`blob`) : le gros coussin de sol capitonné, le pouf vert et son coussin jeté
 * dessus, les bottes de caoutchouc. Chaque maillage est calculé une fois, au chargement de la pièce.
 */
const wool = skin({ roughness: 0.86, clearcoat: 0.05, sheen: 0.45 })
const rubber = skin({ roughness: 0.35, clearcoat: 0.7, sheen: 0 })

const TERRA = 0xd8794e, TERRA_DARK = 0xa84f2e, GREEN = 0x8fae5e, GREEN_DARK = 0x6f8c45, MUSTARD = 0xeec36a, MUSTARD_DARK = 0xc99a3e
const dark = new Color(), mud = new Color(0x6b5136)

// le coussin de sol : un carré mou aux coins ronds, cinq capitons (un au centre, un à chaque coin) et un passepoil plus sombre
const DIMPLES: V3[] = [[0, 0, 0], [0.2, 0, 0.19], [-0.2, 0, 0.19], [0.2, 0, -0.19], [-0.2, 0, -0.19]]
const FLOOR = blob(
  [
    box([0, 0.15, 0], [0.38, 0.1, 0.36], 0.09, { color: TERRA, rot: [0, 0.12, 0.03] }),
    ell([0, 0.155, 0], [0.43, 0.125, 0.41], { color: TERRA, k: 0.09, rot: [0, 0.12, 0.03] }),
    ...DIMPLES.map(([x, , z]) => ell([x, 0.305, z], [0.05, 0.04, 0.05], { op: 'sub', k: 0.04 })),
  ],
  {
    h: 0.02, k: 0.07,
    paint: (p, c) => {
      // un creux sombre au fond de chaque capiton, et le passepoil à mi-hauteur du flanc
      for (const [x, , z] of DIMPLES) {
        const d = Math.hypot(p.x - x, p.z - z)
        if (p.y > 0.22 && d < 0.07) c.lerp(dark.setHex(TERRA_DARK), 1 - d / 0.07)
      }
      if (Math.abs(p.y - 0.15) < 0.011) c.lerp(dark.setHex(TERRA_DARK), 0.7)
      return c
    },
  },
)

// le pouf vert : un pouf rond un peu tassé, une couture en haut, un passepoil clair
const POUF = blob(
  [
    ell([0, 0.125, 0], [0.36, 0.125, 0.36], { color: GREEN, k: 0.06 }),
    box([0, 0.13, 0], [0.3, 0.1, 0.3], 0.1, { color: GREEN }),
    ell([0, 0.255, 0], [0.07, 0.03, 0.07], { op: 'sub', k: 0.04 }),
  ],
  {
    h: 0.02, k: 0.06,
    paint: (p, c) => {
      if (Math.abs(p.y - 0.115) < 0.012) c.lerp(dark.setHex(MUSTARD), 0.8)
      if (p.y > 0.2 && Math.hypot(p.x, p.z) < 0.07) c.lerp(dark.setHex(GREEN_DARK), 0.8)
      return c
    },
  },
)

// le coussin moutarde jeté dessus : un coussin bombé, pincé au milieu, aux quatre coins en oreilles
const PILLOW = blob(
  [
    box([0, 0, 0], [0.15, 0.035, 0.115], 0.034, { color: MUSTARD }),
    ell([0, 0, 0], [0.17, 0.05, 0.135], { color: MUSTARD, k: 0.05 }),
    ell([0, 0.05, 0], [0.035, 0.03, 0.03], { op: 'sub', k: 0.03 }),
  ],
  {
    h: 0.014, k: 0.05,
    paint: (p, c) => {
      if (Math.hypot(p.x, p.z) < 0.04 && p.y > 0.02) c.lerp(dark.setHex(MUSTARD_DARK), 0.7)
      return c
    },
  },
)

/** Le gros coussin de sol capitonné : ses boutons, ses quatre glands de laine aux coins. À poser au pied du coussin. */
export function FloorCushion() {
  return (
    <>
      <mesh geometry={FLOOR} material={wool} castShadow receiveShadow />
      {DIMPLES.map(([x, , z], i) => (
        <Part key={i} geo={SPH} m={T.blanket} scale={0.022} p={[x, 0.285, z]} castShadow={false} />
      ))}
      {[[0.4, 0.38], [-0.4, 0.38], [0.4, -0.38], [-0.4, -0.38]].map(([x, z], i) => (
        <group key={i} position={[x, 0.12, z]}>
          <Part geo={SPH} m={T.cushion3} scale={0.02} p={[0, 0.02, 0]} castShadow={false} />
          <Part geo={cyl(0.012, 0.022, 0.07, 8)} m={T.cushion3} p={[Math.sign(x) * 0.012, -0.03, Math.sign(z) * 0.012]} castShadow={false} />
        </group>
      ))}
    </>
  )
}

/** Le pouf vert mousse et le coussin moutarde qu'on y a jeté. */
export function Pouf() {
  return (
    <>
      <mesh geometry={POUF} material={wool} castShadow receiveShadow />
      <mesh geometry={PILLOW} material={wool} position={[0.05, 0.29, 0.02]} rotation={[0.2, 0.5, 0.15]} castShadow={false} receiveShadow />
    </>
  )
}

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
