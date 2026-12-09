import { useEffect, useMemo } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import { DepthTexture, HalfFloatType, LinearFilter, NearestFilter, ShaderMaterial, UnsignedIntType, Vector2, WebGLRenderTarget, type OrthographicCamera } from 'three'
import { FullScreenQuad } from 'three/examples/jsm/postprocessing/Pass.js'
import type { DayNight, Grade, Room } from '../rooms/types'
import { smooth } from '../math'
import { mood } from './anim'

// Le rendu « maquette miniature » : la pièce comme une maquette photographiée de près.
//
// 1. La scène se dessine dans une cible multiéchantillonnée (l'anticrénelage du canvas est coupé) qui garde sa profondeur.
// 2. Occlusion ambiante (à deux échelles : les plis, puis l'ombre de contact au pied des meubles), à mi-résolution, depuis la seule profondeur : la caméra est orthographique, la profondeur est linéaire et la
//    position d'un pixel se lit directement. 12 échantillons (les mêmes sur ordinateur et téléphone) tournés selon une matrice de Bayer 4 × 4, lissés à
//    l'écran sur 4 × 4 en respectant les bords : les coins, le dessous des meubles et les contacts s'assombrissent doucement.
//    La même passe écrit le « lointain » de chaque pixel : 0 dans la pièce et ses abords, 1 loin dehors.
// 3. Flou de profondeur : une copie floue à mi-résolution, mêlée au lointain. La pièce reste nette, le dehors s'adoucit.
// 4. Halo : ce qui brille (lampes, fenêtres, flammes, guirlandes) rayonne, surtout la nuit (quart de résolution).
// 5. Grain de photo très fin (il casse les bandes des dégradés).
// 6. Étalonnage filmique de la pièce et de ses abords : saturation, ombres relevées et froides, lumières dorées, contraste en S.
//    Le lointain n'est pas étalonné : il se fond dans le ciel CSS (skyFade), qui doit le rejoindre sans couture.
// Tout est en couleurs prémultipliées (le canvas est transparent sur le ciel CSS) : un halo sur le ciel s'y ajoute comme une lumière.
//
// `?brut` dans l'adresse : sans ce rendu (comparaison). Sans carte graphique, le rendu simple aussi (voir `rawRender`).

/** L'étalonnage commun, de jour puis de nuit (chaque pièce peut le changer : `grade` de sa fiche). */
export const GRADE: Record<keyof Grade, DayNight<number>> = {
  warm: [0.55, 0.75],
  contrast: [0.2, 0.22],
  sat: [1.1, 1.06],
  lift: [0.025, 0.035],
  bloom: [0.08, 0.7],
  threshold: [0.93, 0.8],
  dof: [0.75, 0.7],
  ao: [1.3, 1.1],
}

/**
 * Sans carte graphique (rendu logiciel : SwiftShader, llvmpipe), la maquette coûterait plusieurs secondes par image : le rendu simple
 * prend le relais (c'est aussi le cas du test de fumée et des captures, sauf `?maquette` dans l'adresse, qui force la maquette).
 */
const softwareGL = (() => {
  try {
    const c = document.createElement('canvas'), g = (c.getContext('webgl2') ?? c.getContext('webgl')) as WebGLRenderingContext | null
    if (!g) return false
    const ext = g.getExtension('WEBGL_debug_renderer_info'), r = ext ? String(g.getParameter(ext.UNMASKED_RENDERER_WEBGL)) : ''
    g.getExtension('WEBGL_lose_context')?.loseContext()
    return /swiftshader|llvmpipe|software/i.test(r)
  } catch {
    return false
  }
})()
export const rawRender = /[?&]brut\b/.test(location.search) || (softwareGL && !/[?&]maquette\b/.test(location.search))

const VERT = /* glsl */ `varying vec2 vUv;
void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }`

