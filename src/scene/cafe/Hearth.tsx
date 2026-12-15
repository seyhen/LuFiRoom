import { useMemo, useRef } from 'react'
import { Float32BufferAttribute, Path, Shape, ShapeGeometry, type Group, type Texture } from 'three'
import { skin } from '../materials'
import { preloadGlb, useGlb, useGlbSkin } from '../glb'
import { Part, SPH, cyl } from '../parts'
import { useSquash } from '../anim'
import { Flames } from '../objects/Flames'
import { Static } from '../Static'
import { K } from './materials'
import { Candle } from '../objects/Candle'

// La cheminée est au milieu du mur de gauche (x = -3, face à +x), entre les deux bibliothèques.
// Le groupe est posé à x = -2.7 : dans ses coordonnées, +x va vers la salle et z suit le mur.
const X = -2.7
// Le papier peint du conduit, percé de l'ouverture du foyer (rectangle et arche : mêmes cotes que la niche de hearth.py). Les UV sont ceux du plan entier.
const paperGeo = (() => {
  const W = 1.84, H = 4.1, Y0 = 2.13, R = 0.26
  const s = new Shape()
  s.moveTo(-W / 2, -H / 2); s.lineTo(W / 2, -H / 2); s.lineTo(W / 2, H / 2); s.lineTo(-W / 2, H / 2); s.closePath()
  const h = new Path(), y0 = 0.1 - Y0, yc = 0.66 - Y0
  h.moveTo(-R, y0); h.lineTo(R, y0); h.lineTo(R, yc); h.absarc(0, yc, R, 0, Math.PI, false); h.lineTo(-R, y0)
  s.holes.push(h)
  const g = new ShapeGeometry(s, 24), p = g.attributes.position, uv = new Float32Array(p.count * 2)
  for (let i = 0; i < p.count; i++) { uv[i * 2] = p.getX(i) / W + 0.5; uv[i * 2 + 1] = p.getY(i) / H + 0.5 }
  g.setAttribute('uv', new Float32BufferAttribute(uv, 2))
  return g
})()
const COALS = [[-0.16, 0.37], [-0.08, 0.4], [0, 0.38], [0.08, 0.41], [0.16, 0.37], [-0.12, 0.44], [0.04, 0.45], [0.12, 0.44], [-0.03, 0.48]]

