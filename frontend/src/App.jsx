import React, { useEffect, useState } from 'react'
import { fetchRiders, fetchTeams, simulateStage } from './api'

export default function App() {
  const [riders, setRiders] = useState([])
  const [teams, setTeams] = useState([])
  const [simResult, setSimResult] = useState(null)

  useEffect(() => {
    fetchRiders().then(setRiders)
    fetchTeams().then(setTeams)
  }, [])

  return (
    <div style={{ padding: 24, fontFamily: 'Inter, system-ui' }}>
      <h1>Truedines — Starter</h1>
      <section style={{ marginBottom: 24 }}>
        <h2>Teams</h2>
        <ul>
          {teams.map(t => (
            <li key={t.id}>{t.name} ({t.country})</li>
          ))}
        </ul>
      </section>

      <section style={{ marginBottom: 24 }}>
        <h2>Riders</h2>
        <table>
          <thead><tr><th>Name</th><th>Team</th><th>Stamina</th><th>Climb</th></tr></thead>
          <tbody>
            {riders.map(r => (
              <tr key={r.id}>
                <td>{r.name}</td>
                <td>{r.team_id ?? '-'}</td>
                <td>{r.stamina}</td>
                <td>{r.climb}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section>
        <h2>Simulación</h2>
        <button onClick={async () => {
          const res = await simulateStage(1)
          setSimResult(res)
        }}>Simular etapa (stage_id=1)</button>

        {simResult && (
          <div style={{ marginTop: 12 }}>
            <h3>Resultados</h3>
            <ol>
              {simResult.results.map(r => (
                <li key={r.rider_id}>{r.rider_id} — {Math.round(r.time_seconds)} s</li>
              ))}
            </ol>
          </div>
        )}
      </section>
    </div>
  )
}