const AO_FRAG = /* glsl */ `
uniform sampler2D tDepth;
uniform vec2 uTexel;      // un pixel de la profondeur (pleine résolution)
uniform vec4 uFrustum;    // gauche, droite, bas, haut de la caméra
uniform float uNear, uFar, uRadius, uStrength;
uniform mat4 uCamWorld;
varying vec2 vUv;

vec3 viewPos(vec2 uv) {
  float d = texture2D(tDepth, uv).x;
  return vec3(mix(uFrustum.x, uFrustum.y, uv.x), mix(uFrustum.z, uFrustum.w, uv.y), -(uNear + d * (uFar - uNear)));
}

float bayer(vec2 p) {
  vec2 q = mod(floor(p), 4.0);
  int i = int(q.x + q.y * 4.0);
  float b[16];
  b[0]=0.;b[1]=8.;b[2]=2.;b[3]=10.;b[4]=12.;b[5]=4.;b[6]=14.;b[7]=6.;b[8]=3.;b[9]=11.;b[10]=1.;b[11]=9.;b[12]=15.;b[13]=7.;b[14]=13.;b[15]=5.;
  for (int k = 0; k < 16; k++) if (k == i) return b[k] / 16.0;
  return 0.0;
}

void main() {
  float d = texture2D(tDepth, vUv).x;
  vec3 p = viewPos(vUv);
  if (d >= 0.9999) { gl_FragColor = vec4(1.0, p.z + 40.0, 1.0, 1.0); return; }
  vec3 wp = (uCamWorld * vec4(p, 1.0)).xyz;
  float dist = length(wp.xz);
  // le lointain : net jusqu'à 6,5 m du centre (la pièce et ses abords, les façades voisines), flou complet à 13 m
  float far = smoothstep(6.5, 13.0, dist);
  // l'occlusion s'éteint plus tôt : le dehors se fond dans le ciel, il n'y garde pas d'auréole sombre
  float fade = 1.0 - smoothstep(4.6, 6.8, dist);
  if (fade <= 0.0) { gl_FragColor = vec4(1.0, p.z + 40.0, far, 1.0); return; }
  vec3 r = viewPos(vUv + vec2(uTexel.x, 0.0)) - p, l = p - viewPos(vUv - vec2(uTexel.x, 0.0));
  vec3 u = viewPos(vUv + vec2(0.0, uTexel.y)) - p, b = p - viewPos(vUv - vec2(0.0, uTexel.y));
  vec3 n = normalize(cross(abs(r.z) < abs(l.z) ? r : l, abs(u.z) < abs(b.z) ? u : b));
  if (n.z < 0.0) n = -n;
  vec2 span = vec2(uFrustum.y - uFrustum.x, uFrustum.w - uFrustum.z);
  float a0 = bayer(gl_FragCoord.xy) * 6.2831853;
  float occ = 0.0;
  for (int i = 0; i < SAMPLES; i++) {
    float fi = float(i) + 0.5;
    float a = a0 + fi * 2.3999632; // angle d'or
    float rad = uRadius * sqrt(fi / float(SAMPLES));
    vec3 s = viewPos(vUv + vec2(cos(a), sin(a)) * rad / span) - p;
    float len = length(s);
    occ += max(0.0, dot(s, n) / (len + 1e-4) - 0.12) * (1.0 - smoothstep(uRadius * 0.7, uRadius * 1.5, len));
  }
  // La seconde échelle, plus large (2,4 fois), moitié moins d'échantillons : l'ombre de contact au pied des meubles. Le sol à côté d'un lit, sous une
  // table, au pied d'un pot s'assombrit sur un mètre, ce que le premier rayon (les coins, les plis) ne voit pas ; le lit ne flotte plus.
  float occ2 = 0.0;
  float R2 = uRadius * 2.8;
  for (int i = 0; i < SAMPLES / 2; i++) {
    float fi = float(i) + 0.5;
    float a = a0 + 1.3 + fi * 2.3999632;
    float rad = R2 * sqrt(fi / float(SAMPLES / 2));
    vec3 s = viewPos(vUv + vec2(cos(a), sin(a)) * rad / span) - p;
    float len = length(s);
    occ2 += max(0.0, dot(s, n) / (len + 1e-4) - 0.2) * (1.0 - smoothstep(R2 * 0.7, R2 * 1.4, len));
  }
  float ao = 1.0 - uStrength * fade * (occ / float(SAMPLES) + 1.1 * occ2 / float(SAMPLES / 2));
  gl_FragColor = vec4(clamp(ao, 0.0, 1.0), p.z + 40.0, far, 1.0);
}`

