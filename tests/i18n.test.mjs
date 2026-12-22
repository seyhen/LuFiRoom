import './setup.mjs'
import test from 'node:test'
import assert from 'node:assert/strict'

const { tr, useLang } = await import('../src/i18n.ts')

test('le nombre de morceaux se traduit quel que soit le nombre', () => {
  useLang.setState({ lang: 'en' })
  assert.equal(tr('lofi · 39 morceaux'), 'lofi · 39 tracks')
  assert.equal(tr('lofi · 1 morceau'), 'lofi · 1 track')
  assert.equal(tr('un texte absent'), 'un texte absent')
  useLang.setState({ lang: 'fr' })
  assert.equal(tr('lofi · 39 morceaux'), 'lofi · 39 morceaux')
})
