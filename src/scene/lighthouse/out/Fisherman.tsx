import { blob, ell, pair } from '../../blob'

const SLICK = 0xf2c14e, SLICK_DEEP = 0xd9a232, SKIN = 0xe8b898, HAT = 0xe8b43c, HAT_DEEP = 0xc88e22, STRAP = 0x4a3a30

/**
 * Le pêcheur de la barque, d'une seule peau, vu de dos (il tourne le dos à la proue : il regarde la poupe, donc vers -x). Le buste
 * part du bassin (repère : le groupe du buste, y vers le haut), les épaules larges d'un ciré, un col relevé, la nuque, le suroît
 * à long bord de nuque, les épaules (les bras qui bougent sont ajoutés par `Rowboat`).
 */
export const FISHER = blob(
  [
    // le torse en ciré, plus large aux épaules, avec un pli de ceinture et un petit sac de cirage sur le dos
    ell([0, 0.17, 0], [0.12, 0.2, 0.17], { color: SLICK, k: 0.05 }),
    ell([0, 0.3, 0], [0.11, 0.1, 0.2], { color: SLICK, k: 0.06 }),
    ell([0.0, 0.05, 0], [0.125, 0.04, 0.165], { color: SLICK_DEEP, k: 0.04 }),
    ell([0.1, 0.2, 0], [0.04, 0.09, 0.1], { color: SLICK_DEEP, k: 0.04 }),
    // deux épaules rondes et le haut des bras
    ...pair(ell([0.0, 0.31, 0.15], [0.07, 0.07, 0.07], { color: SLICK, k: 0.05 }), 'z'),
    // le col relevé, la nuque, la tête
    ell([0, 0.4, 0], [0.085, 0.045, 0.1], { color: SLICK_DEEP, k: 0.05 }),
    ell([-0.01, 0.46, 0], [0.065, 0.065, 0.065], { color: SKIN, k: 0.04 }),
    // le suroît : une calotte, un long bord de nuque qui retombe sur le col, un bord étroit devant
    ell([-0.02, 0.5, 0], [0.085, 0.06, 0.09], { color: HAT, k: 0.04 }),
    ell([0.04, 0.455, 0], [0.11, 0.022, 0.12], { color: HAT_DEEP, k: 0.04, rot: [0, 0, -0.35] }),
    ell([-0.12, 0.47, 0], [0.04, 0.045, 0.1], { color: HAT_DEEP, k: 0.04 }),
    // la jugulaire de cuir
    ell([-0.03, 0.43, 0], [0.012, 0.02, 0.08], { color: STRAP, k: 0.01 }),
  ],
  { h: 0.017, k: 0.04 },
)
