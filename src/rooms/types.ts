// Le format d'une pièce. Une pièce est une donnée : ses objets interactifs, les sons qu'ils pilotent, ses enregistrements,
// sa palette et sa lumière. Le moteur (scène, audio, interface) lit ces données ; sa scène 3D est associée dans
// src/scene/scenes.ts. Pour en ajouter une : docs/ROOMS.md.

/** Un son du mixeur. Le moteur a un canal par identifiant (src/audio/engine.ts). */
export type SoundId =
  | 'radio' | 'rain' | 'fan' | 'purr' | 'outside' | 'fire' | 'wind' | 'street' | 'murmur' | 'espresso' | 'pages'
  | 'waves' | 'gulls' | 'chimes' | 'rails' | 'city' | 'pigeons' | 'keys' | 'kettle' | 'spring'
  // le phare, le sous-marin, le marché de nuit
  | 'foghorn' | 'bell' | 'sonar' | 'bubbles' | 'hull' | 'engine' | 'whale' | 'sizzle' | 'simmer' | 'tram'
  // les nouveaux objets : diffuseur, tricot, bâton de pluie, cartes, arrosoir, pinceau, fouet, plume, conque
  | 'mist' | 'knit' | 'rainstick' | 'cards' | 'watering' | 'brush' | 'whisk' | 'quill' | 'shell' | 'drip'
  // le sablier du train, le bol chantant de l'atelier, la cascade de l'onsen
  | 'sand' | 'bowl' | 'waterfall'
  // la plage : le clapotis de la barque au ponton
  | 'lapping'
  // le phare : le pêcheur qui rame au large
  | 'oars'
  // la serre : la fontaine du parc
  | 'fountain'
  // la cabane : le hibou du chicot, la forêt de nuit
  | 'owl'
  // le toit-terrasse : le saxophoniste du toit d'en face ; l'atelier : l'accordéoniste du toit voisin
  | 'sax' | 'accordion'
  // le café : le joueur de handpan de la rue ; le marché : la danse bon-odori au loin ; la laverie : le piano de la fenêtre d'en face
  | 'handpan' | 'bonodori' | 'windowpiano'
  // l'igloo : l'aurore, le trou de pêche, le réchaud, le husky
  | 'aurora' | 'icehole' | 'stove' | 'husky'
  // la cabane perchée : le ruisseau, les cigales (le vent et les oiseaux reprennent les sons de base)
  | 'brook' | 'cicadas'
  // la serre : le chœur de grenouilles du bassin, la boîte à musique, le tonneau d'eau de pluie
  | 'frogs' | 'musicbox' | 'rainbarrel'
  // la serre : la volière d'oiseaux de forêt tropicale
  | 'aviary'
  // la laverie de nuit : le lave-linge, le sèche-linge, le rinçage, la gouttière
  | 'wash' | 'tumble' | 'rinse' | 'gutter'
  // la laverie de nuit : les voitures de la rue mouillée, derrière la vitrine
  | 'wetroad'
  // la carte « Bruit » (blanc, rose, brun, vert, bleu, violet), dans toutes les pièces, sans objet 3D : voir docs/NOISE.md
  | 'noise'
// la cabane perchée : le joueur de flûte du pont de corde
  | 'flute'
  // l'igloo : le guitariste de la banquise ; le sous-marin : les méduses qui chantent
  | 'guitar' | 'jellies'
  // l'onsen : la joueuse de koto de la terrasse
  | 'koto'
  // le café : l'horloge à balancier ; le marché de nuit : l'aquarium de l'étal
  | 'clock' | 'aquarium'
  // la cabane : le chien qui dort sur le tapis, devant la cheminée
  | 'snore'
  // la salle de bain : le robinet de la baignoire, la mousse du bain, la douche à effet pluie, le bain aux yuzus du capybara
  | 'faucet' | 'suds' | 'shower' | 'capybara'
  // l'oasis du désert : le vent des dunes, les palmes du palmier, la source de la mare, les clochettes de la caravane
  | 'dunes' | 'palms' | 'oasis' | 'caravan'
  // l'avion de nuit : le souffle des moteurs (le hublot), la berceuse du violoncelle, l'ocarina d'un passager
  | 'jet' | 'lullaby' | 'ocarina'
