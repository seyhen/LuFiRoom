import { useT } from '../i18n'
import { Suspense, useEffect, useLayoutEffect, useRef, useState, type MutableRefObject } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { Raycaster, Vector2, Vector3, type Group, type Object3D, type OrthographicCamera } from 'three'
import { useStore } from '../state/store'
import { roomById } from '../rooms'
import type { ObjectId, Room as RoomData } from '../rooms/types'
import { clamp } from '../math'
import { pointer, reduceMotion } from './anim'
import { coarsePointer } from '../motion'
import { shadowTex } from './textures'
import { Lights } from './Lights'
import { Miniature, rawRender } from './Miniature'
import { Reflections } from './Reflections'
import { SoftShadows } from '@react-three/drei'
import { Hotspots } from './Hotspot'
import { scenes } from './scenes'

type Layer = MutableRefObject<HTMLDivElement>

// Caméra orthographique dans la direction (1, 0.8, 1), à 40 unités, qui vise le centre de la pièce.
const LOOK = new Vector3(0, 1.85, 0)
const CAM_POS = LOOK.clone().addScaledVector(new Vector3(1, 0.8, 1).normalize(), 40)

// `legacy linear flat` : rendu de three r128 comme le prototype (couleurs telles quelles, pas de tone mapping).
export function Stage({ hotspotLayer }: { hotspotLayer: Layer }) {
  const room = useStore((s) => roomById(s.room))
  const t = useT()
  // Quand le navigateur rend le contexte WebGL (retour sur l'onglet, écran rallumé), on reconstruit le canvas : plus de textures noires.
  const [epoch, setEpoch] = useState(0)
  return (
    <Canvas
      key={epoch}
      className="scene"
      style={{ position: 'fixed', inset: 0 }}
      resize={{ offsetSize: true }} // `.leaving .scene` met un scale(.97) : sans cela le canvas se mesure à 97 % et garde cette taille
      role="img"
      aria-label={t(room.description)}
      orthographic
      camera={{ manual: true, near: 0.1, far: 120 }}
      shadows
      // Téléphone (écran tactile) : 1,5 au plus, un tiers de pixels en moins qu'à 2 pour la même image de loin. Ordinateur : jusqu'à 2.
      dpr={[1, coarsePointer ? 1.5 : 2]}
      legacy
      linear
      flat
      // L'anticrénelage se fait dans la cible de <Miniature> (multiéchantillonnée) : celui du canvas ne servirait à rien.
      gl={{ antialias: rawRender }}
      // Le rythme des images est réglé par <FrameGovernor> (plein régime à l'action, 30 images/s au repos, rien si l'onglet est caché).
      frameloop="never"
    >
      <FrameGovernor />
      <Framing zoom={room.zoom} />
      <ContextGuard onRestored={() => setEpoch((n) => n + 1)} />
      <Lights room={room} />
      {!rawRender && <Miniature room={room} />}
      {!rawRender && <Reflections room={room} />}
      {/* ombres douces (PCSS) : nettes au contact, floues quand l'objet qui les porte est loin du sol */}
      {!rawRender && <SoftShadows size={16} samples={10} focus={0.4} />}
      {/* ombre douce sous le diorama, pour l'effet « flotte » */}
      <mesh rotation-x={-Math.PI / 2} position={[-0.2, -1.8, -0.2]}>
        <planeGeometry args={[13, 13]} />
        <meshBasicMaterial map={shadowTex} transparent depthWrite={false} opacity={0.6} />
      </mesh>
      <Room key={room.id} room={room} hotspotLayer={hotspotLayer} />
    </Canvas>
  )
}

const BOOST_MS = 4000 // plein régime pendant ce temps après la dernière action
const IDLE_FPS = 30 // au repos
const SLEEP_FPS = 20 // pendant le minuteur de sommeil : l'écran n'est plus regardé (delta = 0,05 s, la limite que les animations acceptent)
const BOOST_EVENTS = ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'wheel', 'keydown', 'resize', 'focus', 'visibilitychange'] as const

/**
 * Remplace la boucle de rendu de React Three Fiber (`frameloop="never"`, on appelle `advance` nous-mêmes). Pourquoi pas
 * `frameloop="demand"` : le décor est vivant partout (flottement de la pièce, vapeur, flammes, étoiles, ciel), plus de cent `useFrame`
 * avancent seuls sans jamais appeler `invalidate` ; il faudrait invalider en continu, soit la même chose en plus fragile. Ici toutes les animations tournent
 * comme avant, avec le `delta` et l'horloge réels de `advance` (à 30 images/s, delta = 0,033 s : sous le plafond de 0,05 s des `Math.min(delta, 0.05)`,
 * et les phases s'additionnent image après image, sans saut).
 * - Action (toucher, glisser, survol, clavier, redimensionnement, retour sur l'onglet, tout changement du store : son, météo, pièce, jour / nuit,
 *   minuteur) : pleine fréquence de l'écran pendant `BOOST_MS`.
 * - Repos : `IDLE_FPS` ; minuteur de sommeil en cours : `SLEEP_FPS`. Onglet caché : aucune image.
 * `ContextGuard` et `Ready` ne changent pas : le canvas reste reconstruit par `ContextGuard`, et les deux premières images sont à pleine fréquence.
 */
