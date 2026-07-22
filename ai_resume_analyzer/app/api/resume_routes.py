# resume_routes.py

from fastapi import(
    APIRouter,
    UploadFile,
    File,
    Depends
)

from sqlalchemy.orm import Session
from app.database.session import get_db

from app.services.resume_service import (
    create_candidate
)

router  =  APIRouter( 
    prefix = "/resume",
    tags = ["Resume"]
)

@router.post("/upload")

def upload_file(
    file : UploadFile = File(...),
    db :  Session = Depends(get_db)
):
    return create_candidate(
        db = db,
        file =  file
    )