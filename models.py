"""SQLAlchemy ORM models for Pulse."""

from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, Date, DateTime, Boolean, func
from database import Base


class CheckIn(Base):
    __tablename__ = "checkins"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(Date, unique=True, nullable=False, index=True)
    distance_km = Column(Float, nullable=False)
    duration_min = Column(Integer, nullable=False)
    notes = Column(String, nullable=True)
    created_at = Column(DateTime, default=func.now())


class Settings(Base):
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True)
    weekly_goal_km = Column(Float, default=0.0)
    dark_mode = Column(Boolean, default=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
