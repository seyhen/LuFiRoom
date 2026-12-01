import { ColorManagement, DoubleSide, MeshBasicMaterial, MeshPhysicalMaterial, MeshStandardMaterial, ShaderChunk, type MeshPhysicalMaterialParameters } from 'three'

// Même rendu que le prototype, qui tourne sur three r128 :
// - pas de gestion des couleurs, les hex sont utilisés tels quels (avec <Canvas legacy linear flat>).
//   À régler avant de créer la moindre couleur, d'où sa place ici.
ColorManagement.enabled = false
// - three r155+ a retiré l'éclairage « legacy » de r128. Les intensités sont multipliées par π là où on les règle,
//   et on remet ici l'atténuation linéaire des lumières ponctuelles (la lampe de nuit).
ShaderChunk.lights_pars_begin = ShaderChunk.lights_pars_begin.replace(
  /(float getDistanceAttenuation\([^)]*\) \{)[\s\S]*?\n\}/,
  '$1\n\tif ( cutoffDistance > 0.0 && decayExponent > 0.0 ) return pow( saturate( 1.0 - lightDistance / cutoffDistance ), decayExponent );\n\treturn 1.0;\n}',
)

// - l'environnement (Reflections.tsx) ne donne que des reflets : sa part diffuse délavait les couleurs réglées pièce par pièce
//   (essai du 2026-12-01). La lumière ambiante reste celle de l'hémisphère de chaque pièce.
ShaderChunk.lights_fragment_maps = ShaderChunk.lights_fragment_maps.replace('iblIrradiance += getIBLIrradiance( geometryNormal );', '')

// - la lumière « gomme » : comme dans un bonbon, la lumière directe déborde un peu au-delà de la ligne d'ombre (diffusion enveloppée)
//   et s'y teinte de la couleur saturée de la matière, comme si elle traversait la gomme. Les faces à contre-jour gardent leur ombre ;
//   c'est la bordure entre lumière et ombre qui s'adoucit et rougeoie (refonte du moteur, 2026-12-01).
ShaderChunk.lights_physical_pars_fragment = ShaderChunk.lights_physical_pars_fragment
  .replace(
    'vec3 irradiance = dotNL * directLight.color;',
    `vec3 irradiance = dotNL * directLight.color;
	float gumWrap_ = saturate( ( dot( geometryNormal, directLight.direction ) + 0.35 ) / 1.35 );
	vec3 gumTint_ = mix( vec3( 1.0 ), material.diffuseColor / max( max( material.diffuseColor.r, max( material.diffuseColor.g, material.diffuseColor.b ) ), 1e-3 ), 0.75 );
	vec3 gumIrradiance_ = irradiance + max( gumWrap_ - dotNL, 0.0 ) * 0.55 * directLight.color * gumTint_;`,
  )
  .replace('reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );', 'reflectedLight.directDiffuse += gumIrradiance_ * BRDF_Lambert( material.diffuseColor );')

// Gummy : un peu brillant, vernis doux.
export const gummy = (color: number, o: MeshPhysicalMaterialParameters = {}) =>
  new MeshPhysicalMaterial({ color, roughness: 0.46, metalness: 0, clearcoat: 0.55, clearcoatRoughness: 0.3, ...o })

/**
 * Gummy léger pour le dehors et les éléments lointains : un `MeshStandardMaterial` (même couleur, même rugosité, même éclairage
 * que `gummy`) sans le vernis, qui n'est pas lisible de loin et coûte cher (`MeshPhysicalMaterial` est le shader le plus lourd
 * de three.js). Accepte les mêmes paramètres que `gummy` (le vernis est ignoré). Les chunks de lumière sont ceux du physique, donc
 * `skyFade` et `snowTop` (onBeforeCompile) s'y appliquent sans changement. Ni pour le mobilier, ni pour ce qui est près de la caméra.
 */
export const far = (color: number, o: MeshPhysicalMaterialParameters = {}) => {
  const { clearcoat, clearcoatRoughness, clearcoatMap, clearcoatNormalMap, clearcoatNormalScale, ior, reflectivity, sheen, sheenColor, sheenRoughness, transmission, thickness, iridescence, ...rest } = o
  void [clearcoat, clearcoatRoughness, clearcoatMap, clearcoatNormalMap, clearcoatNormalScale, ior, reflectivity, sheen, sheenColor, sheenRoughness, transmission, thickness, iridescence]
  return new MeshStandardMaterial({ color, roughness: 0.46, metalness: 0, ...rest })
}

