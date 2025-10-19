# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, schemas, crud
from .database import engine, get_db, Base

# create tables if non existent (dev)
Base.metadata.create_all(bind=engine)

app = FastAPI(title='Truedines API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/', tags=['root'])
async def root():
    return {"ok": True, "message": "Truedines API"}

# Teams
@app.post('/teams', response_model=schemas.Team)
def create_team(team: schemas.TeamCreate, db: Session = Depends(get_db)):
    return crud.create_team(db, team)

@app.get('/teams', response_model=list[schemas.Team])
def list_teams(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_teams(db, skip, limit)

# Riders
@app.post('/riders', response_model=schemas.Rider)
def create_rider(rider: schemas.RiderCreate, db: Session = Depends(get_db)):
    return crud.create_rider(db, rider)

@app.get('/riders', response_model=list[schemas.Rider])
def list_riders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_riders(db, skip, limit)

# Races & stages
@app.post('/races', response_model=schemas.Race)
def create_race(race: schemas.RaceCreate, db: Session = Depends(get_db)):
    return crud.create_race(db, race)

@app.get('/races', response_model=list[schemas.Race])
def list_races(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_races(db, skip, limit)

@app.post('/stages', response_model=schemas.Stage)
def create_stage(stage: schemas.StageCreate, db: Session = Depends(get_db)):
    return crud.create_stage(db, stage)

@app.get('/stages', response_model=list[schemas.Stage])
def list_stages(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_stages(db, skip, limit)

@app.get('/races/{race_id}/stages', response_model=list[schemas.Stage])
def list_stages_by_race(race_id: int, db: Session = Depends(get_db)):
    return crud.get_stages_by_race(db, race_id)

# Simulate stage endpoint (simple)
from .sim import simulate_stage
from fastapi import Body

@app.post('/simulate_stage')
def simulate_stage_endpoint(input: schemas.SimulateStageIn, db: Session = Depends(get_db)):
    stage_id = input.stage_id
    stage = db.query(models.Stage).filter(models.Stage.id == stage_id).first()
    if not stage:
        raise HTTPException(status_code=404, detail='Stage not found')

    riders = db.query(models.Rider).all()
    results = simulate_stage(db, stage, riders)
    # save Result rows
    for rider_id, time_s in results:
        r = models.Result(stage_id=stage.id, rider_id=rider_id, time_seconds=time_s)
        db.add(r)
    db.commit()
    return {
        'stage_id': stage.id,
        'stage_name': stage.name,
        'results': [{'rider_id': r[0], 'time_seconds': r[1]} for r in results]
    }
