# Modèles Blender

**La méthode de travail (étapes, budgets, défauts, répartition entre agents) est dans le skill `blender-models`** ; ici, la référence technique.

Essai commencé le 2026-12-14 sur le café, étendu aux dix-huit pièces : des objets modélisés avec Blender (script Python `bpy`, sans interface), exportés en `.glb`, chargés par le moteur. Le modèle donne la **forme**, le moteur garde le **rendu** gummy (matériaux `skin`, `K.*`, ombres, occlusion, flou lointain).

## Chaîne

1. `scripts/blender/cafe/<objet>.py` : le modèle, avec les briques de `scripts/blender/gummy.py` (`rbox`, `ell`, `cyl`, `cone`, `lathe`, `torus`, `export`). Repère de three.js (y haut, face avant vers +z, mètres, pied à l'origine) : le module convertit vers Blender.
2. `public/models/cafe/<objet>.glb` : le fichier écrit par `export()`. Une seule géométrie, couleurs de sommets (`COLOR_0`), pas de matériau, pas d'UV.
3. `src/scene/glb.ts` : `useGlb('cafe', '<objet>')` rend la géométrie (partagée : ne jamais la transformer sur place, `.clone()` d'abord) ; `preloadGlb` lance le chargement. Le composant de l'objet l'utilise comme n'importe quelle géométrie : `<Part geo={geo} m={velour} />`. Le matériau doit avoir `vertexColors` (`skin(...)` de `scene/materials.ts`, comme les `blob`).

4. **Compression** (obligatoire avant de livrer : 6,2 Mo → 1,4 Mo pour le café) : pour chaque fichier,
   `npx @gltf-transform/cli@4 optimize <source>.glb public/models/cafe/<nom>.glb --compress meshopt --simplify false --texture-compress webp`
   (fait par `build.py`, qui ne recompresse que les modèles que les scripts viennent d'écrire : un WebP réencodé perd un peu à chaque passage ;
   `--all` recompresse tout).
   Les positions sont alors quantifiées avec une transformation sur le nœud : `useGlb` la rétablit (sans elle les objets sortent géants).
   Garde les sources non compressées hors de `public/` (le script `export()` écrit la version brute ; recompresse après chaque relance).

## Moteur v2 (2026-12-14) : options de `export()`

- `python scripts/blender/build.py cafe [objet…]` régénère et compresse tous les modèles d'une pièce (en parallèle, 40 s pour le café).
- `blend=0.03` : fond tous les volumes en **une seule peau lisse** (remaillage voxel, couleurs reprises par plus proche voisin), comme l'union lisse des `blob`. Pour les corps épais et mous (fauteuil, coussin, personnage) ; une pièce plus fine que 2 voxels disparaît (rayons, franges).
- `polish=True` : cuit dans les couleurs de sommets l'occlusion ambiante, l'éclaircissement des arêtes convexes, l'assombrissement des creux, une variation de teinte, et densifie le maillage (`maxlen`, `cap`) pour porter ces couleurs. Réglages : `ao`, `edge`, `vary`, `foot`, `maxlen`, `cap`.
- `disp=0.006, disp_freq=11` : plis et bosselures le long des normales (velours, cuir, pâte).
- **Mesuré sur le café** : `polish` appliqué à tous les objets ajoute 150 000 triangles (590 000 → 740 000, 970 000 avec un maillage plus fin) pour une différence presque invisible à l'échelle de la pièce, et un rendu un peu plus sombre ; il est donc **désactivé par défaut**. `blend` + `disp` se voient bien sur les objets mous (fauteuil). À l'échelle d'une pièce entière, c'est la silhouette et la couleur des objets qui font la différence, pas la finition.

## Moteur v3 (2026-12-14) : textures cuites

- `kind='wood' | 'wood_v' | 'fabric' | 'marble' | 'metal' | 'leather' | 'stone' | 'knit'` sur chaque brique (ou `set_kind(obj, …)`) : une matière procédurale de Blender (veinage, trame, veines, stries, craquelures, grain, mailles) module la couleur de la pièce.
- `export(..., bake=256)` : dépliage UV, cuisson (Cycles) de la couleur, de l'occlusion et d'une normal map à demi-taille, écrites dans le .glb. Côté moteur : `const { geo, map, normalMap } = useGlbSkin('cafe', '<objet>')` puis `skin({ map, normalMap, vertexColors: false, … })` dans un `useMemo` (exemple : `Armchair.tsx`).
- **Budget mobile** : sur le GPU une image est décompressée (4 octets par pixel, un tiers de plus pour les mipmaps) : 1,4 Mo en 512 px, 0,33 Mo en 256 px, 0,08 Mo en 128 px, quelle que soit la taille du WebP. La passe 3 du café (une texture de 1024, une de 768, dix-huit de 512, avec leurs normal maps) montait à **110 Mo** de textures pour la pièce, de quoi faire perdre le contexte WebGL à un téléphone. Règle : **128 px** pour un petit objet (tasse, livre, tête, pièces fines de laiton), **256 px** par défaut, **512 px** pour une ou deux pièces maîtresses par pièce, jamais plus. Le café est ainsi à 43 Mo (17 Mo de modèles, le reste en textures peintes), 3,7 Mo à télécharger.
- Le test de fumée mesure la mémoire des textures de chaque pièce et échoue au-dessus de 48 Mo (`LOFI_SMOKE_MAX_TEXTURE_MB`) ; `window.__lofiTextures()` (adresse avec `?stats`) liste les plus grosses.
- Pour réduire les textures sans recuire (une cuisson de 1024 px prend 15 min) : `npx @gltf-transform/cli@4 resize <glb> <sortie> --pattern gummy_albedo --width 256 --height 256` (puis `--pattern normal` à la moitié), et `build.py <pièce> --all`.

## Couleurs

Le moteur désactive la gestion des couleurs (`ColorManagement.enabled = false`, `scene/materials.ts`) : les couleurs de sommets sont les hex bruts, comme celles des `blob`. `gummy.py` les écrit telles quelles (une conversion en linéaire assombrissait tout, corrigé le 2026-12-14).

Pour relancer : un Python avec `bpy` (`pip install bpy`, Python 3.13 ; Blender n'est pas installé en tant que programme) puis `python scripts/blender/cafe/<objet>.py`. Les `.glb` sont versionnés : le site n'a pas besoin de Blender pour tourner.

## Règles du style gummy

- Arêtes très arrondies partout (`r` de 0,03 à 0,12 selon la taille), 4 à 6 segments par congé ; rien de pointu, pas de plan à angle vif.
- Une couleur par partie, en pastel de la palette de la pièce (valeurs de `materials.ts`) ; une trace d'usage et un accessoire voisin (voir CLAUDE.md, « Le soin des ambiances »).
- Pas de faces coplanaires entre deux volumes (elles grésillent) : décale de 0,005 à 0,015. Un volume qui en traverse un autre doit être voulu (union lisse impossible ici : cache la jonction sous un bourrelet).
- Budget : le café est à 664 000 triangles par image avec ses modèles (le plafond du test de fumée est 1 000 000) et 43 Mo de textures (plafond 48 Mo, voir « Moteur v3 »).
- Ce qui bouge (aiguilles, fumée, rebond de clic), le son, les bouteilles à étiquette, les textures peintes restent dans le TSX : le modèle ne contient que la forme fixe.

## Les dix-sept autres pièces (2026-12-15)

Le café a ouvert la voie ; les dix-sept autres pièces ont reçu leurs modèles le lendemain, un agent par pièce (scripts dans `scripts/blender/<pièce>/`, modèles dans `public/models/<pièce>/`, un `baked.ts`, `models.ts` ou `decorMat.ts` par pièce pour le hook de chargement). Test de fumée complet (18 pièces, 390 px et desktop) : tout passe, au plus 804 000 triangles (onsen) et 39,8 Mo de textures (café).

À retenir pour la suite :
- **Couleur** : chaque hook de chargement met `map.colorSpace = NoColorSpace` (le moteur n'a pas de gestion des couleurs : sans cela le cuit sort plus sombre et saturé) et prend un `lift` de matériau (1 à 1,45) : l'occlusion cuite et le motif assombrissent le bois (× 0,65 à 0,75). Réglages de cuisson plus doux sur les pièces claires : `bake_ao` 0,3, `pattern` 0,15, `normal` 0,3.
- **Regrouper** : un modèle « zone » (une carriole avec ses tabourets, un lit avec sa literie) coûte un tracé ; un modèle par bibelot en coûte un chacun. Les 17 pièces ajoutent de 2 à 14 tracés.
- **Rotations** : le `rot` de `gummy.py` suit l'ordre d'Euler de Blender (Rz·Ry·Rx), pas celui de three (Rx·Ry·Rz) : seules les rotations sur un seul axe sont sûres ; pour deux axes, `place` / `eul` de la `_lib.py` de la pièce.
- **Surfaces ouvertes** : un volume fermé à l'envers sort gris (coussins de la plage) ; la `_lib.py` de la plage retourne les volumes à l'envers.
- **Ce qui est resté en TSX partout** : tout ce qui bouge ou joue un son (`useBeat`, `useSquash`, flammes, vapeur, eau, aiguilles, animaux animés), les verres et surfaces transparentes, les textes et affiches peints.
- **Pas encore refait** (idées pour une seconde passe) : sous-marin (vannes, manomètres, couchette, poissons, coffres), avion (hublots, valises, violoncelle), oasis (chameau, palmiers, narguilé), phare (rochers, goélands), igloo (radio, séchoir, blocs de glace), onsen (montagnes, bambou, érable), serre (papillons, fontaine), laverie (comptoir, table à plier).

## Passe de revue (2026-12-15)

- **La nuit** : un modèle cuit vu de dos par rapport à la seule lampe de la pièce sort presque noir (phare, atelier, sous-marin). Le hook de la pièce
  donne au matériau `emissive: 0xffffff, emissiveMap: map` et appelle `useNightGlow(m, base, nuit)` de `scene/glb.ts` : une lueur de sa propre
  couleur qui monte avec la nuit, sans toucher au jour. Les pièces dont le hook a déjà une lueur fixe (toit, serre, laverie, salle de bain…) n'en
  ont pas besoin.
- **Les franges fines** (le plaid du lit de la chambre) : des cônes blancs de 0,009 se lisaient comme les dents d'un peigne. Un gland tricoté
  (brin court et pompon) dans la couleur du tissu.
- **Une peau à plat** (la peau de renne de l'igloo) : lisse et d'une teinte, elle se lisait comme une flaque de café. Une raie sombre continue,
  des mèches allongées couchées dans le sens du poil, peu contrastées (des taches contrastées font un cookie), un bord clair plus large.
- `useAtelierModel` libère maintenant son matériau (`dispose`), comme les autres hooks.

## Seconde passe : tout au niveau du café (2026-12-22)

Les dix-sept autres pièces ont été reprises, un agent par pièce : presque tout ce qui était construit en code (meubles, accessoires, plantes,
personnages, dehors proche) est maintenant un modèle. Restent en TSX ce qui bouge, s'allume ou est transparent, et les plans peints.
Test de fumée des 18 pièces, desktop (une passe, sons coupés) :

| Pièce | Triangles | Tracés | Textures |
|---|---|---|---|
| Chambre | 519 000 | 112 | 29,1 Mo |
| Cabane | 617 000 | 134 | 22,0 Mo |
| Café (inchangé) | 656 000 | 263 | 39,8 Mo |
| Plage | 671 000 | 173 | 25,4 Mo |
| Train de nuit | 617 000 | 201 | 23,1 Mo |
| Toit-terrasse | 507 000 | 108 | 16,5 Mo |
| Atelier | 643 000 | 108 | 20,6 Mo |
| Onsen | 742 000 | 142 | 18,3 Mo |
| Phare | 476 000 | 138 | 20,9 Mo |
| Sous-marin | 635 000 | 197 | 22,2 Mo |
| Marché de nuit | 556 000 | 233 | 30,8 Mo |
| Igloo | 573 000 | 186 | 22,6 Mo |
| Cabane perchée | 682 000 | 143 | 26,0 Mo |
| Laverie de nuit | 512 000 | 241 | 36,1 Mo |
| Serre | 625 000 | 116 | 17,4 Mo |
| Salle de bain | 722 000 | 135 | 17,5 Mo |
| Avion de nuit | 607 000 | 120 | 28,9 Mo |
| Oasis du désert | 806 000 | 123 | 36,2 Mo |

À savoir pour régénérer ou ajouter un modèle :
- **`BAKE`, à ne pas poser** : c'est un interrupteur dans certaines pièces (chambre, oasis, onsen, sous-marin, cabane perchée, train : sans lui, pas de
  texture) et une taille en pixels dans les autres (`BAKE=1` y donnerait une texture d'un pixel). `build.py` règle la bonne valeur pour chaque script,
  et remet l'ancien modèle si sa texture a disparu. Pour un essai rapide, lance le script seul, sans `build.py`.
- **Couleurs de sommets sans texture** (toit, îles de la plage, nuages de la chambre) : zéro Mo, un seul matériau pour toute une zone, et `<Static>`
  fusionne avec le reste. C'est le meilleur choix pour un dehors ou un petit objet. Le glTF donne des couleurs à 4 composantes : ramène-les à 3
  flottants (`usePlant` de `greenhouse/models.ts`), sinon `mergeGeometries` échoue (« itemSize »).
- **Pièces liées** : la laverie prend ses immeubles à l'atelier (`Block`, `Chimney`, `Antenna`), le phare ses goélands à la plage (`Soarers`) :
  teste les deux quand tu touches à l'une.
- **Lueur de nuit d'une matière très colorée** (lanternes rouges de l'onsen) : `emissive` blanc la laisse rouge ; pousse le vert et le bleu au-dessus
  de 1 (`setRGB(1.15, 2.5, 1.7)`) pour tirer vers l'or.
- **Formes qui se lisent mal** : un sac de toile noué d'une houppe fait tête d'ail (ouvre-le, plein), un rabat relevé fait panneau, des pilastres
  étroits et clairs sur un bassin font fenêtres, une étoile de mer aux bras fins perd son côté gummy.