function FrameGovernor() {
  const advance = useThree((s) => s.advance)
  useEffect(() => {
    const t0 = performance.now()
    let raf = 0, last = -Infinity, until = t0 + BOOST_MS
    const boost = () => {
      until = performance.now() + BOOST_MS
    }
    const tick = (now: number) => {
      raf = requestAnimationFrame(tick)
      if (document.visibilityState !== 'visible') return
      const fps = now < until ? Infinity : useStore.getState().sleepEnd !== null ? SLEEP_FPS : IDLE_FPS
      if (now - last < 1000 / fps - 3) return // 3 ms de tolérance : à 60 Hz on rend une image sur deux, pas une sur trois
      last = now
      advance((now - t0) / 1000)
    }
    raf = requestAnimationFrame(tick)
    for (const e of BOOST_EVENTS) window.addEventListener(e, boost, { capture: true, passive: true })
    const unsub = useStore.subscribe(boost)
    return () => {
      cancelAnimationFrame(raf)
      for (const e of BOOST_EVENTS) window.removeEventListener(e, boost, { capture: true })
      unsub()
    }
  }, [advance])
  return null
}

/**
 * Le navigateur peut reprendre le contexte WebGL quand l'onglet reste caché (surtout sur téléphone). À son retour, les textures et les
 * tampons de la carte graphique sont vides : on remonte tout le canvas, la pièce se redessine avec des ressources neuves.
 */
function ContextGuard({ onRestored }: { onRestored: () => void }) {
  const gl = useThree((s) => s.gl), scene = useThree((s) => s.scene)
  useEffect(() => {
    const el = gl.domElement
    const lost = (e: Event) => e.preventDefault() // sans cela, le navigateur ne rend jamais le contexte
    const back = () => onRestored()
    const visible = () => {
      if (document.visibilityState !== 'visible') return
      if (gl.getContext().isContextLost()) return onRestored()
      // le contexte est intact mais le navigateur a pu vider la mémoire des textures : on les renvoie à la carte graphique
      scene.traverse((o) => {
        const m = (o as Object3D & { material?: unknown }).material
        for (const mat of ([] as Record<string, unknown>[]).concat((m as Record<string, unknown>[]) ?? [])) {
          for (const k in mat) {
            const v = mat[k] as { isTexture?: boolean; image?: unknown; needsUpdate?: boolean } | null
            if (v?.isTexture && v.image) v.needsUpdate = true
          }
        }
      })
    }
    el.addEventListener('webglcontextlost', lost)
    el.addEventListener('webglcontextrestored', back)
    document.addEventListener('visibilitychange', visible)
    return () => {
      el.removeEventListener('webglcontextlost', lost)
      el.removeEventListener('webglcontextrestored', back)
      document.removeEventListener('visibilitychange', visible)
    }
  }, [gl, scene, onRestored])
  return null
}

/** Prévient l'écran de chargement quand la scène a été dessinée (la première image compile les shaders). */
function Ready() {
  const frames = useRef(0), get = useThree((s) => s.get), gl = useThree((s) => s.gl), scene = useThree((s) => s.scene), camera = useThree((s) => s.camera)
  // Tous les shaders de la pièce se compilent d'un coup, en parallèle (là où le navigateur sait), au lieu de l'un après l'autre à la première image.
  // `compile` et pas `compileAsync` : celui-ci interroge ensuite chaque matériau toutes les 10 ms, et plantait (`isReady` d'undefined) quand on
  // changeait de pièce avant la fin, le matériau étant déjà libéré ; personne n'attend son résultat.
  useEffect(() => {
    gl.compile(scene, camera)
  }, [gl, scene, camera])
  // Pont de développement (retiré du build) : `window.__lofi.three()` rend la scène, le rendu et la caméra, pour compter les tracés et inspecter les maillages.
  if (import.meta.env.DEV) ((window as unknown as { __lofi?: Record<string, unknown> }).__lofi ??= {}).three = get
  // `?stats` : expose les compteurs de rendu au test de fumée (chunk à part, absent de l'usage normal).
  useEffect(() => {
    if (location.search.includes('stats')) void import('./stats').then((m) => m.exposeStats(get))
  }, [get])
  useFrame(() => {
    if (++frames.current === 2) useStore.setState((s) => ({ loading: { ...s.loading, scene: true } }))
  })
  return null
}

