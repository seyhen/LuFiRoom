import { skin } from '../materials'

/**
 * Les peaux molles de la cabine (sommets colorés : voir `blob.ts`). `fabric` : étoffe, coton, polaire (mat, velours au bord) ;
 * `shell` : coque rigide vernie (valise, coussin de siège en simili) ; `vinyl` : toile enduite, cuir souple (sac, baskets).
 */
export const S = {
  fabric: skin({ roughness: 0.92, clearcoat: 0, sheen: 0.45, sheenRoughness: 0.6 }),
  vinyl: skin({ roughness: 0.55, clearcoat: 0.35, sheen: 0.15 }),
  shell: skin({ roughness: 0.3, clearcoat: 0.85, sheen: 0 }),
}
