from fastapi import FastAPI

from app.database.models import Base
from app.database.db import engine

from app.api.resume_routes import router as resume_router
from app.api.job_routes import router as job_router

# Drop and recreate all tables to sync with current models
# NOTE: Remove drop_all() once your schema is stable (it deletes all data)
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Resume Screening System"
)

app.include_router(resume_router)
app.include_router(job_router)


@app.get("/")
def home():
    return {
        "message": "AI Resume Screening System"
    }


@app.get("/health")
def health_check():
    return {
        "status": "Success"
    }
