import { useLayoutEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, Vector3, type Group, type Mesh } from 'three'
import { isActive, useStore } from '../../state/store'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { LIVE } from '../Static'
import { reduceMotion, useParticles } from '../anim'
import { glowTex, mistTex } from '../textures'
import { rand } from '../../math'
import { I } from './materials'
import { puff } from './puff'
import { BEANIE, FABRIC, Pack } from './Soft'
import { BENCH, along, polar } from './IglooShell'
import { useBaked, SOFTY, WOODY, GLOSSY } from './models'

/** L'angle qui fait regarder un objet vers le centre de l'igloo depuis la direction `a` (degrés). */
export const facing = (a: number) => Math.atan2(-Math.cos((a * Math.PI) / 180), -Math.sin((a * Math.PI) / 180))

// Le sac de couchage momie, le long de la banquette : des pieds (x = -0,6) aux épaules (x = 0,5), la capuche au bout. Son rayon
// s'élargit des pieds aux épaules, et chaque boudin du matelassage (neuf) gonfle entre deux coutures.
const BAG = { x0: -0.6, x1: 0.5, y: 0.05, up: 0.6, down: 0.3 }
const bagR = (u: number) => (0.13 + 0.07 * Math.min(1, u / 0.75) ** 0.8 - 0.012 * Math.max(0, (u - 0.85) / 0.15)) * (1 + 0.06 * Math.sin(Math.PI * 9 * u) ** 2)
const bagPts = (x0: number, x1: number) => [0, 0.25, 0.5, 0.75, 1].map((t) => new Vector3(x0 + (x1 - x0) * t, BAG.y, 0))
// la hauteur du dessus du sac à l'abscisse x (pour y poser le livre, la frontale, la couverture)
const bagTop = (x: number, z = 0) => {
  const r = bagR((x - BAG.x0) / (BAG.x1 - BAG.x0))
  return BAG.y + BAG.up * r * Math.sqrt(Math.max(0, 1 - (z / r) ** 2))
}

/**
 * Le couchage sur la banquette de neige, en couches comme au bivouac : une peau de mouton découpée, le tapis de mousse à côtes,
 * le sac de couchage momie (rouille, ses boudins gonflés, sa fermeture éclair sur le flanc, sa capuche doublée de flanelle à
 * carreaux et son cordon à deux arrêts, l'oreiller de laine dedans), la couverture de laine rayée jetée sur les pieds, et posés
 * dessus le livre ouvert retourné et la frontale.
 */