/** La version légère d'un matériau physique existant (mêmes couleur, texture, rugosité, émission), sans le vernis. */
export const farOf = (m: MeshStandardMaterial) => new MeshStandardMaterial().copy(m)

/** Gummy dont la couleur vient des sommets (voir `blob.ts` : une créature d'une seule peau). */
// Un reflet de velours (sheen) au bord des silhouettes : le pelage, la peluche, les tissus se lisent doux au lieu de plastique.
export const skin = (o: MeshPhysicalMaterialParameters = {}) => gummy(0xffffff, { vertexColors: true, roughness: 0.62, clearcoat: 0.25, sheen: 0.3, sheenRoughness: 0.7, sheenColor: 0xffffff, ...o })

/** Palette partagée. */
export const M = {
  wallLeft: gummy(0xf3e8e1, { roughness: 0.78, clearcoat: 0.12 }),
  base: gummy(0xc5b3dc, { roughness: 0.6 }),
  toffee: gummy(0xc77f5e),
  toffeeLight: gummy(0xe2b08b),
  cream: gummy(0xfff7ef, { roughness: 0.62, clearcoat: 0.25 }),
  pillow: gummy(0xfffaf4, { roughness: 0.66, clearcoat: 0.2 }),
  teal: gummy(0x37a3b5),
  tealLight: gummy(0x9edbe0),
  pink: gummy(0xf3afc6),
  mint: gummy(0x8fd8c6),
  mintDark: gummy(0x58b3a3),
  butter: gummy(0xf6d071),
  butterDeep: gummy(0xe2b34a),
  plum: gummy(0x4a3a5a, { roughness: 0.38 }),
  peri: gummy(0xabb6ef, { roughness: 0.7, clearcoat: 0.2 }),
  woodLight: gummy(0xecc9a0),
  woodLeg: gummy(0xd8ad85),
  terracotta: gummy(0xee9d86),
  leaf: gummy(0x67bb7c),
  leaf2: gummy(0x8ed59b),
  fur: gummy(0xb7b4ca, { roughness: 0.62, clearcoat: 0.2 }),
  furDark: gummy(0x8a879f, { roughness: 0.6 }),
  furLight: gummy(0xe6e3ee, { roughness: 0.62 }),
  nose: gummy(0xf4a3b5),
  ink: gummy(0x2e2438, { roughness: 0.3 }),
  lampCap: gummy(0xffd9a6, { emissive: 0xffa94d, emissiveIntensity: 0.05 }),
  dial: gummy(0xfff3d6, { emissive: 0xffcf7a, emissiveIntensity: 0.1 }),
  red: gummy(0xe0586e),
  mug: gummy(0xfdf6ff),
  brass: gummy(0xd9a84a, { roughness: 0.3, clearcoat: 0.9 }),
  bulb: new MeshStandardMaterial({ color: 0xffe2a8, emissive: 0xffb45e, emissiveIntensity: 1.2, roughness: 0.3 }),
  /** Cire des bougies (elle luit un peu la nuit) et leur flamme : voir objects/Candles. */
  wax: gummy(0xfff3e0, { roughness: 0.5, emissive: 0xffa95e, emissiveIntensity: 0 }),
  candleFlame: new MeshBasicMaterial({ color: 0xffc766 }),
  glass: new MeshPhysicalMaterial({ color: 0xe2f4ff, transparent: true, opacity: 0.16, roughness: 0.05, clearcoat: 1, depthWrite: false, side: DoubleSide }),
}

/** Flammes (cheminée, bougies) : elles brillent d'elles-mêmes, pas de lumière à calculer. */
export const flameMats = {
  outer: new MeshBasicMaterial({ color: 0xff8a3d, transparent: true, opacity: 0.92 }),
  core: new MeshBasicMaterial({ color: 0xffd36b, transparent: true, opacity: 0.95 }),
}

/** Ampoules de la guirlande (jaune, rose, menthe). */
export const fairyMats = [0xffd36b, 0xff9fc0, 0x8ff0dc].map(
  (c) => new MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: 0.2, roughness: 0.4 }),
)

