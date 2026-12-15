import { useEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, BufferAttribute, CatmullRomCurve3, CircleGeometry, Color, Euler, Matrix4, MeshBasicMaterial, Quaternion, TubeGeometry, Vector3, type Mesh, type Sprite } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { smooth } from '../../math'
import { Part, SPH, cyl, noRay, rbox, type V3 } from '../parts'
import { mood, reduceMotion } from '../anim'
import { glowTex } from '../textures'
import { LIVE } from '../Static'
import { Steam } from '../objects/Steam'
import { K } from './materials'
import { YATAI } from './Yatai'
import { Bicycle } from './Bicycle'
import { Bonsai } from './Bonsai'
import { Crates } from './Crates'
import { useBaked } from './baked'
import { turn } from '../igloo/turned'

// la poubelle d'acier : une paroi à trois nervures, un bord roulé ; son couvercle bombé à poignée
const canR = (y: number) => 0.208 + 0.04 * (y / 0.7) + [0.15, 0.32, 0.49].reduce((a, c) => a + 0.013 * Math.max(0, 1 - Math.abs(y - c) / 0.025), 0)
const CAN = turn([[0, 0], [0.19, 0], ...Array.from({ length: 36 }, (_, i): [number, number] => [canR(0.01 + (i / 35) * 0.69), 0.01 + (i / 35) * 0.69]), [0.232, 0.705], [0.22, 0.7], [0, 0.7]], 28)
const CAN_LID = turn([[0, 0], [0.262, 0], [0.268, 0.01], [0.256, 0.024], [0.2, 0.036], [0.08, 0.048], [0.04, 0.054], [0.036, 0.066], [0, 0.07]], 28)
// le verre de bière : évasé, un pied épais, la mousse au bord
const GLASS = turn([[0, 0], [0.036, 0], [0.036, 0.014], [0.04, 0.02], [0.046, 0.12], [0.044, 0.122], [0.0001, 0.122]], 20)

// Les flaques : [x, z, demi-axe x, demi-axe z, couleur du reflet]. Elles prennent les couleurs de ce qui est près d'elles.
const PUDDLES: [number, number, number, number, number][] = [
  [-1.3, -1.45, 0.8, 0.5, 0x4ac8ff], [0.8, 0.95, 0.95, 0.6, 0xff7a5a], [-1.0, -2.1, 0.55, 0.32, 0xff4fb0], [-1.4, 2.25, 0.55, 0.38, 0x7a8cff],
  [2.1, 1.7, 0.7, 0.45, 0xffb36a], [-1.85, 0.35, 0.7, 0.55, 0xffa050],
]

/**
 * Les flaques du pavé : un miroir sombre qui reprend les couleurs des lumières voisines (rien ne tombe dedans : la ruelle est couverte).
 * Les six flaques sont fondues en deux maillages (le miroir, et les reflets colorés à couleurs de sommets, qui respirent ensemble) :
 * 12 tracés avant, 2 maintenant (troisième passe : de quoi loger les plantes de l'appui sans dépasser le budget du marché).
 */
function Puddles() {
  const decal = useRef<Mesh>(null!)
  const { mirror, glow, glowMat } = useMemo(() => {
    const m = new Matrix4(), q = new Quaternion().setFromEuler(new Euler(-Math.PI / 2, 0, 0))
    const build = (k: number, y: number, tint: boolean) => {
      const geos = PUDDLES.map(([x, z, rx, rz, col]) => {
        const g = new CircleGeometry(1, 28)
        g.applyMatrix4(m.compose(new Vector3(x, y, z), q, new Vector3(rx * k, rz * k, 1)))
        if (tint) {
          const c = new Color(col), n = g.attributes.position.count, a = new Float32Array(n * 3)
          for (let i = 0; i < n; i++) a.set([c.r, c.g, c.b], i * 3)
          g.setAttribute('color', new BufferAttribute(a, 3))
        }
        return g
      })
      const out = mergeGeometries(geos, false)!
      geos.forEach((g) => g.dispose())
      return out
    }
    return {
      mirror: build(1, 0.011, false),
      glow: build(1.5, 0.013, true),
      glowMat: new MeshBasicMaterial({ map: glowTex, vertexColors: true, blending: AdditiveBlending, transparent: true, depthWrite: false, opacity: 0.3 }),
    }
  }, [])
  useEffect(() => () => { mirror.dispose(); glow.dispose(); glowMat.dispose() }, [mirror, glow, glowMat])
  useFrame(({ clock }) => {
    const t = clock.elapsedTime, n = smooth(mood.night)
    glowMat.opacity = (0.16 + 0.6 * n) * (0.9 + (reduceMotion ? 0 : Math.sin(t * 0.9) * 0.1))
  })
  return (
    <group userData={LIVE}>
      <mesh geometry={mirror} material={K.puddle} receiveShadow raycast={noRay} />
      <mesh ref={decal} geometry={glow} material={glowMat} raycast={noRay} />
    </group>
  )
}

