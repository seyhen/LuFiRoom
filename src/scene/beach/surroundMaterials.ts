import { AdditiveBlending, DoubleSide, MeshBasicMaterial, MeshStandardMaterial } from 'three'
import { far, gummy } from '../materials'
import { SNOW, snowTop } from '../snowTop'
import { sway } from './sway'
import { glintTex, isleFade, lace, rippleTex, sandTex, waveTex } from './surroundTex'

// Les matériaux du décor autour du bungalow : sable, eau (écume, paillettes, ronds de pluie), herbes des dunes, lanterne du ponton.
// Les palmiers, les rochers, le ponton et les îles ont leurs matières dans models.ts.

/**
 * Le sol de l'île : le sable vient des couleurs de sommets, son grain d'une texture ; sous la neige il blanchit là où `land` vaut 1
 * (pas sur la mer, qui garde ses couleurs). `alphaMap` : le fondu des bords dans le ciel. On garde ce fondu transparent plutôt que
 * `skyFade` : le voile de pluie et la pluie peints derrière le canvas (`WeatherSky`) restent visibles à travers le bord de l'île.
 */
function ground() {
  const m = new MeshStandardMaterial({ map: sandTex, alphaMap: isleFade, vertexColors: true, transparent: true, roughness: 0.92, metalness: 0 })
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uSnow = SNOW.uSnow
    sh.uniforms.uSnowColor = SNOW.uSnowColor
    sh.uniforms.uUp = SNOW.uUp
    sh.uniforms.uSnowGlow = SNOW.uSnowGlow
    sh.vertexShader = sh.vertexShader
      .replace('void main() {', 'attribute float land;\nvarying float vLand;\nvoid main() {\n  vLand = land;')
    sh.fragmentShader = sh.fragmentShader
      .replace('void main() {', 'uniform float uSnow;\nuniform float uSnowGlow;\nuniform vec3 uSnowColor;\nuniform vec3 uUp;\nvarying float vLand;\nvoid main() {')
      .replace(
        '#include <normal_fragment_maps>',
        `#include <normal_fragment_maps>
        float snowMask = uSnow * smoothstep(0.55, 0.9, vLand) * smoothstep(0.3, 0.75, dot(normal, uUp));
        diffuseColor.rgb = mix(diffuseColor.rgb, uSnowColor, snowMask * 0.92);`,
      )
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n        totalEmissiveRadiance += uSnowColor * snowMask * uSnowGlow;')
  }
  m.customProgramCacheKey = () => 'beachGround'
  return m
}

const basic = (o: ConstructorParameters<typeof MeshBasicMaterial>[0]) => new MeshBasicMaterial({ transparent: true, depthWrite: false, ...o })

export const S = {
  ground: ground(),
  // l'eau : des vagues qui défilent, la dentelle du bord, les paillettes, les ronds de pluie (toutes sans lumière, teintées à chaque image)
  wave: basic({ map: waveTex, vertexColors: true, opacity: 1 }),
  lace: basic({ map: lace, vertexColors: true }),
  glint: basic({ map: glintTex, alphaMap: isleFade, blending: AdditiveBlending, opacity: 0.5 }),
  ripple: basic({ map: rippleTex, alphaMap: isleFade, opacity: 0 }),
  foamRing: basic({ color: 0xffffff, opacity: 0.8 }),
  /** Le verre de la lanterne du ponton, qui s'allume le soir. */
  lantern: gummy(0xffe9c0, { roughness: 0.3, clearcoat: 0.6, emissive: 0xffb050, emissiveIntensity: 0 }),
  grass: sway(snowTop(far(0xffffff, { vertexColors: true, roughness: 0.7, clearcoat: 0.1, side: DoubleSide }), 0.9), 0.12),
}
