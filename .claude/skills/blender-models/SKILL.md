---
name: blender-models
description: Modéliser dans Blender (scripts Python bpy) les meubles, objets, plantes, personnages et le dehors d'une pièce de LufiRoom, puis les brancher dans la scène. À lancer dès qu'on crée une pièce, qu'on ajoute ou refait un objet 3D, qu'un modèle fait pauvre, sort trop sombre ou mal lisible, ou que l'utilisateur parle de Blender, de modèles 3D ou de « niveau du café ». Donne la chaîne complète (script, cuisson, compression, composant), les budgets, les défauts déjà payés, et la façon de répartir plusieurs pièces entre plusieurs agents.
---

# Modèles Blender d'une pièce

**La norme, depuis le 2026-12-22 : presque tout ce qu'on voit est un modèle Blender** (15 à 57 par pièce). Un objet nouveau ne se construit plus en `Part` empilés. Le propriétaire veut « plus qualitatif, plus massif, plus gummy, plus de détails », et des risques sur les formes, sans perdre l'ambiance propre de la pièce.

Référence technique (moteur, options, mémoire, tableau des 18 pièces) : `docs/BLENDER.md`. Ici : comment travailler. Après : skill `audit-room`.

## 1. Ce qui devient un modèle, ce qui reste dans le TSX

| Modèle `.glb` | Reste dans le TSX |
|---|---|
| meubles, accessoires, plantes, instrument de musique, animaux et personnages, îlot ou socle, dehors proche et visible | murs et sols texturés, plans peints (affiches, enseignes, écrans, cadrans), eau, verre, vitres |
| la forme fixe d'un objet animé | ce qui bouge ou s'allume (aiguille, hélice, soufflet, flamme, vapeur), `userData={{ id }}`, `anchor`, `useSquash`, `useBeat` |

Un modèle **remplace** le code : supprime l'ancien TSX, ses matériaux et ses textures. Avant de supprimer un fichier, cherche qui l'importe : la laverie prend ses immeubles à l'atelier (`Block`, `Chimney`, `Antenna`), le phare ses goélands à la plage (`Soarers`). Si tu touches à l'un, regarde et teste l'autre.

## 2. La chaîne