/** Un objet interactif de la scène. */
export type ObjectId =
  | 'radio' | 'turntable' | 'window' | 'fan' | 'cat' | 'lamp' | 'fireplace' | 'espresso' | 'guests' | 'books'
  | 'gull' | 'chimes' | 'brazier' | 'pigeons' | 'city' | 'laundry' | 'keyboard' | 'kettle'
  | 'spring' | 'waterfall' | 'furin' | 'maple'
  | 'foghorn' | 'bell' | 'stove' | 'barometer' | 'sonar' | 'valve' | 'gauge' | 'telegraph' | 'wok' | 'pot' | 'tram'
  | 'mist' | 'knit' | 'rainstick' | 'cards' | 'watering' | 'brush' | 'whisk' | 'quill' | 'shell' | 'drip'
  | 'hourglass' | 'bowl' | 'skiff' | 'rowboat'
  | 'icewindow' | 'icehole' | 'husky'
  | 'birdhouse' | 'hammock' | 'oak' | 'brook' | 'lemonade'
  | 'washer' | 'dryer' | 'changer' | 'folding' | 'rinse' | 'gutter' | 'wetroad'
  | 'pond' | 'musicbox' | 'barrel' | 'fountain' | 'owl' | 'aviary'
  | 'handpan' | 'yagura' | 'pianowindow'
  | 'sax' | 'accordion'
  | 'flautist'
  | 'guitarist' | 'jellychoir'
  | 'koto'
  | 'clock' | 'aquarium'
  | 'dog'
  | 'faucet' | 'foam' | 'shower' | 'capybara'
  // l'oasis du désert : l'auvent de toile (le vent des dunes), le palmier, la mare, le dromadaire accroupi (les clochettes)
  | 'awning' | 'datepalm' | 'waterhole' | 'camel'
  // l'avion de nuit : le hublot (les moteurs), le violoncelle sanglé sur son siège, l'ocarina d'un passager (le chaton du sac est `cat`)
  | 'porthole' | 'cello' | 'ocarina'
/** Ce qu'un objet pilote : un son, ou le passage jour / nuit. */
export type Target = SoundId | 'night'

export type V3 = [number, number, number]
/** Une valeur de jour, puis la même de nuit. */
export type DayNight<T> = [day: T, night: T]

export interface RoomObject {
  id: ObjectId
  target: Target
  /** Bulle du hotspot, et son nom accessible. */
  label: string
  /** Position du hotspot, dans le repère de la pièce. */
  anchor: V3
}

export interface RoomSound {
  id: SoundId
  name: string
  /** Couleur de la pastille dans le mixeur. */
  chip: string
  /** Icône de la carte, si ce n'est pas celle du son (un tourne-disque est un son « radio » à l'oreille, mais pas à l'œil). */
  icon?: 'vinyl'
  /** Nom du bouton qui change la musique de la carte « radio » (« Station suivante » par défaut). */
  skip?: string
  /** Volume par défaut (0 → 1). */
  volume: number
  /** Sous-titre vivant de la carte du mixeur. */
  sub: (s: { night: boolean; on: Record<SoundId, boolean>; onAir: string; station: string }) => string
}

/** Une boucle d'ambiance enregistrée. */
export interface Loop {
  /** Chemin sous `public/`, sans extension. */
  src: string
  /**
   * Niveau dans le mélange. Les fichiers sortent tous de `npm run audio` à la même sonie (-20 LUFS) : c'est ce gain
   * qui fait qu'un ronron reste plus discret que la pluie. Points de départ dans docs/ASSETS.md.
   */
  gain: number
}

export type Loops = Partial<Record<Exclude<SoundId, 'radio' | 'outside'> | 'birds' | 'crickets' | 'garden' | 'drizzle' | 'storm' | 'snow' | 'blizzard', Loop>>

/** Une piste de la radio. */
export interface Track {
  /** Chemin sous `public/`, sans extension. Les pistes sortent aussi à -20 LUFS. */
  src: string
  title: string
  artist: string
  /** Tempo : la radio pulse tous les deux temps. */
  bpm: number
  /** Instant du premier temps, en secondes (0 par défaut). */
  beat?: number
}

/** Les couleurs d'interface qu'une pièce peut changer (noms des variables CSS de tokens.css). */
export type UiToken = 'accent' | 'ink' | 'ink-soft' | 'panel' | 'line' | 'bg'

/** Les trois usages proposés d'un toucher, sur le mixeur silencieux. */
export type PresetId = 'work' | 'read' | 'sleep'
/** Une ambiance toute prête : les sons à allumer avec leur volume, et si elle impose la nuit. */
export interface Preset {
  sounds: [id: SoundId, volume: number][]
  night?: boolean
}

