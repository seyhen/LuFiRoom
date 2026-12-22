import { useRef } from 'react'
import type { Group } from 'three'
import { Part, type V3 } from '../parts'
import { reduceMotion } from '../anim'
import { useBeat } from '../objects/useBeat'
import { useBaked } from './models'

const HALF = 0.23 // demi-longueur du soufflet au repos
const SC = 1.25 // l'échelle de l'instrument : assez grand pour se lire depuis la pièce
const APO = 0.2 * Math.sin(Math.PI / 3) // apothème d'un plateau (le rayon du hexagone est 0,2)
const PLAY = { roughness: 0.5, clearcoat: 0.5 } as const

/**
 * Un concertina de marin posé sur le coffre, dans le sens de la crête du couvercle (scripts/blender/lighthouse/concertina.py) : deux
 * plateaux hexagonaux d'ébène marine à coins de laiton, quinze boutons de laiton et de nacre, une courroie de main ; un soufflet en
 * accordéon rouge et crème, un pan rapiécé de toile moutarde, ses garde-coins et la sangle qui le tient. Joué, il s'ouvre et se referme ;
 * il pulse à chaque kick et lâche des notes. La feuille de chants et l'harmonica, par terre devant le coffre, sont dans le modèle `floor`.
 * C'est l'objet « radio ».
 */
export function Concertina({ position }: { position: V3 }) {
  const bellows = useRef<Group>(null!), right = useRef<Group>(null!), left = useRef<Group>(null!)
  const end = useBaked('concertina_end', PLAY), body = useBaked('concertina_bellows', { roughness: 0.6, clearcoat: 0.25 })
  const { g, notes } = useBeat(position, 0.8, (on, t, pulse) => {
    const s = 1 + (on && !reduceMotion ? Math.sin(t * 1.7) * 0.2 + pulse * 0.1 : 0)
    bellows.current.scale.x = s
    right.current.position.x = HALF * s
    left.current.position.x = -HALF * s
  })
  return (
    <>
      <group ref={g} userData={{ id: 'radio' }} position={position} rotation-y={-1.5}>
        <group position={[0, APO * SC + 0.012, 0]} scale={SC}>
          <group ref={bellows}>
            <Part geo={body.geo} m={body.m} castShadow={false} />
          </group>
          {/* les deux plateaux : le même modèle, celui de gauche tourné d'un demi-tour */}
          <group ref={right} position={[HALF, 0, 0]}>
            <Part geo={end.geo} m={end.m} />
          </group>
          <group ref={left} position={[-HALF, 0, 0]} rotation-y={Math.PI}>
            <Part geo={end.geo} m={end.m} />
          </group>
        </group>
      </group>
      <group ref={notes.group} />
    </>
  )
}