1. **Inventaire** : chaque objet de `src/scene/<pièce>/` et `out/`, modèle ou code. Commence par le centre et les objets interactifs, finis par les bords et le dehors.
2. **Script** `scripts/blender/<pièce>/<objet>.py` : repère de three.js (y haut, face avant +z, pied à l'origine, mètres), briques de `gummy.py`, aides de la pièce dans `_lib.py`. Exemples aboutis : `scripts/blender/cafe/`, `roof/` (couleurs de sommets), `onsen/`.
3. **Regarde-le** : lance le script seul (il écrit un `.glb` brut), puis `python scripts/blender/preview.py <brut.glb> <sortie.png>`. Itère jusqu'à ce qu'on le reconnaisse sans étiquette. Un objet n'est pas fini parce qu'il s'exporte.
4. **Cuis et compresse** : `python scripts/blender/build.py <pièce> <objet>`, une cuisson à la fois. Ne pose pas la variable `BAKE` : `build.py` la règle. S'il affiche `ECHEC … sa texture a disparu`, le modèle d'avant a été remis.
5. **Branche-le** dans le composant avec le hook de la pièce (`baked.ts` ou `models.ts`), `<Static>` autour de ce qui ne bouge pas.
6. **Regarde dans l'app**, jour **et nuit**, en gros plan : `node .claude/skills/blender-models/closeup.mjs <dossier> <pièce> d|n` (densité 2), puis `audit-room/zoom.sh` ou `sheet.sh`.

Python avec `bpy` : `pip install bpy` dans un environnement virtuel (Python 3.13). Pas de Blender à installer. Les `.glb` sont versionnés.

**Une pièce neuve** a besoin de son hook : copie `src/scene/onsen/baked.ts`. Il doit mettre `NoColorSpace` sur la texture, donner la lueur de nuit (`emissive: 0xffffff`, `emissiveMap: map`, `useNightGlow`) et libérer le matériau au démontage.

## 3. Texture cuite ou couleurs de sommets ?

- **Couleurs de sommets, sans texture** : le meilleur choix pour le dehors, les petits objets, les séries. Zéro Mo, un matériau pour toute une zone, et `<Static>` fusionne avec le reste. Le toit entier tient ainsi en 108 tracés et 16,5 Mo.
- **Texture cuite** : pour une matière qui se voit de près (bois veiné, velours, tricot). 128 px pour un petit objet, 256 par défaut, 512 pour une ou deux pièces maîtresses.
- **Regroupe par zone** : un mur habillé, un bureau garni, un coin entier en un seul modèle. Un modèle cuit par bibelot coûte un tracé et un matériau chacun.

Budgets par pièce, mesurés au test de fumée :

| | Objectif | Échec du test |
|---|---|---|
| Triangles | 850 000 | 1 000 000 |
| Textures | 40 Mo | 48 Mo |
| Tracés (une passe) | 100 à 250, jamais plus que le tableau de `docs/BLENDER.md` sans raison | — |

Mesure dans **ta** pièce : vérifie `window.__lofi.store.getState().room`. La chambre est la pièce par défaut, et plusieurs agents semblent avoir rendu ses chiffres à la place des leurs. Le compteur du serveur de développement donne plus que le test de fumée ; seul ce dernier fait foi. Trop lourd : `decimate` (0,5 à 0,6) sur les plus gros, ombre portée coupée sur les objets lointains ou fins.

## 4. Les défauts déjà payés

**Couleur et lumière**
- **Trop sombre, trop saturé** : il manque `NoColorSpace` sur la texture (plage et atelier, trouvés des mois après). Compare toujours l'objet à ses voisins en code.
- **Noir la nuit** : la lampe éclaire l'autre face. Lueur de nuit, sur tout modèle cuit.
- **Un papier rouge allumé reste rouge** : lueur tirée vers l'or, `emissive.setRGB(1.15, 2.5, 1.7)` (lanternes de l'onsen).
- **Creux ou noir dans l'app, normal dans l'aperçu Blender** : volume retourné comme un gant (coussins de l'oasis, toit de la pagode). `lathe` et `softbox` s'en protègent (`outward` de `gummy.py`) ; pour une forme faite main, appelle `outward(bm)`. Un `LatheGeometry` de three veut son profil **du bas vers le haut** (les sapins étaient creux). `audit-room/zfight.mjs` les compte.
- **Un plan peint posé sur un cadre du modèle** : 0,005 devant sa face, jamais à la même cote (les tarifs de la laverie clignotaient). Pareil pour deux tissus ou des rangs de tuiles qui se recouvrent.
- **Un trait blanc au bord d'un toit** : une gouttière de zinc clair en plein soleil. Prends une teinte sourde.

**Forme**
- **Il ressemble à autre chose** : sac noué d'une houppe = tête d'ail ; rabat relevé = panneau ; pilastres étroits et clairs = fenêtres ; abat-jour ouvert vu d'en haut = tasse ; île sous un nuage = champignon ; parabole de face = horloge ; pouf à côtes = cocotte. Pour chaque objet, demande-toi ce que verrait quelqu'un sans étiquette, **vu d'en haut à 38°**.
- **Pas assez gummy** : bras ou pieds fins (étoile de mer). Épaissis, arrondis (`r` 0,03 à 0,12).
- **Franges, cordes, fils trop fins** : dents de peigne ou invisibles. Glands épais, 0,009 de rayon au moins.
- **Grand aplat brun** : il se lit comme une flaque. Raie, mèches, bord, motif.
- **Personnage** : épaules, bras, mains qui touchent ce qu'elles tiennent. **Animal** : une seule peau, genoux, oreilles, museau.
- **Rien ne flotte** : lampe, mouette ou meuble posés sur leur appui. Un contenu ne dépasse pas de son contenant (le monstera de la bulle).

**Technique**
- **`mergeAttributes() failed… itemSize`** : le glTF donne des couleurs à 4 composantes. Ramène-les à 3 flottants (`usePlant` de `greenhouse/models.ts`) et ajoute des UV vides s'il en manque.
- **`rot` de `gummy.py`** suit l'ordre d'Euler de Blender : sûr sur un axe seulement ; sinon `eul` ou `place`.
- **`useGlb` rend une géométrie partagée** : `.clone()` avant de la transformer.
- **Ne recompresse jamais un `.glb` déjà compressé.**
- **Un détail perdu en route** : relis l'ancien TSX avant de le supprimer. Le lettrage « LUFI AIR » avait disparu du chariot de l'avion.

## 5. Plusieurs pièces, plusieurs agents

Seulement si l'utilisateur le demande.

- **Un agent par pièce, 5 ou 6 à la fois**, par vagues. Donne à chacun : sa pièce, son port Vite, ses chiffres de départ au test de fumée, ce skill à lire, les fichiers partagés à préserver, les pièces voisines à regarder.
- **Chacun n'écrit que dans** `scripts/blender/<pièce>/`, `public/models/<pièce>/`, `src/scene/<pièce>/`. Ni moteur, ni objets partagés, ni docs : il signale ses besoins dans son rapport.
- **Aucun ne commite, ne construit ni ne lance le test de fumée** : la session principale le fait, une fois par vague.
- **Limite d'utilisation atteinte** : leur travail reste sur le disque. Vérifie `git status` et `tsc`, puis relance le **même** agent là où il s'est arrêté.
- **Rapport demandé** : modèles et composants, tailles de texture, triangles, tracés et Mo avant et après, ce qui a été vu en gros plan, ce qui reste imparfait.
- **Un rapport n'est pas une preuve** : regarde toi-même l'avant / après et refais les mesures.

Après chaque vague : `tsc`, build, `LOFI_SMOKE_ROOMS=<pièces> npm run test:smoke` avec les pièces voisines, planche avant / après jour et nuit envoyée au propriétaire, liste des défauts restants, puis la question du commit. Garde les captures « avant » **avant** de commencer : on ne peut plus les refaire ensuite.
