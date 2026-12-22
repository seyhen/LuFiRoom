import { useEffect, useMemo } from 'react'
import { useFrame } from '@react-three/fiber'
import { AdditiveBlending, Color, Euler, Matrix4, MeshBasicMaterial, PlaneGeometry, Quaternion, SpriteMaterial, Vector3 } from 'three'
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js'
import { smooth } from '../../../math'
import { mood } from '../../anim'
import { Static } from '../../Static'
import { Part, cyl, noRay, rbox, worldUV } from '../../parts'
import { far, gummy } from '../../materials'
import { farFoliage } from '../../nature/materials'
import { canvasTex, seeded } from '../../paint'
import { barkTex, cobbleTex, drainTex, manholeTex, reflectTex, roadTex, slabTex, treeGrateTex, wetTex } from './streetTex'
import { Dressing, DressingLife } from './Dressing'
import { SkyFadeClock, skyFade } from '../../outdoor'
import { snowTop } from '../../snowTop'
import { glowTex } from '../../textures'
import { OutdoorPrecip } from '../../objects/OutdoorPrecip'
import { laundromat } from '../../../rooms/laundromat'
import { Block } from '../../atelier/out/Haussmann'
import { P } from '../../atelier/out/materials'
import { PianoWindow } from './PianoWindow'
import { useStreetModel } from './models'
import { WetRoad } from './WetRoad'
import { Morris, Neon, Walker } from './Extras'

// Le dehors de la laverie : le coin de rue d'une ville française, la nuit. Le trottoir fait le tour (la vitrine donne sur la rue,
// derrière), une rue de côté à droite avec son passage piéton, le réverbère du coin et sa flaque de lumière, une borne à incendie,
// des sacs-poubelle, un banc, des poubelles dans la cour ; à gauche, l'immeuble voisin et sa boutique éclairée ; en face, de
// l'autre côté de la rue, l'immeuble de la boulangerie et de la pharmacie (celui qu'on voit dans la vitrine).

const SIDEWALK = -0.2, ROAD = -0.34
const F = { c: [0, 0] as [number, number], r0: 7.5, r1: 12.5 }

const PUDDLE_NIGHT = new Color(0x86a2bc)
/** Les flaques de la chaussée : [x, hauteur, z, largeur, profondeur, rotation] (celles qui portent un reflet de nuit sont allongées dans le sens de la raie : l'axe de l'écran est la diagonale). */
const PUDDLES = [[8.6, ROAD + 0.014, 5.9, 2.4, 1.5, 0.4], [9.4, ROAD + 0.03, 0.2, 2.2, 3.6, Math.PI / 4], [-2.6, ROAD + 0.018, 7.9, 1.7, 3.0, Math.PI / 4], [-6.4, ROAD + 0.02, 8.1, 1.5, 2.6, Math.PI / 4], [8.0, ROAD + 0.02, -7.2, 2.6, 1.6, 0.1]] as const
roadTex.repeat.set(5, 5)
roadTex.wrapS = roadTex.wrapT = 1000

// Peu de matériaux, partagés, et pas d'ombre portée : chaque matériau du dehors coûte un tracé (deux avec l'ombre). Les sacs sont
// du même noir que la fonte, l'auvent du même vert que les poubelles, la lanterne et la vitrine de la même lumière chaude.
/** La vitrine du fleuriste voisin : trois baies et une porte vitrée dans un cadre vert, des seaux de fleurs sur les gradins, des
 *  plantes vertes, le lettrage « FLEURS » sur le bandeau. Elle sert aussi de lueur (`emissiveMap`) : la boutique est allumée le soir. */
