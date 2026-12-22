# LufiRoom

Webapp d'ambiance sonore : des pièces en 3D isométrique, style « gummy » (dix-huit aujourd'hui : chambre, cabane, café, plage, train de nuit, toit-terrasse, atelier, onsen, phare, sous-marin, marché de nuit, igloo, cabane perchée, laverie de nuit, serre, salle de bain, avion de nuit, oasis du désert), où chaque objet est un interrupteur de son. On touche la radio pour lancer la musique lofi, le ventilo pour le bruit blanc, etc., et on choisit la météo (pluie, orage, neige…) dans le sélecteur du haut. On compose son ambiance pour travailler, lire ou dormir.

Nom : « LufiRoom » (le dossier et les clés de stockage gardent « chambre-lofi »).

## Point de départ

`docs/prototype.html` est un prototype complet et fonctionnel (un seul fichier, Three.js r128 + Web Audio). **C'est la spec de référence** du moteur : caméra, éclairage, matériaux gummy, interactions, synthèse du son. Les décors des pièces ont depuis été redessinés (la chambre n'est plus celle du prototype) : pour eux, la référence est le code et `docs/ROOMS.md`. Ouvre le prototype avant de toucher au rendu ou au moteur.

- `docs/PROTOTYPE.md` : notes techniques du prototype (caméra, matériaux, moteur audio, valeurs exactes). À lire avant de porter une partie.
- `docs/PLAN.md` : les phases du projet et ce qui est fait. Les phases 1 à 5 sont faites ; la suite se décide pièce par pièce.
- `docs/ROOMS.md` : comment est faite une pièce, les outils de décor, le budget de dessin. À lire avant d'ajouter ou de refaire une pièce.
- `docs/BLENDER.md` : les modèles faits dans Blender (les dix-huit pièces depuis le 2026-12-22) : chaîne, compression, couleurs, tableau des triangles, tracés et textures par pièce. La méthode de travail est dans le skill `blender-models`.
- `docs/RADIO.md` : les stations de la radio générative.
- `docs/WEATHER.md` : la météo (sélecteur, son, ce qu'on voit dehors).
- `docs/NOISE.md` : la carte « Bruit » (blanc, rose, brun, vert, bleu, violet ; worklet, tonalité, niveaux).
- `docs/FAN.md` : le ventilateur de la chambre (une seule vitesse : les pastilles d'intensité ont été retirées le 2026-11-27) et le chien endormi de la cabane (souffle partagé entre le son et le corps).
- `docs/captures/` : captures du prototype, jour et nuit, mobile et desktop.

## Stack cible

- Vite + React 18 + TypeScript (strict)
- React Three Fiber + @react-three/drei pour la 3D
- Zustand pour l'état global (sons actifs, volumes, jour/nuit)
- Web Audio API natif pour le son (pas Howler : on a besoin de chaînes de filtres, ex. pluie étouffée quand la fenêtre est fermée)
- CSS natif avec variables (tokens dans `src/styles/tokens.css`), pas de Tailwind
- PWA avec vite-plugin-pwa (service worker actif seulement dans le build : `npm run build` puis `npm run preview`)

Le développement se fait sous Windows : les commandes doivent fonctionner dans PowerShell (pas de `rm -rf`, `export`, etc. dans les scripts npm).

## Structure visée

```
src/
  main.tsx, App.tsx
  state/store.ts            # Zustand : on/off et volume par son, mode nuit, pièce, minuteur, ambiances
  i18n.ts                   # langue (fr / en), dictionnaire des traductions, `tr` et `useT`
  state/mixes.ts            # ambiances : modèle, stockage, lien de partage (voir docs/MIXES.md)
  state/noise.ts            # la carte « Bruit » : couleur et tonalité, retenues et partagées avec les ambiances (voir docs/NOISE.md)
  state/weather.ts          # la météo : les choix, ce qu'on voit et entend (voir docs/WEATHER.md)
  state/daylight.ts         # le jour et la nuit qui suivent l'heure, et la règle de la main (voir docs/ROOMS.md)
  state/snore.ts           # le souffle du chien endormi de la cabane, partagé par le son et le corps (voir docs/FAN.md, « Le chien de la cabane »)
  state/focus.ts            # le minuteur de concentration 25/5 ou 50/10
  math.ts, motion.ts        # petits utilitaires (maths, prefers-reduced-motion)
  rooms/                    # types.ts (format d'une pièce), une pièce par fichier (bedroom, cabin, cafe, beach, train, roof, atelier, onsen, lighthouse, submarine, market, igloo, treehouse, laundromat, greenhouse, bathroom, airplane, oasis), index.ts, playlist.ts (les morceaux de la radio), weather.ts (enregistrements de la météo partagés)
  scene/
    Stage.tsx               # <Canvas>, caméra iso, lumières, cadrage, rotation au drag
    scenes.ts               # associe chaque pièce à sa scène 3D ; ajouter une pièce : docs/ROOMS.md
    <pièce>/out/            # le décor du dehors de chaque pièce (Surroundings.tsx) : forêt, rue, mer, toits… (bedroom/sky pour la chambre ; voir docs/ROOMS.md, « Le dehors d'une pièce »)
    bedroom/, cabin/, cafe/, beach/, train/, roof/, atelier/, onsen/, lighthouse/, submarine/, market/, igloo/, treehouse/, laundromat/, greenhouse/, bathroom/, airplane/, oasis/   # la scène de chaque pièce, un fichier par objet, ses matériaux et ses textures
    objects/                # objets partagés entre pièces : Window, Radio, Lamp, Cat, FairyLights, Candles, Candle, Steam, Flames, ScrollLayer, Garment, ViewFlakes, FlashVeil, FlyBy (oiseau de loin qui passe), OutdoorPrecip, GlowPoints, useBeat, beads
    nature/                 # pierres, feuillages, feuilles, fougères, plantes retombantes, rosettes, sapins : formes et matériaux partagés
    parts.tsx, Static.tsx   # briques (Part, Batch, rbox, cyl, worldUV, orient) ; <Static> regroupe le décor immobile en peu de tracés
    paint.ts, walls.ts      # vues peintes qui suivent le jour / la nuit et la météo, murs percés
    snowTop.ts              # la neige posée sur les volumes du dehors (tours du toit, montagnes de l'onsen)
    outdoor.ts              # le dehors autour d'une pièce : skyFade (fondu dans le ciel), sol en grille, SkyFadeClock
    materials.ts            # palette de matériaux gummy partagés
    Floaters.tsx            # neige autour de la cabane, poussières de la chambre
    life.ts                 # les petits évènements rares (useEvery), la lueur des éclairs
    Hotspot.tsx             # bouton DOM projeté sur un objet 3D (drei <Html>)
    Lights.tsx, textures.ts # lumières jour / nuit et ombres ; `makeCanvas` et textures peintes
    glb.ts                  # `useGlb` : les modèles Blender (public/models/<pièce>/*.glb, scripts dans scripts/blender/, voir docs/BLENDER.md)
    blob.ts                 # les créatures d'une seule peau (chats, manchots, poissons…)
    stats.ts                # compteurs de dessin, chargés seulement avec `?stats`
  audio/
    engine.ts               # AudioContext, master, compresseur, un bus par son
    buffers.ts              # bruits en boucle sans couture, gouttes, crépitement, ronron
    recordings.ts           # chargement Opus/MP3, boucles en fondu, repli sur la synthèse
    session.ts              # Media Session : titre, pause / lecture depuis l'écran verrouillé
    background.ts           # l'app Android : service de lecture de premier plan tant qu'un son joue (voir docs/MOBILE.md)
    stations.ts             # les stations de la radio générative (accords, rythmes, timbres) ; chaque pièce choisit les siennes
    events.ts               # canal d'évènements ponctuels (tasse qui tinte, page qui se tourne)
    noiseGen.ts             # repli de la carte « Bruit » sans AudioWorklet (mêmes formules que public/noise-worklet.js)
    thunder.ts              # le tonnerre de l'orage (dans le bus de la pluie ou de la tempête)
    channels/               # un canal par son : radio.ts, tracks.ts (pistes lofi), rain.ts, noise.ts (bruit blanc, rose, brun, vert, bleu, violet ; public/noise-worklet.js), fan.ts, purr.ts, outside.ts, waves.ts, rails.ts…
  ui/                       # TopBar, WeatherPicker (sélecteur de météo), WeatherSky (pluie et neige dans le ciel du fond), SkyLife (étoile filante, oiseau, éclair, crépuscule derrière la pièce), RoomPicker, Mixer, MixerCard, SleepTimer, FocusTimer (minuteur de concentration), QuickStart (la puce « Reprendre » : la dernière ambiance, sur le mixeur silencieux), StationButton (changer de station), MasterVolume, NoiseControls (couleur et tonalité de la carte « Bruit »), FanControls (la vitesse du ventilateur de la chambre), MixesMenu, SharedMix, InstallButton, icons.tsx, splash.ts (écran de chargement, HTML dans index.html)
  styles/tokens.css, app.css
tests/                      # npm run test:unit : tests unitaires des fonctions pures (node --test)
public/noise-worklet.js    # AudioWorklet des bruits blanc, rose, brun, bleu, violet, et vert (voir docs/NOISE.md)
scripts/encode-audio.mjs    # npm run audio : sources → Opus/WebM + MP3 dans public/audio/
scripts/check-stations.mjs  # npm run stations : vérifie la musique des stations (accords, notes, rythmes)
scripts/check-audio.mjs     # npm run audio:check : crêtes, sonie et paires webm + mp3 de public/audio/
scripts/measure-levels.mjs  # npm run audio:levels : sonie de chaque canal (rendu hors ligne dans Chromium), écarts à la médiane ; `--ids`, `--rooms`, `--seconds`, `--json`
scripts/mobile-audio.mjs    # un seul format de son dans les apps (WebM pour Android, MP3 pour iOS), après le build mobile
scripts/smoke.mjs           # npm run test:smoke : test de fumée dans Chromium (Playwright), chaque pièce en 390 px et en desktop
.github/workflows/ci.yml    # CI GitHub Actions à chaque push et pull request : build, traductions, crédits, tests unitaires, stations, audio:check (pas le test de fumée)
wrangler.jsonc              # hébergement : Cloudflare Workers publie dist/ (voir docs/DEPLOY.md)
public/_headers             # cache et en-têtes lus par Cloudflare ; netlify.toml dit la même chose pour Netlify (plus utilisé, gardé en réserve)
vite.config.ts              # dont vite-plugin-pwa : manifeste, service worker, cache des sons (voir docs/PWA.md)
capacitor.config.ts, android/, ios/   # l'app mobile (Capacitor) : le site embarqué dans une coque native (voir docs/MOBILE.md)
```

Principe clé : **une chambre est une donnée**. Les objets interactifs, les sons qu'ils pilotent, leurs ancres, le ciel et les lumières viennent de `rooms/*.ts`, pour pouvoir ajouter d'autres pièces (café, cabane sous la neige, toit-terrasse...) sans toucher au moteur.

## Conventions

- Interface en français (ton simple et chaleureux, tutoiement) et en anglais : les textes s'écrivent en français dans le code, et chaque texte visible a sa traduction dans le dictionnaire de `src/i18n.ts` (clé = le texte français ; un texte absent reste en français). Nouvelle pièce ou nouveau son : ajoute ses libellés, ses noms et ses sous-titres au dictionnaire.
- Mobile-first : tout doit marcher au doigt sur un téléphone de milieu de gamme à 60 fps.
- L'audio ne démarre qu'après un geste utilisateur (règle d'autoplay des navigateurs). Le premier toucher crée ou relance l'`AudioContext`.
- Chaque hotspot est un vrai `<button>` avec `aria-label` et `aria-pressed`. Le mixeur reste utilisable sans toucher la 3D.
- Respecter `prefers-reduced-motion` (pas de flottement de la pièce, pas d'animations de pulsation).
- **Le mixeur du bas reste compact** (remarque du propriétaire, 2026-11-27, à propos des trois pastilles de vitesse du ventilateur) : une carte de son = un nom, un volume ; pas de pastilles ni de réglages en plus (seules les cartes « Bruit » et « Météo », communes à toutes les pièces, en ont).
- Pas de nouvelle dépendance sans raison claire. Demander avant d'en ajouter une lourde.
- Composants petits, un objet 3D par fichier. Pas de logique audio dans les composants 3D : ils lisent le store, l'audio s'abonne au store.
- Le décor immobile va dans `<Static>` (il fusionne les maillages), ce qui bouge reste dehors ; le budget de dessin par pièce est dans `docs/ROOMS.md`.

## Direction artistique

- 3D isométrique (caméra orthographique), pièce en diorama qui flotte sur un ciel doux.
- Style gummy : formes arrondies partout, matériaux un peu brillants (clearcoat), couleurs pastel, rien de pointu.
- Chaque pièce a sa propre ambiance, de la lumière à l'interface (`ui`, `light` et `sky` de sa fiche) : la chambre est rêveuse (lilas, menthe, rose, un soir de pluie), la cabane un cocon de Noël (miel, canneberge, sapin, feu), et ainsi de suite. Une nouvelle pièce ne ressemble pas aux autres.
- Palette de base : lavande, menthe, rose, bleu canard, beurre, toffee (valeurs dans `docs/PROTOTYPE.md`) ; chaque pièce y ajoute la sienne dans son `materials.ts`.
- Typo : Gluten (titre), Nunito (texte), DM Mono (données).
- L'image d'inspiration d'origine est le travail d'un autre artiste : on s'en inspire pour l'ambiance, on ne reproduit pas sa scène.

## Le soin des ambiances

Le cœur du projet, c'est qu'une pièce ait un thème unique et détaillé. **Chaque détail compte** et on a le temps : mieux vaut passer plus de temps sur un objet que laisser le propriétaire revenir sur le même défaut. Un objet n'est pas fini parce qu'il compile : il l'est quand on le regarde en gros plan et qu'on comprend ce que c'est.

Les défauts qui reviennent le plus, à traquer avant de dire « fini » (explications et correctifs : `docs/ROOMS.md`) :

- **Ça grésille** : deux surfaces à la même hauteur (une boisson dans une tasse, la terre d'un pot, l'eau d'une vasque, la glace d'un seau, un volet collé sur une boîte) se disputent le pixel. Décale-les de 0,005 à 0,015. Un tiroir ou un panneau au ras de la façade d'un meuble grésille aussi : fais-le dépasser de 0,02. Les arêtes en pointillés viennent des ombres (déjà réglées dans `Lights.tsx`). Un damier très contrasté scintille : baisse le contraste. Un ponton posé sur un débarcadère, un chant au niveau du biseau d'un mur, deux boîtes voisines aux faces de côté communes (grès et brique d'un angle) clignotent aussi quand la pièce flotte (2026-11-11) : le détecteur `coplanar.js` du skill `audit-room` les liste.
- **Ça traverse le solide** : disques qui sortent d'un bloc plein, plaid enfoncé dans une assise, tige de plante qui passe à travers une planche, rails dans un tissu. Vérifie que rien n'entre dans un volume plein. Un bac a ses parois basses côté caméra.
- **On ne sait pas ce que c'est** : un détail minuscule posé sur une surface se lit comme du bruit. Fais-le grand et reconnaissable (un seau de bouteilles a un corps, une épaule, un goulot et une capsule), ou supprime-le.
- **Trop entassé** : répartis les objets dans toute la pièce (le fond et le devant, la gauche et la droite) ; ne remplis pas un seul coin. Garde au moins 0,15 de jeu entre deux objets posés au sol (un banc contre une télé, une poubelle dans un distributeur) et fais courir tuyaux et guirlandes en dehors des meubles : le skill `audit-room` a un détecteur de chevauchements.
- **Le rebond de clic déplace l'objet** : `useSquash` agrandit le groupe autour de son origine. Un objet interactif se pose avec `position` à son pied, jamais à l'origine du monde avec des enfants en coordonnées du monde.
- **Une animation qui saute** : n'écris jamais `sin(t * f(k))` avec une fréquence qui change ; additionne la phase image après image.
- **Un bouton mal placé** : l'`anchor` de l'objet est sur son corps, centré, pas à côté ni sur l'objet voisin. Vérifie avec la boîte englobante projetée.
- **Une fumée grossière** : `emit(..., { soft: true })` avec des volutes fines (`wispTexes`) pour une tasse et du brouillard doux (`mistTex`) ailleurs.
- **Une pièce animée qui quitte sa place** : un `useBeat` ou `useFrame` qui écrit `position.y = -dip` remplace la hauteur du JSX (touches d'orgue tombées au sol). Écris toujours `BASE + décalage`.
- **Des pieds pas droits** : une inclinaison de pieds au mauvais signe fait converger les pieds vers le bas ; vérifie de face que l'évasement va vers l'extérieur.
- **Des commandes qui touchent l'écran** : garde 0,05 de jeu entre le bord d'une lunette ou d'un cadran et les boutons voisins, et ne laisse pas la rangée du bas s'enterrer dans le coffre.
- **Du contenu caché par du transparent** : l'eau ou le verre qui écrit la profondeur masque ses bulles et ses poissons ; matériau du contenant en `depthWrite: false`, teinte distincte du mur derrière.
- **Un objet à l'envers ou de dos** : regarde de quel côté il fait face (la table à dessin montrait son dos). La caméra voit les faces +x et +z.
- **Quelque chose qui tombe dans un lieu couvert** : une pièce qui a un toit ou des murs n'a pas de gouttes, de ronds dans l'eau ni de flocons à l'intérieur. La pluie se voit dehors (par la baie, dans le ciel autour du diorama) ; à l'intérieur on montre l'humidité par des reflets et des flaques calmes.
- **Un visage qui fait casque** : sur un animal, le masque clair couvre tout le devant de la tête, yeux et bec posés dessus ; sinon la couleur du pelage entoure le visage comme un casque (les manchots de l'igloo). Mais pas jusqu'au sommet du crâne : vu d'en haut, un masque crème qui monte jusqu'en haut fait un manchot chauve (remarque du propriétaire, 2026-11-11) ; le crâne garde une calotte de la couleur du pelage. Dans une texture plus haute que large, un rayon vertical se convertit avec la hauteur (`R` de `Penguin.tsx` ne le fait que pour la largeur).
- **Une géométrie partagée qu'on transforme sur place** : `cyl`, `rbox`, `worldUV` et `SPH` sont en cache et partagées ; `.translate()` ou `.rotateZ()` dessus la change pour tout le monde, et encore à chaque retour dans la pièce (le cône du projecteur du sous-marin finissait dressé dans l'eau, 2026-11-11). Toujours `.clone()` d'abord.
- **Une aile ou une oreille plus fine que le pas du `blob`** : le rayon le plus petit reste à 1,2 × `h` au moins, sinon elle se découpe en morceaux détachés du corps (les mouettes en vol, « oiseau sans ailes », 2026-11-11).
- **Un blanc qui éblouit** : un nuage, de la neige, un mur clair n'est jamais 255 ; une grande surface reste sous 250 et son émission sous 0,12 le jour (les nuages de la chambre, 2026-11-11).
- **Une haie en boudin, un lampadaire dans un buisson** : une haie est un cœur bas et une rangée de buis, pas une boîte de plusieurs mètres ; lampadaires, poteaux et bancs gardent 0,3 de jeu avec les haies et les boules de buis du dehors (serre, 2026-11-11).
- **Un texte vu à travers une vitre** se lit à l'endroit depuis la caméra, jamais en miroir (la caméra voit les faces +x et +z) ; une étiquette de bidon ou un lettrage se pose sur un plan, pas sur une `rbox`.
- **Un récipient fermé** : `cyl` est un cylindre plein, son dessus couvre ce qu'on pose dedans (le cacao d'un quart, l'eau d'un seau, la neige d'une casserole). Un récipient qu'on regarde dedans est ouvert : paroi, paroi intérieure, fond, bord (`Vessel` dans `scene/igloo/Vessel.tsx`), et son contenu assez haut pour que le bord de devant ne le cache pas.
- **L'arrière est vide** : le haut de l'écran, c'est le fond de la pièce (la caméra voit +x et +z, le fond est en -x, -z). Un aplat de ciel là-haut est un défaut : pose des volumes derrière (immeubles, tours, collines…) qui dépassent le mur du fond et restent entre 5 et 10 du centre, sinon `skyFade` les efface.
- **Un dehors qui ne va pas avec la pièce** : mêmes matières, mêmes teintes, même pays et même activité qu'à l'intérieur (marché japonais : immeubles sombres de béton, enseignes en kana et kanji, étals de street food, distributeurs, fils ; jamais de brique européenne ni de lettrage latin). Le dehors du toit reste des toits plus bas et une ville de la même famille que les tours de la pièce.
- **Un horizon en lame** : des dunes ou des collines lointaines dont la face a plus de 0,7 de pente (la caméra regarde à 38°) cachent le sol derrière elles et font une arête nette sur le ciel, au lieu de se fondre dans la brume. Garde la pente sous 0,5 là où `skyFade` commence à voiler, et fais les palmiers du fond à 6 à 8 m (au-delà, leur couronne sort par le haut de l'écran) (oasis, 2026-11-19).
- **Un dehors à une autre échelle** : le dehors continue ce que la pièce montre déjà, à la même taille (petites tours dans la pièce du toit = petites tours dehors, pas de grandes). Compare fenêtres, étages, arbres côte à côte sur la capture.
- **Des coins du haut vides sur grand écran** : à 1440 px ils sont à 13 à 18 du centre, au-delà du fondu standard de `skyFade` (`r1` ≈ 12,5). Un décor lointain, bas et pâle, prend son propre fondu large (`r0` ≈ 9,5, `r1` ≈ 17,5 : falaises du phare, glaciers de l'igloo). Vérifie en 1440 et en 390 px (2026-11-11).
- **Un halo qui ne s'éteint pas avec la distance** : `skyFade` ne touche pas les `SpriteMaterial` ; fais un plan face caméra en matériau additif `skyFade({ additive: true })` (méduses du sous-marin).
- **Un groupe animé en trop de tracés** : fusionne ses maillages en un seul (`mergeGeometries`), une méduse passe de 8 tracés à 2.
- **Le même bâtiment dans plusieurs pièces** : un style par pièce (la serre avait le château de l'atelier et de la laverie ; elle a son manoir de brique).
- **Un décor sombre noyé dans une brume** : un ciel de jour trop clair et saturé (le marché, rose clair) ; ciel plus mat et fondu qui commence plus loin. La nuit, le gain de lune de `skyFade` suit la luminance : sans cela la neige virait au violet.
- **Un dehors qui ne dit pas où l'on est** : un skyline de tours identiques à fenêtres bleutées fait mégalopole chinoise, pas New York. Prends les matières, le matériel de toit et les repères du vrai lieu (brique, châteaux d'eau de bois, vapeur, escaliers de secours, gradins Art déco). Et remplis les quatre coins du haut de l'écran, le haut gauche compris.
- **Un cône de lumière à l'envers** : `CylinderGeometry(haut, bas, …)` a son haut en +y ; le bout étroit va à la source (lanterne), le large au loin.
- **Un objet posé mais invisible, ou qui gêne** : recadre où tu l'as mis ; un panier derrière un client, un poteau devant la fenêtre sont à déplacer ou à supprimer.
- **Des textures noires au retour sur l'onglet** : le navigateur peut vider le contexte WebGL ; `Stage.tsx` reconstruit le canvas (`ContextGuard`). Ne contourne jamais ce garde. Toute texture peinte passe par `makeCanvas` (`textures.ts`), qui crée un canvas en mémoire normale (`willReadFrequently`) : un canvas accéléré peut être vidé par le navigateur quand l'onglet dort, et sol et murs reviennent noirs (laverie, mobile, 2026-11-07).
- **Une ressource GPU refaite à chaque rendu** : un `useMemo` (texture canvas, géométrie) dont la dépendance est un tableau ou un objet neuf à chaque rendu du parent refabrique la ressource sans jamais la libérer (`GlowPoints`, le néon `Blade` du marché : +1 géométrie ou +4 textures par visite, 2026-11-12). Clé sur le contenu (`points.flat().join(',')`, `lines.join('\n')`) et `useEffect(() => () => tex.dispose(), [tex])` ; vérifie avec le test de fuite par pièce de `release-check`.
- **Des milliers de fenêtres en `rbox` à gros congé** : une `rbox` dont le congé dépasse 0,07 fait 588 triangles ; en série instanciée (`Batch` des fenêtres, volets et pots d'une ville du dehors) la salle de bain montait à 2,3 millions de triangles par image (2026-11-18). Une série de petites boîtes prend un `BoxGeometry` simple (12 triangles) ; le test de fumée échoue au-dessus d'un million.
- **Des textures trop lourdes pour un téléphone** : sur le GPU une image prend 4 octets par pixel plus ses mipmaps, quelle que soit la taille du fichier (un WebP de 60 Ko devient 1,4 Mo en 512 px). Les modèles Blender du café à textures cuites montaient la pièce à 110 Mo (2026-12-14) ; 128 px pour un petit objet, 256 par défaut, 512 pour une ou deux pièces maîtresses (`docs/BLENDER.md`). Le test de fumée échoue au-dessus de 48 Mo.
- **Un appui, un trait dessiné dans une texture au mauvais endroit** : l'appui de fenêtre de `farWall()` (atelier) était à y = 74 au milieu de la vitre (16 à 88) et barrait chaque fenêtre ; à vérifier sur une texture de façade en gros plan, de jour comme de nuit (2026-11-11).
- **Un objet pas assez abouti** : lisible mais pauvre. Chaque objet a 5 formes au moins, deux matières, une trace d'usage et un accessoire voisin ; l'extérieur visible de la pièce est habillé (voir le skill `audit-room`, « Pas assez abouti »).
- **Tout ce qui regarde la caméra est dans le noir** : une seule lampe au centre d'une pièce ouverte éclaire les faces tournées vers elle, et la caméra voit les autres (la tente, retirée le 2026-11-20 : caisse, bocal, bottes noirs de nuit). Ajoute un reflet doux venu de l'avant (une seconde lumière ponctuelle, `bounce` de `oasis/Lantern.tsx`), jamais plus de trois lumières. Et un objet minuscule posé sur une surface (une botte de 3 pièces, un ukulélé aux cordes épaisses) ne se lit pas : vérifie le gros plan, le contour d'abord (une botte est un contour extrudé, `outline`). Un modèle Blender à texture cuite (l'occlusion cuite l'assombrit déjà) sortait presque noir de nuit, vu de dos par rapport à la lampe (fauteuil et coffre du phare, 2026-12-15) : son matériau prend `useNightGlow` (`glb.ts`), une lueur de sa propre texture qui monte avec la nuit.
- **Un modèle trop sombre à côté de ses voisins** : sa texture cuite est lue sans `NoColorSpace` (plage et atelier, 2026-12-22). Le hook de la pièce le règle, avec la lueur de nuit et la libération du matériau.
- **Un volume retourné comme un gant** : faces vers l'intérieur, l'objet sort creux ou noir dans l'app alors que l'aperçu Blender est normal (trois coussins de l'oasis, sapins du train et de l'onsen, 2026-12-22). `node .claude/skills/audit-room/zfight.mjs <dossier> <pièce>` les compte et montre les pixels qui clignotent vraiment.
- **Un objet refait qui se lit comme autre chose, ou qui a perdu un détail** : sac noué en tête d'ail, rabat en panneau, pilastres en fenêtres, étoile de mer maigre, lettrage « LUFI AIR » disparu, lanternes qui ne s'allument plus (2026-12-22). Compare toujours l'avant et l'après, jour et nuit, et relis l'ancien TSX avant de le supprimer.
- **Deux fichiers dont le nom ne diffère que par la casse** (`palm.ts` et `Palm.tsx`) : sous Windows, `import './Palm'` peut ouvrir l'autre, et la pièce plante en dev (oasis, 2026-11-27). Un nom par fichier, sans jeu de majuscules.
- **Une radio qui ne va pas avec la pièce** : l'objet qui joue la musique est propre à la pièce (tourne-disque, shamisen, boombox, gramophone, ukulélé, jukebox…), pas une radio partout. Il a son id `radio`, le hook `useBeat` (`src/scene/objects/useBeat.ts`) et son libellé.

Comment travailler un objet :
1. Imagine-le entier (forme, matière, couleur dans la palette de la pièce, ce qu'il fait quand le son joue), puis modélise-le dans Blender (skill `blender-models`) ; les briques du code (`Part`, `Batch`, `Vines`, `Rock`, `Steam`, `useBeat`…) servent à ce qui bouge, s'allume, est transparent ou peint.
2. Regarde-le en **gros plan** (écran à densité 2, recadre dessus), pas seulement dans la vue d'ensemble de la pièce.
3. Cherche chaque défaut de la liste ci-dessus, objet par objet, avant d'annoncer que c'est fini.
4. Si une remarque du propriétaire revient, corrige la cause (ici ou dans les briques partagées) et ajoute-la à cette liste.

## Sons

Le moteur synthétise tout en direct (celui du prototype) : c'est le repli de tout son sans enregistrement, et la radio est générative (`src/audio/stations.ts`, `docs/RADIO.md`). Les boucles enregistrées se déclarent dans `loops` de la pièce (`docs/ASSETS.md`).
Licences : CC0 ou licence achetée qui permet l'usage commercial. Seule exception accordée par le propriétaire du projet : la Pixabay Content License, pour les boucles déjà listées (2026-10-02) et pour les futurs sons de météo (2026-10-24). Toute autre licence se demande d'abord.
Note la source de chaque fichier dans `public/audio/CREDITS.md`.
**Des sons de base, agréables, faits pour rester en fond** (remarque du propriétaire sur la cabane perchée et la laverie, 2026-11-07) : l'appli sert à mettre un son et à faire autre chose. Un objet interactif pilote un son **continu, doux et familier** (pluie, vent, feu, vagues, ruisseau, oiseaux, grillons, ventilateur, bourdonnement, machine qui tourne, musique), qu'on peut écouter une heure sans y penser. Jamais un bruitage ponctuel ou un détail (glaçons qui tintent, pièces de monnaie, linge qu'on plie, froissement de feuilles synthétique) : ça ne se supporte pas en boucle et ça n'a pas de sens pour l'ambiance. **Un son qu'on a envie d'écouter** (remarque du propriétaire, 2026-11-07) : cohérent avec la pièce ne suffit pas ; une personne doit le lancer exprès pour se détendre (pluie, feu, vagues, ruisseau, oiseaux, grenouilles, vent doux, musique, berceuse). Pas de bourdonnement d'insectes, de chaudière, de machine ou de grésillement. **Pas de son répété d'une pièce à l'autre** (remarque du propriétaire, 2026-11-07) : chaque pièce a ses propres sons, sauf la météo (`rain`) et la carte « Bruit » (`noise`, blanc / rose / brun / vert / bleu / violet, générée en direct par un AudioWorklet : voir `docs/NOISE.md`), deux exceptions voulues, présentes dans les dix-huit pièces sans objet 3D ; un son qui existe déjà ailleurs n'a aucun intérêt ici. Un son synthétisé n'est qu'un repli provisoire de l'enregistrement qui viendra. Un son nouveau doit être cohérent avec la pièce (on l'entendrait vraiment là) ET familier ; en cas de doute, demande. Pas d'enregistrement qui convienne : génère un son synthétisé continu et doux (provisoire), le propriétaire trouvera un enregistrement à associer.

## Les skills du projet (`.claude/skills/`)

Une pièce nouvelle les prend dans cet ordre : `room-objects` (objets et sons), `blender-models` (formes), `source-sounds` (enregistrements), `audit-room` (contrôle en gros plan), `release-check` (avant de pousser). `review-rooms` compare toutes les pièces entre elles. Un agent à qui on confie une pièce reçoit le nom des skills à lire dans sa consigne : il ne connaît pas la conversation.
Une remarque du propriétaire qui vaut pour la suite s'ajoute au skill concerné et à ce fichier, pas seulement au code.

## Commandes

```
npm install
npm run dev       # serveur local
npm run build     # doit passer sans erreur TS avant chaque commit
npm run preview
npm run audio     # encode audio-src/ vers public/audio/ (ffmpeg requis, voir docs/ASSETS.md)
npm run stations  # vérifie la musique des stations de la radio
npm run test:unit # tests unitaires (node --test, sans dépendance) des fonctions pures : tests/*.test.mjs, moins d'une seconde
npm run audio:check  # vérifie les crêtes (max -0,5 dBTP) et la sonie des sons de public/audio/ (ffmpeg requis)
npm test          # test:unit + build + stations + test de fumée (la CI fait les trois premiers ; le test de fumée se lance à la main)
npm run test:smoke   # test de fumée seul, sur le dist/ déjà construit
npm run mobile:sync  # construit et copie le site dans les apps Android (sons WebM) et iOS (sons MP3) ; :android ou :ios pour une seule (voir docs/MOBILE.md)
```

Tests unitaires (`tests/`, `node --test`, Node ≥ 22, pas de vitest) : ambiances et liens de partage (`state/mixes.ts`, courbe des volumes), bruit, météo, jour / nuit, repli du bruit (`audio/noiseGen.ts`, pentes spectrales), aides des stations.
`tests/register.mjs` résout les imports sans extension de `src/` ; `tests/setup.mjs` simule `localStorage` et `document` (le strict minimum). Un module testé ne doit pas toucher à three, au DOM ni à `import.meta.env` au chargement : sinon extrais la partie pure (comme `mixQuery` dans `mixes.ts`).
Nouveau test : `tests/<sujet>.test.mjs`, importe les sources avec leur extension `.ts`. La théorie musicale des stations reste dans `npm run stations`. Le rendu et les sons restent au test de fumée.
Pour vérifier qu'un test mord : casse une règle à la main (la √ de `sliderOf`), il doit rougir.

Le test de fumée (`scripts/smoke.mjs`) sert `dist/` avec `vite preview` et ouvre chaque pièce dans Chromium sans écran (WebGL logiciel),
en 390 px tactile puis en 1440 px : la pièce se charge, le canvas dessine, un `<button>` avec `aria-label` et `aria-pressed` par objet,
une carte par son dans le mixeur (la carte « Bruit » dans la barre du haut), un clic sur une carte allume un son ; aucune erreur en console ni « Enregistrement indisponible ».
Ce qu'il attend vient des fiches `src/rooms/*.ts` : une pièce ajoutée est testée d'office. Compte 3 à 6 minutes (4 navigateurs en parallèle).
Il faut le Chromium de Playwright : `npx playwright install chromium` une fois (ou `LOFI_CHROMIUM` = chemin d'un Chromium).
Il affiche les triangles par image et la mémoire des textures de chaque pièce, et échoue au-dessus de `LOFI_SMOKE_MAX_TRIANGLES` (1 000 000 par défaut) ou de `LOFI_SMOKE_MAX_TEXTURE_MB` (48 Mo : RGBA décompressé et mipmaps, `window.__lofiTextures()` liste les plus grosses) ; les compteurs viennent de `window.__lofiStats`, chargé seulement si l'adresse porte `?stats` (`src/scene/stats.ts`, absent du bundle normal ; `window.__lofi` reste réservé au dev).
`LOFI_SMOKE_ROOMS=cafe,market` ne teste que ces pièces ; en échec, les captures sont dans `test-results/`.
La CI (`.github/workflows/ci.yml`) lance à chaque push et pull request le build, les traductions, les crédits, les tests unitaires et les stations ; `audio:check` y tourne à part, avec ffmpeg installé par apt. Le test de fumée n'y est plus (demande du propriétaire, 2026-12-02) : lance-le à la main après un changement de pièce, de scène ou de moteur.

## Avant de dire qu'une tâche est finie

1. `npm run build` passe (et `npm run stations` si la musique des stations a changé). Après un changement de pièce, de scène ou de moteur : `npm run test:smoke`.
2. Pour une pièce nouvelle ou beaucoup retouchée : lance le skill **`audit-room`** (`.claude/skills/audit-room/SKILL.md`) et colle son rapport dans ta réponse. Une pièce n'est pas finie sans lui.
   Sinon, vérifie ce que la modification touche, dans le navigateur, **en gros plan** pour un objet (voir « Le soin des ambiances » : chaque défaut de la liste, objet par objet). Pas besoin de revoir toutes les pièces, en mobile et en desktop, de jour et de nuit, à chaque fois : la vérification complète (largeur mobile 390 px et desktop, jour et nuit) est pour les gros changements de rendu ou de moteur.
3. Pour un changement de moteur, compare au prototype : mêmes sons, mêmes interactions (sauf changement voulu).
4. Ne commite et ne pousse que sur demande.
