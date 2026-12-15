import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, type Group, type PointLight, type Sprite } from 'three'
import { smooth } from '../../math'
import { M, skin } from '../materials'
import { preloadGlb, useGlb, useGlbSkin } from '../glb'
import { Part, SPH, cyl, noRay, type V3 } from '../parts'
import { mood, useSquash } from '../anim'
import { Static } from '../Static'
import { K } from './materials'
import { bulbGlowTex } from '../textures'

import { Steam } from '../objects/Steam'
import { Vessel, innerR } from '../igloo/Vessel'

preloadGlb('cafe', ['sidetable', 'lamp', 'lampshade', 'lampshade_brass'])
// à 15 cm et plus de l'accoudoir droit du fauteuil (et de son plaid) : le plateau ne rentre plus dedans
const AT: V3 = [-0.14, 0, -0.61]

/** Guéridon de noyer à côté du fauteuil (plateau à filet de laiton, balustre tourné, trois pieds galbés, deux livres : Blender) : une tasse de thé. */
function SideTable() {
  const t = useGlbSkin('cafe', 'sidetable')
  const tableSkin = useMemo(() => skin({ map: t.map, normalMap: t.normalMap, vertexColors: false, roughness: 0.5, clearcoat: 0.3, sheen: 0 }), [t])
  return (
    <>
      <Part geo={t.geo} m={tableSkin} />
      <Part geo={cyl(0.075, 0.07, 0.012, 20)} m={M.cream} p={[0.15, 0.668, 0.12]} castShadow={false} />
      <Vessel p={[0.15, 0.674, 0.12]} rt={0.045} rb={0.035} h={0.06} m={M.cream} inner={K.cupInner} t={0.007} />
      <Part geo={cyl(innerR(0.045, 0.035, 0.06, 0.045, 0.007), innerR(0.045, 0.035, 0.06, 0.045, 0.007), 0.005, 16)} m={K.tea} p={[0.15, 0.719, 0.12]} castShadow={false} />
      <Steam at={[0.15, 0.75, 0.12]} every={1.1} />
    </>
  )
}

/** Lampe de banquier, abat-jour de verre vert : bascule jour / nuit et fait une flaque de lumière chaude le soir. */
export function LibraryLamp() {
  const lamp = useGlb('cafe', 'lamp'), shade = useGlb('cafe', 'lampshade'), trim = useGlb('cafe', 'lampshade_brass')
  const g = useRef<Group>(null!), light = useRef<PointLight>(null!), glow = useRef<Sprite>(null!)
  useSquash('lamp', g)
  useFrame(() => {
    const e = smooth(mood.night)
    light.current.intensity = e * 1.6 * Math.PI // × π : voir materials.ts
    K.bankerGlass.emissiveIntensity = 0.05 + e * 0.8
    glow.current.material.opacity = e * 0.85
  })
  return (
    <group position={AT}>
      <SideTable />
      <group ref={g} userData={{ id: 'lamp' }} position={[0.02, 0.665, -0.08]} rotation-y={0.5}>
        <Static>
          {/* le pied, la colonne, le bras et la chaînette de laiton ; l'abat-jour de verre (sa lueur suit le jour et la nuit) et son lien */}
          <Part geo={lamp} m={K.brass} />
          <Part geo={shade} m={K.bankerGlass} />
          <Part geo={trim} m={K.brass} castShadow={false} />
          <mesh geometry={SPH} material={K.bulb} scale={[0.09, 0.025, 0.04]} position={[0, 0.375, 0.02]} />
        </Static>
        <pointLight ref={light} color={0xffc286} intensity={0} distance={6} decay={1.6} position={[0, 0.3, 0.1]} />
        <sprite ref={glow} scale={1.0} position={[0, 0.32, 0.06]} raycast={noRay}>
          <spriteMaterial map={bulbGlowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0} />
        </sprite>
      </group>
    </group>
  )
}
