# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

from pydantic import BaseModel
from typing import Optional

class TeamBase(BaseModel):
    name: str
    country: Optional[str] = None
    logo: Optional[str] = None

class TeamCreate(TeamBase):
    pass

class Team(TeamBase):
    id: int
    class Config:
        orm_mode = True

class RiderBase(BaseModel):
    name: str
    nationality: Optional[str] = None
    stamina: int = 50
    sprint: int = 50
    climb: int = 50
    time_trial: int = 50
    team_id: Optional[int] = None
    avatar: Optional[str] = None

class RiderCreate(RiderBase):
    pass

class Rider(RiderBase):
    id: int
    class Config:
        orm_mode = True

class RaceBase(BaseModel):
    name: str
    country: Optional[str] = None

class RaceCreate(RaceBase):
    pass

class Race(RaceBase):
    id: int
    class Config:
        orm_mode = True

class StageBase(BaseModel):
    name: str
    distance_km: float = 100.0
    profile: str = 'flat'

class StageCreate(StageBase):
    race_id: int

class Stage(StageBase):
    id: int
    race_id: int
    class Config:
        orm_mode = True

class SimulateStageIn(BaseModel):
    stage_id: int