export function Bedding() {
  const h = BENCH.h
  const [sheep, sheepM] = useBaked('sheepskin', SOFTY)
  const geo = useMemo(() => {
    const bag = puff(bagPts(BAG.x0, BAG.x1), bagR, { n: 72, radial: 22, up: BAG.up, down: BAG.down })
    // la couverture : une demi-coque un peu plus large que le sac, qui retombe des deux côtés jusqu'au tapis
    const u1 = 0.4, drape = puff(bagPts(BAG.x0 - 0.04, BAG.x0 + (BAG.x1 - BAG.x0) * u1), (u) => bagR(u * u1) * 1.0 + 0.03, {
      n: 24, radial: 20, up: BAG.up, down: 1, phi0: -0.35, phi1: Math.PI + 0.35,
    })
    return { bag, drape }
  }, [])
  return (
    <>
      {/* la peau de mouton, découpée (la même forme que la peau de renne du sol), à plat sur la banquette */}
      <group position={polar(224, 2.43, h)} rotation-y={along(224)}>
        <mesh geometry={sheep} material={sheepM} position={[0, -0.003, 0]} receiveShadow />
      </group>
      <group position={polar(232, 2.45, h + 0.032)} rotation-y={along(232)}>
        {/* le tapis de mousse, ses côtes en travers */}
        <Part geo={rbox(1.42, 0.03, 0.6, 0.012)} m={I.pad} p={[0, 0.015, 0]} />
        {Array.from({ length: 11 }, (_, k) => (
          <Part key={k} geo={rbox(0.06, 0.016, 0.58, 0.007)} m={I.pad} p={[-0.62 + k * 0.124, 0.032, 0]} castShadow={false} />
        ))}
        <group position={[0, 0.03, 0]}>
          {/* le sac, son pied arrondi */}
          <mesh geometry={geo.bag} material={I.bag} castShadow receiveShadow />
          <Part geo={SPH} m={I.rust} scale={[0.07, 0.075, 0.13]} p={[BAG.x0, 0.058, 0]} />
          {/* la capuche : un dôme rond au bout, son ouverture doublée de flanelle, l'oreiller de laine qui dépasse, le cordon */}
          <Part geo={SPH} m={I.rust} scale={[0.17, 0.15, 0.21]} p={[0.55, 0.1, 0]} />
          <Part geo={SPH} m={I.plaid} scale={[0.1, 0.045, 0.14]} p={[0.55, 0.215, 0]} rotation-z={0.3} castShadow={false} />
          <Part geo={SPH} m={I.wool} scale={[0.075, 0.04, 0.1]} p={[0.57, 0.24, 0]} rotation-z={0.3} castShadow={false} />
          {[-1, 1].map((z) => (
            <Part key={z} geo={cyl(0.014, 0.014, 0.035, 10)} m={I.rubber} p={[0.44, 0.165, z * 0.12]} castShadow={false} />
          ))}
          {/* la tirette de la fermeture éclair, au bout de la glissière, côté caméra */}
          <Part geo={rbox(0.045, 0.02, 0.008, 0.005)} m={I.darkSteel} p={[0.38, BAG.y + 0.04, 0.195]} rotation-x={-0.6} castShadow={false} />
          {/* la couverture de laine rouge jetée sur les pieds */}
          <mesh geometry={geo.drape} material={I.drape} castShadow receiveShadow />
          {/* le livre ouvert, retourné sur le sac, et la frontale posée à plat, sa lentille vers nous */}
          <group position={[0.04, bagTop(0.04) + 0.012, 0.0]} rotation-y={0.4}>
            {[-1, 1].map((sd) => (
              <Part key={sd} geo={rbox(0.16, 0.014, 0.22, 0.006)} m={I.book} p={[sd * 0.08, 0.008, 0]} rotation-z={sd * -0.18} castShadow={false} />
            ))}
            <Part geo={rbox(0.3, 0.008, 0.2, 0.004)} m={I.paper} castShadow={false} />
          </group>
          <group position={[0.24, bagTop(0.24, -0.07) + 0.01, -0.07]} rotation-y={-0.5}>
            <Part m={I.rubber} rotation-x={Math.PI / 2} castShadow={false}>
              <torusGeometry args={[0.075, 0.014, 6, 20]} />
            </Part>
            <Part geo={rbox(0.08, 0.05, 0.05, 0.016)} m={I.orange} p={[0.075, 0.02, 0]} castShadow={false} />
            <Part geo={cyl(0.017, 0.017, 0.01, 12)} m={I.lampGlass} p={[0.118, 0.022, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          </group>
        </group>
      </group>
    </>
  )
}

/** Les peaux au sol : une grande peau de renne au milieu, où dort le chien. */
export function Rugs() {
  // le modèle Blender (hide.py) : épais, le bord roulé, les pattes rondes ; son dessus est à ~0,03 (le husky s'y couche)
  const [geo, m] = useBaked('reindeer', SOFTY)
  return <mesh geometry={geo} material={m} position={[-1.05, -0.006, 0.25]} rotation-y={0.5} receiveShadow />
}

/**
 * Le réchaud de camp au milieu, sur une planchette : son brûleur, sa petite flamme bleue, la casserole cabossée où fond la neige,
 * son couvercle, et la vapeur qui s'en échappe en brume douce.
 */
export function Stove({ position }: { position: V3 }) {
  const [geo, m] = useBaked('stove', GLOSSY)
  const steam = useParticles(), since = useRef(0), flame = useRef<Mesh>(null!), ph = useRef(0)
  useFrame((_, delta) => {
    const dt = Math.min(delta, 0.05), on = isActive(useStore.getState(), 'stove') // le son joue : le gaz souffle plus fort, plus de vapeur
    if (!reduceMotion) {
      ph.current += dt * 9
      since.current += dt
      if (since.current > (on ? 0.55 : 1.3)) {
        since.current = 0
        steam.emit(mistTex, position[0] + rand(-0.05, 0.05), position[1] + 0.48, position[2] + rand(-0.04, 0.04), { size: 0.3, life: 3, vy: 0.16, sway: 0.04, grow: 1.4, peak: 0.35, soft: true })
      }
    }
    flame.current.scale.y = (on ? 1.5 : 1) + Math.sin(ph.current) * (on ? 0.25 : 0.15)
  })
  return (
    <>
      <group position={position}>
        {/* le modèle Blender (stove.py) : planchette, brûleur, pattes, casserole ouverte (la neige dedans, la cuillère), couvercle, anse, cartouche, tuyau, allumettes */}
        <Part geo={geo} m={m} />
        {/* la flamme bleue, au-dessus de la tête du brûleur */}
        <mesh ref={flame} position={[0, 0.17, 0]} userData={LIVE} raycast={noRay}>
          <cylinderGeometry args={[0.055, 0.04, 0.03, 16, 1, true]} />
          <meshBasicMaterial color={0x6ab0ff} transparent opacity={0.7} />
        </mesh>
      </group>
      <group ref={steam.group} />
    </>
  )
}

/** La caisse de vivres au fond à droite, ses planches et son couvercle de corde : la lampe tempête est posée dessus. */
export function SupplyCrate({ position, ry = 0, top = 0.5 }: { position: V3; ry?: number; top?: number }) {
  // le modèle Blender (supplycrate.py, dessus à 0,5) : lattes, couvercle, sangles, poignées de corde ; le pochoir peint reste ici
  const [geo, m] = useBaked('supplycrate', WOODY)
  return (
    <group position={position} rotation-y={ry} scale={top / 0.5}>
      <Part geo={geo} m={m} />
      <mesh material={I.stencil} position={[0, 0.25, 0.218]}>
        <planeGeometry args={[0.44, 0.22]} />
      </mesh>
    </group>
  )
}

/** Une paire de raquettes à neige appuyée contre la paroi : le cadre de bois ovale, le laçage, la fixation de cuir. */
export function Snowshoes({ a }: { a: number }) {
  return (
    <group position={polar(a, 2.72, 0)} rotation-y={along(a)}>
      {[-0.17, 0.17].map((x, i) => (
        <group key={x} position={[x, 0.42, 0]} rotation={[-0.22, 0, i ? 0.06 : -0.06]} scale={0.85}>
          <Part m={I.wood} scale={[0.15, 0.4, 1]}>
            <torusGeometry args={[1, 0.06, 8, 28]} />
          </Part>
          {/* le laçage de babiche : un treillis serré de brins clairs, bien visible dans le cadre sombre */}
          {[-0.27, -0.18, -0.09, 0, 0.09, 0.18, 0.27].map((y) => (
            <Part key={y} geo={cyl(0.009, 0.009, 0.28 * Math.sqrt(1 - (y / 0.4) ** 2), 4)} m={I.rope} p={[0, y, 0]} rotation-z={Math.PI / 2} castShadow={false} />
          ))}
          {[-0.07, 0, 0.07].map((x2) => (
            <Part key={x2} geo={cyl(0.009, 0.009, 0.74 * Math.sqrt(1 - (x2 / 0.15) ** 2), 4)} m={I.rope} p={[x2, 0, 0]} castShadow={false} />
          ))}
          <Part geo={rbox(0.12, 0.06, 0.03, 0.01)} m={I.leatherDark} p={[0, 0.05, 0.015]} castShadow={false} />
          {/* la queue de la raquette : les deux bois du cadre se rejoignent en bas, liés par une lanière */}
          {[-1, 1].map((s) => (
            <Part key={s} geo={cyl(0.012, 0.012, 0.26, 6)} m={I.wood} p={[s * 0.04, -0.5, 0]} rotation-z={-s * 0.28} castShadow={false} />
          ))}
          <Part geo={rbox(0.05, 0.03, 0.03, 0.01)} m={I.leatherDark} p={[0, -0.61, 0]} castShadow={false} />
          {/* la sangle du talon, en travers */}
          <Part geo={rbox(0.2, 0.02, 0.025, 0.006)} m={I.leatherDark} p={[0, -0.02, 0.02]} castShadow={false} />
        </group>
      ))}
    </group>
  )
}

/** Le sac d'expédition, debout contre la paroi : toile kaki, rabat, sangles de cuir, le tapis de sol roulé sur le dessus. */
export function Backpack({ a }: { a: number }) {
  return (
    <group position={polar(a, 2.55, 0)} rotation-y={along(a)}>
      {/* le dos contre la paroi, la face (poche, sangles, piolet) vers nous ; il s'appuie un peu en arrière */}
      <group rotation-x={-0.12}>
        <Pack />
        {/* les sangles : sur le rabat, puis sur le corps jusqu'aux boucles de laiton */}
        {[-0.1, 0.1].map((x) => (
          <group key={x}>
            <Part geo={rbox(0.035, 0.18, 0.02, 0.008)} m={I.leatherDark} p={[x, 0.52, 0.19]} castShadow={false} />
            <Part geo={rbox(0.035, 0.14, 0.02, 0.008)} m={I.leatherDark} p={[x, 0.36, 0.15]} castShadow={false} />
            <Part geo={rbox(0.05, 0.035, 0.03, 0.008)} m={I.brass} p={[x, 0.42, 0.175]} castShadow={false} />
          </group>
        ))}
        {/* la gourde dans sa poche de côté, le mousqueton accroché à la bretelle */}
        <Part geo={cyl(0.048, 0.048, 0.2, 14)} m={I.thermos} p={[0.245, 0.34, 0.03]} />
        <Part geo={cyl(0.03, 0.03, 0.04, 10)} m={I.darkSteel} p={[0.245, 0.45, 0.03]} castShadow={false} />
        <Part m={I.brass} p={[-0.24, 0.45, 0.05]} rotation-y={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.03, 0.006, 6, 14]} />
        </Part>
        {/* le piolet sanglé sur le devant du sac : son manche, sa tête de métal */}
        <group position={[-0.08, 0.38, 0.235]} rotation-z={0.15}>
          <Part geo={cyl(0.014, 0.016, 0.62, 8)} m={I.wood} castShadow={false} />
          <Part geo={rbox(0.2, 0.035, 0.03, 0.01)} m={I.steel} p={[0, 0.3, 0]} castShadow={false} />
        </group>
        {/* le tapis de sol roulé, sangle autour */}
        <Part geo={cyl(0.09, 0.09, 0.5, 18)} m={I.rust} p={[0, 0.71, 0]} rotation-z={Math.PI / 2} />
        <Part m={I.leatherDark} p={[0.12, 0.71, 0]} rotation-y={Math.PI / 2} castShadow={false}>
          <torusGeometry args={[0.093, 0.01, 6, 18]} />
        </Part>
      </group>
    </group>
  )
}

/**
 * Une niche creusée dans la paroi au-dessus de la banquette, une bougie dedans : sa petite lueur chaude sur la neige. Pas de
 * lumière (la lampe tempête suffit) : un halo seulement.
 */
export function IceNiche({ a, y }: { a: number; y: number }) {
  const g = useRef<Group>(null!), glow = useRef<{ material: { opacity: number } }>(null!), ph = useRef(rand(0, 9))
  const r = Math.sqrt(3.0 * 3.0 - y * y) - 0.03
  useLayoutEffect(() => g.current.lookAt(0, y * 0.6, 0), [y])
  useFrame((_, delta) => {
    if (!reduceMotion) ph.current += Math.min(delta, 0.05) * 6
    glow.current.material.opacity = 0.55 + Math.sin(ph.current) * 0.06
  })
  return (
    <group ref={g} position={polar(a, r, y)} userData={LIVE}>
      {/* le creux, plus bleu, avec son petit rebord */}
      <mesh material={I.niche} position={[0, 0, 0.03]}>
        <circleGeometry args={[0.2, 24]} />
      </mesh>
      <Part geo={rbox(0.36, 0.04, 0.12, 0.02)} m={I.snow} p={[0, -0.16, 0.08]} castShadow={false} />
      {/* la bougie et sa flamme */}
      <Part geo={cyl(0.035, 0.035, 0.12, 14)} m={I.wool} p={[0, -0.08, 0.09]} castShadow={false} />
      <Part geo={SPH} m={I.flame} scale={[0.014, 0.03, 0.014]} p={[0, 0.0, 0.09]} castShadow={false} />
      <sprite ref={glow as never} scale={0.55} position={[0, 0.0, 0.13]} raycast={noRay}>
        <spriteMaterial map={glowTex} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.5} />
      </sprite>
    </group>
  )
}

