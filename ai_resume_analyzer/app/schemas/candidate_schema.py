# candidate_schema.py

from pydantic import BaseModel
from typing import Optional

class CandiateCreate(BaseModel):
    name :  str
    email : str
    phone : str
    experience  :  str
    
class candiateResponse(BaseModel):
    id : int
    name  : str
    email : str
    phone :  str
    experience : str
    ats_score : str
    
    class Config:
        from_attributes =  True
