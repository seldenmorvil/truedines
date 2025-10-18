// Truedines - Cycling Manager
// Copyright (c) 2025 Sergio Jiménez-Monferrer
// Licensed under a Non-Commercial Open Source License (see LICENSE file)

import React, { useEffect, useState } from 'react'
import { fetchRiders, fetchTeams, simulateStage } from './api'
import './styles.css'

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
      <section className="teams">
        <h2>Teams</h2>
        <ul>
          {teams.map(t => (
            <li key={t.id}>{t.name} ({t.country})</li>
          ))}
        </ul>
      </section>

      <section className="riders">
        <h2>Riders</h2>
        <table>
          <thead>
	    <tr>
	      <th>Name</th>
	      <th>Team</th>
	      <th>Stamina</th>
	      <th>Climb</th>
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

      <section className="stages">
        <h2>Simulation</h2>
        <button onClick={async () => {
          const res = await simulateStage(1)
          setSimResult(res)
        }}>Simulate stage (stage_id=1)</button>
      </section>

      <section className="results">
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
