import type { Material } from 'three'

/** Le vent : le temps et la force (1 par beau temps, plus fort sous l'orage), lus par les palmes et les herbes. <Surroundings> les tient à jour. */
export const WIND = { uTime: { value: 0 }, uWind: { value: 1 } }

/**
 * Fait osciller un matériau de feuillage dans le vent, sans rien recalculer côté CPU : le sommet se déplace d'autant plus que sa
 * coordonnée v (le long de la palme, de la tige vers la pointe) est grande. La phase vient de la position, donc deux palmes
 * ne battent pas ensemble. S'applique APRÈS `snowTop` (`sway(snowTop(m))`) : `snowTop` remplace le `onBeforeCompile` qu'il trouve,
 * alors que `sway` garde le précédent.
 */
export function sway<T extends Material>(m: T, amp = 0.1): T {
  const prev = m.onBeforeCompile
  m.onBeforeCompile = (sh, r) => {
    prev?.call(m, sh, r)
    sh.uniforms.uTime = WIND.uTime
    sh.uniforms.uWind = WIND.uWind
    sh.vertexShader = sh.vertexShader
      .replace('void main() {', 'uniform float uTime;\nuniform float uWind;\nvoid main() {')
      .replace(
        '#include <begin_vertex>',
        `#include <begin_vertex>
        {
          float k = pow(clamp(uv.y, 0.0, 1.0), 1.5) * uWind * ${amp.toFixed(3)};
          float ph = uTime * 1.7 + transformed.x * 0.9 + transformed.z * 0.7;
          transformed.y += sin(ph) * k * 0.7;
          transformed.x += sin(ph * 0.8 + 1.3) * k;
          transformed.z += cos(ph * 0.7) * k * 0.6;
        }`,
      )
  }
  const key = m.customProgramCacheKey
  m.customProgramCacheKey = () => `${key.call(m)}sway${amp}`
  return m
}