const shopTex = canvasTex(384, 208, (x) => {
  const r = seeded(7)
  x.fillStyle = '#2a4a3e'; x.fillRect(0, 0, 384, 208)
  // le bandeau et son lettrage
  x.fillStyle = '#1f3a30'; x.fillRect(0, 0, 384, 40)
  x.fillStyle = '#f0d9a0'; x.font = 'bold 30px Georgia, serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('F L E U R S', 192, 22)
  // trois baies, la porte à droite
  const panes: [number, number][] = [[12, 92], [112, 92], [212, 92], [316, 58]]
  for (const [X, W] of panes) {
    const g = x.createLinearGradient(0, 48, 0, 200)
    g.addColorStop(0, '#fff2d2'); g.addColorStop(1, '#f2c784')
    x.fillStyle = g; x.fillRect(X, 48, W, 152)
  }
  // les gradins et leurs seaux de fleurs, dans les trois baies
  for (let b = 0; b < 3; b++) {
    const X = 12 + b * 100
    for (let k = 0; k < 2; k++) {
      const y = 150 - k * 46
      x.fillStyle = 'rgba(90,60,40,.55)'; x.fillRect(X, y + 18, 92, 5)
      for (let i = 0; i < 4; i++) {
        const cx = X + 12 + i * 22, hue = ['#e86a7a', '#f4c040', '#c88ae8', '#ff9a5a', '#f6f0f0', '#e84a5a'][Math.floor(r() * 6)]
        x.fillStyle = '#5a8a5a'; x.fillRect(cx - 1, y - 2, 2, 14)
        x.fillStyle = hue; for (let f = 0; f < 4; f++) { x.beginPath(); x.arc(cx + (r() - 0.5) * 12, y - 4 + (r() - 0.5) * 8, 4 + r() * 2, 0, 6.3); x.fill() }
        x.fillStyle = '#8a9aa6'; x.fillRect(cx - 6, y + 8, 12, 10)
      }
    }
  }
  // une grande plante verte derrière la porte, la poignée
  x.fillStyle = '#4a7a4a'; for (let f = 0; f < 9; f++) { x.beginPath(); x.ellipse(345 + (r() - 0.5) * 26, 120 + (r() - 0.5) * 50, 9, 4, r() * 3, 0, 6.3); x.fill() }
  x.fillStyle = '#b06a4a'; x.fillRect(334, 165, 22, 30)
  x.fillStyle = '#d8b060'; x.fillRect(320, 120, 4, 16)
})
const M = {
  // le sol reste mat (presque pas de vernis) : sinon les lampes de la laverie y font une traînée de lumière devant la pièce
  slab: skyFade(snowTop(far(0xffffff, { map: slabTex, roughness: 0.85, clearcoat: 0.08, clearcoatRoughness: 0.7 }), 1, 0.4, 0.8), F),
  road: skyFade(snowTop(far(0xffffff, { map: roadTex, roughness: 0.7, clearcoat: 0.2, clearcoatRoughness: 0.65 }), 1, 0.4, 0.8), F),
  cobble: skyFade(snowTop(far(0xffffff, { map: cobbleTex, roughness: 0.55 }), 1, 0.4, 0.8), F),
  manhole: skyFade(far(0xffffff, { map: manholeTex, roughness: 0.4, metalness: 0.25 }), F),
  drain: skyFade(far(0xffffff, { map: drainTex, roughness: 0.4, metalness: 0.2 }), F),
  grate: skyFade(far(0xffffff, { map: treeGrateTex, roughness: 0.45, metalness: 0.2 }), F),
  bark: skyFade(snowTop(far(0xffffff, { map: barkTex, roughness: 0.8 }), 0.8, 0.4, 0.8), F),
  leaves: [0x7d9650, 0x8fa058, 0xa09a48].map((c) => skyFade(snowTop(farFoliage(c), 0.7, 0.45, 0.8), F)),
  scooter: skyFade(far(0x86c9bd, { roughness: 0.3 }), F),
  seat: skyFade(far(0x3a2e2a, { roughness: 0.6 }), F),
  chrome: skyFade(far(0xc8d2d8, { roughness: 0.2, metalness: 0.5 }), F),
  tyre: skyFade(far(0x1f2326, { roughness: 0.8 }), F),
  curb: skyFade(snowTop(far(0xa8acb0, { roughness: 0.7, clearcoat: 0.1 }), 1, 0.4, 0.8), F),
  stripe: skyFade(snowTop(far(0xf2f0e8, { roughness: 0.6, emissive: 0xcfd4dc, emissiveIntensity: 0 }), 1, 0.4, 0.8), F),
  iron: skyFade(snowTop(far(0x2a3236, { roughness: 0.35, clearcoat: 0.6 }), 0.6, 0.55, 0.9), F),
  red: skyFade(far(0xc8403a, { roughness: 0.4, clearcoat: 0.6 }), F),
  green: skyFade(snowTop(far(0x37725a, { roughness: 0.55, clearcoat: 0.3 }), 0.9, 0.45, 0.85), F),
  wood: skyFade(snowTop(far(0x8a5e3e, { roughness: 0.6 }), 0.9, 0.45, 0.85), F),
  shop: skyFade(far(0xffffff, { map: shopTex, emissiveMap: shopTex, emissive: 0xffffff, emissiveIntensity: 0.1, roughness: 0.25, clearcoat: 0.8 }), F),
  lit: skyFade(far(0xfbe4b8, { roughness: 0.2, clearcoat: 0.9, emissive: 0xffc884, emissiveIntensity: 0.15 }), F),
  puddle: gummy(0x6a8296, { emissive: 0x2c4258, emissiveIntensity: 0, map: wetTex, alphaMap: wetTex, roughness: 0.02, clearcoat: 1, transparent: true, opacity: 0.75, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 }),
  // les reflets des lumières dans les flaques : une raie verticale à l'écran (texture `reflectTex`), une par source, teintée
  streak: new MeshBasicMaterial({ map: reflectTex, color: 0xffd49a, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -3 }),
  streakCool: new MeshBasicMaterial({ map: reflectTex, color: 0xb8dcff, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -3 }),
  streakShop: new MeshBasicMaterial({ map: reflectTex, color: 0xffcf8a, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -3 }),
  // le jour, le ciel et les façades se reflètent dans les flaques : une raie claire par flaque
  streakSky: new MeshBasicMaterial({ map: reflectTex, color: 0xeaf3ff, transparent: true, opacity: 0.4, depthWrite: false, blending: AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -3 }),
  spill: new MeshBasicMaterial({ map: glowTex, color: 0x9cc8f0, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -1 }),
  pool: new MeshBasicMaterial({ map: glowTex, color: 0xffc888, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -2 }),
  glow: new SpriteMaterial({ map: glowTex, color: 0xffd090, transparent: true, opacity: 0, depthWrite: false, blending: AdditiveBlending }),
}