/**
 * Le gril à yakitori : braises rougeoyantes dans une caisse de fonte, brochettes en travers, un éventail, de la fumée légère ;
 * à côté un tonneau pour table, deux verres de bière, une assiette de brochettes et deux caisses retournées en guise de tabourets.
 */
function Grill() {
  const coals = useRef<Mesh>(null!), glow = useRef<Sprite>(null!)
  const [grillGeo, grillM] = useBaked('grill'), [barrelGeo, barrelM] = useBaked('barrel')
  useFrame(({ clock }) => {
    const t = clock.elapsedTime, n = smooth(mood.night), f = 0.8 + (reduceMotion ? 0 : Math.sin(t * 5.1) * 0.1 + Math.sin(t * 13.7) * 0.07)
    ;(coals.current.material as MeshBasicMaterial).color.setRGB(1 * f, 0.34 * f, 0.1 * f)
    glow.current.material.opacity = (0.3 + 0.5 * n) * f
  })
  return (
    <>
      <group position={[-1.05, 0, 1.05]} rotation-y={0.3}>
        {/* le gril, ses braises de pierre, ses brochettes et l'éventail : modèle Blender `grill` ; le plan de braise rougeoyant reste vivant */}
        <Part geo={grillGeo} m={grillM} />
        <mesh ref={coals} position={[0, 0.385, 0]} rotation-x={-Math.PI / 2} raycast={noRay} userData={LIVE}>
          <planeGeometry args={[0.78, 0.24]} />
          <meshBasicMaterial color={0xff5a1a} />
        </mesh>
        <sprite ref={glow} scale={1.3} position={[0, 0.55, 0.05]} raycast={noRay}>
          <spriteMaterial map={glowTex} color={0xff7a30} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.3} />
        </sprite>
        <Steam at={[0, 0.7, 0]} every={1.2} />
      </group>
      <group position={[-0.25, 0, 2.15]}>
        <Part geo={barrelGeo} m={barrelM} />
        {[-0.12, 0.1].map((x, i) => (
          <group key={x} position={[x, 0.74, i * 0.1 - 0.05]}>
            <Part geo={GLASS} m={K.glass} castShadow={false} />
            <Part geo={cyl(0.042, 0.037, 0.095, 14)} m={K.yellow} p={[0, 0.0625, 0]} castShadow={false} />
            <Part geo={cyl(0.044, 0.044, 0.026, 14)} m={K.cream} p={[0, 0.123, 0]} castShadow={false} />
            <Part m={K.glass} p={[0.056, 0.07, 0]} castShadow={false}>
              <torusGeometry args={[0.026, 0.007, 6, 14, Math.PI]} />
            </Part>
          </group>
        ))}
      </group>
      {[[-0.85, 2.55, 0.3], [0.45, 2.45, -0.4]].map(([x, z, r], i) => (
        <group key={i} position={[x, 0, z]} rotation-y={r}>
          {/* une caisse à bouteilles retournée : l'âme sombre entre deux ceintures, quatre montants, le fond devenu siège, la poignée creuse */}
          <Part geo={rbox(0.38, 0.26, 0.28, 0.02)} m={K.iron} p={[0, 0.17, 0]} castShadow={false} />
          {[0.035, 0.31].map((y) => <Part key={y} geo={rbox(0.42, 0.07, 0.32, 0.02)} m={i ? K.red : K.yellow} p={[0, y, 0]} />)}
          {[-0.19, 0.19].flatMap((x2) => [-0.14, 0.14].map((z2) => <Part key={`${x2}${z2}`} geo={rbox(0.06, 0.3, 0.06, 0.015)} m={i ? K.red : K.yellow} p={[x2, 0.17, z2]} castShadow={false} />))}
          <Part geo={rbox(0.42, 0.03, 0.32, 0.012)} m={i ? K.red : K.yellow} p={[0, 0.355, 0]} castShadow={false} />
          <Part geo={rbox(0.36, 0.014, 0.26, 0.006)} m={K.iron} p={[0, 0.375, 0]} castShadow={false} />
          {[-1, 1].map((sx) => <Part key={sx} geo={rbox(0.012, 0.05, 0.12, 0.004)} m={K.iron} p={[sx * 0.215, 0.31, 0]} castShadow={false} />)}
        </group>
      ))}
    </>
  )
}

