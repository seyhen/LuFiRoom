import { CanvasTexture } from 'three'
import { blob, ell } from '../blob'
import { M, gummy } from '../materials'
import { Part, SPH, cyl, rbox } from '../parts'
import { makeCanvas } from '../textures'
import { innerR } from '../igloo/Vessel'
import { preloadGlb } from '../glb'
import { GLOSS, MARBLE, METAL, WOOD, useBaked } from './decorMat'
import { Candle } from '../objects/Candle'
import { K } from './materials'

// Une page imprimée : un titre de chapitre, une lettrine, des lignes de texte grises (lisibles comme du texte, pas comme du bruit).
const page = (() => {
  const [c, x] = makeCanvas(128, 176)
  x.fillStyle = '#fbf3e4'; x.fillRect(0, 0, 128, 176)
  x.fillStyle = '#7a2e3a'; x.fillRect(14, 16, 22, 22)
  x.fillStyle = '#5b5560'
  x.fillRect(42, 20, 60, 6)
  for (let i = 0; i < 13; i++) {
    const y = 46 + i * 9.5, w = i === 12 ? 52 : 100 - ((i * 37) % 11)
    x.globalAlpha = 0.55
    x.fillRect(14, y, w, 3.5)
  }
  x.globalAlpha = 1
  return gummy(0xffffff, { map: new CanvasTexture(c), roughness: 0.8, clearcoat: 0.05 })
})()
// La chaise de bistrot : le bois vient de Blender (chair.py) ; son coussin matelassé (creusé au milieu) est un blob.
const PAD = blob(
  [ell([0, 0, 0], [0.19, 0.035, 0.19], { color: 0xffffff }), ell([0, 0.035, 0], [0.07, 0.02, 0.07], { op: 'sub', k: 0.04 })],
  { h: 0.016, k: 0.04 },
)
import { Steam } from '../objects/Steam'

// Le guéridon, le livre, la tasse et la théière sont modélisés dans Blender (scripts/blender/cafe/gueridon.py) : un plateau de marbre
// veiné au jonc de laiton, une ceinture de fonte à clous de laiton, une colonne tournée à bagues, trois pieds. Le texte des pages,
// le thé, la fumée, le scone et la bougie restent ici.
preloadGlb('cafe', ['gueridon_top', 'gueridon_base', 'chair', 'book', 'teacup', 'saucer', 'teapot'])

// Le coussin prend la matière de la chaise (rose, beurre) : sans couleur de sommet, pour fusionner avec les autres pièces de même matière.
PAD.deleteAttribute('color')

/** Chaise de bistrot en bois courbé, dossier rond : pieds tournés, assise moulurée, jonc, arceau bombé (Blender, chair.py) ; le coussin reste ici. */
export function BistroChair({ position, rotation = 0, seat = M.pink }: { position: [number, number, number]; rotation?: number; seat?: typeof M.pink }) {
  const [FRAME, wood] = useBaked('chair', WOOD)
  return (
    <group position={position} rotation-y={rotation}>
      <Part geo={FRAME} m={wood} />
      <Part geo={PAD} m={seat} p={[0, 0.535, 0]} castShadow={false} />
    </group>
  )
}

/**
 * Table de lecture, au milieu : plateau de marbre sur pied de fonte, un livre ouvert (on lit le texte), un thé, un scone, une bougie à côté.
 * Quelqu'un vient de se lever : sa chaise est tirée, son pull sur le dossier.
 */
export function ReadingTable() {
  const [TOP, stone] = useBaked('gueridon_top', MARBLE), [BASE, lacquer] = useBaked('gueridon_base', METAL), [BOOK, leather] = useBaked('book', { roughness: 0.6, clearcoat: 0.3 })
  const [TEACUP, china] = useBaked('teacup', GLOSS), [SAUCER, china2] = useBaked('saucer', GLOSS), [TEAPOT, china3] = useBaked('teapot', GLOSS)
  return (
    <group position={[1.1, 0, 1.3]}>
      <Part geo={TOP} m={stone} />
      <Part geo={BASE} m={lacquer} />
      {/* le livre ouvert : couverture bordeaux aux coins dorés, deux blocs de pages qui remontent vers le dos, le signet ; le texte imprimé par-dessus */}
      <group position={[-0.1, 0.805, 0.06]} rotation-y={0.5}>
        <Part geo={BOOK} m={leather} castShadow={false} />
        {[-1, 1].map((s) => (
          <group key={s} position={[s * 0.115, 0.03, 0]} rotation-z={s * -0.07}>
            <mesh position={[0, 0.0205, 0]} rotation-x={-Math.PI / 2} material={page}>
              <planeGeometry args={[0.19, 0.27]} />
            </mesh>
          </group>
        ))}
      </group>
      {/* le thé (tasse et soucoupe de Blender, la cuillère dessus), le scone à la confiture */}
      <Part geo={TEACUP} m={china} p={[0.22, 0.806, -0.12]} scale={1.2} castShadow={false} />
      <Part geo={cyl(innerR(0.05, 0.04, 0.07, 0.055, 0.008), innerR(0.05, 0.04, 0.07, 0.055, 0.008), 0.006, 18)} m={K.tea} p={[0.22, 0.806 + 0.0655 * 1.2, -0.12]} scale={[1.2, 1, 1.2]} castShadow={false} />
      <Steam at={[0.22, 0.93, -0.12]} />
      <Part geo={SAUCER} m={china2} p={[-0.2, 0.806, -0.22]} scale={1.25} castShadow={false} />
      {/* la théière : un ventre rond, un couvercle à bouton de laiton, un bec courbe, une anse */}
      <group position={[0.08, 0.806, -0.34]} rotation-y={0.5} scale={1.15}>
        <Part geo={TEAPOT} m={china3} />
      </group>
      <Part geo={SPH} m={K.scone} scale={[0.06, 0.04, 0.06]} p={[-0.2, 0.845, -0.22]} />
      <Part geo={SPH} m={K.berry} scale={[0.035, 0.012, 0.035]} p={[-0.2, 0.882, -0.22]} castShadow={false} />
      <Candle position={[0.3, 0.805, 0.2]} holder="jar" height={0.08} radius={0.035} />
      <BistroChair position={[-0.62, 0, -0.38]} rotation={0.95} seat={M.pink} />
      <group>
        <BistroChair position={[0.72, 0, 0.42]} rotation={-2.3} seat={M.butter} />
        {/* le pull vert laissé sur le dossier */}
        <group position={[0.86, 0.94, 0.56]} rotation-y={-2.3}>
          <Part geo={rbox(0.34, 0.12, 0.08, 0.04)} m={K.jumper} />
          <Part geo={rbox(0.08, 0.3, 0.06, 0.03)} m={K.jumper} p={[-0.13, -0.17, 0.02]} rotation-z={0.15} castShadow={false} />
        </group>
      </group>
    </group>
  )
}