/** Le réverbère du coin : le fût de fonte, la crosse et le chapeau sont un modèle (lamppost.glb) ; la lanterne qui s'allume reste ici. */
function StreetLamp({ x, z }: { x: number; z: number }) {
  const { geo, m } = useStreetModel('lamppost')
  return (
    <group position={[x, SIDEWALK, z]}>
      <Part geo={geo} m={m} castShadow={false} />
      <Part geo={rbox(0.24, 0.3, 0.24, 0.04)} m={M.lit} p={[0.45, 3.35, 0]} castShadow={false} />
    </group>
  )
}

/** Le platane, le scooter, la borne à incendie, les sacs-poubelle, le banc et les poubelles de la cour : un modèle (street.glb). */
function StreetProps() {
  const { geo, m } = useStreetModel('street')
  return <Part geo={geo} m={m} castShadow={false} />
}

/** Le passage piéton sur la rue de droite : des bandes blanches. */
function Crosswalk() {
  return (
    <>
      {Array.from({ length: 7 }, (_, i) => (
        <Part key={i} geo={rbox(4.0, 0.02, 0.38, 0.01)} m={M.stripe} p={[7.9, ROAD + 0.012, -5.2 + i * 0.7]} castShadow={false} />
      ))}
    </>
  )
}


/** Un plan au sol dont les UV suivent les mètres (`tile` mètres par texture) : la même texture garde sa taille sur tous les plans. */
const flats = new Map<string, PlaneGeometry>()
function flat(w: number, d: number, tile: number) {
  const k = `${w},${d},${tile}`
  let g = flats.get(k)
  if (!g) {
    g = new PlaneGeometry(w, d)
    const uv = g.attributes.uv
    for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * (w / tile), uv.getY(i) * (d / tile))
    flats.set(k, g)
  }
  return g
}
const ground = (m: (typeof M)[keyof typeof M], w: number, d: number, tile: number, p: [number, number, number], ry = 0) => (
  <mesh geometry={flat(w, d, tile)} material={m as never} position={p} rotation={[-Math.PI / 2, 0, ry]} receiveShadow raycast={noRay} />
)

