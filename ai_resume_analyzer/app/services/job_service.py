from sqlalchemy.orm import Session

from app.database.models import Job
from app.schemas.job_schema import JobCreate


def create_job(
    db: Session,
    job_data: JobCreate
):
    job = Job(
        title=job_data.title,
        company=job_data.company,
        location=job_data.location,
        experience=job_data.experience,
        skills=job_data.skills,
        description=job_data.description
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


def get_all_jobs(db: Session):
    return db.query(Job).all()


def get_job_by_id(
    db: Session,
    job_id: int
):
    return (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )


def delete_job(
    db: Session,
    job_id: int
):
    job = (
        db.query(Job)
        .filter(Job.id == job_id)
        .first()
    )

    if not job:
        return None

    db.delete(job)
    db.commit()

    return {
        "message": "Job deleted successfully"
    }