/** Cadrage : la pièce tient dans la zone libre entre le titre et le mixeur. */
function Framing({ zoom = 1 }: { zoom?: number }) {
  const camera = useThree((s) => s.camera) as OrthographicCamera
  const { width, height } = useThree((s) => s.size)
  const { top, bottom } = useStore((s) => s.insets)
  const frame = useRef<() => void>(() => {})
  // Le zoom de la main (pincement, molette) repart à 1 à chaque pièce.
  useLayoutEffect(() => {
    view.target = view.now = 1
  }, [zoom])
  useFrame((_, delta) => {
    if (Math.abs(view.target - view.now) < 0.001) return
    view.now += (view.target - view.now) * Math.min(1, Math.min(delta, 0.05) * 12)
    frame.current()
  })
  useLayoutEffect(() => {
    frame.current = () => {
    camera.position.copy(CAM_POS)
    camera.lookAt(LOOK)
    const unit = Math.min(width / 10.4, Math.max(180, height - top - bottom) / 9.6) * zoom * view.now // pixels par unité
    const vw = width / unit, vh = height / unit, shift = (bottom - top) / 2 / unit
    camera.left = -vw / 2
    camera.right = vw / 2
    camera.top = vh / 2 - shift
    camera.bottom = -vh / 2 - shift
    camera.updateProjectionMatrix()
    }
    frame.current()
  }, [camera, width, height, top, bottom, zoom])
  return null
}

/** Le zoom de la main : `target` (pincement, molette, double toucher) et `now` qui le rejoint en douceur. */
const view = { target: 1, now: 1 }
const ZOOM_MAX = 2.5
const setZoom = (z: number) => {
  view.target = clamp(z, 1, ZOOM_MAX)
}

/**
 * Libère sur le GPU les géométries et les textures d'une pièce qu'on quitte. React Three Fiber ne libère que ce qu'il a créé lui-même
 * dans le JSX : une géométrie ou une texture fabriquée dans un `useMemo` (rideaux, fils, vues peintes) restait sur la carte graphique
 * à chaque visite. Libérer une ressource partagée est sans risque : three.js la renvoie au GPU au prochain rendu qui s'en sert.
 */
function freeScene(root: Object3D) {
  root.traverse((o) => {
    const m = o as Object3D & { geometry?: { dispose(): void }; material?: unknown }
    m.geometry?.dispose()
    for (const mat of ([] as Record<string, unknown>[]).concat((m.material as Record<string, unknown>[]) ?? [])) {
      for (const k in mat) {
        const v = mat[k] as { isTexture?: boolean; dispose?: () => void } | null
        if (v?.isTexture) v.dispose?.()
      }
    }
  })
}

/** La pièce : flotte, tourne quand on la glisse. */
function Room({ room, hotspotLayer }: { room: RoomData; hotspotLayer: Layer }) {
  const group = useRef<Group>(null!)
  const turn = useTapAndTurn(group, room)
  const Scene = scenes[room.id]
  const gl = useThree((s) => s.gl)
  // Dans un effet de mise en page : il se défait avant que React Three Fiber détache les objets de la pièce (qu'il vide ensuite).
  useLayoutEffect(() => {
    const g = group.current
    return () => {
      freeScene(g)
      // three.js ne remet à jour une géométrie qu'une fois par image : la passe des ombres de l'image précédente a déjà marqué
      // les géométries partagées (SPH, cylindres…) qu'on vient de libérer, qui seraient alors dessinées sans leurs tampons (les
      // flammes du braséro, les boutons de la boombox, les gouttes de l'arrosoir n'apparaissaient jamais après un changement de
      // pièce). Avancer le compteur d'images force la remise en mémoire au prochain rendu.
      gl.info.render.frame++
    }
  }, [gl])
  useFrame(({ clock }, delta) => {
    const t = turn.current
    t.angle += (t.target - t.angle) * Math.min(1, Math.min(delta, 0.05) * 6)
    group.current.rotation.y = t.angle
    group.current.position.y = reduceMotion ? 0 : Math.sin(clock.elapsedTime * 0.7) * 0.06
  }, -1)
  return (
    <group ref={group}>
      {/* Sans repli visible : le changement de pièce attend que la scène soit chargée (store.goto), et le premier chargement
          est sous l'écran de chargement. `Ready` est ici pour ne compter ses images qu'une fois la scène montée. */}
      <Suspense fallback={null}>
        <Scene />
        <Hotspots room={room} layer={hotspotLayer} />
        <Ready />
      </Suspense>
    </group>
  )
}