/** Le caniveau : une bande de pavés le long du trottoir, ses deux avaloirs, une plaque d'égout, une autre sur la chaussée de devant. */
function Gutter() {
  const y = ROAD + 0.01
  return (
    <>
      {ground(M.cobble, 0.75, 12.4, 0.8, [6.68, y, 0.5])}
      {ground(M.cobble, 16.4, 0.75, 0.8, [-2.1, y, 6.43])}
      {ground(M.drain, 0.5, 0.8, 1, [6.68, y + 0.012, 2.6])}
      {ground(M.drain, 0.8, 0.5, 1, [-6.6, y + 0.012, 6.43], Math.PI / 2)}
      <Part geo={cyl(0.4, 0.4, 0.03, 28)} m={M.manhole} p={[8.6, ROAD + 0.015, 3.1]} castShadow={false} />
      <Part geo={cyl(0.4, 0.4, 0.03, 28)} m={M.manhole} p={[1.6, ROAD + 0.015, 8.4]} castShadow={false} />
    </>
  )
}

/** Les marquages : la ligne de voie en tirets sur la rue de devant et sur celle de droite (elle s'arrête au passage piéton). */
function Markings() {
  const y = ROAD + 0.012
  return (
    <>
      {Array.from({ length: 11 }, (_, i) => <Part key={i} geo={rbox(0.13, 0.02, 1.0, 0.01)} m={M.stripe} p={[9.6, y, 0.6 + i * 1.9]} castShadow={false} />)}
      {Array.from({ length: 8 }, (_, i) => <Part key={i} geo={rbox(1.0, 0.02, 0.13, 0.01)} m={M.stripe} p={[-7.6 + i * 1.9, y, 9.4]} castShadow={false} />)}
      <Part geo={rbox(0.36, 0.02, 4.4, 0.01)} m={M.stripe} p={[11.25, y, -3.1]} castShadow={false} />
    </>
  )
}

/**
 * Les flaques de la chaussée et leur reflet de ciel de jour, fondus en deux maillages (un par matériau) au lieu de dix : la laverie était
 * au-dessus de son budget de tracés (2026-12-02). Chaque plan garde la place, la rotation et les UV qu'il avait en mesh séparé.
 */
function Puddles() {
  const { water, sky } = useMemo(() => {
    const flat = (w: number, d: number, p: [number, number, number], ry: number) => {
      const g = new PlaneGeometry(w, d)
      g.applyMatrix4(new Matrix4().compose(new Vector3(...p), new Quaternion().setFromEuler(new Euler(-Math.PI / 2, 0, ry)), new Vector3(1, 1, 1)))
      return g
    }
    const gs = PUDDLES.map(([px, py, pz, w, d, ry]) => flat(w, d, [px, py, pz], ry))
    const ss = PUDDLES.map(([px, py, pz, w, d]) => flat(Math.min(w, d) * 0.42, Math.min(2.4, Math.max(w, d) * 0.8), [px, py + 0.012, pz], Math.PI / 4))
    const out = { water: mergeGeometries(gs, false)!, sky: mergeGeometries(ss, false)! }
    gs.concat(ss).forEach((g) => g.dispose())
    return out
  }, [])
  useEffect(() => () => { water.dispose(); sky.dispose() }, [water, sky])
  return (
    <>
      <mesh geometry={water} material={M.puddle} raycast={noRay} />
      {/* le reflet du ciel de jour dans l'eau : une raie claire par flaque, verticale à l'écran */}
      <mesh geometry={sky} material={M.streakSky} renderOrder={3} raycast={noRay} />
    </>
  )
}

