import { AdditiveBlending, DoubleSide, MeshBasicMaterial, MeshStandardMaterial, type Material } from 'three'
import { gummy, skin } from '../materials'
import {
  floorTex, leafPrintTex, moonPrintTex, muralTex, notebookTex, polaroidsTex, rainGlassTex, rugTex, screenTex,
  starGlowTex, sunsetPrintTex, wallBackTex, windowLightTex,
} from './textures'

/** Matériaux propres à la chambre (les pastels communs sont dans ../materials). */
export const B = {
  floor: gummy(0xffffff, { map: floorTex, roughness: 0.5, clearcoat: 0.45 }),
  wallBack: gummy(0xffffff, { map: wallBackTex, roughness: 0.78, clearcoat: 0.1 }),
  /** Chants du mur du fond (dont l'embrasure de la fenêtre). */
  wallEdge: gummy(0xeee6f6, { roughness: 0.78, clearcoat: 0.12 }),
  /** Mur de gauche : fresque, et les étoiles collées sur le mur qui brillent la nuit (voir BedroomShell). */
  mural: new MeshStandardMaterial({ map: muralTex, roughness: 0.85, emissive: 0xffffff, emissiveMap: starGlowTex, emissiveIntensity: 0 }),
  // bois clair, rose, lilas
  blushDeep: gummy(0xee9db6),
  mintSoft: gummy(0xa9e1d1),
  cloud: gummy(0xfffaf6, { roughness: 0.55, clearcoat: 0.25 }),
  // sol
  rug: gummy(0xffffff, { map: rugTex, roughness: 0.92, clearcoat: 0.02 }),
  rugEdge: gummy(0xcdbcf0, { roughness: 0.9, clearcoat: 0.02 }),
  // bureau
  screen: new MeshStandardMaterial({ map: screenTex, emissive: 0xffffff, emissiveMap: screenTex, emissiveIntensity: 0.5, roughness: 0.4 }),
  notebook: gummy(0xffffff, { map: notebookTex, roughness: 0.8, clearcoat: 0.05 }),
  // fenêtre
  curtain: gummy(0xf8c9d8, { roughness: 0.85, clearcoat: 0.05, side: DoubleSide }),
  lightPatch: new MeshBasicMaterial({ map: windowLightTex, color: 0xffe9b8, transparent: true, blending: AdditiveBlending, depthWrite: false, opacity: 0 }),
  rainGlass: new MeshBasicMaterial({ map: rainGlassTex, transparent: true, depthWrite: false, opacity: 0 }),
  // cadres et décors à plat
  sunset: new MeshStandardMaterial({ map: sunsetPrintTex, roughness: 0.8 }),
  moonPrint: new MeshStandardMaterial({ map: moonPrintTex, roughness: 0.8 }),
  leafPrint: new MeshStandardMaterial({ map: leafPrintTex, roughness: 0.8 }),
  polaroids: new MeshStandardMaterial({ map: polaroidsTex, roughness: 0.9, transparent: true, alphaTest: 0.04, side: DoubleSide }),
  // les modèles Blender en couleurs de sommets
  /** Plastique et céramique laqués (radio, ventilateur, portable, diffuseur, piètement de la chaise) : la couleur vient des sommets. */
  vinyl: skin({ roughness: 0.38, clearcoat: 0.6, clearcoatRoughness: 0.25, sheen: 0, emissive: 0xffffff, emissiveIntensity: 0.08 }),
  /** Peluche, bois peint, feuillage mat, boiseries : la couleur vient des sommets. */
  plush: skin({ roughness: 0.82, clearcoat: 0.08, emissive: 0xffffff, emissiveIntensity: 0.12 }),
}

/** L'émission prend la couleur des sommets : l'objet luit de sa propre teinte au lieu de blanchir. */
export const vertexGlow = <T extends Material>(m: T) => {
  m.onBeforeCompile = (sh) => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n#ifdef USE_COLOR\n\ttotalEmissiveRadiance *= vColor.rgb;\n#endif')
  }
  m.customProgramCacheKey = () => 'bedroom-plush-glow'
  return m
}
// La peluche et la laque luisent très doucement de la couleur de leurs sommets : la nuit, la lune ne vire pas à l'olive, le pouf menthe
// ni les chaussons roses ne passent au bleu nuit (règle « une couleur qui vire la nuit »).
vertexGlow(B.plush)
vertexGlow(B.vinyl)