/** Tap (moins de 8 px) sur un objet : bascule. Glisser : tourne la pièce sur ±0.6 rad. Souris : survol. */
function useTapAndTurn(group: MutableRefObject<Group>, room: RoomData) {
  const gl = useThree((s) => s.gl), camera = useThree((s) => s.camera)
  const turn = useRef({ angle: 0, target: 0 })
  useEffect(() => {
    const el = gl.domElement, ray = new Raycaster(), ndc = new Vector2()
    // Le premier maillage touché décide ; on remonte jusqu'au groupe de l'objet interactif.
    const pick = (x: number, y: number): ObjectId | null => {
      ndc.set((x / el.clientWidth) * 2 - 1, -(y / el.clientHeight) * 2 + 1)
      ray.setFromCamera(ndc, camera)
      if (!group.current) return null // pendant un changement de pièce, la pièce peut être démontée
      for (let o: Object3D | null = ray.intersectObjects(group.current.children, true)[0]?.object ?? null; o; o = o.parent) {
        if (o.userData.id) return o.userData.id
      }
      return null
    }
    let down: { x: number; y: number; from: number; moved: boolean; id: number } | null = null
    // Pincement : deux doigts posés, le zoom suit l'écart entre eux ; le glisser (rotation) et le tap sont suspendus.
    const touches = new Map<number, { x: number; y: number }>()
    let pinch: { d: number; z: number } | null = null
    let lastTap = 0
    const spread = () => {
      const [a, b] = [...touches.values()]
      return Math.hypot(a.x - b.x, a.y - b.y)
    }
    const onWheel = (e: WheelEvent) => {
      e.preventDefault()
      setZoom(view.target * Math.exp(-e.deltaY * 0.0015))
    }
    const onDown = (e: PointerEvent) => {
      if (e.pointerType === 'touch') {
        touches.set(e.pointerId, { x: e.clientX, y: e.clientY })
        if (touches.size === 2) {
          pinch = { d: spread() || 1, z: view.target }
          down = null
          return
        }
      }
      down = { x: e.clientX, y: e.clientY, from: turn.current.target, moved: false, id: e.pointerId }
      try {
        el.setPointerCapture(e.pointerId)
      } catch {
        // pointeur déjà relâché : on tourne quand même sans capture
      }
    }
    const onMove = (e: PointerEvent) => {
      if (touches.has(e.pointerId)) touches.set(e.pointerId, { x: e.clientX, y: e.clientY })
      if (pinch && touches.size === 2) return setZoom(pinch.z * (spread() / pinch.d))
      if (down && e.pointerId === down.id) {
        const dx = e.clientX - down.x, dy = e.clientY - down.y
        if (!down.moved && Math.hypot(dx, dy) > 8) down.moved = true
        if (down.moved) turn.current.target = clamp(down.from + dx * 0.006, -0.6, 0.6)
      } else if (e.pointerType === 'mouse') {
        pointer.hover = pick(e.clientX, e.clientY)
        el.style.cursor = pointer.hover ? 'pointer' : 'grab'
      }
    }
    const onUp = (e: PointerEvent) => {
      touches.delete(e.pointerId)
      if (touches.size < 2) pinch = null
      if (!down || e.pointerId !== down.id) return
      if (!down.moved) {
        const id = pick(e.clientX, e.clientY)
        const obj = room.objects.find((o) => o.id === id)
        if (obj) useStore.getState().touch(obj.target)
        // Double toucher sur le fond : retour au cadrage de la pièce.
        else if (e.timeStamp - lastTap < 300) setZoom(1)
        lastTap = obj ? 0 : e.timeStamp
      }
      down = null
    }
    const onCancel = (e: PointerEvent) => {
      touches.delete(e.pointerId)
      if (touches.size < 2) pinch = null
      down = null
    }
    const onLeave = () => {
      if (!down) pointer.hover = null
    }
    el.addEventListener('pointerdown', onDown)
    el.addEventListener('pointermove', onMove)
    el.addEventListener('pointerup', onUp)
    el.addEventListener('pointercancel', onCancel)
    el.addEventListener('pointerleave', onLeave)
    el.addEventListener('wheel', onWheel, { passive: false })
    return () => {
      el.removeEventListener('wheel', onWheel)
      el.removeEventListener('pointerdown', onDown)
      el.removeEventListener('pointermove', onMove)
      el.removeEventListener('pointerup', onUp)
      el.removeEventListener('pointercancel', onCancel)
      el.removeEventListener('pointerleave', onLeave)
    }
  }, [gl, camera, group, room])
  return turn
}