/** Le soir, le réverbère, la boutique voisine et les fenêtres s'allument. */
function Evening() {
  useFrame(() => {
    const n = smooth(mood.night), k = Math.min(1, n + mood.rain * 0.3)
    M.lit.emissiveIntensity = 0.15 + k * 1.4
    M.shop.emissiveIntensity = 0.1 + k * 0.85
    M.glow.opacity = k * 0.9
    M.pool.opacity = k * 0.5
    M.streak.opacity = k * 0.95
    M.streakCool.opacity = k * 0.7
    M.streakShop.opacity = k * 0.6
    M.spill.opacity = k * 0.3
    // de nuit, le sol mouillé et les marquages se détachent de l'asphalte : l'eau prend le ciel, la peinture blanche accroche la lumière
    M.puddle.emissiveIntensity = k * 0.3
    M.stripe.emissiveIntensity = k * 0.16
    M.puddle.color.setHex(0x6c8092).lerp(PUDDLE_NIGHT, k)
    M.puddle.opacity = 0.62 + k * 0.13
    M.streakSky.opacity = (1 - k) * 0.5
    for (const m of P.facade) m.emissiveIntensity = 0.04 + n * 0.55
    P.dormerGlass.emissiveIntensity = n * 1.3
  })
  return null
}

export function Surroundings() {
  return (
    <>
      <SkyFadeClock room={laundromat} />
      <Evening />
      <DressingLife />
      {/* la chaussée partout, le trottoir autour de la laverie et de ses voisins */}
      <mesh position={[0, ROAD, 0]} rotation-x={-Math.PI / 2} material={M.road} receiveShadow raycast={noRay}><planeGeometry args={[34, 34]} /></mesh>
      <Static>
        <Part geo={worldUV(rbox(16.2, 0.16, 11.5, 0.05), 1)} m={M.slab} p={[-1.9, SIDEWALK - 0.08, 0.25]} castShadow={false} />
        <Part geo={rbox(16.3, 0.18, 0.18, 0.05)} m={M.curb} p={[-1.9, SIDEWALK - 0.08, -5.5]} castShadow={false} />
        <Part geo={rbox(16.5, 0.18, 0.18, 0.05)} m={M.curb} p={[-1.9, SIDEWALK - 0.08, 6.0]} castShadow={false} />
        <Part geo={rbox(0.18, 0.18, 11.6, 0.05)} m={M.curb} p={[6.2, SIDEWALK - 0.08, 0.25]} castShadow={false} />
        <Crosswalk />
        <Markings />
        <Gutter />
        {/* la grille de fonte au pied du platane (le platane est dans StreetProps) */}
        {ground(M.grate, 0.7, 0.7, 1, [5.85, SIDEWALK + 0.008, 0])}
        <StreetProps />
        {/* l'immeuble voisin à gauche, sa boutique éclairée au rez-de-chaussée ; l'immeuble d'en face, de l'autre côté de la rue */}
        <Block x0={-9.6} x1={-3.8} z0={-3.6} z1={3.4} wall={3.2} top={4.9} s={1} shift={0.25} dormers={[3, 3]} lowBalcony={false} />
        {/* en face : plus bas, plus loin et moins large que le voisin, pour ne pas fermer le coin en haut à droite */}
        <Block x0={2.8} x1={10.5} z0={-15.5} z1={-8.2} wall={3.0} top={4.6} s={2} shift={0.2} dormers={[3, 3]} lowBalcony={false} />
        <Block x0={-9.6} x1={-3.9} z0={-10.6} z1={-3.9} wall={2.9} top={4.3} s={0} shift={0.8} dormers={[3, 3]} lowBalcony={false} />
        <Block x0={-8.4} x1={2.2} z0={-17} z1={-10.4} wall={2.8} top={4.5} s={1} shift={0.6} dormers={[4, 2]} lowBalcony={false} />
        <group position={[-6.7, SIDEWALK, 3.42]}>
          <Part geo={rbox(4.2, 2.5, 0.06, 0.03)} m={M.iron} p={[0, 1.25, 0.02]} castShadow={false} />
          <mesh material={M.shop} position={[0, 1.2, 0.055]} raycast={noRay}><planeGeometry args={[3.7, 2.0]} /></mesh>
          <Part geo={rbox(4.4, 0.08, 0.9, 0.03)} m={M.green} p={[0, 2.55, 0.45]} rotation-x={0.25} castShadow={false} />
        </group>
        <Dressing />
        <StreetLamp x={5.5} z={-4.6} />
        {/* un second réverbère au bout du trottoir de la fleuriste, et la colonne Morris devant la vitrine de la laverie */}
        <StreetLamp x={-9.4} z={5.3} />
        <Morris at={[-3.9, SIDEWALK, 4.75]} green={M.green} lit={M.lit} red={M.red} stripe={M.stripe} />
      </Static>
      {/* la fenêtre au piano de l'immeuble d'en face : interactive (son windowpiano), donc hors du <Static> */}
      <PianoWindow at={[-3.2, 1.68, -10.35]} />
      {/* les voitures de la rue de droite : celle qui attend est interactive (son wetroad), donc hors du <Static> */}
      <WetRoad />
      {/* les enseignes au néon de la façade d'en face, et la passante au parapluie qui longe la vitrine de loin en loin */}
      <Neon />
      <Walker />
      <sprite position={[-8.95, SIDEWALK + 3.35, 5.3]} scale={1.4} material={M.glow} raycast={noRay} renderOrder={4} />
      <sprite position={[5.95, SIDEWALK + 3.35, -4.6]} scale={1.4} material={M.glow} raycast={noRay} renderOrder={4} />
      <mesh position={[5.95, SIDEWALK + 0.01, -4.6]} rotation-x={-Math.PI / 2} material={M.pool} renderOrder={3} raycast={noRay}><planeGeometry args={[3.6, 3.6]} /></mesh>
      {/* la vitrine du fleuriste étale sa lueur chaude sur le trottoir : un peu de chaleur contre le bleu de la laverie */}
      <mesh position={[-6.7, SIDEWALK + 0.02, 4.7]} rotation-x={-Math.PI / 2} material={M.pool} renderOrder={3} raycast={noRay}><planeGeometry args={[5.4, 2.8]} /></mesh>
      {/* les flaques de la chaussée (celles qui portent un reflet sont allongées dans le sens de la raie : l'axe de l'écran est la diagonale) */}
      <Puddles />
      {/* le reflet du réverbère (dans la flaque de la rue de droite), celui de la vitrine de la laverie, celui de la boutique voisine */}
      <mesh material={M.streak} position={[9.4, ROAD + 0.05, 0.2]} rotation={[-Math.PI / 2, 0, Math.PI / 4]} renderOrder={3} raycast={noRay}><planeGeometry args={[0.95, 3.2]} /></mesh>
      <mesh material={M.streakCool} position={[-2.6, ROAD + 0.04, 7.9]} rotation={[-Math.PI / 2, 0, Math.PI / 4]} renderOrder={3} raycast={noRay}><planeGeometry args={[0.85, 2.7]} /></mesh>
      <mesh material={M.streakShop} position={[-6.4, ROAD + 0.04, 8.1]} rotation={[-Math.PI / 2, 0, Math.PI / 4]} renderOrder={3} raycast={noRay}><planeGeometry args={[0.75, 2.4]} /></mesh>
      {/* la lumière de la laverie qui s'étale sur l'asphalte mouillé devant elle */}
      <mesh material={M.spill} position={[0.6, ROAD + 0.025, 8.0]} rotation-x={-Math.PI / 2} renderOrder={2} raycast={noRay}><planeGeometry args={[6.5, 3.2]} /></mesh>
      <OutdoorPrecip ground={(x, z) => (x < 6.2 && z > -5.5 && z < 6 && x > -10 ? SIDEWALK : ROAD)} area={[-13, 13, -12, 12]} />
    </>
  )
}
