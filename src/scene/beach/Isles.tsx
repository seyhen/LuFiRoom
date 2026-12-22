import { WATER } from './isle'
import { noRay } from '../parts'
import { V, useBeachGeo, type PlainName } from './models'

// Les îles du large, six modèles Blender (scripts/blender/beach/isle_*.py, rayon 2) : la jungle et sa cascade, l'atoll et sa paillote sur pilotis,
// la pile de roche et son arche, l'île sèche, les jumelles au phare, la barre de sable au hamac. Leur face est tournée vers la caméra (+x, +z).
// Fondu proche (9,5 à 17,5) pour les premières, large (12 à 22) pour le grand large des grands écrans.

export interface Isle {
  name: PlainName
  /** Place (x, z), rayon le long de l'île, tour autour de y. */
  p: [number, number]
  r: number
  ry: number
  /** Profondeur rapportée à la longueur, pour l'anneau d'écume. */
  k: number
}

/** À gauche (-x), au fond et au fond à droite, à 11 à 16 du centre. */
export const ISLES: Isle[] = [
  { name: 'isle_jungle', p: [-13.6, -3.0], r: 2.6, ry: 0.35, k: 0.78 },
  { name: 'isle_stack', p: [-12.0, 5.0], r: 1.6, ry: 0.5, k: 0.76 },
  { name: 'isle_atoll', p: [-4.6, -14.2], r: 2.0, ry: 0.1, k: 0.86 },
  { name: 'isle_twin', p: [11.6, -10.2], r: 2.0, ry: 0.2, k: 0.66 },
  { name: 'isle_twin', p: [-9.6, -11.2], r: 2.1, ry: 0.9, k: 0.66 },
  { name: 'isle_bar', p: [4.8, -14.8], r: 1.9, ry: 0.4, k: 0.46 },
]
/** Plus loin, plus petites, pour les coins du haut des grands écrans. */
export const FAR_ISLES: Isle[] = [
  { name: 'isle_jungle', p: [-5.2, -20.5], r: 2.6, ry: -0.2, k: 0.78 },
  { name: 'isle_dry', p: [15.2, -6.2], r: 1.5, ry: 0.3, k: 0.76 },
  { name: 'isle_bar', p: [-17.6, -2.4], r: 2.2, ry: 0.6, k: 0.46 },
  { name: 'isle_dry', p: [-16.4, 3.2], r: 1.6, ry: 0.2, k: 0.76 },
]

function One({ name, p, r, ry, far }: Isle & { far: boolean }) {
  return <mesh geometry={useBeachGeo(name)} material={far ? V.isleFar : V.isle} position={[p[0], WATER, p[1]]} rotation-y={ry} scale={r / 2} raycast={noRay} />
}

/** Les îles du large (à poser dans le `<Static>` de la pièce : un tracé par fondu). `far` : le grand large. */
export function Isles({ far = false }: { far?: boolean }) {
  return <>{(far ? FAR_ISLES : ISLES).map((l, i) => <One key={i} {...l} far={far} />)}</>
}
