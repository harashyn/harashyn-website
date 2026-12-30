import {useCallback, useEffect, useState} from 'react'
import {useClient, type Tool} from 'sanity'
import seed from './seed.json'

function Start() {
  const client = useClient({apiVersion: '2025-02-19'})
  const [missing, setMissing] = useState<number | null>(null)
  const [state, setState] = useState<'idle' | 'busy' | 'error'>('idle')
  const check = useCallback(
    () =>
      client
        .fetch<number>('count(*[_id in $ids])', {ids: seed.map((d) => d._id)}, {perspective: 'raw'})
        .then((n) => setMissing(seed.length - n), () => setState('error')),
    [client],
  )
  useEffect(() => void check(), [check])
  const load = async () => {
    setState('busy')
    try {
      // never overwrites: a document that exists stays as it is
      const t = client.transaction()
      seed.forEach((d) => t.createIfNotExists(d as any))
      await t.commit()
      await check()
      setState('idle')
    } catch {
      setState('error')
    }
  }
  return (
    <div style={{maxWidth: 560, padding: 32, font: '16px/1.5 system-ui, sans-serif', color: 'var(--card-fg-color, inherit)'}}>
      <h1 style={{fontSize: 24}}>harashyn.com texts</h1>
      {missing === null && state !== 'error' && <p>Checking…</p>}
      {missing !== null && missing > 0 && (
        <>
          <p>The current case studies and recommendations are not in Sanity yet. Load them once, then edit them under Content.</p>
          <button onClick={load} disabled={state === 'busy'} style={{padding: '12px 20px', borderRadius: 10, border: 0, background: '#ffd645', color: '#141413', font: 'inherit', fontWeight: 600, cursor: 'pointer'}}>
            {state === 'busy' ? 'Loading…' : 'Load current texts'}
          </button>
        </>
      )}
      {missing === 0 && (
        <>
          <p>Everything is in place. Open Content, change a text and press Publish. The website checks for changes several times an hour and updates itself.</p>
          <p>Drafts are not public. Everything you publish here is, so add only what may appear on the website.</p>
        </>
      )}
      {state === 'error' && <p role="alert">That did not work. Reload the page and try again.</p>}
    </div>
  )
}

export const startTool: Tool = {name: 'start', title: 'Start', component: Start}
