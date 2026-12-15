import type { RootState } from '@react-three/fiber'
import type { Material, Mesh, Texture } from 'three'

// Compteurs de rendu pour le test de fumée (scripts/smoke.mjs). Ce module n'est téléchargé que si l'adresse porte `?stats` :
// le build normal n'en contient que l'appel (voir `Ready` dans Stage.tsx), et `window.__lofi` reste réservé au dev.

/** Mémoire graphique des textures de la scène, en octets : une texture décompressée prend 4 octets par pixel (RGBA), un tiers de plus
 *  avec ses mipmaps. Une image WebP de 60 Ko devient 1,4 Mo sur le GPU en 512 px (café Blender, 2026-12-14 : 88 Mo, trop pour un téléphone). */
function textures(get: () => RootState) {
  const seen = new Set<Texture>()
  get().scene.traverse((o) => {
    const m = (o as Mesh).material as Material | Material[] | undefined
    if (!m) return
    for (const mat of Array.isArray(m) ? m : [m]) {
      for (const v of Object.values(mat)) if (v && (v as Texture).isTexture) seen.add(v as Texture)
    }
  })
  const out: { name: string; size: string; bytes: number }[] = []
  for (const t of seen) {
    const img = t.image as { width?: number; height?: number } | undefined
    if (!img?.width || !img.height) continue
    out.push({ name: t.name || t.uuid.slice(0, 8), size: `${img.width}x${img.height}`, bytes: img.width * img.height * 4 * (t.generateMipmaps ? 4 / 3 : 1) })
  }
  return out.sort((a, b) => b.bytes - a.bytes)
}

export function exposeStats(get: () => RootState) {
  ;(window as unknown as { __lofiStats?: () => Record<string, number> }).__lofiStats = () => {
    const { render, memory } = get().gl.info
    const tex = textures(get)
    return { triangles: render.triangles, calls: render.calls, lines: render.lines, points: render.points, geometries: memory.geometries, textures: memory.textures, textureMB: tex.reduce((s, t) => s + t.bytes, 0) / 1048576 }
  }
  // Les plus grosses textures de la pièce (pour savoir quoi réduire quand le test de fumée dépasse le plafond).
  ;(window as unknown as { __lofiTextures?: () => { name: string; size: string; mb: number }[] }).__lofiTextures = () =>
    textures(get).map((t) => ({ name: t.name, size: t.size, mb: Math.round((t.bytes / 1048576) * 100) / 100 }))
}
