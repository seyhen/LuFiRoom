import { useRef } from 'react'
import type { BufferGeometry, Group, Material } from 'three'
import { useSquash } from '../anim'
import { usePainted } from '../paint'
import { Part, noRay, rbox } from '../parts'
import { useBaked } from './baked'
import { Static } from '../Static'
import { A } from './materials'
import { EXIT_DOOR, IN, PORTS } from './layout'
import { paintView } from './view'

const PW = PORTS[0].w, PH = PORTS[0].y1 - PORTS[0].y0, PY = (PORTS[0].y0 + PORTS[0].y1) / 2

/** Un hublot : le cadre, la vitre intérieure, le store à moitié baissé (ou non), la vue peinte derrière. `drop` : la part du hublot que le store cache. */
function Port({ x, drop, tex, group, id, frame }: { x: number; drop: number; tex: ReturnType<typeof usePainted>; group?: React.RefObject<Group>; id?: boolean; frame: readonly [BufferGeometry, Material] }) {
  const shadeH = PH * drop
  return (
    <group ref={group} userData={id ? { id: 'porthole' } : undefined} position={[x, PY, IN]}>
      <Static>
        {/* le cadre : un modèle Blender (port.py), un gros boudin d'ivoire et sa lèvre */}
        <Part geo={frame[0]} m={frame[1]} castShadow={false} />
        {/* le store : une plaque qui coulisse depuis le haut, sa poignée creuse en bas */}
        {drop > 0 && (
          <>
            <Part geo={rbox(PW - 0.03, shadeH, 0.022, 0.01)} m={A.shade} p={[0, PH / 2 - shadeH / 2, -0.078]} castShadow={false} />
            <Part geo={rbox(0.14, 0.028, 0.03, 0.01)} m={A.binDark} p={[0, PH / 2 - shadeH - 0.002, -0.062]} castShadow={false} />
          </>
        )}
      </Static>
      {/* la vitre : on la devine à peine, elle a juste un reflet */}
      <mesh material={A.glass} position={[0, 0, -0.1]} raycast={noRay}>
        <planeGeometry args={[PW, PH]} />
      </mesh>
      {/* la vue : un grand plan derrière le mur (ce qu'on voit au travers glisse vers le haut et la droite, d'où le décalage) */}
      <mesh position={[-0.28, -0.3, -0.5]} raycast={noRay}>
        <planeGeometry args={[PW + 1.1, PH + 0.9]} />
        <meshBasicMaterial map={tex} />
      </mesh>
    </group>
  )
}

/**
 * Les hublots du flanc : celui de la rangée 1 (au-dessus du siège vide, store à moitié baissé) est l'objet « hublot » ; celui de la rangée 2
 * est ouvert sur l'aurore. Le petit hublot de la porte de secours montre la même vue. Les vues suivent le jour, la nuit et la météo.
 */
export function Hublots() {
  const g = useRef<Group>(null!)
  useSquash('porthole', g)
  const t0 = usePainted(150, 215, (x, n, r, w) => paintView(x, 150, 215, n, r, w, 0, 11))
  const t1 = usePainted(150, 215, (x, n, r, w) => paintView(x, 150, 215, n, r, w, 1, 23))
  const ew = EXIT_DOOR.win
  const frame = useBaked('port', { roughness: 0.5, clearcoat: 0.4 })
  return (
    <>
      <Port x={PORTS[0].x} drop={0.42} tex={t0} group={g} id frame={frame} />
      <Port x={PORTS[1].x} drop={0} tex={t1} frame={frame} />
      {/* le hublot de la porte : un petit anneau et la même vue */}
      <group position={[ew.x, (ew.y0 + ew.y1) / 2, IN]}>
        <mesh position={[-0.2, -0.2, -0.5]} raycast={noRay}>
          <planeGeometry args={[ew.w + 0.9, ew.y1 - ew.y0 + 0.8]} />
          <meshBasicMaterial map={t1} />
        </mesh>
      </group>
    </>
  )
}

