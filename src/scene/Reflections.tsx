import { useEffect, useMemo } from 'react'
import { useFrame, useThree } from '@react-three/fiber'
import { BackSide, BufferAttribute, Color, Mesh, MeshBasicMaterial, PlaneGeometry, PMREMGenerator, Scene, SphereGeometry, type Texture } from 'three'
import type { Room } from '../rooms/types'
import { smooth } from '../math'
import { mood } from './anim'

// Les reflets du vernis gummy : chaque pièce a son petit « studio » d'environnement, de jour et de nuit, fait de ses propres
// couleurs (le ciel de sa fiche en haut, son sol en bas) et de deux fenêtres lumineuses (le soleil ou la lune, et un contre-jour).
// Filtré une fois par pièce (PMREM). Il ne donne que des reflets (voir materials.ts : sa part diffuse est retirée), donc les couleurs
// de la pièce ne changent pas : le vernis, les vitres, la céramique, le métal y gagnent des reflets doux de fenêtre.

const DAY = 0.6, NIGHT = 0.4

function studio(top: string, mid: string, ground: number, light: number, lightPower: number) {
  const scene = new Scene()
  const sky = new SphereGeometry(10, 32, 16), col = new Float32Array(sky.attributes.position.count * 3)
  const a = new Color(top), b = new Color(mid), g = new Color(ground), c = new Color()
  for (let i = 0; i < sky.attributes.position.count; i++) {
    const y = sky.attributes.position.getY(i) / 10
    if (y > 0) c.copy(b).lerp(a, Math.min(1, y * 1.4))
    else c.copy(b).lerp(g, Math.min(1, -y * 3))
    c.toArray(col, i * 3)
  }
  sky.setAttribute('color', new BufferAttribute(col, 3))
  scene.add(new Mesh(sky, new MeshBasicMaterial({ vertexColors: true, side: BackSide })))
  // deux fenêtres : la lumière principale (dans la direction du soleil de Lights.tsx) et un contre-jour plus faible
  const win = (x: number, y: number, z: number, w: number, h: number, power: number) => {
    const m = new Mesh(new PlaneGeometry(w, h), new MeshBasicMaterial({ color: new Color(light).multiplyScalar(power) }))
    m.position.set(x, y, z)
    m.lookAt(0, 0, 0)
    scene.add(m)
  }
  win(4.2, 6.5, 5.8, 4, 3, lightPower)
  win(-6, 3, -5, 3, 2.2, lightPower * 0.35)
  return scene
}

export function Reflections({ room }: { room: Room }) {
  const gl = useThree((s) => s.gl), scene = useThree((s) => s.scene)
  const maps = useMemo(() => {
    const pmrem = new PMREMGenerator(gl)
    const make = (night: 0 | 1) => {
      const sc = studio(room.sky[night ? 'night' : 'day'][0], room.sky[night ? 'night' : 'day'][1], room.light.hemi.ground[night], room.light.sun.color[night], night ? 1.6 : 2.4)
      const t = pmrem.fromScene(sc, 0.02).texture
      sc.traverse((o) => {
        const m = o as Mesh
        m.geometry?.dispose()
        ;(m.material as MeshBasicMaterial | undefined)?.dispose()
      })
      return t
    }
    const out: [Texture, Texture] = [make(0), make(1)]
    pmrem.dispose()
    return out
  }, [gl, room])
  useEffect(() => () => {
    scene.environment = null
    maps[0].dispose()
    maps[1].dispose()
  }, [scene, maps])
  useFrame(() => {
    const e = smooth(mood.night)
    scene.environment = maps[e < 0.5 ? 0 : 1]
    // au milieu du passage jour / nuit, les reflets s'effacent un instant : le changement de studio ne se voit pas
    scene.environmentIntensity = (DAY + (NIGHT - DAY) * e) * Math.min(1, Math.abs(e - 0.5) * 4)
  })
  return null
}
