import { useEffect, useMemo } from 'react'
import { Float32BufferAttribute, NoColorSpace, type BufferGeometry, type MeshPhysicalMaterialParameters } from 'three'
import { useGlb, useGlbSkin, useNightGlow } from '../glb'
import { skin } from '../materials'

/**
 * Un modèle de la chambre fait dans Blender (scripts/blender/bedroom/*.py → public/models/bedroom/*.glb, voir docs/BLENDER.md) :
 * sa géométrie et son matériau gummy à textures cuites. `glow` : la peluche luit très doucement de sa propre couleur (comme
 * B.plush), même le jour. La nuit, tous luisent un peu plus : la lampe n'éclaire que les faces tournées vers elle, la caméra voit les autres. Sans texture cuite (modèle de travail
 * en couleurs de sommets), le matériau lit les couleurs de sommets.
 */
export function useBaked(name: string, o: MeshPhysicalMaterialParameters = {}, glow = false) {
  const { geo, map, normalMap } = useGlbSkin('bedroom', name)
  const m = useMemo(
    () => {
      // le moteur n'a pas de gestion des couleurs et le cuit est en hex bruts, comme les couleurs de sommets : sans cela le GPU décode
      // l'image comme du sRGB (glTF) et tout sort plus sombre et plus saturé
      if (map && map.colorSpace !== NoColorSpace) {
        map.colorSpace = NoColorSpace
        map.needsUpdate = true
      }
      return skin({ map, normalMap, vertexColors: !map, ...(map ? { emissive: 0xffffff, emissiveMap: map } : {}), ...o })
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [map, normalMap, glow],
  )
  useNightGlow(m, glow ? 0.12 : 0.02, glow ? 0.12 : 0.17)
  useEffect(() => () => m.dispose(), [m])
  return { geo, m }
}

/** Réglages de matière : du bois verni, de la peluche, une feuille cirée. */
export const WOOD = { roughness: 0.5, clearcoat: 0.4, sheen: 0 } as const
export const SOFT = { roughness: 0.82, clearcoat: 0.08 } as const
export const LEAFY = { roughness: 0.5, clearcoat: 0.4, sheen: 0 } as const

const verts = new Map<BufferGeometry, BufferGeometry>()
/**
 * La géométrie d'un modèle en couleurs de sommets (`finish_v` de scripts/blender/bedroom/_lib.py), à poser avec `B.plush` (tissu, feuille,
 * céramique mate), `B.vinyl` (laque) ou `K.toy` (dehors). Une copie qui porte des UV vides et une couleur à trois flottants : `<Static>`
 * ne fusionne que des maillages aux attributs identiques, et tous ces objets tiennent ainsi en un seul tracé par matériau.
 */
export function useVerts(name: string) {
  const src = useGlb('bedroom', name)
  let g = verts.get(src)
  if (!g) {
    g = src.clone()
    const n = g.attributes.position.count, c = g.attributes.color
    if (!g.attributes.uv) g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(n * 2), 2))
    if (c && c.itemSize !== 3) {
      const rgb = new Float32Array(n * 3)
      for (let i = 0; i < n; i++) { rgb[i * 3] = c.getX(i); rgb[i * 3 + 1] = c.getY(i); rgb[i * 3 + 2] = c.getZ(i) }
      g.setAttribute('color', new Float32BufferAttribute(rgb, 3))
    }
    verts.set(src, g)
  }
  return g
}
