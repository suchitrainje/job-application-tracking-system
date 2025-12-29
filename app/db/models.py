from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from app.db.database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    password = Column(String)
    role = Column(String)
    company_id = Column(Integer, nullable=True)

class Job(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    status = Column(String)
    company_id = Column(Integer)

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True)
    job_id = Column(Integer)
    candidate_id = Column(Integer)
    stage = Column(String, default="Applied")

class ApplicationHistory(Base):
    __tablename__ = "application_history"
    id = Column(Integer, primary_key=True)
    application_id = Column(Integer)
    from_stage = Column(String)
    to_stage = Column(String)
    changed_by = Column(Integer)
    changed_at = Column(DateTime, default=datetime.utcnow)
