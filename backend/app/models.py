# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, Date, Enum, Boolean
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from .database import Base

class ProfileType(PyEnum):
    flat = 'flat'
    hilly = 'hilly'
    mountain = 'mountain'
    time_trial = 'time_trial'
    team_tt = 'team_tt'
    cobbled = 'cobbled'

class Team(Base):
    __tablename__ = 'teams'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    country = Column(String, nullable=True)
    budget = Column(Float, nullable=True)
    ranking_points = Column(Integer, default=0)
    manager_name = Column(String, nullable=True)
    founded_year = Column(Integer, nullable=True)
    sponsor = Column(String, nullable=True)
    logo = Column(String, nullable=True)  # path/url to logo

    riders = relationship('Rider', back_populates='team')

class Rider(Base):
    __tablename__ = 'riders'
    id = Column(Integer, primary_key=True, index=True)
    team_id = Column(Integer, ForeignKey('teams.id'))
    name = Column(String, index=True, nullable=False)
    age = Column(Integer, nullable=True)
    nationality = Column(String, nullable=True)
    form = Column(Integer, default=5) # 0-10
    morale = Column(Integer, default=5) # 0-10
    stamina = Column(Integer, default=50) # 0-100
    punch = Column(Integer, default=50) # 0-100
    sprint = Column(Integer, default=50) # 0-100
    climb = Column(Integer, default=50) # 0-100
    hill = Column(Integer, default=50) # 0-100
    downhill = Column(Integer, default=50) # 0-100
    cobbles = Column(Integer, default=50) # 0-100
    time_trial = Column(Integer, default=50) # 0-100
    overall_rating = Column(Float, default= 50) # 0-100
    is_leader = Column(Boolean, nullable=True)
    date_of_birth = Column(Date, nullable=True)
    avatar = Column(String, nullable=True)  # asset path

    team = relationship('Team', back_populates='riders')

class Race(Base):
    __tablename__ = 'races'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=True)
    num_stages = Column(Integer, nullable=True)
    category = Column(String, nullable=True)
    edition = Column(Integer, nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)

class Stage(Base):
    __tablename__ = 'stages'
    id = Column(Integer, primary_key=True, index=True)
    race_id = Column(Integer, ForeignKey('races.id'))
    name = Column(String, nullable=False)
    distance_km = Column(Float, default=100.0)
    profile = Column(Enum(ProfileType), default=ProfileType.flat)
    elevation_gain = Column(Integer, nullable=True)
    stage_order = Column(Integer, nullable=True)
    weather = Column(String, nullable=True)
    date = Column(Date, nullable=True)

    race = relationship('Race')

class Result(Base):
    __tablename__ = 'results'
    id = Column(Integer, primary_key=True, index=True)
    stage_id = Column(Integer, ForeignKey('stages.id'))
    rider_id = Column(Integer, ForeignKey('riders.id'))
    time_seconds = Column(Float)

    rider = relationship('Rider')
    stage = relationship('Stage')
