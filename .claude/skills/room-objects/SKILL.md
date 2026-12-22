---
name: room-objects
description: Choisir, concevoir et sonoriser les objets interactifs d'une pièce de LufiRoom (nouvelle pièce, ou objet à ajouter). À lancer dès qu'on crée une pièce, qu'on veut « un objet de plus », « un nouveau son », ou que l'utilisateur demande des objets qui donnent envie de toucher et d'écouter pour étudier, lire ou dormir. Garantit un son propre à chaque objet (jamais repris d'une autre pièce), agréable (ASMR, étude, sommeil), cohérent avec l'histoire de la pièce, visible quand il joue, et branché de bout en bout (données, canal audio, enregistrement, niveaux, traductions, préréglages).
---

# Objets interactifs d'une pièce

Un objet interactif de LufiRoom est une promesse : « touche-moi, je fais un son que tu as envie d'entendre pendant une heure ». Il doit donc être **juste** (il appartient à cette pièce), **unique** (son son n'existe nulle part ailleurs), **doux** (on peut travailler ou s'endormir dessus) et **vivant** (on voit qu'il joue).

**L'ordre pour une pièce nouvelle** : les sons et les objets d'abord (ce skill), puis les formes (`blender-models`), puis les enregistrements (`source-sounds`), puis `audit-room`, puis `release-check`.

Règles de la maison : `CLAUDE.md` (« Le soin des ambiances », « Sons », licences). Après construction : skill `audit-room`.

## Étape 1 — Inventaire (5 minutes, obligatoire)

