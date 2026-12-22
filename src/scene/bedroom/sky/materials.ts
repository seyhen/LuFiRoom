import { Color, MeshBasicMaterial, MeshStandardMaterial } from 'three'
import { SNOW } from '../../snowTop'
import { far, skin } from '../../materials'
import { vertexGlow } from '../materials'

/** Les matériaux du décor du dehors (nuages, arc-en-ciel, jouets de ciel, îlot du village). Les couleurs qui suivent le jour sont réglées dans Surroundings.tsx. */
export const K = {
  /** Nuage : blanc rosé, la teinte du jour, de la nuit et de la pluie se règle à l'image. */
  cloud: far(0xffffff, { vertexColors: true, roughness: 0.95, emissive: 0xfff3fb, emissiveIntensity: 0.22 }),
  rainbow: skin({ roughness: 0.6, clearcoat: 0.3, transparent: true, opacity: 0.9, emissive: 0xffffff, emissiveIntensity: 0.1 }),
  /** Peluches de ciel : un matériau par couleur de peluche (la couleur de la lune vient de ses sommets). */
  moon: vertexGlow(skin({ roughness: 0.82, clearcoat: 0.08, emissive: 0xffffff, emissiveIntensity: 0.14 })),
  starButter: far(0xf6d071, { vertexColors: true, roughness: 0.82, emissive: 0xf6d071, emissiveIntensity: 0.12 }),
  starPink: far(0xf6aec6, { vertexColors: true, roughness: 0.82, emissive: 0xf6aec6, emissiveIntensity: 0.12 }),
  starMint: far(0x93dcc8, { vertexColors: true, roughness: 0.82, emissive: 0x93dcc8, emissiveIntensity: 0.12 }),
  starLilac: far(0xc3b1ee, { vertexColors: true, roughness: 0.82, emissive: 0xc3b1ee, emissiveIntensity: 0.12 }),
  balloonPink: far(0xf6aec6, { roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.15 }),
  balloonMint: far(0x93dcc8, { roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.15 }),
  balloonButter: far(0xf6d071, { roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.15 }),
  thread: far(0xfff3e6, { roughness: 0.7, clearcoat: 0.1 }),
  // l'îlot du village : toutes ses teintes viennent des sommets, seules ses fenêtres (qui s'allument la nuit) ont leur matériau
  toy: vertexGlow(far(0xffffff, { vertexColors: true, roughness: 0.62, emissive: 0xffffff, emissiveIntensity: 0.05 })),
  win: new MeshStandardMaterial({ color: 0xd8cfe8, emissive: 0xffd596, emissiveIntensity: 0, roughness: 0.5 }),
  rain: new MeshBasicMaterial({ color: 0xdfe6ff, transparent: true, opacity: 0, depthWrite: false }),
}

export const CLOUD = {
  day: new Color(0xe9e1f1), night: new Color(0xaaa4e0), rain: new Color(0xc9c3de), storm: new Color(0x8d89a8),
  emDay: new Color(0xdccfeb), emNight: new Color(0x7a74c4),
}

/**
 * L'ombrage des nuages : un dégradé par pixel (le dessus garde sa couleur, le dessous se teinte de lilas, sans dépendre des teintes
 * de chaque boule) et un liseré lumineux au bord des silhouettes, comme un nuage éclairé par derrière. `CLOUD_LOOK` se règle à
 * l'image (Surroundings.tsx) : plus doré le jour, plus froid et plus discret la nuit.
 */
export const CLOUD_LOOK = { uCloudUnder: { value: new Color(0xd9cff2) }, uCloudRim: { value: new Color(0xfff2e6) }, uCloudRimK: { value: 0.3 } }
K.cloud.onBeforeCompile = (sh) => {
  Object.assign(sh.uniforms, CLOUD_LOOK, { uUp: SNOW.uUp })
  sh.fragmentShader = sh.fragmentShader
    .replace('void main() {', 'uniform vec3 uCloudUnder;\nuniform vec3 uCloudRim;\nuniform float uCloudRimK;\nuniform vec3 uUp;\nvoid main() {')
    .replace(
      '#include <emissivemap_fragment>',
      `#include <emissivemap_fragment>
      {
        float up_ = dot( normal, uUp );
        diffuseColor.rgb *= mix( uCloudUnder, vec3( 1.0 ), smoothstep( -0.55, 0.65, up_ ) );
        vec3 vd_ = isOrthographic ? vec3( 0.0, 0.0, 1.0 ) : normalize( vViewPosition );
        float rim_ = pow( 1.0 - saturate( dot( normal, vd_ ) ), 2.6 ) * smoothstep( -0.3, 0.5, up_ );
        totalEmissiveRadiance += uCloudRim * rim_ * uCloudRimK;
      }`,
    )
}
K.cloud.customProgramCacheKey = () => 'bedroom-cloud-look'
