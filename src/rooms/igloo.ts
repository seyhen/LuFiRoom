import { radioSub } from '../audio/stations'
import { PLAYLIST } from './playlist'
import type { Room } from './types'
import { WEATHER_LOOPS } from './weather'

// Le bivouac d'un explorateur dans un igloo, sous les aurores. Sons : aurore, trou de pêche, réchaud, husky (enregistrements CC0 ; synthèse de repli). Déclarés dans `loops` (docs/ASSETS.md), sources et licences dans public/audio/CREDITS.md.

export const igloo: Room = {
  id: 'igloo',
  name: 'Igloo',
  description:
    'Le bivouac d’un explorateur dans un igloo, en 3D isométrique : un dôme de blocs de neige ouvert sur le devant, une fenêtre ' +
    'de glace claire sur l’aurore boréale, une banquette de neige couverte de fourrures et un duvet, une radio de secours à ' +
    'manivelle, une lampe tempête, un réchaud et sa casserole, un thermos de cacao, une moufle en cours de couture, un husky ' +
    'endormi, et un trou de pêche dans la glace.',
  ui: {
    accent: ['#c2552e', '#7fe8c0'],
    ink: ['#1d2a38', '#eaf6ff'],
    'ink-soft': ['#5a6878', '#a9c2d6'],
    panel: ['rgba(246, 250, 253, .84)', 'rgba(14, 24, 38, .84)'],
    line: ['rgba(60, 90, 120, .16)', 'rgba(127, 232, 192, .18)'],
    bg: ['#e4edf5', '#0a1322'],
  },
  // la banquise de l'igloo flotte sur une mer arctique (glaces, icebergs, kayak) : on recule pour la voir
  zoom: 0.84,
  // la neige renvoie la lumière des lampes : un halo plus discret, sinon elle brûle au blanc autour du réchaud
  grade: { bloom: [0.05, 0.4], threshold: [0.95, 0.86], warm: [-0.35, 0.2], sat: [1.12, 1.06] },
  // (warm négatif le jour : la neige reste d'un blanc bleuté au lieu de virer à l'ivoire sous l'étalonnage commun, qui dore)
  sky: { day: ['#eef4fa', '#d3e3f0', '#aec7de'], night: ['#163045', '#0d1d33', '#060c1c'] },
  light: {
    hemi: { sky: [0xeef6ff, 0x4f6fa0], ground: [0xa8a2a0, 0x5e4644], intensity: [0.66, 0.42] },
    sun: { color: [0xfff1e0, 0xa8c4ff], intensity: [0.5, 0.2] },
  },
  loops: {
    ...WEATHER_LOOPS,
    aurora: { src: 'audio/igloo/aurora', gain: 0.8 },
    icehole: { src: 'audio/igloo/icehole', gain: 0.8 },
    stove: { src: 'audio/igloo/stove', gain: 0.8 },
    husky: { src: 'audio/igloo/husky', gain: 0.8 },
    guitar: { src: 'audio/igloo/guitar', gain: 0.8 },
  },
  stations: ['minuit', 'brume', 'nuit-douce'],
  playlist: PLAYLIST,
  presets: {
    work: { sounds: [['radio',.55], ['icehole',.3], ['stove',.25]] },
    read: { sounds: [['husky',.35], ['icehole',.3], ['stove',.25], ['radio',.3]] },
    sleep: { sounds: [['aurora',.5], ['husky',.35], ['icehole',.3]], night: true },
  },
  // Les ancres sont à l'échelle de la scène (× 1,15, voir IGLOO_SCALE dans scene/igloo/IglooScene.tsx).
  objects: [
    { id: 'radio', target: 'radio', label: 'Radio à manivelle · lofi', anchor: [-2.7, 0.8, -0.99] },
    { id: 'icewindow', target: 'aurora', label: 'Fenêtre de glace · l’aurore', anchor: [-1.44, 1.29, -2.83] },
    { id: 'lamp', target: 'night', label: 'Lampe tempête · jour / nuit', anchor: [1.78, 0.9, -2.01] },
    { id: 'stove', target: 'stove', label: 'Réchaud · la casserole', anchor: [0.17, 0.5, -0.63] },
    { id: 'icehole', target: 'icehole', label: 'Trou de pêche · l’eau sous la glace', anchor: [2.3, 0.14, 0.86] },
    { id: 'husky', target: 'husky', label: 'Husky · il dort', anchor: [-1.3, 0.32, 0.4] },
    // hors de l'igloo : le guitariste de la plaque de glace de droite (repère du monde, pas mis à l'échelle)
    { id: 'guitarist', target: 'guitar', label: 'Guitariste · l’air de la banquise', anchor: [6.5, 0.3, -0.8] },
  ],
  sounds: [
    { id: 'radio', name: 'Radio à manivelle', chip: 'var(--c-radio)', volume: 0.7, sub: radioSub(PLAYLIST.length) },
    { id: 'aurora', name: 'Aurore', chip: 'var(--c-aurora)', volume: 0.55, sub: () => 'le ciel qui chante' },
    { id: 'icehole', name: 'Trou de pêche', chip: 'var(--c-icehole)', volume: 0.55, sub: () => 'l’eau sous la glace' },
    { id: 'stove', name: 'Réchaud', chip: 'var(--c-stove)', volume: 0.45, sub: () => 'la neige qui fond' },
    { id: 'husky', name: 'Husky', chip: 'var(--c-husky)', volume: 0.5, sub: () => 'il dort près du réchaud' },
    { id: 'guitar', name: 'Guitare', chip: 'var(--c-guitar)', volume: 0.4, sub: () => 'des accords lents sur la glace' },
    { id: 'rain', name: 'Météo', chip: 'var(--c-rain)', volume: 0.6, sub: () => 'contre la neige' },
    { id: 'noise', name: 'Bruit', chip: 'var(--c-noise)', volume: 0.4, sub: () => 'souffle continu' },
  ],
}
