import { radioSub } from '../audio/stations'
import { PLAYLIST } from './playlist'
import type { Room } from './types'
import { WEATHER_LOOPS } from './weather'

// Un bungalow au bord de la mer, au coucher du soleil. Les enregistrements sont à déclarer dans `loops`
// (waves, gulls, chimes, purr) et `playlist` (docs/ASSETS.md) ; sources et licences : public/audio/CREDITS.md.

export const beach: Room = {
  id: 'beach',
  name: 'Plage',
  description:
    'Bungalow au bord de la mer, au coucher du soleil, en 3D isométrique : grande porte ouverte sur la terrasse et la plage, ' +
    'voilages de lin, carillon de bois flotté, une mouette sur un poteau, lit de jour en rotin où dort un chat roux, ' +
    'fauteuil en éventail, lampe de rotin, table basse en bois flotté, planche de surf, et au loin un voilier et un phare.',
  ui: {
    accent: ['#e0705c', '#ffb38a'],
    ink: ['#4a2e34', '#fff1ea'],
    'ink-soft': ['#8a6a68', '#d9bfc6'],
    panel: ['rgba(255, 248, 242, .82)', 'rgba(36, 30, 62, .8)'],
    line: ['rgba(160, 90, 80, .16)', 'rgba(255, 190, 160, .18)'],
    bg: ['#fbe9dc', '#1b1d42'],
  },
  // la plage s'étend autour du bungalow (sable, mer, ponton) : on recule pour la voir
  zoom: 0.82,
  // la nuit, la lampe de la plage rayonne sur des murs clairs : un halo plus discret, sinon la pièce vire au blanc
  grade: { bloom: [0.08, 0.25], threshold: [0.93, 0.92] },
  skyLife: { bird: false },
  sky: { day: ['#ffe7d2', '#fbd2c3', '#eab8c3'], night: ['#232857', '#171b40', '#0d1028'] },
  light: {
    hemi: { sky: [0xffe9d8, 0x6a70b8], ground: [0xd9b48c, 0x4a3448], intensity: [0.58, 0.38] },
    sun: { color: [0xffd2a8, 0xa0b2ff], intensity: [0.5, 0.22] },
  },
  shelter: 'open',
  loops: {
    ...WEATHER_LOOPS,
    gulls: { src: 'audio/beach/gulls', gain: 0.8 },
    chimes: { src: 'audio/beach/chimes', gain: 0.7 },
    waves: { src: 'audio/beach/waves', gain: 0.8 },
    rainstick: { src: 'audio/beach/rainstick', gain: 0.8 },
    purr: { src: 'audio/beach/purr', gain: 0.75 },
    lapping: { src: 'audio/beach/lapping', gain: 0.8 },
  },
  stations: ['soleil-bas', 'rosee', 'petit-matin'],
  // le chat roux de la plage : jeune, léger et vif (la voix de repli du ronron ; l'enregistrement, lui, ne change pas)
  tune: { purr: { pitch: 1.12, tone: 900, body: 215, bout: 0.8, rest: 0.7, level: 0.62 } },
  playlist: PLAYLIST,
  presets: {
    work: { sounds: [['radio',.55], ['waves',.4], ['rainstick',.25]] },
    read: { sounds: [['waves',.5], ['rainstick',.3], ['gulls',.25], ['chimes',.25]] },
    sleep: { sounds: [['waves',.55], ['rainstick',.3], ['lapping',.2], ['chimes',.2]], night: true },
  },
  objects: [
    { id: 'window', target: 'waves', label: 'La mer · vagues', anchor: [1.9, 1.5, -3.0] },
    { id: 'gull', target: 'gulls', label: 'Mouette · cris au loin', anchor: [-0.28, 1.25, -3.6] },
    { id: 'chimes', target: 'chimes', label: 'Carillon · brise', anchor: [1.85, 2.95, -2.9] },
    { id: 'radio', target: 'radio', label: 'Ukulélé · lofi', anchor: [-2.45, 1.15, 1.55] },
    { id: 'cat', target: 'purr', label: 'Chat · ronron', anchor: [-2.35, 0.85, -0.4] },
    { id: 'lamp', target: 'night', label: 'Lampe · jour / nuit', anchor: [-1.25, 1.0, -2.55] },
    { id: 'rainstick', target: 'rainstick', label: 'Bâton de pluie · bascule', anchor: [-1.8, 2.35, -2.8] },
    // hors du bungalow : la barque sur l’eau calme, au large
    { id: 'skiff', target: 'lapping', label: 'Barque · clapotis', anchor: [-1.2, -0.4, -9.0] },
  ],
  sounds: [
    { id: 'radio', name: 'Ukulélé lofi', chip: 'var(--c-radio)', volume: 0.7, sub: radioSub(PLAYLIST.length) },
    { id: 'waves', name: 'Vagues', chip: 'var(--c-waves)', volume: 0.7, sub: (s) => (s.night ? 'marée de nuit' : 'le ressac') },
    { id: 'gulls', name: 'Mouettes', chip: 'var(--c-gulls)', volume: 0.4, sub: () => 'au-dessus de la plage' },
    { id: 'chimes', name: 'Carillon', chip: 'var(--c-chimes)', volume: 0.45, sub: () => 'dans la brise' },
    { id: 'rainstick', name: 'Bâton de pluie', chip: 'var(--c-rainstick)', volume: 0.4, sub: () => 'les graines dans le bambou' },
    { id: 'lapping', name: 'Clapotis', chip: 'var(--c-lapping)', volume: 0.4, sub: () => 'la barque sur l’eau calme' },
    { id: 'purr', name: 'Chat', chip: 'var(--c-cat)', volume: 0.7, sub: () => 'sieste au soleil' },
    { id: 'rain', name: 'Météo', chip: 'var(--c-rain)', volume: 0.6, sub: () => 'sur la terrasse' },
    { id: 'noise', name: 'Bruit', chip: 'var(--c-noise)', volume: 0.4, sub: () => 'souffle continu' },
  ],
}
