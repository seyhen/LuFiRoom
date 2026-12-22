import { BlackCat } from './BlackCat'

/** Le chat noir qui dort sur le repose-pieds, devant le fauteuil (le repose-pieds, dessus à 0,333, est dans le modèle `nook`). */
export function FloorNook() {
  return <BlackCat position={[-0.5, 0.332, 2.5]} rotation={-0.5} />
}
