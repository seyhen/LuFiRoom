import { Part } from '../parts'
import { D } from './materials'
import { BRASSY, WOODY, useBaked } from './baked'

// Le décor posé et pendu (seconde passe Blender, 2026-12-16) : la natte de jonc du devant et ce qu'on y pose, les murs de gauche et du fond avec
// tout ce qui y tient. Chaque zone est un modèle cuit (un tracé), dans le `<Static>` de la scène.

/** La natte de jonc du devant à gauche et ce qu'on pose dessus (modèle Blender `matcorner` : le narguilé, la darbouka, la tawla) ; le damier peint de la tawla reste un plan. */
function MatCorner() {
  const [geo, mat] = useBaked('matcorner', BRASSY, 1.08)
  return (
    <group position={[-1.75, 0.0125, 2.55]}>
      <mesh material={D.reedMat} rotation-x={-Math.PI / 2} receiveShadow raycast={() => {}}>
        <planeGeometry args={[2.1, 1.0]} />
      </mesh>
      <Part geo={geo} m={mat} />
      {/* le damier de la tawla, entre ses bords relevés (au-dessus du fond de 0,004) */}
      <mesh material={D.tawla} position={[0.75, 0.034, 0]} rotation={[-Math.PI / 2, 0, 0.12]} raycast={() => {}}>
        <planeGeometry args={[0.452, 0.272]} />
      </mesh>
    </group>
  )
}

/** Le mur de gauche (modèle `leftwall`, repère de la pièce : moucharabieh, poutres, étagère de poteries, plateau de laiton, piments, herbes, ail, tringle du kilim) et le mur du fond (modèle `backwall` : cadre de l'arche, poutres, mors du dromadaire). */
function Walls() {
  const [lg, lm] = useBaked('leftwall', WOODY, 1.1)
  const [bg, bm] = useBaked('backwall', WOODY, 1.08)
  return (
    <>
      <Part geo={lg} m={lm} />
      <Part geo={bg} m={bm} />
    </>
  )
}

export function OasisExtras() {
  return (
    <>
      <Walls />
      <MatCorner />
    </>
  )
}
