import { Part, WIN, rbox } from '../parts'
import { M } from '../materials'
import { K } from './materials'

// Les murs : la face du fond est à z = -3,0, celle de gauche à x = -3,0 (le mur est plat, sans la moindre moulure).
// Ici : corniche, plinthe de noyer, et l'encadrement de pierre de la vitrine. Tout dépasse de 1 à 6 cm, rien à fleur.
const noShadow = { castShadow: false, receiveShadow: false } as const

export function CafeTrim() {
  const cx = (WIN.x0 + WIN.x1) / 2, w = WIN.x1 - WIN.x0
  return (
    <>
      {/* corniche sur les deux murs (une seule barre, en retrait : le fil de la guirlande court juste devant) */}
      <Part geo={rbox(6.2, 0.1, 0.06, 0.025)} m={M.cream} p={[0.1, 4.23, -2.97]} {...noShadow} />
      <Part geo={rbox(0.06, 0.1, 6.2, 0.025)} m={M.cream} p={[-2.97, 4.23, 0.1]} {...noShadow} />
      {/* plinthe de noyer : le long du mur du fond, à droite du comptoir, et dans la partie avant du mur de gauche */}
      <Part geo={rbox(4.1, 0.2, 0.05, 0.02)} m={K.walnut} p={[1.1, 0.1, -2.975]} {...noShadow} />
      <Part geo={rbox(4.1, 0.035, 0.07, 0.015)} m={K.walnut} p={[1.1, 0.215, -2.965]} {...noShadow} />
      <Part geo={rbox(0.05, 0.2, 1.5, 0.02)} m={K.walnut} p={[-2.975, 0.1, 2.4]} {...noShadow} />
      <Part geo={rbox(0.07, 0.035, 1.5, 0.015)} m={K.walnut} p={[-2.965, 0.215, 2.4]} {...noShadow} />
      {/* encadrement de pierre de la vitrine : deux montants, un linteau, un dessous d'appui à trois consoles */}
      {[WIN.x0 - 0.1, WIN.x1 + 0.1].map((x) => (
        <Part key={x} geo={rbox(0.16, WIN.y1 - WIN.y0 + 0.3, 0.07, 0.025)} m={M.cream} p={[x, (WIN.y0 + WIN.y1) / 2 + 0.07, -2.965]} />
      ))}
      <Part geo={rbox(w + 0.5, 0.15, 0.08, 0.03)} m={M.cream} p={[cx, WIN.y1 + 0.12, -2.96]} />
      <Part geo={rbox(0.2, 0.2, 0.1, 0.03)} m={M.cream} p={[cx, WIN.y1 + 0.14, -2.95]} />
      {[WIN.x0 + 0.18, cx, WIN.x1 - 0.18].map((x) => (
        <Part key={x} geo={rbox(0.12, 0.2, 0.24, 0.03)} m={M.cream} p={[x, WIN.y0 - 0.19, -2.89]} />
      ))}
    </>
  )
}