/**
 * La patère près de l'entrée : deux chevilles de bois plantées dans la neige, un bonnet de laine bleu à pompon accroché à l'une,
 * une corde d'alpinisme lovée à l'autre.
 */
export function Pegs({ a, y }: { a: number; y: number }) {
  const r = Math.sqrt(3.0 * 3.0 - y * y) - 0.02
  return (
    <group position={polar(a, r, y)} rotation-y={along(a)}>
      {[-0.22, 0.22].map((x) => (
        <Part key={x} geo={cyl(0.022, 0.026, 0.16, 8)} m={I.wood} p={[x, 0, 0.07]} rotation-x={Math.PI / 2 - 0.25} castShadow={false} />
      ))}
      {/* le bonnet : la calotte, le revers côtelé, le pompon */}
      <group position={[-0.22, -0.1, 0.12]}>
        <mesh geometry={BEANIE} material={FABRIC} position={[0, 0.0, 0]} rotation={[0, 0, 0.08]} castShadow receiveShadow />
      </group>
      {/* la corde lovée, pendue à sa cheville */}
      {[0.13, 0.115, 0.1].map((rr, i) => (
        <Part key={rr} m={I.orange} p={[0.22, -0.12 - i * 0.012, 0.12 + i * 0.012]} castShadow={false}>
          <torusGeometry args={[rr, 0.014, 6, 20]} />
        </Part>
      ))}
    </group>
  )
}
