# job_schema.py
from pydantic import BaseModel
from typing import Optional

class JobCreate(BaseModel):
    title: str
    description: str
    company: str
    location: Optional[str] = None
    experience: str
    skills: str
    required_skills: Optional[str] = None

class JobResponse(BaseModel):
    id: int
    title: str
    description: str
    company: str
    location: str
    experience: str
    skills: str
    required_skills: Optional[str] = None

    class Config:
        from_attributes = True
    
    
     
    