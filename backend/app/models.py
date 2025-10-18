# Truedines - Cycling Manager
# Copyright (c) 2025 Sergio Jiménez-Monferrer
# Licensed under a Non-Commercial Open Source License (see LICENSE file)

from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
from .database import Base

class Team(Base):
    __tablename__ = 'teams'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    country = Column(String, nullable=True)
    logo = Column(String, nullable=True)  # path/url to logo

    riders = relationship('Rider', back_populates='team')

class Rider(Base):
    __tablename__ = 'riders'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    nationality = Column(String, nullable=True)
    stamina = Column(Integer, default=50)   # 0-100
    sprint = Column(Integer, default=50)
    climb = Column(Integer, default=50)
    time_trial = Column(Integer, default=50)
    team_id = Column(Integer, ForeignKey('teams.id'))
    avatar = Column(String, nullable=True)  # asset path

    team = relationship('Team', back_populates='riders')

class Race(Base):
    __tablename__ = 'races'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    country = Column(String, nullable=True)

class Stage(Base):
    __tablename__ = 'stages'
    id = Column(Integer, primary_key=True, index=True)
    race_id = Column(Integer, ForeignKey('races.id'))
    name = Column(String, nullable=False)
    distance_km = Column(Float, default=100.0)
    profile = Column(String, default='flat')  # flat, hilly, mountain, tt

    race = relationship('Race')

class Result(Base):
    __tablename__ = 'results'
    id = Column(Integer, primary_key=True, index=True)
    stage_id = Column(Integer, ForeignKey('stages.id'))
    rider_id = Column(Integer, ForeignKey('riders.id'))
    time_seconds = Column(Float)

    rider = relationship('Rider')
    stage = relationship('Stage')
