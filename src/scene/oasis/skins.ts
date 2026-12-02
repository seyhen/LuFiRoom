import { skin } from '../materials'

/** Les peaux molles de l'oasis (sommets colorés : `blob.ts`) : `fabric` pour les laines, les toiles et les sacs, `leather` pour le cuir. */
export const K = {
  fabric: skin({ roughness: 0.95, clearcoat: 0.02, sheen: 0.5, sheenRoughness: 0.55 }),
  leather: skin({ roughness: 0.55, clearcoat: 0.3, sheen: 0.1 }),
}