export interface Room {
  /** Identifiant stable (clé de la scène, mémorisé entre deux visites). */
  id: string
  /** Nom affiché dans le sélecteur de pièce. */
  name: string
  /** Description de la scène pour les lecteurs d'écran. */
  description: string
  /** Dans l'ordre des hotspots : ordre de tabulation et décalage de leur pulsation. */
  objects: RoomObject[]
  /** Dans l'ordre du mixeur. */
  sounds: RoomSound[]
  /**
   * Enregistrements de la pièce, chemins sous `public/`, sans extension. Chaque fichier existe en `.webm` (Opus) et en `.mp3`
   * (repli) : `npm run audio` les produit, voir docs/ASSETS.md. Un son sans enregistrement reste synthétisé.
   * Le dehors n'utilise ses enregistrements que si les oiseaux (jour) et les grillons (nuit) sont là.
   */
  loops: Loops
  /**
   * Réglages propres à la pièce de ses sons synthétisés, par son (ex. `purr: { pitch: 0.88, tone: 520 }`) : les nombres que lit
   * le canal (src/audio/tune.ts) ; sans eux, il garde ses valeurs par défaut. N'agit pas sur les enregistrements.
   */
  tune?: Partial<Record<SoundId, Record<string, number>>>
  /** Les stations de la radio générative de la pièce (identifiants de src/audio/stations.ts), dans l'ordre : la première est celle d'une première visite. Toutes par défaut. */
  stations?: string[]
  /** Pistes de la radio, jouées dans un ordre mélangé. Sans piste, la radio joue sa musique générative. */
  playlist: Track[]
  /** Couleurs d'interface propres à la pièce, de jour puis de nuit. Celles qui manquent gardent la teinte de base. */
  ui?: Partial<Record<UiToken, DayNight<string>>>
  /** Ciel du fond (dégradé radial : centre, milieu, bord), de jour puis de nuit. */
  sky: { day: [string, string, string]; night: [string, string, string] }
  /** Lumières : ciel et sol de l'hémisphérique, soleil (ou lune). Couleurs hexadécimales, intensités avant × π. */
  light: {
    hemi: { sky: DayNight<number>; ground: DayNight<number>; intensity: DayNight<number> }
    sun: { color: DayNight<number>; intensity: DayNight<number> }
  }
  /** Ambiances toutes prêtes de la pièce : travailler, lire, dormir. */
  presets?: Partial<Record<PresetId, Preset>>
  /**
   * D'où l'on entend la météo (la carte « Météo », le son `rain`) : derrière une vitre (`glass`, par défaut : étouffée, plus claire
   * quand l'objet « window » de la pièce est ouvert), en plein air (`open`), ou de très loin, à travers une coque (`deep`).
   */
  shelter?: 'glass' | 'open' | 'deep'
  /**
   * Un son de la pièce qui porte aussi l'orage (la tempête du phare) : quand il joue, un éclair de loin en loin dans le ciel du dehors,
   * puis le tonnerre, doux et lointain, comme avec la météo « Orage » (voir src/scene/Lights.tsx). Sans par défaut.
   */
  storm?: SoundId
  /**
   * Ce qui passe dans le ciel du fond (src/ui/SkyLife.tsx) : une étoile filante la nuit, un oiseau le jour, et les couleurs du
   * crépuscule quand le jour et la nuit suivent l'heure. `bird: false` là où un oiseau traverse déjà la scène ; `false` : le fond
   * n'est pas un ciel (sous la mer), rien n'y passe.
   */
  skyLife?: { star?: boolean; bird?: boolean } | false
  /**
   * Cadrage : multiplie l'échelle de la vue (1 par défaut). Moins de 1 recule la caméra, pour une pièce dont le décor déborde
   * (la chambre sur son banc de nuages).
   */
  zoom?: number
  /**
   * L'étalonnage de la maquette (src/scene/Miniature.tsx), de jour puis de nuit : ce qui manque garde la valeur commune (`GRADE`).
   * Il ne touche que la pièce et ses abords : le dehors lointain se fond dans le ciel CSS sans être étalonné.
   */
  grade?: Partial<Record<keyof Grade, DayNight<number>>>
}

/** Les réglages de l'étalonnage (voir src/scene/Miniature.tsx). */
export interface Grade {
  /** Chaleur : > 0 dore les lumières et bleuit les ombres, < 0 refroidit. */
  warm: number
  /** Contraste doux, en S (0 : aucun). */
  contrast: number
  /** Saturation (1 : inchangée). */
  sat: number
  /** Ombres relevées (0 : aucune). */
  lift: number
  /** Force du halo des lumières. */
  bloom: number
  /** Seuil du halo (luminance au-delà de laquelle un pixel rayonne). */
  threshold: number
  /** Flou du dehors (0 : net, 1 : le flou complet de la maquette). */
  dof: number
  /** Force de l'occlusion ambiante. */
  ao: number
}
