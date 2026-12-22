import { useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Sprite } from 'three'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Static } from '../../Static'
import { noRay } from '../../parts'
import { glowTex } from '../../textures'
import { SkyFadeClock } from '../../outdoor'
import { cabin } from '../../../rooms/cabin'
import { O } from './materials'
import { snowY } from './ground'
import { Snowfield } from './Snowfield'
import { Woodshed } from './Woodshed'
import { Owl } from './Owl'
import { Forest } from './Forest'
import { Fence, LampPost, Thing } from './Yard'
import { Clearing } from './Clearing'
import { Peaks } from './Peaks'
import { Birches } from './Birches'
import { Chalet, ChaletLife } from './Chalet'
import { XmasFir } from './XmasFir'
import { Aurora } from './Aurora'

/** La lanterne du sentier s'allume le soir (un peu par temps sombre) ; son halo et sa flaque de lumière sur la neige. */
function LanternLight({ x, z }: { x: number; z: number }) {
  const halo = useRef<Sprite>(null!)
  const g = snowY(x, z)
  useFrame(() => {
    const k = Math.min(1, smooth(mood.night) + mood.rain * 0.25 + mood.snow * 0.2)
    O.lanternGlass.emissiveIntensity = 0.15 + k * 1.6
    halo.current.material.opacity = k * 0.85
    O.glow.opacity = k * 0.55
  })
  return (
    <group position={[x + 0.4, g, z]}>
      <sprite ref={halo} position={[0, 1.63, 0.05]} scale={1.1} raycast={noRay} renderOrder={4}>
        <spriteMaterial map={glowTex} color={0xffc277} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
      </sprite>
      <mesh position={[0, 0.03, 0]} rotation-x={-Math.PI / 2} material={O.glow} raycast={noRay} renderOrder={3}>
        <planeGeometry args={[2.4, 2.4]} />
      </mesh>
    </group>
  )
}

/**
 * Le dehors de la cabane : une clairière enneigée au milieu des sapins. Les congères montent contre les rondins, un sentier tassé
 * mène à l'abri à bois, la mare est gelée, un bonhomme de neige en bonnet attend près de sa luge et la lanterne du sentier
 * s'allume le soir. Tout se fond dans le ciel d'hiver sur les bords. La neige qui tombe est celle de la cabane (Snowfall).
 */
export function Surroundings() {
  return (
    <>
      <SkyFadeClock room={cabin} />
      <Snowfield />
      <Aurora />
      <Peaks />
      <Static>
        <Forest />
        <Woodshed />
        <Thing name="snowman" x={-2.5} z={5.5} ry={Math.PI / 4 - 0.15} />
        <Thing name="sled" x={-0.9} z={6.2} ry={0.55} dy={-0.01} />
        <Fence posts={[[-7.4, 1.4], [-6.7, 3.3], [-5.8, 5.0], [-4.7, 6.6], [-3.3, 7.9]]} />
        <LampPost x={5.45} z={1.7} />
        {/* devant, au milieu de la clairière : le banc tourné vers nous, la pelle plantée près du sentier */}
        <Thing name="bench" x={2.3} z={5.4} ry={Math.PI / 4} dy={-0.02} />
        <Thing name="shovel" x={3.95} z={2.9} ry={Math.PI / 4} />
        <Clearing />
        <Birches />
        <Chalet />
      </Static>
      <LanternLight x={5.45} z={1.7} />
      <XmasFir />
      <ChaletLife />
      {/* le hibou sur son chicot, au bord du sentier : interactif (son `owl`), donc hors du <Static> */}
      <Owl at={[7.4, 2.6]} />
    </>
  )
}
