# models.py
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    Text,
    ForeignKey
)

from sqlalchemy.orm import declarative_base

from sqlalchemy.orm import relationship

Base =  declarative_base()

class Candidate(Base):
    __tablename__ = "candidates"
    
    id = Column(
        Integer,
        primary_key= True,
        index= True
    )
    
    name  = Column(
        String(255)
    )
    
    email =  Column(
        String(225),
        unique=True
    )
    
    phone  =  Column(
        String(100)
    )
    
    experience = Column(
        Float
    )
    
    resume_path = Column(
        String(500)
    )
    ats_score = Column(
        Float,
        default=0
    )

    skills = relationship(
        "CandidateSkill",
        back_populates="candidate"
    )

class CandidateSkill(Base):

    __tablename__ = "candidate_skills"

    id = Column(
        Integer,
        primary_key=True
    )

    candidate_id = Column(
        Integer,
        ForeignKey("candidates.id")
    )

    skill_name = Column(
        String(100)
    )

    candidate = relationship(
        "Candidate",
        back_populates="skills"
    )


class Job(Base):

    __tablename__ = "jobs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    title = Column(
        String(255),
        nullable=False
    )

    company = Column(
        String(255),
        nullable=False
    )

    location = Column(
        String(255),
        nullable=True
    )

    experience = Column(
        String(255),
        nullable=False
    )

    skills = Column(
        Text,
        nullable=False
    )

    description = Column(
        Text,
        nullable=False
    )

    required_skills = Column(
        Text
    )
    