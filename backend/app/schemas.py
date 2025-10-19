# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

from pydantic import BaseModel
from typing import Optional
from datetime import date
from enum import Enum as PyEnum

class ProfileType(str, PyEnum):
    flat = "flat"
    hilly = "hilly"
    mountain = "mountain"
    time_trial = "time_trial"
    team_tt = "team_tt"
    cobbled = "cobbled"

class TeamBase(BaseModel):
    name: str
    country: Optional[str] = None
    budget: Optional[float] = None
    ranking_points: int = 0
    manager_name: Optional[str] = None
    founded_year: Optional[int] = None
    sponsor: Optional[str] = None
    logo: Optional[str] = None

class TeamCreate(TeamBase):
    pass

class Team(TeamBase):
    id: int
    class Config:
        orm_mode = True

class RiderBase(BaseModel):
    team_id: Optional[int] = None
    name: str
    age: Optional[int] = None
    nationality: Optional[str] = None
    form: int = 5
    morale: int = 5
    stamina: int = 50
    punch: int = 50
    sprint: int = 50
    climb: int = 50
    hill: int = 50
    downhill: int = 50
    cobbles: int = 50
    time_trial: int = 50
    overall_rating: int = 50
    is_leader: Optional[bool] = None
    date_of_birth: Optional[date] = None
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
    num_stages: Optional[int] = None
    category: Optional[str] = None
    edition: Optional[int] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None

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
    profile: ProfileType = ProfileType.flat
    elevation_gain: Optional[int] = None
    stage_order: Optional[int] = None
    weather: Optional[str] = None
    date: Optional[date] = None

class StageCreate(StageBase):
    race_id: int

class Stage(StageBase):
    id: int
    race_id: int
    class Config:
        orm_mode = True

class SimulateStageIn(BaseModel):
    stage_id: int
