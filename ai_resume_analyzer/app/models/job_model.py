# from sqlalchemy import Column, Integer, String, Text
# from app.database.models import Base


# class Job(Base):
#     __tablename__ = "jobs"

#     id = Column(Integer, primary_key=True, index=True)

#     title = Column(String, nullable=False)

#     company = Column(String, nullable=False)

#     location = Column(String, nullable=False)

#     experience = Column(String, nullable=False)

#     skills = Column(Text, nullable=False)

#     description = Column(Text, nullable=False)
from sqlalchemy import Column, Integer, String
from app.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    description = Column(String(1000))
    company = Column(String(255))
    location = Column(String(255))
    experience = Column(Integer)
    skills = Column(String(500))
    required_skills = Column(String(500))