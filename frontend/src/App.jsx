// Truedines - Cycling Manager
// Copyright (c) 2025 Sergio Jiménez-Monferrer
// Licensed under a Non-Commercial Open Source License (see LICENSE file)

import React, { useEffect, useState } from 'react'
import { fetchRiders, fetchTeams, fetchRaces, fetchStagesByRace, simulateStage } from './api'
import './styles.css'

export default function App() {
  const [riders, setRiders] = useState([])
  const [teams, setTeams] = useState([])
  const [races, setRaces] = useState([])
  const [stages, setStages] = useState([])
  const [selectedRace, setSelectedRace] = useState('')
  const [selectedStage, setSelectedStage] = useState('')
  const [simResult, setSimResult] = useState(null)

  useEffect(() => {
    fetchRiders().then(setRiders)
    fetchTeams().then(setTeams)
    fetchRaces().then(setRaces)
  }, [])

  // load stages when race is selected
  useEffect(() => {
    if (selectedRace) {
      fetchStagesByRace(selectedRace).then(setStages)
    } else {
      setStages([])
      setSelectedStage('')
    }
  }, [selectedRace])

  const handleSimulate = async () => {
    if (!selectedStage) return
    const res = await simulateStage(Number(selectedStage))
    setSimResult(res)
  }

  return (
    <div style={{ padding: 24, fontFamily: 'Inter, system-ui' }}>
      <h1>Truedines - Cycling Manager</h1>
     
      {/* Teams and Riders */}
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
	      <th>Age</th>
	      <th>NAT</th>
	      <th>FO</th>
	      <th>MO</th>
	      <th>ST</th>
              <th>PU</th>
              <th>SP</th>
	      <th>CL</th>
              <th>HI</th>
              <th>DO</th>
              <th>CO</th>
              <th>TT</th>
              <th>OV</th>
	    </tr>
	  </thead>
          <tbody>
            {riders.map(r => (
              <tr key={r.id}>
                <td>{r.name}</td>
                <td>{teams.find(t => t.id === r.team_id)?.name || 'Unknown'}</td>
                <td>{r.age}</td>
                <td>{r.nationality}</td>
                <td>{r.form}</td>
                <td>{r.morale}</td>
                <td>{r.stamina}</td>
                <td>{r.punch}</td>
                <td>{r.sprint}</td>
                <td>{r.climb}</td>
                <td>{r.hill}</td>
                <td>{r.downhill}</td>
                <td>{r.cobbles}</td>
                <td>{r.time_trial}</td>
                <td>{r.overall_rating}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      {/* Race and Stage */}
      <section className="stages">
        <h2>Select Race</h2>
        <select
          value={selectedRace}
          onChange={e => setSelectedRace(e.target.value)}
          style={{ width: '100%', padding: '8px', marginBottom: '16px' }}
        >
          <option value="">-- Choose a race --</option>
          {races.map(r => (
            <option key={r.id} value={r.id}>{r.name}</option>
          ))}
        </select>

        {stages.length > 0 && (
          <>
            <h3>Select Stage</h3>
            <select
              value={selectedStage}
              onChange={e => setSelectedStage(e.target.value)}
              style={{ width: '100%', padding: '8px', marginBottom: '16px' }}
            >
              <option value="">-- Choose a stage --</option>
              {stages.map(s => (
                <option key={s.id} value={s.id}>
                  Stage {s.id} - {s.name} ({s.profile}, {s.distance_km} km)
                </option>
              ))}
            </select>
          </>
        )}

        <button
          onClick={handleSimulate}
          disabled={!selectedStage}
          style={{
            padding: '8px 16px',
            backgroundColor: selectedStage ? '#4f46e5' : '#9ca3af',
            color: 'white',
            border: 'none',
            borderRadius: '6px',
            cursor: selectedStage ? 'pointer' : 'not-allowed'
          }}
        >
          Simulate Stage
        </button>
      </section>

      {/* Results */}
      <section className="results">
        {simResult && (
          <div style={{ marginTop: 12 }}>
            <h2>Results ({simResult.stage_name})</h2>
	    <table className="results">
	      <thead>
		<tr>
		  <th></th>
		  <th>Name</th>
		  <th>Team</th>
		  <th>NAT</th>
		  <th>Time</th>
		  <th>Gap</th>
		</tr>
	      </thead>
	      <tbody>
		{simResult.results.map((r, index) => {
		  const rider = riders.find(rid => rid.id === r.rider_id);
		  const team = rider
		    ? teams.find(t => t.id === rider.team_id)
		    : null;
		  const leaderTime = simResult.results[0]?.time_seconds;
		  const time_h = Math.floor(r.time_seconds/3600);
                  const time_m = Math.floor((r.time_seconds-time_h*3600)/60);
                  const time_s = Math.round((r.time_seconds-time_h*3600-time_m*60)*100)/100;
		  const gap = r.time_seconds - leaderTime;
		  const gap_h = Math.floor(gap/3600);
		  const gap_m = Math.floor((gap-gap_h*3600)/60);
		  const gap_s = Math.round((gap-gap_h*3600-gap_m*60));
		  return (
		    <tr key={r.rider_id}>
		      <td>{index + 1}</td>
		      <td>{rider ? rider.name : `Rider ${r.rider_id}`}</td>
		      <td>{team ? team.name : 'Unknown team'}</td>
		      <td>{rider?.nationality || '-'}</td>
		      <td>{time_h === 0 ? '' : `${time_h}h`} {time_m === 0 ? '' : `${time_m}m`} {time_s === 0 ? '' : `${time_s}s`}</td>
		      <td>{index === 0 ? '-' : '+'} {gap_h === 0 ? '' : `${gap_h}h`} {gap_m === 0 ? '' : `${gap_m}m`} {gap_s === 0 ? '' : `${gap_s}s`}</td>
		    </tr>
		  );
		})}
	      </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  )
}
