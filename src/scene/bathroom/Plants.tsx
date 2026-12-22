import { Part, type V3 } from '../parts'
import { CERAMIC, useBaked } from './baked'

/** Un oiseau de paradis (strelitzia) en grand pot blanc, ses tiges, ses grandes feuilles en palette et deux fleurs : un modèle Blender (strelitzia_pot.py). */
export function Strelitzia({ position, s = 1 }: { position: V3; s?: number }) {
  const [geo, m] = useBaked('strelitzia_pot', CERAMIC, 1.05)
  return (
    <group position={position} scale={s}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Un monstera sur un petit guéridon de bois, une touffe de grandes feuilles fendues sur des tiges arquées : un modèle Blender (monstera_stand.py). */
export function MonsteraStand({ position, s = 1 }: { position: V3; s?: number }) {
  const [geo, m] = useBaked('monstera_stand', CERAMIC, 1.05)
  return (
    <group position={position} scale={s}>
      <Part geo={geo} m={m} />
    </group>
  )
}

/** Une fougère de Boston dans un panier suspendu à une potence de laiton scellée dans le mur du fond (chaînettes, panier, frondes, pothos) : un modèle Blender (fern.py). */
export function HangingFern({ position }: { position: V3 }) {
  const [geo, m] = useBaked('fern', CERAMIC, 1.05)
  return (
    <group position={position}>
      <Part geo={geo} m={m} />
    </group>
  )
}
