# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

from sqlalchemy.orm import Session
from . import models, schemas

# Teams
def get_teams(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Team).offset(skip).limit(limit).all()

def create_team(db: Session, team: schemas.TeamCreate):
    db_team = models.Team(
            name=team.name, country=team.country, budget=team.budget,
            ranking_points=team.ranking_points, manager_name=team.manager_name,
            founded_year=team.founded_year, sponsor=team.sponsor, logo=team.logo)
    db.add(db_team)
    db.commit()
    db.refresh(db_team)
    return db_team

# Riders
def get_riders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Rider).offset(skip).limit(limit).all()

def create_rider(db: Session, rider: schemas.RiderCreate):
    db_rider = models.Rider(**rider.dict())
    db.add(db_rider)
    db.commit()
    db.refresh(db_rider)
    return db_rider

# Races / stages
def get_races(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Race).offset(skip).limit(limit).all()

def create_race(db: Session, race: schemas.RaceCreate):
    db_race = models.Race(**race.dict())
    db.add(db_race)
    db.commit()
    db.refresh(db_race)
    return db_race

def get_stages(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Stage).offset(skip).limit(limit).all()

def create_stage(db: Session, stage: schemas.StageCreate):
    db_stage = models.Stage(**stage.dict())
    db.add(db_stage)
    db.commit()
    db.refresh(db_stage)
    return db_stage

def get_stages_by_race(db: Session, race_id: int):
    return db.query(models.Stage).filter(models.Stage.race_id == race_id).all()

