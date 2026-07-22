from fastapi import APIRouter

from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db

from app.schemas.job_schema import(
    JobCreate,
    JobResponse
)
from app.services.job_service import(
    create_job,
    get_all_jobs,
    get_job_by_id,
    delete_job
)

router =  APIRouter(
    prefix = "/jobs",
    tags = ["jobs"]
)

@router.post(
    "/",
    response_model =  JobResponse
)

def create_new_job(
    job : JobCreate,
    db : Session =  Depends(get_db)
):
    return create_job(
        db =  db,
        job_data = job
    )
@router.get(
    "/",
    response_model = list[JobResponse]
)

def fetch_all_jobs(
    db : Session =  Depends(get_db)
):
    return get_all_jobs(db)
    
@router.get(
    "/{job_id}",
    response_model = JobResponse
)

def fetch_job(
    job_id : int,
    db : Session =  Depends(get_db)
):
    return get_job_by_id(
        db,
        job_id
    )
@router.delete(
    "/{job_id}",
)
def remove_job(
    job_id : int,
    db : Session =  Depends(get_db)
):
    return delete_job(
        db,
        job_id
    )