1. Les sons qui existent déjà, toutes pièces confondues (et leurs enregistrements dans `public/audio/`, à réutiliser, voir l'étape 1 quater) : `grep -n "build:" src/audio/engine.ts` (le registre `CHANNELS`) et `SoundId` dans `src/rooms/types.ts`. **Un nouvel objet a un identifiant de son qui n'est pas dans cette liste**, et un son qui ne ressemble pas à un existant (pas de « pluie 2 », pas de « feu 2 », pas d'un second bruit de pages). Une pièce peut reprendre un son *générique* (pluie, chat) seulement si l'utilisateur le demande.
2. Les objets de la pièce (`objects` de `src/rooms/<id>.ts`) et ce que la pièce raconte (le commentaire en tête de sa scène, `src/scene/<id>/<Id>Scene.tsx`).
3. Les zones vides de la pièce (capture de jour, vue d'ensemble) et **la carte des objets interactifs** : relève l'`anchor` de chacun dans `objects` et place-les sur un plan de la pièce en neuf cases (fond / milieu / devant × gauche / centre / droite).

## Étape 1 bis — Où le poser : éparpiller

Les objets interactifs sont **répartis dans toute la pièce**, pas entassés dans un coin. On doit avoir envie de parcourir la pièce du regard pour les trouver.

- **Une case vide d'abord.** Le nouvel objet va dans une des neuf cases qui n'a pas encore d'objet interactif, de préférence au devant ou au milieu (le fond est souvent déjà pris par la fenêtre, la radio, la lampe).
- **Pas de grappe.** Au plus 2 objets interactifs dans la même case, et au moins **1,2** (unités de la scène) entre l'ancre du nouveau et celle de chacun des autres. En dessous, les boutons se chevauchent à l'écran, surtout sur téléphone.
- **Exception seulement si le contexte l'impose.** Deux objets peuvent être proches quand l'histoire le veut vraiment : le fouet à matcha posé sur le même plateau que la théière, l'encrier sur le bureau à côté du journal. Dans ce cas, garde au moins **0,6** entre les ancres, décale-les en hauteur, et écris la raison en une ligne dans la description du composant.
- **Le meuble suit l'objet, pas l'inverse.** Si la seule place cohérente est dans une zone déjà chargée, déplace plutôt l'objet sur un autre meuble ou ajoute un petit meuble (tabouret, guéridon, étagère) dans une case vide.
- **Vérifie à l'écran** : capture jour, desktop et 390 px, avec les points blancs des boutons visibles. Les boutons doivent être répartis sur toute la pièce et ne jamais se toucher.

Toujours : 0,15 au moins entre deux objets posés au sol (CLAUDE.md, « Trop entassé »).

## Étape 1 ter — Le dehors fait partie de la pièce

Quand on crée une pièce (ou qu'on ajoute un objet qui change ce qu'on voit au-dessus et autour), pense au dehors **dès le départ** (`docs/ROOMS.md`, « Le dehors d'une pièce ») :

- **Pas de vide derrière.** Le haut de l'écran, c'est l'arrière de la pièce (-x, -z) : il doit porter des volumes (immeubles, tours, toits, forêt, collines, mer, rochers) qui montent au-dessus du mur du fond. Une pièce dont l'arrière est un aplat de ciel est à refaire.
- **Le dehors parle du même lieu.** Mêmes teintes et mêmes matières que l'intérieur, architecture et écriture du pays : un marché japonais donne dehors des immeubles sombres de béton, des enseignes en kana et kanji, des distributeurs, des étals de street food, des fils électriques ; jamais de lettrage latin ni de brique européenne.
- **Reconnaissable et à l'échelle.** Le dehors dit *où* on est (New York : brique, châteaux d'eau de bois, vapeur, escaliers de secours, repères Art déco ; pas une grille de tours identiques) et garde la taille de ce que la pièce montre déjà (petites tours dedans = petites tours dehors). Remplis les quatre coins du haut de l'écran, pas seulement le centre.
- **Du vivant autour.** Un lieu qui vit (marché, café, laverie) montre dehors ce qu'on y fait : étals, vitrines, véhicules, lanternes.
- **Chaque objet qu'on pose doit se voir** : recadre où tu l'as mis. Un objet derrière un client ou un meuble (le panier de la laverie) ou un poteau devant la fenêtre sont des erreurs de placement.
- **Un cône de lumière** (faisceau, halo) est étroit à la source et large au loin.

## Étape 1 quater — Des sons de base, agréables, faits pour le fond (remarque du propriétaire, 2026-11-07)

L'appli sert à lancer un son et à faire autre chose. Chaque objet pilote donc un **son de base** :
- **continu, doux, familier** : pluie, vent, feu, vagues, ruisseau, oiseaux, grenouilles, berceuse, musique (et le ronron d'une machine à laver ou d'un ventilateur seulement quand l'enregistrement est doux et que l'objet est la pièce). Il tient une heure sans qu'on y pense ;
- **cohérent avec la pièce** : on l'entendrait vraiment là ;
- **jamais un bruitage de détail** : glaçons dans une carafe, pièces de monnaie, linge qu'on plie, froissement de feuilles synthétique. Ils fatiguent en boucle et ne font pas une ambiance (la cabane perchée et la laverie ont dû être refaites pour ça) ;
- **un son qu'on a envie d'entendre** (remarque du propriétaire, 2026-11-07) : être « plausible dans la pièce » ne suffit pas. Un bourdonnement de bourdons ou le souffle d'une chaudière sont cohérents, mais personne ne les met en fond pour se détendre. Teste chaque idée avec la question : « est-ce qu'une personne lance ce son exprès, pour travailler, lire ou dormir ? ». Oui : pluie, feu, vagues, ruisseau, oiseaux, grenouilles, vent doux, musique, berceuse, cloches de vent. Non : insectes qui bourdonnent, machines et chaudières, ventilation industrielle, grésillements, tout ce qui évoque un bruit à supporter. Quand le seul son possible d'un objet est désagréable, l'objet est du décor, ou on choisit un autre objet de la pièce ;
- **un son qu'aucune autre pièce n'a** (remarque du propriétaire, 2026-11-07) : ne répète pas un son d'une pièce à l'autre, chaque son doit avoir un intérêt dans **cette** pièce (la météo, `rain`, est la seule exception). Avant de choisir, relis la liste des sons existants (étape 1) et prends une famille de sons **absente** : si ton idée existe déjà ailleurs, change d'objet ou de pièce. La pièce choisie se décide d'abord sur ses sons : une pièce dont les sons sont tous déjà pris ailleurs n'a pas d'intérêt ;
- **pas d'enregistrement qui convient ? génère-en un provisoire** (remarque du propriétaire, 2026-11-07) : le son n'a pas besoin d'exister déjà. Écris un canal synthétisé **continu et doux** (`src/audio/channels/`, voir `cicadas.ts`, `fan.ts`, `neon.ts`), branché de bout en bout ; le propriétaire trouvera ensuite un enregistrement à associer par `loops`. Le repli synthétisé reste une vraie ambiance (pas un bruitage), et son commentaire dit qu'il est provisoire ;
- si aucun son de base ne va avec l'objet, même généré, **l'objet n'est pas interactif** : c'est du décor ;
- **ne garde pas de code mort** : quand un son disparaît, retire son canal, son identifiant (`SoundId`), son icône, sa teinte et ses synchronisations de scène (`pulses`).

## Étape 2 — Choisir l'objet : la grille

Propose 3 candidats par pièce, puis garde celui qui coche le plus de cases. **Un candidat qui rate une case « bloquante » est écarté.**

| Critère | Bloquant ? | Question |
|---|---|---|
| Cohérent | oui | Quelqu'un vivant dans cette pièce aurait-il cet objet sous la main, ce soir ? (un fouet à matcha dans l'onsen oui, dans le sous-marin non) |
| Son unique | oui | Ce son n'existe dans aucune autre pièce (étape 1) et ne ressemble à aucun |
| Doux | oui | On l'écouterait 1 h en étudiant ou pour s'endormir. Pas d'aigu perçant, pas de bip, pas d'alarme, pas de cri, pas de coup sec répété, pas de grincement, pas de souffle de respiration humaine |
| Geste humain ou nature | — | Les sons préférés de l'ASMR sont des gestes lents : tricoter, fouetter, verser, feuilleter, gratter une plume, moudre, battre des cartes, un bâton de pluie, l'eau qui coule |
| Continu ou régulier | — | Un fond continu (eau, souffle) ou un geste qui revient sans cesse (aiguilles, pinceau) ; pas un évènement unique qu'on attend |
| Visible quand il joue | — | Quelque chose bouge : les aiguilles s'entrecroisent, la vapeur monte, le fouet tourne, le sable coule |
| Reconnaissable de loin | — | Une silhouette qu'on comprend sans l'étiquette (voir « On ne sait pas ce que c'est » dans CLAUDE.md) |
| Trouvable | — | Un enregistrement existe (Pixabay, CC0) ou se synthétise bien (bruits filtrés, gouttes, grains) |

**Les gestes de cette liste ne valent que continus** : aiguilles qui tricotent, pinceau, eau qui coule, oui ; un coup de carte ou une pièce qui tombe, non (revue du 2026-11-11 : la grille favorisait les gestes alors que la règle de base les écarte quand ils sont ponctuels).

Familles de sons qui marchent pour l'étude et le sommeil : **eau** (filet, versement, gouttes espacées, bulles douces), **papier et bois** (feuilles, plume, pinceau, cartes, boulier, aiguilles de bois), **textiles** (tricot, couture), **souffle** (vapeur douce, sable, bâton de pluie), **cuisine lente** (moudre, fouetter, remuer). À éviter : métal qui claque, électronique, voix, animaux qui crient, moteurs, **et tout ce qui frotte, râcle ou broie** (moulin à café, moulin à poivre, ponceuse, lime, mortier : le grain abrasif fatigue l'oreille au bout de quelques minutes, même quand le geste est humain). Un geste est agréable quand il **glisse, tombe, souffle ou claque doucement** (eau, papier, bois, tissu), pas quand il **gratte**.

**Règles d'ancrage (refus de l'utilisateur sur capture, octobre 2026) :**
- **Rien ne flotte.** Tout objet suspendu a un support visible et plausible : un crochet, une corde, une étagère, un clou. Un parapluie « accroché » à un bras de laiton trop fin se lit comme en l'air : écarté. Si le support est trop petit pour se voir, change d'objet ou de porteur (ici : le manteau déjà accroché au portemanteau, qui goutte).
- **Un souvenir ne se pose pas sur un pied de sol.** Un bâton de pluie, une conque ou un instrument d'ornement s'accroche au mur ou se pose sur un meuble ; un support de bois planté au milieu du tapis fait « jouet ». Le geste (basculer, tourner) se fait autour d'un pivot réel.
- **Les plantes se soignent comme le reste** : pot assez grand pour la plante, tiges qui ondulent (`Vines`, brique partagée), feuilles serrées et de tailles variées ; trois ficelles droites avec trois feuilles se lisent « moches ».

Test d'écoute avant de proposer un objet : imagine le son 20 minutes de suite (l'appli tourne des heures), en fond, à voix basse, et demande-toi quel moment on finirait par attendre. Si une seule seconde du son (un raclement, un grincement, un cliquetis métallique, un souffle humain) te ferait baisser le volume, écarte l'objet. Mieux : fais écouter un extrait à l'utilisateur avant de construire.

