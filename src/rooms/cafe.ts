import { radioSub } from '../audio/stations'
import { PLAYLIST } from './playlist'
import type { Room } from './types'
import { WEATHER_LOOPS } from './weather'

// Un café-librairie d'Édimbourg sous la pluie : coin du feu, murs de livres. Les enregistrements sont à déclarer dans `loops`
// (street, murmur, espresso, pages, fire, rain) et `playlist` (docs/ASSETS.md) ; sources et licences : public/audio/CREDITS.md.

export const cafe: Room = {
  id: 'cafe',
  name: 'Café',
  description:
    "Café-librairie de la vieille ville d'Édimbourg, un jour de pluie, en 3D isométrique : cheminée victorienne et son feu, " +
    'fauteuil à oreilles en tartan, skye terrier endormi sur son coussin, murs de livres avec leur échelle, lampe de banquier, ' +
    "comptoir avec une machine à café, deux clients autour d'une théière à la fenêtre, et dehors, sous la pluie, " +
    'le Château, les toits de la vieille ville et un réverbère.',
  // Dehors gris et froid ; la lumière chaude vient du dedans (feu, guirlande, lampe), pas du ciel.
  ui: {
    accent: ['#2f6b58', '#f2c46b'],
    ink: ['#24302b', '#fff4e0'],
    'ink-soft': ['#5f6f66', '#d8c8a8'],
    panel: ['rgba(250, 247, 238, .82)', 'rgba(28, 34, 30, .82)'],
    line: ['rgba(40, 70, 55, .16)', 'rgba(242, 196, 107, .18)'],
    bg: ['#e6e9e4', '#151c1a'],
  },
  // le bout de rue autour du café déborde de la salle : on recule la caméra
  zoom: 0.84,
  sky: { day: ['#e3e7ec', '#c6ced8', '#a3afbd'], night: ['#232a47', '#151a31', '#0b0f21'] },
  light: {
    hemi: { sky: [0xe8ebf0, 0x4d548f], ground: [0xa89a8e, 0x2a2340], intensity: [0.6, 0.36] },
    sun: { color: [0xe9eefa, 0x8ea2e8], intensity: [0.42, 0.2] },
  },
  loops: {
    ...WEATHER_LOOPS,
    murmur: { src: 'audio/cafe/murmur', gain: 0.8 },
    espresso: { src: 'audio/cafe/espresso', gain: 0.8 },
    pages: { src: 'audio/cafe/pages', gain: 0.55 },
    street: { src: 'audio/cafe/street', gain: 0.8 },
    rain: { src: 'audio/cafe/rain', gain: 0.6 },
    fire: { src: 'audio/cafe/fire', gain: 0.8 },
    drip: { src: 'audio/cafe/drip', gain: 0.8 },
    handpan: { src: 'audio/cafe/handpan', gain: 0.8 },
  },
  stations: ['pluie-fine', 'soleil-bas', 'brume', 'veillee'],
  // la cheminée du café : un feu de salon plus doux (voix de repli, docs/SOUNDS.md)
  tune: { fire: { roar: 0.42, hollow: 380, flame: 0.04, crackle: 0.75 } },
  playlist: PLAYLIST,
  presets: {
    work: { sounds: [['radio',.5], ['murmur',.4], ['rain',.35], ['espresso',.2]] },
    read: { sounds: [['pages',.4], ['rain',.5], ['drip',.2], ['fire',.35], ['radio',.3], ['clock',.25]] },
    sleep: { sounds: [['rain',.6], ['drip',.2], ['fire',.35], ['clock',.2]], night: true },
  },
  objects: [
    { id: 'window', target: 'street', label: 'Fenêtre · la rue', anchor: [1.4, 3.35, -3.0] },
    { id: 'radio', target: 'radio', label: 'Jukebox · lofi', anchor: [-0.3, 1.5, -2.53] },
    { id: 'espresso', target: 'espresso', label: 'Machine à café · expresso', anchor: [-2.05, 1.6, -2.5] },
    { id: 'guests', target: 'murmur', label: 'Clients · conversations', anchor: [2.2, 1.25, -2.2] },
    { id: 'fireplace', target: 'fire', label: 'Cheminée · feu', anchor: [-2.45, 1.0, 0] },
    { id: 'books', target: 'pages', label: 'Bibliothèque · pages', anchor: [-2.55, 2.6, 1.85] },
    // hors du café : le joueur de handpan, sur le trottoir de devant
    { id: 'handpan', target: 'handpan', label: 'Joueur de handpan · l’air de la rue', anchor: [-0.7, 0.2, 4.55] },
    { id: 'lamp', target: 'night', label: 'Lampe · jour / nuit', anchor: [-0.11, 1.0, -0.67] },
    { id: 'drip', target: 'drip', label: 'Manteau mouillé · gouttes', anchor: [2.97, 1.45, 1.08] },
    { id: 'clock', target: 'clock', label: 'Horloge à balancier · tic-tac', anchor: [-0.43, 3.08, -2.84] },
  ],
  sounds: [
    { id: 'radio', name: 'Jukebox lofi', chip: 'var(--c-radio)', volume: 0.7, sub: radioSub(PLAYLIST.length) },
    { id: 'rain', name: 'Météo', chip: 'var(--c-rain)', volume: 0.7, sub: (s) => (s.on.street ? 'vitre ouverte' : 'vitre fermée') },
    { id: 'noise', name: 'Bruit', chip: 'var(--c-noise)', volume: 0.4, sub: () => 'souffle continu' },
    { id: 'fire', name: 'Feu de bois', chip: 'var(--c-fire)', volume: 0.7, sub: (s) => (s.on.fire ? 'ça crépite' : 'cheminée') },
    { id: 'street', name: 'La rue', chip: 'var(--c-street)', volume: 0.45, sub: (s) => (s.night ? 'bus dans la nuit' : 'voitures sur le pavé') },
    { id: 'murmur', name: 'Brouhaha', chip: 'var(--c-murmur)', volume: 0.5, sub: () => 'conversations' },
    { id: 'espresso', name: 'Expresso', chip: 'var(--c-espresso)', volume: 0.5, sub: () => 'vapeur et tasses' },
    { id: 'drip', name: 'Gouttes', chip: 'var(--c-drip)', volume: 0.45, sub: () => 'le manteau qui s’égoutte' },
    { id: 'handpan', name: 'Joueur de handpan', chip: 'var(--c-handpan)', volume: 0.4, sub: () => 'des notes rondes sous l’auvent' },
    { id: 'pages', name: 'Pages', chip: 'var(--c-pages)', volume: 0.55, sub: () => 'pages tournées' },
    { id: 'clock', name: 'Horloge', chip: 'var(--c-clock)', volume: 0.4, sub: () => 'le balancier bat la seconde' },
  ],
}