/** Le bonsaï du soir, une poubelle d'acier et ses sacs noués. */
function Greenery() {
  return (
    <>
      <Bonsai position={[2.7, 0, 2.2]} />
      <group position={[-1.6, 0, -2.7]}>
        <Part geo={CAN} m={K.steel} />
        <Part geo={CAN_LID} m={K.steelDark} p={[0, 0.7, 0]} />
        <Part m={K.steelDark} p={[0, 0.775, 0]} rotation-y={0.4} castShadow={false}>
          <torusGeometry args={[0.04, 0.008, 6, 12]} />
        </Part>
        {/* les deux anses latérales et une étiquette orange de tri, d'un côté */}
        {[-1, 1].map((sx) => (
          <Part key={sx} m={K.steelDark} p={[sx * 0.246, 0.5, 0]} rotation-y={Math.PI / 2} castShadow={false}>
            <torusGeometry args={[0.04, 0.008, 6, 12, Math.PI]} />
          </Part>
        ))}
        <Part geo={rbox(0.13, 0.16, 0.012, 0.004)} m={K.yellow} p={[0.0, 0.4, 0.238]} castShadow={false} />
        {/* les sacs, du côté libre de la poubelle (à droite et devant) : plus contre le distributeur */}
        {[[0.4, 0.18, -0.02], [0.12, 0.14, 0.34]].map(([x, y, z], i) => (
          <group key={i} position={[x, y, z]}>
            <Part geo={SPH} m={K.iron} scale={[0.2, 0.17, 0.18]} />
            <Part geo={SPH} m={K.iron} scale={[0.04, 0.05, 0.04]} p={[0.02, 0.19, 0]} castShadow={false} />
            <Part geo={cyl(0.012, 0.03, 0.06, 6)} m={K.iron} p={[0.02, 0.24, 0]} rotation-z={0.4} castShadow={false} />
          </group>
        ))}
      </group>
    </>
  )
}

const catenary = (a: V3, b: V3, sag: number, n: number): V3[] =>
  Array.from({ length: n }, (_, i) => {
    const u = i / (n - 1)
    return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 4 * sag * u * (1 - u), a[2] + (b[2] - a[2]) * u]
  })

const STRANDS: [V3, V3, number, number][] = [
  [[-2.93, 3.7, -0.3], [YATAI.x - 1.12, 2.35, -1.27], 0.34, 9],
  [[YATAI.x - 1.12, 2.35, -1.27], [-0.95, 3.0, -2.9], 0.22, 6],
  [[YATAI.x + 1.12, 2.35, -1.27], [2.92, 3.45, -2.85], 0.28, 7],
]

/** Des guirlandes d'ampoules nues tendues entre la carriole et les murs : elles s'allument et respirent à la nuit. */
function Festoon() {
  const halos = useRef<Sprite[]>([])
  const bulbMat = useMemo(() => new MeshBasicMaterial({ color: 0xffe8b0 }), [])
  const all = useMemo(() => STRANDS.flatMap(([a, b, sag, n], s) => catenary(a, b, sag, n).slice(1, -1).map((p, i) => ({ p, s, i }))), [])
  const wires = useMemo(() => STRANDS.map(([a, b, sag]) => new TubeGeometry(new CatmullRomCurve3(catenary(a, b, sag, 14).map((p) => new Vector3(...p))), 28, 0.008, 4)), [])
  useFrame(({ clock }) => {
    const t = clock.elapsedTime, n = smooth(mood.night)
    bulbMat.color.setRGB(0.6 + n * 0.4, 0.5 + n * 0.38, 0.3 + n * 0.1)
    halos.current.forEach((h, i) => {
      const tw = reduceMotion ? 1 : 0.88 + Math.sin(t * 1.3 + i * 1.9) * 0.08 + Math.sin(t * 7.1 + i) * 0.04
      h.material.opacity = (0.1 + 0.65 * n) * tw
    })
  })
  return (
    <>
      {wires.map((g, i) => (
        <Part key={i} geo={g} m={K.iron} castShadow={false} />
      ))}
      {all.map(({ p }, i) => (
        <group key={i} position={p}>
          <Part geo={SPH} m={bulbMat} scale={0.04} p={[0, -0.05, 0]} castShadow={false} />
          <Part geo={cyl(0.014, 0.014, 0.04, 6)} m={K.brass} p={[0, -0.005, 0]} castShadow={false} />
        </group>
      ))}
      <group userData={LIVE}>
        {all.filter((_, i) => i % 2 === 0).map(({ p }, i) => (
          <sprite key={i} ref={(el) => void (el && (halos.current[i] = el))} position={[p[0], p[1] - 0.05, p[2]]} scale={0.5} raycast={noRay}>
            <spriteMaterial map={glowTex} color={0xffc070} blending={AdditiveBlending} transparent depthWrite={false} opacity={0.1} />
          </sprite>
        ))}
      </group>
    </>
  )
}

/** Ce qui habille la ruelle : flaques et leurs ronds, gouttes du store, vélo, caisses, bonsaï, poubelle, guirlandes. */
export function Street() {
  return (
    <>
      <Puddles />
      <Bicycle position={[-2.4, 0, -0.45]} />
      <Crates />
      <Greenery />
      <Grill />
      <Festoon />
    </>
  )
}
