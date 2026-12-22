import { useEffect, useMemo } from 'react'
import { NoColorSpace, PlaneGeometry } from 'three'
import { useGlbSkin, useNightGlow } from '../../glb'
import { far } from '../../materials'
import { canvasTex } from '../../paint'
import { Part, SPH, noRay, type V3 } from '../../parts'
import { skyFade } from '../../outdoor'
import { F } from './Zakkyo'

// La street food autour de la ruelle : des étals de rue (yatai) alignés sur les trottoirs, sous leurs lanternes rouges, avec leur
// auvent à rayures, leurs noren, leur enseigne en kana et ce qu'on y cuit : takoyaki, yakitori, taiyaki, oden.

const JP = '"Yu Gothic","Hiragino Sans","Meiryo","Noto Sans JP","Noto Sans CJK JP",sans-serif'
export type Food = 'takoyaki' | 'yakitori' | 'taiyaki' | 'oden'
const WORDS: [Food, string, string][] = [['takoyaki', 'たこ焼', '#b02a3c'], ['yakitori', '焼き鳥', '#1c1c24'], ['taiyaki', 'たい焼き', '#2a4a8a'], ['oden', 'おでん', '#c8641e']]

/** L'atlas des quatre enseignes (une ligne chacune). `glow` : les lettres seules, sur noir. */
const atlas = (glow: boolean) =>
  canvasTex(256, 4 * 64, (x) => {
    x.fillStyle = '#000'; x.fillRect(0, 0, 256, 256)
    x.textAlign = 'center'; x.textBaseline = 'middle'
    WORDS.forEach(([, w, bg], i) => {
      x.fillStyle = glow ? '#000' : bg; x.fillRect(0, i * 64, 256, 64)
      x.strokeStyle = glow ? '#ffe9b0' : 'rgba(255,240,210,.7)'; x.lineWidth = 3; x.strokeRect(5, i * 64 + 5, 246, 54)
      x.fillStyle = '#fff2d6'; x.font = `bold 40px ${JP}`; x.fillText(w, 128, i * 64 + 34)
    })
  })

export const S = {
  sign: skyFade(far(0xffffff, { map: atlas(false), emissiveMap: atlas(true), emissive: 0xffffff, emissiveIntensity: 0.5, roughness: 0.6 }), F),
  wood: skyFade(far(0x5a3a2a, { roughness: 0.6, clearcoat: 0.2 }), F),
  woodPale: skyFade(far(0xc89a68, { roughness: 0.55, clearcoat: 0.2 }), F),
  steel: skyFade(far(0xb8bec8, { roughness: 0.3, clearcoat: 0.7, metalness: 0.2 }), F),
  iron: skyFade(far(0x26242e, { roughness: 0.5, clearcoat: 0.3 }), F),
  red: skyFade(far(0xd6334f, { roughness: 0.6 }), F),
  indigo: skyFade(far(0x27358c, { roughness: 0.8 }), F),
  cream: skyFade(far(0xf2e8d2, { roughness: 0.7 }), F),
  lantern: skyFade(far(0xe0402e, { roughness: 0.6, emissive: 0xff5a2a, emissiveIntensity: 0.4 }), F),
  coals: skyFade(far(0x3a1a10, { roughness: 0.8, emissive: 0xff5a1e, emissiveIntensity: 0.6 }), F),
  takoyaki: skyFade(far(0xb4722e, { roughness: 0.55, clearcoat: 0.4 }), F),
  batter: skyFade(far(0xe8c878, { roughness: 0.6 }), F),
  taiyaki: skyFade(far(0xd8923a, { roughness: 0.5, clearcoat: 0.4 }), F),
  meat: skyFade(far(0x9a5a30, { roughness: 0.5, clearcoat: 0.4 }), F),
  broth: skyFade(far(0xc98a3c, { roughness: 0.2, clearcoat: 0.9, emissive: 0xc98a3c, emissiveIntensity: 0.25 }), F),
  white: skyFade(far(0xf6f0e4, { roughness: 0.4, clearcoat: 0.5 }), F),
}
const WALK = -0.3
/** Où sont les étals : le trottoir de gauche (face à la rue, +x) et celui du fond à droite (face à +z). */
export const STALLS: { p: V3; ry: number; kind: Food }[] = [
  { p: [-3.15, WALK, 5.5], ry: Math.PI / 2, kind: 'takoyaki' }, { p: [-3.15, WALK, 7.2], ry: Math.PI / 2, kind: 'oden' }, { p: [-3.15, WALK, 8.9], ry: Math.PI / 2, kind: 'taiyaki' },
  { p: [6.3, WALK, -4.3], ry: 0, kind: 'yakitori' }, { p: [8.1, WALK, -4.3], ry: 0, kind: 'takoyaki' },
]
/** Les lanternes des étals dans le monde (pour leurs halos). */
export const stallLanterns = (): V3[] => STALLS.flatMap(({ p, ry }) => [-0.7, 0.7].map((x): V3 => [p[0] + x * Math.cos(ry) + 0.42 * Math.sin(ry), p[1] + 1.78, p[2] - x * Math.sin(ry) + 0.42 * Math.cos(ry)]))

const signGeo = (k: number) => {
  const g = new PlaneGeometry(0.9, 0.24), uv = g.attributes.uv
  for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i), (3 - k + uv.getY(i)) / 4)
  return g
}
const SIGN_GEO = WORDS.map((_, k) => signGeo(k))

/** Un étal de rue, face à +z : comptoir, quatre montants, auvent à rayures, noren, enseigne, deux lanternes, et ce qu'on y cuit. `p` est le sol. */
export function Stall({ p, ry = 0, kind }: { p: V3; ry?: number; kind: Food }) {
  const k = WORDS.findIndex(([f]) => f === kind)
  return (
    <group position={p} rotation-y={ry}>
      {/* le comptoir, les montants, l'auvent, les noren, le caisson de l'enseigne, les culots des lanternes et ce qu'on y cuit sont dans le
          modèle Blender `stalls` (les cinq étals et le scooter, `StallsModel`) ; ici l'enseigne peinte et le papier des lanternes */}
      <mesh geometry={SIGN_GEO[k]} material={S.sign} position={[0, 1.37, 0.46]} raycast={noRay} />
      {[-0.7, 0.7].map((x) => (
        <Part key={x} geo={SPH} m={S.lantern} scale={[0.1, 0.13, 0.1]} p={[x, 1.78, 0.42]} castShadow={false} />
      ))}
    </group>
  )
}

/** Les cinq étals et le scooter garé : un seul modèle Blender cuit (`stalls`, repère du monde), fondu dans le ciel comme le reste du dehors. */
export function StallsModel() {
  const [geo, m] = useOutModel('stalls')
  return <Part geo={geo} m={m} castShadow={false} />
}

/** Un modèle cuit du dehors : texture et normal map cuites, matériau léger fondu dans le ciel (`skyFade`), lueur de sa propre couleur la nuit. */
export function useOutModel(name: string) {
  const { geo, map, normalMap } = useGlbSkin('market', name)
  const m = useMemo(() => {
    if (map && map.colorSpace !== NoColorSpace) {
      map.colorSpace = NoColorSpace
      map.needsUpdate = true
    }
    return skyFade(far(0xffffff, { map, normalMap, vertexColors: !map, roughness: 0.55, ...(map ? { emissive: 0xffffff, emissiveMap: map, emissiveIntensity: 0 } : {}) }), F)
  }, [map, normalMap])
  useEffect(() => () => m.dispose(), [m])
  useNightGlow(m, 0.04, 0.3)
  return [geo, m] as const
}
