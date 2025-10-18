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
      <h1>Truedines - Starter</h1>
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
        <table style={{width: '40%', borderCollapse: 'collapse', tableLayout: 'fixed'}}>
          <thead>
	    <tr>
	      <th style={{ width: '30%' }}>Name</th>
	      <th style={{ width: '20%' }}>Team</th>
	      <th style={{ width: '25%' }}>Stamina</th>
	      <th style={{ width: '25%' }}>Climb</th>
	    </tr>
	  </thead>
          <tbody>
            {riders.map(r => (
              <tr key={r.id}>
                <td>{r.name}</td>
		    {/*	<td>{r.team_id ?? '-'}</td> */}
                <td>{teams.find(t => t.id === r.team_id)?.name || 'Unknown'}</td>
                <td>{r.stamina}</td>
                <td>{r.climb}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section>
        <h2>Simulation</h2>
        <button onClick={async () => {
          const res = await simulateStage(1)
          setSimResult(res)
        }}>Simulate stage (stage_id=1)</button>

        {simResult && (
          <div style={{ marginTop: 12 }}>
            <h3>Results</h3>
            <ol>
              {simResult.results.map(r => {
		const rider = riders.find(rid => rid.id === r.rider_id);
		const team = rider
		  ? teams.find(t => t.id === rider.team_id)
		  : null;

		return (
		  <li key={r.rider_id}>
		    {rider
		      ? `${rider.name} (${team ? team.name : 'Unknown team'})`
		      : `Rider ${r.rider_id}`} - {rider.nationality} - {Math.round(r.time_seconds)} s
		  </li>
		);
	      })}
            </ol>
          </div>
        )}
      </section>
    </div>
  )
}
