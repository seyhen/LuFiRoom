import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import type { Group } from 'three'
import { approach } from '../../../math'
import { isActive, useStore } from '../../../state/store'
import { reduceMotion, useSquash } from '../../anim'
import { Busker, buskerMats } from '../../objects/Busker'
import { Part, SPH, cyl, rbox, type V3 } from '../../parts'
import { LIVE, Static } from '../../Static'
import { S, useOutModel } from './Stalls'
import { F } from './Zakkyo'

// La yagura de la fête bon-odori, au bout de la rue : la petite tour de bois d'un quartier, ceinte de tissu rouge et blanc (kôhaku maku),
// un taiko sur son support, des lanternes accrochées sous le toit. Interactive (`yagura`) : touchée, le tambour joue au loin (le son
// `bonodori`), le tambourinaire (en happi indigo) se balance, le tambour respire et les lanternes se balancent à peine.

const MATS = buskerMats(F, { shirt: 0x27358c, pants: 0xf2e8d2, hair: 0x1c1c24 })
const DECK = 0.95

/** Le taiko : fût de bois cerclé de clous, deux peaux, sur un support de bois en X. Centré sur son axe z, `y` : le centre. */
function Taiko({ y }: { y: number }) {
  return (
    <group>
      <Part geo={cyl(0.31, 0.31, 0.44, 22)} m={S.woodPale} p={[0, y, 0]} rotation-x={Math.PI / 2} castShadow={false} />
      {/* le cerclage de bois (plus large que la peau) puis, en avant de lui, la peau : sinon le cerclage la cachait */}
      {[-0.245, 0.245].map((z) => <Part key={z} geo={cyl(0.345, 0.345, 0.03, 22)} m={S.wood} p={[0, y, z]} rotation-x={Math.PI / 2} castShadow={false} />)}
      {[-0.27, 0.27].map((z) => <Part key={z} geo={cyl(0.3, 0.3, 0.02, 22)} m={S.cream} p={[0, y, z]} rotation-x={Math.PI / 2} castShadow={false} />)}
      {/* le tomoe rouge au milieu de la peau de devant */}
      <Part geo={cyl(0.13, 0.13, 0.012, 14)} m={S.red} p={[0, y, 0.284]} rotation-x={Math.PI / 2} castShadow={false} />
      <Part geo={cyl(0.05, 0.05, 0.016, 10)} m={S.cream} p={[0, y, 0.292]} rotation-x={Math.PI / 2} castShadow={false} />
      {/* le support : deux pieds en X de chaque côté, une barre */}
      {[-0.22, 0.22].map((z) => (
        <group key={z}>
          <Part geo={rbox(0.05, 0.8, 0.05, 0.015)} m={S.wood} p={[0.36, y - 0.388, z]} rotation-z={0.26} castShadow={false} />
          <Part geo={rbox(0.05, 0.8, 0.05, 0.015)} m={S.wood} p={[-0.36, y - 0.388, z]} rotation-z={-0.26} castShadow={false} />
        </group>
      ))}
      <Part geo={rbox(0.9, 0.05, 0.05, 0.015)} m={S.wood} p={[0, y - 0.5, 0.22]} castShadow={false} />
      <Part geo={rbox(0.9, 0.05, 0.05, 0.015)} m={S.wood} p={[0, y - 0.5, -0.22]} castShadow={false} />
    </group>
  )
}

/** Une lanterne de papier rouge, une bande blanche, ses capuchons noirs et sa cordelette. `y` : le haut de la cordelette. */
function Chochin({ p }: { p: V3 }) {
  return (
    <group position={p}>
      <Part geo={cyl(0.008, 0.008, 0.14, 5)} m={S.iron} p={[0, -0.07, 0]} castShadow={false} />
      <Part geo={SPH} m={S.lantern} p={[0, -0.28, 0]} scale={[0.1, 0.13, 0.1]} castShadow={false} />
      <Part geo={cyl(0.1, 0.1, 0.03, 12)} m={S.cream} p={[0, -0.28, 0]} castShadow={false} />
      <Part geo={cyl(0.05, 0.05, 0.03, 10)} m={S.iron} p={[0, -0.145, 0]} castShadow={false} />
      <Part geo={cyl(0.05, 0.05, 0.03, 10)} m={S.iron} p={[0, -0.415, 0]} castShadow={false} />
    </group>
  )
}

const EAVE: V3[] = [[1.0, 0, 1.0], [0, 0, 1.03], [-1.0, 0, 1.0], [1.03, 0, 0], [1.0, 0, -1.0]]

/** `at` : le pied de la tour sur la chaussée (x, y, z). `ry` : l'orientation (le devant vers la caméra pour π/4). */
export function Yagura({ at, ry }: { at: V3; ry: number }) {
  const root = useRef<Group>(null!), lamps = useRef<Group>(null!), drum = useRef<Group>(null!)
  const s = useRef({ amp: 0, sway: 0, beat: 0 })
  useSquash('yagura', root)
  const [geo, m] = useOutModel('yagura')
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), S2 = s.current
    S2.amp = approach(S2.amp, isActive(useStore.getState(), 'yagura') && !reduceMotion ? 1 : 0, dt * 1.2)
    S2.sway += dt * 1.3
    S2.beat += dt * 5.2
    lamps.current.rotation.z = Math.sin(S2.sway) * 0.05 * S2.amp
    lamps.current.rotation.x = Math.sin(S2.sway * 0.7 + 1) * 0.04 * S2.amp
    // le tambour respire : un petit gonflement à chaque temps, qui retombe
    const pulse = Math.max(0, Math.sin(S2.beat)) ** 3
    drum.current.scale.setScalar(1 + 0.035 * pulse * S2.amp)
  })
  return (
    <group ref={root} position={at} rotation-y={ry} userData={{ id: 'yagura' }}>
      {/* la dalle, le socle et son bandeau, le plancher, les poteaux, les garde-corps, l'escalier, le toit et la bannière : modèle Blender `yagura` */}
      <Part geo={geo} m={m} castShadow={false} />
      {/* les lanternes sous le toit : elles se balancent à peine quand le tambour joue */}
      <group position={[0, 0, 0]} ref={lamps} userData={LIVE}>
        {/* <Static> imbriqué : les lanternes ne bougent pas entre elles, seul leur groupe se balance */}
        <Static>
          {EAVE.map((p, i) => <Chochin key={i} p={[p[0], DECK + 1.52, p[2]]} />)}
        </Static>
      </group>
      <group ref={drum} position={[0, DECK + 0.78, 0.52]} userData={LIVE}>
        <Static>
          <Taiko y={0} />
        </Static>
      </group>
      {/* le tambourinaire debout à côté du tambour, de profil vers lui, les baguettes sur la peau */}
      <Busker
        id="yagura"
        at={[-0.45, DECK, 1.02]}
        ry={1.25}
        mats={MATS}
        scale={0.65}
        hands={[[0.12, 1.25, 0.4], [-0.08, 1.13, 0.45]]}
        head={<Part geo={rbox(0.5, 0.05, 0.1, 0.02)} m={S.cream} p={[0, 1.7, 0.06]} castShadow={false} />}
      >
        {[[0.12, 1.25, 0.4], [-0.08, 1.13, 0.45]].map(([x, y, z]) => <Part key={y} geo={rbox(0.02, 0.02, 0.26, 0.008)} m={S.woodPale} p={[x, y, z + 0.1]} castShadow={false} />)}
      </Busker>
    </group>
  )
}