// Flou gaussien séparable (9 points en 3 lectures bilinéaires de chaque côté).
const BLUR_FRAG = /* glsl */ `
uniform sampler2D tSrc;
uniform vec2 uDir;
varying vec2 vUv;
void main() {
  vec4 c = texture2D(tSrc, vUv) * 0.2270270;
  c += (texture2D(tSrc, vUv + uDir * 1.3846154) + texture2D(tSrc, vUv - uDir * 1.3846154)) * 0.3162162;
  c += (texture2D(tSrc, vUv + uDir * 3.2307692) + texture2D(tSrc, vUv - uDir * 3.2307692)) * 0.0702703;
  gl_FragColor = c;
}`

// Ce qui brille, au quart de la résolution (moyenne de 4 × 4 pixels, puis seuil doux).
const BRIGHT_FRAG = /* glsl */ `
uniform sampler2D tSrc;
uniform vec2 uTexel;
uniform float uThreshold;
varying vec2 vUv;
void main() {
  vec4 c = 0.25 * (texture2D(tSrc, vUv + uTexel * vec2(-1.0, -1.0)) + texture2D(tSrc, vUv + uTexel * vec2(1.0, -1.0))
    + texture2D(tSrc, vUv + uTexel * vec2(-1.0, 1.0)) + texture2D(tSrc, vUv + uTexel * vec2(1.0, 1.0)));
  float l = max(c.r, max(c.g, c.b));
  gl_FragColor = vec4(c.rgb * smoothstep(uThreshold, uThreshold + 0.18, l), 1.0);
}`

const OUT_FRAG = /* glsl */ `
uniform sampler2D tColor, tAO, tDof, tBloom;
uniform vec2 uAOTexel;
uniform float uDof, uBloom, uWarm, uContrast, uSat, uLift, uGrain, uTime;
varying vec2 vUv;

vec3 grade(vec3 x) {
  float l = dot(x, vec3(0.2126, 0.7152, 0.0722));
  x = mix(vec3(l), x, uSat);
  // ombres relevées, un peu froides
  x = x * (1.0 - uLift) + uLift * vec3(0.82, 0.9, 1.15);
  // lumières dorées, ombres bleutées
  vec3 hi = vec3(1.0 + 0.07 * uWarm, 1.0 + 0.015 * uWarm, 1.0 - 0.08 * uWarm);
  vec3 lo = vec3(1.0 - 0.05 * uWarm, 1.0 - 0.01 * uWarm, 1.0 + 0.07 * uWarm);
  x *= mix(lo, hi, smoothstep(0.12, 0.8, l));
  x = clamp(x, 0.0, 1.0);
  return mix(x, x * x * (3.0 - 2.0 * x), uContrast);
}

void main() {
  vec4 c = texture2D(tColor, vUv);
  vec4 a0 = texture2D(tAO, vUv);
  float s = 0.0, w = 0.0, fs = 0.0;
  for (int y = 0; y < 4; y++) for (int x = 0; x < 4; x++) {
    vec3 t = texture2D(tAO, vUv + (vec2(float(x), float(y)) - 1.5) * uAOTexel).rgb;
    // la profondeur est stockée en demi-précision (pas de 0,03 vers 40) : sans marge, ses marches faisaient des traînées dans le dégradé d'ombre
    float k = exp(-max(0.0, abs(t.g - a0.g) - 0.07) * 8.0);
    s += t.r * k;
    fs += t.b * k;
    w += k;
  }
  // le masque du lointain est lissé comme l'occlusion : à demi-résolution, il changeait d'un pixel à l'autre et le flou rayait les surfaces
  float far = w > 0.0 ? fs / w : a0.b;
  // le flou d'abord, l'occlusion ensuite : l'inverse laissait le détail de l'occlusion rayer les surfaces qui se fondent dans le flou
  c = mix(c, texture2D(tDof, vUv), far * uDof);
  c.rgb *= w > 0.0 ? s / w : 1.0;
  if (c.a > 0.002) c.rgb = mix(c.rgb, grade(c.rgb / c.a) * c.a, 1.0 - far);
  c.rgb += texture2D(tBloom, vUv).rgb * uBloom;
  // un grain de photo, très fin, qui bouge : il casse aussi les bandes des dégradés (lumière d'une lampe sur un mur)
  float n = fract(sin(dot(gl_FragCoord.xy + fract(uTime * 7.13) * 91.7, vec2(12.9898, 78.233))) * 43758.5453) - 0.5;
  c.rgb += n * uGrain * c.a * (1.0 - far);
  gl_FragColor = c;
}`