/** Petit bouquet de chardons dans un pot bleu : l'emblème de l'Écosse, sur le manteau. */
function Thistles({ z }: { z: number }) {
  return (
    <group position={[0.12, 1.48, z]}>
      <Part geo={cyl(0.045, 0.035, 0.12, 14)} m={K.navy} p={[0, 0.06, 0]} castShadow={false} />
      {[[-0.03, 0.26, 0.2], [0.02, 0.3, -0.1], [0.035, 0.22, 0.45]].map(([dz, h, tilt], i) => (
        <group key={i} position={[0, 0.1, dz]} rotation-x={tilt}>
          <Part geo={cyl(0.005, 0.005, h, 6)} m={K.leafDark} p={[0, h / 2, 0]} castShadow={false} />
          <Part geo={SPH} m={K.leaf} scale={[0.024, 0.02, 0.024]} p={[0, h, 0]} castShadow={false} />
          <Part geo={SPH} m={K.thistle} scale={[0.02, 0.03, 0.02]} p={[0, h + 0.03, 0]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}


preloadGlb('cafe', ['hearth_body', 'hearth_brass', 'chimney', 'chimney_brass'])
const baked = (t: { map: Texture | null; normalMap: Texture | null }, o: object) => skin({ map: t.map, normalMap: t.normalMap, vertexColors: false, ...o })

/**
 * Cheminée victorienne : conduit de grès, manteau peint crème, joues de carreaux, foyer de fonte à arche de laiton,
 * grille et charbons qui rougeoient, garde-feu de laiton. Au-dessus, un tableau du Château et deux chandeliers.
 */
export function Hearth() {
  const g = useRef<Group>(null!)
  const body = useGlbSkin('cafe', 'hearth_body'), chimney = useGlbSkin('cafe', 'chimney')
  const brass = useGlb('cafe', 'hearth_brass'), chimneyBrass = useGlb('cafe', 'chimney_brass')
  const hearthSkin = useMemo(() => baked(body, { roughness: 0.35, clearcoat: 0.6, sheen: 0 }), [body])
  const stoneSkin = useMemo(() => baked(chimney, { roughness: 0.78, clearcoat: 0.08, sheen: 0 }), [chimney])
  useSquash('fireplace', g)
  return (
    <>
      {/* le conduit, fixe (il ne rebondit pas avec le reste) : grès à chaînages, moulures de chêne, cadre et appliques de laiton, venus de Blender */}
      <group position={[X, 0, 0]}>
        <Part geo={chimney.geo} m={stoneSkin} />
        <Part geo={chimneyBrass} m={K.brass} />
      </group>
      <mesh material={K.paper} geometry={paperGeo} position={[-2.695, 2.13, 0]} rotation-y={Math.PI / 2} receiveShadow />
      {/* le tableau (la toile, dans son cadre doré) */}
      <mesh material={K.painting} position={[-2.645, 2.38, 0]} rotation-y={Math.PI / 2} receiveShadow>
        <planeGeometry args={[1.04, 0.72]} />
      </mesh>
      {/* les globes allumés des deux appliques */}
      {[-0.78, 0.78].map((z) => (
        <mesh key={z} geometry={SPH} material={K.bulb} scale={[0.07, 0.08, 0.07]} position={[-2.58, 2.64, z]} />
      ))}
      <group ref={g} userData={{ id: 'fireplace' }} position={[X, 0, 0]}>
        <Static>
          {/* âtre d'ardoise, jambages et manteau peints, foyer de fonte, livres du manteau : un seul modèle de Blender */}
          {/* corps et manteau mural ont la même demi-largeur (1,06) : le corps dépasse de 0,03 de chaque côté, sinon leurs flancs clignotent */}
          <Part geo={body.geo} m={hearthSkin} scale={[1, 1, 1.03]} />
          <Part geo={brass} m={K.brass} />
          {/* joues de carreaux victoriens */}
          {[-0.53, 0.53].map((z) => (
            <mesh key={z} material={K.tiles} position={[0.035, 0.66, z]} rotation-y={Math.PI / 2} receiveShadow>
              <planeGeometry args={[0.2, 1.0]} />
            </mesh>
          ))}
          {/* l'arche de laiton au bord du foyer creusé (la niche, sa doublure noircie et sa voûte sont dans le modèle) */}
          <Part m={K.brass} p={[0.055, 0.66, 0]} rotation-y={Math.PI / 2}>
            <torusGeometry args={[0.265, 0.022, 8, 24, Math.PI]} />
          </Part>
          {/* les charbons */}
          <group position={[-0.16, 0, 0]}>
          {COALS.map(([z, y], i) => (
            <mesh key={i} geometry={SPH} material={K.coal} scale={[0.05, 0.04, 0.05]} position={[0.08, y, z]} />
          ))}
          <group rotation-y={Math.PI / 2} position={[0.07, 0.4, 0]}>
            <Flames
              id="fireplace"
              size={0.55}
              light={{ at: [0, 0.4, 0.55], intensity: 1.3, distance: 7 }}
              glow={{ at: [0, 0.22, 0.25], scale: 1.9 }}
              embers={{ spread: 0.14, at: [0, 0.08, 0.06] }}
              onFrame={(k, t) => (K.coal.emissiveIntensity = 0.12 + k * (1.3 + Math.sin(t * 2.7) * 0.25))}
            />
          </group>
          </group>
          {/* sur le manteau : chandeliers, chardons, une pile de livres */}
          <Candle position={[0.12, 1.61, -0.7]} holder="brass" height={0.14} />
          <Candle position={[0.12, 1.61, 0.7]} holder="brass" height={0.1} />
          <Thistles z={0.34} />
        </Static>
      </group>
    </>
  )
}
