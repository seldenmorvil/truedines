const API_BASE = import.meta.env.VITE_API_URL || '/api'

export async function fetchRiders() {
  const r = await fetch(`${API_BASE}/riders`)
  return r.json()
}

export async function fetchTeams() {
  const r = await fetch(`${API_BASE}/teams`)
  return r.json()
}

export async function fetchRaces() {
  const r = await fetch(`${API_BASE}/races`)
  return r.json()
}

export async function fetchStagesByRace(raceId) {
  const r = await fetch(`${API_BASE}/races/${raceId}/stages`)
  return r.json()
}

export async function simulateStage(stage_id) {
  const r = await fetch(`${API_BASE}/simulate_stage`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ stage_id })
  })
  return r.json()
}