## Étape 3 — Concevoir l'objet

1. **Fiche** dans `src/rooms/<id>.ts` :
   - `objects` : `{ id, target, label: 'Objet · ce qu'il fait', anchor }` — l'ancre sur le corps de l'objet, centrée.
   - `sounds` : `{ id, name, chip, volume, sub }` — un nom court, un sous-titre vivant (« les aiguilles s'entrecroisent »), un volume par défaut bas (0,4 à 0,6). Ce volume est une **position de curseur** : le moteur joue à `volume² × base` (même courbe que le volume général, `docs/MIXES.md`, « Courbe des volumes »), donc 0,5 sonne à peu près à moitié aussi fort que 1. Une pièce nouvelle porte aussi, en dernière carte et éteinte, la carte commune `{ id: 'noise', name: 'Bruit', chip: 'var(--c-noise)', volume: 0.4 }` (bruit blanc, rose, brun, vert, bleu, violet généré en direct, sans objet 3D ni enregistrement : `docs/NOISE.md`) ; le test de fumée la vérifie dans chaque pièce.
   - `presets` : ajoute le son au préréglage où il a sa place (lire, dormir, travailler).
2. **Types** : le nouvel identifiant dans `SoundId` (et `ObjectId` si l'objet est nouveau), `src/rooms/types.ts`.
3. **Forme** : un modèle Blender (skill `blender-models`), pas un empilement de `Part`. Sépare dès le départ la forme fixe (le `.glb`) et ce qui bouge quand le son joue (dans le TSX, à la bonne place sur le modèle).
   **Scène** : un fichier par objet dans `src/scene/<id>/`, posé avec `position` à son pied (rebond de clic), `userData={{ id }}` sur le groupe, `useSquash`. Ce qui ne bouge pas en `<Static>` imbriqué ; ce qui bouge quand le son joue lit `isActive(useStore.getState(), '<son>')` dans un `useFrame` (jamais de logique audio dans la scène).
4. **Ce qu'il fait quand il joue** : une animation lente, liée au son (vitesse du geste ≈ rythme du son), qui respecte `reduceMotion`. Pour un geste ponctuel (verser, piquer, une bulle), synchronise-le sur ce qu'on entend : le canal appelle `pulse(ctx, '<son>', t)` (`src/audio/events.ts`) et l'objet lit `useStore.getState().pulses['<son>']` dans son `useFrame` (voir `igloo/Thermos.tsx`).
5. **Fini, pas seulement lisible** : 5 formes au moins, deux matières, une trace d'usage et un accessoire voisin (voir `audit-room`, « Pas assez abouti »).
   Les pièges de construction qui ont déjà coûté un aller-retour (détail dans `audit-room`, étape 2) : une géométrie de `parts.tsx` se `.clone()` avant de la transformer (elle est partagée) ; une aile ou une oreille en `blob` reste plus épaisse que le pas `h` ; la caméra voit le dessus des objets (un masque de visage ne monte pas jusqu'au crâne) ; une haie est une rangée de buis, pas une boîte ; deux surfaces au même plan clignotent (décale de 0,012 au moins) ; un blanc pur éclairé aveugle (nuage, neige : 0xf0 à 0xf4).
6. **Traductions** : libellé, nom et sous-titre dans `src/i18n.ts` (français → anglais).
7. **Icône** de la carte du mixeur : `soundIcons` dans `src/ui/icons.tsx`.

## Étape 4 — Le son

1. **Enregistrement d'abord** (le synthétique sonne faux sur les gestes humains). Sources : CC0, ou Pixabay (exception accordée, voir CLAUDE.md) ; propose 2 ou 3 pistes de recherche à l'utilisateur (mots-clés anglais), il choisit par capture. Note la source dans `public/audio/CREDITS.md`.
2. **Préparer** : sans évènement marquant, durée et canaux selon le type de son (skill `source-sounds`, « La boucle juste » : 45 à 60 s pour une grande texture, 30 à 45 s mono pour un objet, un nombre entier de périodes pour un son rythmé), dans `audio-src/<pièce>/<son>.wav`, puis `npm run audio` (−20 LUFS, Opus + MP3). Freesound : `npm run source` fait la recherche et la préparation.
3. **Déclarer** dans `loops` de la pièce : `{ src: 'audio/<pièce>/<son>', gain: 0.8 }`.
4. **Canal** `src/audio/channels/<son>.ts`, enregistré dans `CHANNELS` (`src/audio/engine.ts`), avec la bonne lecture :
   - geste irrégulier ou court qu'on entendrait boucler (aiguilles, pinceau, cartes, arrosoir, bouilloire) → `kit.grainsOr` (segments tirés au hasard) ;
   - fond continu (eau, souffle) de 30 s ou plus, sans alerte d'`analyze-sound.cjs` → `kit.loopOrChannel` ; **un fichier plus court ne se joue jamais en boucle simple** ;
   - son rythmé (rails, horloge, sonar) → `kit.loopOrChannel` seulement s'il est coupé sur un nombre entier de périodes, sinon `kit.shotsOr` d'un temps isolé (le fondu de 2 s fait trébucher un rythme) ;
   - évènement espacé (un versement, un tir) → `kit.shotsOr` avec un `gap` de plusieurs secondes.
   Toujours une synthèse de repli dans le dernier argument (un bruit filtré qui évoque le son suffit).
5. **Niveaux** (pont `window.__lofi.audio`, voir `audit-room` étape 1.5) : fond continu −28 à −32 dB RMS, geste ponctuel ≈ −10 dB de crête ; règle `base` dans `CHANNELS`. Lance aussi `npm run audio:levels --rooms <pièce>` : il rend chaque canal hors ligne et donne sa sonie ; un canal à plus de ±3 dB de la médiane (−26,9 LUFS au 2026-11-13) est à revoir, et chaque son synthétisé de repli doit sonner du même niveau que ses voisins (les repères : `brook`, `frogs`, `rainbarrel`, `cicadas` étaient 5 à 15 dB trop hauts parce que réglés sans mesure). Écoute ensuite **avec les autres sons de la pièce** : le nouveau ne doit pas les couvrir. La chaîne de sortie (liant doux, passe-haut 25 Hz, limiteur −3 dB) est commune à tous les sons : n'ajoute pas de compresseur dans un canal pour « tenir » un évènement fort, baisse son `base`.

## Étape 5 — Vérifier

- `npx tsc --noEmit -p .`, `npm run build`, console vide.
- Objet en gros plan, jour et nuit (défauts de CLAUDE.md), son allumé : l'animation se voit, le bouton est sur l'objet.
- Le son tourne 20 minutes, avec les autres sons de la pièce, sans lasser : pas de moment qu'on attend, pas de rythme qui trébuche, pas de clic aux raccords.
- Inventaire relancé (étape 1) : l'identifiant est unique.
- Fond et dehors (étape 1 ter) : capture plein écran, rien de vide derrière la pièce, dehors du même lieu.
- Carte relancée (étape 1 bis) : les objets interactifs couvrent la pièce, aucune grappe sans raison écrite, les boutons ne se touchent pas.
- `npm run test:smoke` (`LOFI_SMOKE_ROOMS=<id>`) : triangles, tracés et Mo de textures sous les budgets de `blender-models`.
- Skill `audit-room` si la pièce est nouvelle ou beaucoup retouchée.

## Idées déjà retenues (à ne pas reprendre ailleurs)

| Pièce | Objet | Son (`id`) |
|---|---|---|
| Chambre | diffuseur d'huiles qui brume | `mist` |
| Cabane | panier de tricot, aiguilles en bois | `knit` |
| Café | manteau mouillé du portemanteau, qui s'égoutte sur le paillasson (un parapluie suspendu à un bras de laiton a été refusé : il flottait) | `drip` |
| Plage | bâton de pluie en bambou, accroché au mur du fond (sur un pied au sol : refusé, « bizarre ») | `rainstick` |
| Plage | barque au large (dehors du bungalow), le clapotis de l’eau contre la coque | `lapping` |
| Train de nuit | jeu de cartes, une réussite | `cards` |
| Toit-terrasse | arrosoir sur les aromates | `watering` |
| Atelier | pinceau sur la toile du chevalet | `brush` |
| Onsen | bol et fouet à matcha | `whisk` |
| Phare | plume d'oie et encrier, le journal de bord | `quill` |
| Sous-marin | grand coquillage qu'on porte à l'oreille (son synthétisé, faute d'enregistrement) | `shell` |
| Marché de nuit | (néon et boulier retirés : devenus décor, leurs sons n'existent plus) | — |
| Train de nuit | sablier de laiton sur la tablette (le sable coule, il se retourne) | `sand` |
| Atelier | bol chantant sur son zafu, ronds de lumière | `bowl` |
| Onsen | cascade en deux étages (à la place du shishi-odoshi) | `waterfall` |
| Igloo | fenêtre de glace sur l'aurore boréale (le ciel qui chante) | `aurora` |
| Igloo | trou de pêche dans la glace (clapotis, bulles) | `icehole` |
| Igloo | moufle qu'on coud sur un billot | `sew` |
| Igloo | thermos de cacao qu'on verse dans un quart émaillé | `cocoa` |
| Cabane perchée | nichoir au rouge-gorge (et hulotte la nuit) | `outside` (oiseaux de base) |
| Cabane perchée | hamac qui se balance | `cicadas` |
| Cabane perchée | le chêne, le vent dans les feuilles | `wind` (vent de base) |
| Cabane perchée | ruisseau en contrebas | `brook` |
| Laverie de nuit | lave-linge au tambour qui tourne | `wash` |
| Laverie de nuit | sèche-linge (ronron chaud) | `tumble` |
| Laverie de nuit | extracteur, néon | `fan`, `neon` : **à remplacer**, ils reprennent des sons de la chambre et du marché, et un bourdonnement (revue du 2026-11-11) |
| Serre | bassin aux nénuphars | `frogs` |
| Serre | boîte à musique | `musicbox` |
| Serre | tonneau d'eau de pluie | `rainbarrel` |
| Serre | fontaine du parc (dehors de la serre), le jet qui retombe dans le bassin | `fountain` |
| Serre | volière de fer blanc à dôme et toit de pagode vert-de-gris, sur un pied tourné, avec quatre oiseaux de forêt tropicale d'une seule peau (perruche, deux tangaras, colibri) qui sautillent et penchent la tête au rythme des chants : des phrases irrégulières de cinq « oiseaux » aux timbres distincts (sifflements glissés, trille, notes liquides, roucoulement, pépiements) dans l'air feuillu d'une serre humide (son synthétisé, provisoire) ; autre chose que `outside` (oiseaux de base) et `frogs` | `aviary` |
| Café | joueur de handpan sur le trottoir de devant, son étui ouvert (dehors du café) | `handpan` |
| Café | horloge à balancier au mur du fond (régulateur de noyer et de laiton, cadran à l'heure réelle) : un tic-tac lent et feutré, une seconde par battement, tic et tac de timbres différents (son synthétisé, faute d'enregistrement) | `clock` |
| Marché de nuit | yagura de la fête bon-odori au bout de la rue, taiko et lanternes (tambour et flûte, au loin) | `bonodori` |
| Marché de nuit | aquarium d'étal d'un marchand de carpes koï (trois koï, gravier, herbes, filtre suspendu, pierre à air) : le filet du filtre et des bulles rares et feutrées (son synthétisé, faute d'enregistrement) | `aquarium` |
| Laverie de nuit | fenêtre éclairée de l'immeuble d'en face, un piano droit et quelqu'un qui joue | `windowpiano` |
| Laverie de nuit | petite voiture jaune garée le long du trottoir de la rue de droite (panier de linge sur sa galerie), phares et essuie-glaces quand le son joue, d'autres voitures passent sur la route mouillée : le chuintement lointain des pneus sur l'asphalte (son synthétisé, provisoire ; la voiture est dehors, la rue derrière la vitrine est trop étroite pour un objet cliquable qui reste lisible) | `wetroad` |
| Toit-terrasse | saxophoniste sur le toit d’en face (dehors), un air lent de saxo alto | `sax` |
| Atelier | accordéoniste en marinière sur le toit voisin (dehors), une valse, le soufflet qui respire | `accordion` |
| Cabane | hibou sur son chicot, au bord du sentier (dehors de la cabane), la forêt de nuit | `owl` |
| Cabane | chien qui dort sur le tapis tressé, le flanc qui respire avec le son (provisoire : synthèse, une respiration lente et un ronflement très doux) | `snore` |
| Chambre | ventilateur de bureau (une seule vitesse : les pastilles d'intensité ont été retirées le 2026-11-27, elles agrandissaient le mixeur), `docs/FAN.md` | `fan` |
| Phare | pêcheur qui rame au large (dehors du phare), les avirons dans l’eau calme | `oars` |
| Cabane perchée | joueur de flûte debout sur le pont de corde (dehors), un air lent de pâtre (son synthétisé, faute d’enregistrement) | `flute` |
| Igloo | guitariste en parka rouge sur une plaque de glace (dehors), une guitare nylon qui égrène des accords lents | `guitar` |
| Sous-marin | la grande méduse du courant (dehors), tout le banc chante : une nappe de verre, lointaine | `jellies` |
| Onsen | joueuse de koto à genoux sur un tatami, devant le sentier (dehors de l’onsen), des cordes pincées en gamme hirajoshi (son synthétisé, faute d’enregistrement CC0) | `koto` |
| Salle de bain | robinet col de cygne de la baignoire, le filet d'eau chaude dans un bain plein (son synthétisé, provisoire) | `faucet` |
| Salle de bain | mousse du bain (canard, bulles de savon), le pétillement doux de milliers de bulles (son synthétisé, provisoire) | `suds` |
| Salle de bain | douche à effet pluie dans sa niche de zellige, la pluie chaude sur le carrelage avec la réverbération d'une pièce carrelée (son synthétisé, provisoire) | `shower` |
| Avion de nuit | hublot sur l'aile et son réacteur : le souffle grave des moteurs entendu dans la cabine (son synthétisé, provisoire) | `jet` |
| Avion de nuit | violoncelle sanglé sur le siège voisin : nappe de cordes et phrases lentes en ré majeur (son synthétisé, provisoire) | `lullaby` |
| Oasis du désert | auvent de toile rayée sur ses perches, le vent doux qui passe sur le sable des dunes (son synthétisé, provisoire) | `dunes` |
| Oasis du désert | grand palmier dattier, les palmes qui bruissent dans la brise (son synthétisé, provisoire) | `palms` |
| Oasis du désert | mare et sa petite source de pierre, le filet d'eau et le clapotis rond (son synthétisé, provisoire) | `oasis` |
| Salle de bain | capybara dans un baquet de bois aux yuzus, au milieu de la pièce (idée du propriétaire) : l'eau chaude qui roule lentement contre les douelles à chaque respiration et un yuzu qui se cogne de loin en loin (son synthétisé, provisoire) | `capybara` |
| Avion de nuit | ocarina-oiseau d'argile d'un passager, sur une écharpe pliée, siège du couloir : une valse lente en ré majeur, notes liées presque pures (son synthétisé, provisoire) ; autre chose que la flûte de la cabane perchée | `ocarina` |
| Avion de nuit | chaton roux dans son sac de transport sur un siège : le ronron enregistré de la chambre, **repris à la demande du propriétaire** (seule reprise de son voulue avec la météo et le bruit) | `purr` |
| Oasis du désert | dromadaire accroupi devant le camp (dehors), collier à pompons et cloches de cuivre qui se balancent : les clochettes d'une caravane au pas lent, trois notes rondes qui ne tombent jamais ensemble, sur un souffle de sable (son synthétisé, provisoire) | `caravan` |

Mets ce tableau à jour à chaque objet ajouté **et à chaque son retiré** : la liste réelle est `sounds` de chaque `src/rooms/<id>.ts` (`grep -n "id: '" src/rooms/*.ts`), pas ce tableau.

## Idées écartées (et pourquoi)

À relire avant de proposer : ne repropose pas ce qui a déjà été refusé.

| Objet | Son | Raison |
|---|---|---|
| Moulin à café manuel (café) | moulure de grains | refusé par l'utilisateur : « pas agréable à écouter » — le grain abrasif qui broie fatigue (règle « frotte, râcle, broie » de l'étape 2) |
| Verre de thé, livre (train), crayon (atelier), shishi-odoshi (onsen), néon et boulier (marché) | remuer, pages, crayon, bambou, bourdonnement, perles | aucun enregistrement CC0 doux et continu trouvé : objets devenus décor, remplacés par sablier, bol chantant, cascade (2026-11-15) |
| Bouche d'aération, musique d'aéroport, battement de cœur dans un couffin (avion), petite harpe, fontaine de galets, verres chantants, ocean drum, brosse à cheveux (salle de bain) | souffle, nappes, cœur, arpèges, eau, verre, vagues, brosse | proposés le 2026-11-27, aucun retenu ; le propriétaire a voulu des objets de passagers et un animal (avion), un capybara (salle de bain) |
| Troupeau de vaches à cloches (train, dehors) | cloches de vache | tout le dehors du train défile (voie, pré, collines) : le hotspot est fixe et ne peut pas suivre l’objet ; seul un élément immobile convient, et il n’y en a pas dehors (2026-11-15) |

Quand l'utilisateur refuse un objet ou un son, ajoute-le ici avec sa raison, et corrige la règle de l'étape 2 si la raison est générale.
