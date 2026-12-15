import { TAU } from '../../math'
import { Part, cyl } from '../parts'
import { Static } from '../Static'
import { Float32BufferAttribute } from 'three'
import { preloadGlb } from '../glb'
import { useEffect, useMemo } from 'react'
import { skin } from '../materials'
import { useGlb } from '../glb'
import { WOOD, useBaked } from './decorMat'
import { K } from './materials'

// Grandes feuilles de figuier lyre : [hauteur, angle autour du tronc, inclinaison]. Serrées sur le tronc, plus petites en haut.
const LEAVES = Array.from({ length: 30 }, (_, i) => [0.72 + i * 0.043, i * 2.4, 0.45 + (i % 3) * 0.2] as const)
// Deux branches qui partent du tronc, chacune avec son bouquet de feuilles au bout : [hauteur du départ, angle, longueur, pente].
// (vers la pièce, jamais vers le mur du fond ni hors du plancher)
const BRANCHES = [[1.15, 0.3, 0.36, 0.75], [1.45, -0.9, 0.3, 0.7], [1.75, -0.3, 0.3, 0.7]] as const
preloadGlb('cafe', ['figtree', 'figleaf'])

/** Un grand figuier lyre au feuillage dense, deux branches, dans un cache-pot de laiton ouvert (on voit la terre), près de la fenêtre. */
export function FigTree() {
  const [BASE, soft] = useBaked('figtree', WOOD)
  // la feuille lyre (nervure, bord foncé) vient de Blender (figleaf.py) : deux teintes, une feuille sur deux
  const leafSrc = useGlb('cafe', 'figleaf')
  // des UV vides (la feuille n'a que des couleurs de sommets) : sans UV, <Static> ne la fusionne pas et chaque feuille coûtait un tracé
  const LEAF = useMemo(() => {
    const g = leafSrc.clone()
    g.setAttribute('uv', new Float32BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2))
    return g
  }, [leafSrc])
  useEffect(() => () => LEAF.dispose(), [LEAF])
  const [fa, fb] = useMemo(() => [0xffffff, 0xb9d6b4].map((c) => skin({ color: c, vertexColors: true, roughness: 0.35, clearcoat: 0.7, sheen: 0 })), [])
  return (
    <group position={[2.82, 0, -2.78]}>
      <Static>
      {/* le cache-pot de laiton (pieds, bagues, anses), la terre et ses cailloux, le tronc noueux, ses deux branches et le tuteur de bambou : Blender (scripts/blender/cafe/figtree.py) */}
      <Part geo={BASE} m={soft} />
      {LEAVES.map(([y, a, tilt], i) => {
        const small = i > 22
        return (
          <group key={i} position={[0, y, 0]} rotation={[0, a % TAU, 0]}>
            <Part geo={cyl(0.008, 0.01, 0.06, 5)} m={K.walnut} p={[0, 0.01, 0.025]} rotation-x={1.2} castShadow={false} />
            <Part geo={LEAF} m={i % 3 ? fa : fb} p={[0, 0.02, 0.05]} rotation={[-tilt * 0.8, 0, (i % 2 ? 1 : -1) * 0.15]} scale={[small ? 0.1 : 0.14, small ? 0.16 : 0.21, small ? 0.22 : 0.3]} castShadow={i % 2 === 0} />
          </group>
        )
      })}
      {BRANCHES.map(([y, a, len, up], b) => {
        const dx = Math.sin(a) * Math.sin(up) * len, dz = Math.cos(a) * Math.sin(up) * len, dy = Math.cos(up) * len
        return (
          <group key={b}>
            {Array.from({ length: 8 }, (_, i) => (
              <group key={i} position={[dx, y + dy - 0.06 + i * 0.03, dz]} rotation={[0, a + i * 1.1, 0]}>
                <Part geo={LEAF} m={i % 2 ? fa : fb} p={[0, 0.02, 0.04]} rotation={[-0.5 - (i % 3) * 0.2, 0, (i % 2 ? 1 : -1) * 0.2]} scale={[0.12, 0.18, 0.25]} castShadow={i % 3 === 0} />
              </group>
            ))}
          </group>
        )
      })}
      </Static>
    </group>
  )
}