const size = new Vector2()
const pick = (g: Partial<Record<keyof Grade, DayNight<number>>> | undefined, k: keyof Grade, e: number) => {
  const [d, n] = g?.[k] ?? GRADE[k]
  return d + (n - d) * e
}

/** Remplace le rendu de la scène (priorité 1 : React Three Fiber ne dessine plus de lui-même). */
export function Miniature({ room }: { room: Room }) {
  const gl = useThree((s) => s.gl), scene = useThree((s) => s.scene), camera = useThree((s) => s.camera) as OrthographicCamera
  const width = useThree((s) => s.size.width), height = useThree((s) => s.size.height), dpr = useThree((s) => s.viewport.dpr)

  const res = useMemo(() => {
    const depth = new DepthTexture(1, 1, UnsignedIntType)
    const lin = { minFilter: LinearFilter, magFilter: LinearFilter, depthBuffer: false }
    const color = new WebGLRenderTarget(1, 1, { samples: 4, depthTexture: depth, minFilter: LinearFilter, magFilter: LinearFilter })
    const ao = new WebGLRenderTarget(1, 1, { type: HalfFloatType, minFilter: NearestFilter, magFilter: NearestFilter, depthBuffer: false })
    const dofA = new WebGLRenderTarget(1, 1, lin), dofB = new WebGLRenderTarget(1, 1, lin)
    const glowA = new WebGLRenderTarget(1, 1, lin), glowB = new WebGLRenderTarget(1, 1, lin)
    const mat = (fragmentShader: string, uniforms: Record<string, { value: unknown }>, defines?: Record<string, number>) =>
      new ShaderMaterial({ vertexShader: VERT, fragmentShader, uniforms, defines, depthTest: false, depthWrite: false })
    const aoMat = mat(AO_FRAG, {
      tDepth: { value: depth }, uTexel: { value: new Vector2() }, uFrustum: { value: [0, 0, 0, 0] }, uNear: { value: 0 }, uFar: { value: 1 },
      uRadius: { value: 0.55 }, uStrength: { value: 1 }, uCamWorld: { value: camera.matrixWorld },
    }, { SAMPLES: 12 })
    const blurMat = mat(BLUR_FRAG, { tSrc: { value: null }, uDir: { value: new Vector2() } })
    const brightMat = mat(BRIGHT_FRAG, { tSrc: { value: color.texture }, uTexel: { value: new Vector2() }, uThreshold: { value: 0.8 } })
    const outMat = mat(OUT_FRAG, {
      tColor: { value: color.texture }, tAO: { value: ao.texture }, tDof: { value: dofB.texture }, tBloom: { value: glowB.texture },
      uAOTexel: { value: new Vector2() }, uDof: { value: 0 }, uBloom: { value: 0 }, uWarm: { value: 0 }, uContrast: { value: 0 }, uSat: { value: 1 }, uLift: { value: 0 }, uGrain: { value: 0.022 }, uTime: { value: 0 },
    })
    const quad = new FullScreenQuad()
    return { depth, color, ao, dofA, dofB, glowA, glowB, aoMat, blurMat, brightMat, outMat, quad, full: new Vector2(), half: new Vector2(), quarter: new Vector2() }
  }, [camera])

  useEffect(() => {
    gl.getDrawingBufferSize(size)
    const w = Math.max(1, size.x), h = Math.max(1, size.y)
    const hw = Math.ceil(w / 2), hh = Math.ceil(h / 2), qw = Math.ceil(w / 4), qh = Math.ceil(h / 4)
    res.color.setSize(w, h)
    res.ao.setSize(hw, hh)
    res.dofA.setSize(hw, hh)
    res.dofB.setSize(hw, hh)
    res.glowA.setSize(qw, qh)
    res.glowB.setSize(qw, qh)
    res.full.set(1 / w, 1 / h)
    res.half.set(1 / hw, 1 / hh)
    res.quarter.set(1 / qw, 1 / qh)
    res.aoMat.uniforms.uTexel.value.copy(res.full)
    res.brightMat.uniforms.uTexel.value.copy(res.full)
    res.outMat.uniforms.uAOTexel.value.copy(res.half)
  }, [gl, res, width, height, dpr])

  useEffect(() => {
    // Les compteurs de rendu (test de fumée, `?stats`) : remis à zéro avant la scène, ils comptent la scène et ses passes.
    const auto = gl.info.autoReset
    gl.info.autoReset = false
    return () => {
      gl.info.autoReset = auto
      for (const r of [res.color, res.ao, res.dofA, res.dofB, res.glowA, res.glowB]) r.dispose()
      res.depth.dispose()
      for (const m of [res.aoMat, res.blurMat, res.brightMat, res.outMat]) m.dispose()
    }
  }, [gl, res])

  useFrame(({ clock }) => {
    const e = smooth(mood.night), g = room.grade
    const { quad, aoMat, blurMat, brightMat, outMat } = res
    const blur = (src: WebGLRenderTarget, dst: WebGLRenderTarget, x: number, y: number) => {
      blurMat.uniforms.tSrc.value = src.texture
      blurMat.uniforms.uDir.value.set(x, y)
      gl.setRenderTarget(dst)
      quad.render(gl)
    }
    gl.setRenderTarget(res.color)
    gl.clear()
    gl.info.reset()
    gl.render(scene, camera)

    quad.material = aoMat
    const u = aoMat.uniforms
    u.uFrustum.value = [camera.left, camera.right, camera.bottom, camera.top]
    u.uNear.value = camera.near
    u.uFar.value = camera.far
    u.uStrength.value = pick(g, 'ao', e)
    gl.setRenderTarget(res.ao)
    quad.render(gl)

    // flou du dehors : de la pleine image vers la moitié, puis à la verticale
    quad.material = blurMat
    blur(res.color, res.dofA, res.full.x * 1.5, 0)
    blur(res.dofA, res.dofB, 0, res.half.y * 1.2)

    // halo : ce qui brille, au quart, flou deux fois
    quad.material = brightMat
    brightMat.uniforms.uThreshold.value = pick(g, 'threshold', e)
    gl.setRenderTarget(res.glowA)
    quad.render(gl)
    quad.material = blurMat
    blur(res.glowA, res.glowB, res.quarter.x * 1.5, 0)
    blur(res.glowB, res.glowA, 0, res.quarter.y * 1.5)
    blur(res.glowA, res.glowB, res.quarter.x * 3, 0)
    blur(res.glowB, res.glowA, 0, res.quarter.y * 3)
    outMat.uniforms.tBloom.value = res.glowA.texture

    const o = outMat.uniforms
    o.uDof.value = pick(g, 'dof', e)
    o.uBloom.value = pick(g, 'bloom', e)
    o.uWarm.value = pick(g, 'warm', e)
    o.uContrast.value = pick(g, 'contrast', e)
    o.uSat.value = pick(g, 'sat', e)
    o.uLift.value = pick(g, 'lift', e)
    o.uTime.value = clock.elapsedTime
    quad.material = outMat
    gl.setRenderTarget(null)
    quad.render(gl)
  }, 1)
  return null
}
