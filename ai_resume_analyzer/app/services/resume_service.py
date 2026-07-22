import os
import re
import shutil

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.database.models import Candidate
from app.utils.pdf_parser import extract_text_from_pdf


UPLOAD_DIR = "app/uploads/resumes"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


def extract_email(text: str):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    return match.group(0) if match else None


def extract_phone(text: str):
    pattern = r"(?:\+91[\-\s]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    return match.group(0) if match else None


def create_candidate(
        db: Session,
        file: UploadFile
):

    filename = file.filename
    if filename.lower().endswith('.pdf'):
        filename_without_ext = filename[:-4]
    else:
        filename_without_ext = filename

    file_path = os.path.join(
        UPLOAD_DIR,
        filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    resume_text = extract_text_from_pdf(
        file_path
    )

    print(f"DEBUG - Extracted text from PDF: {resume_text[:500]}")

    email = extract_email(
        resume_text
    )

    phone = extract_phone(
        resume_text
    )

    print(f"DEBUG - Email found: {email}")
    print(f"DEBUG - Phone found: {phone}")

    candidate = Candidate(
        name=filename_without_ext,
        email=email,
        phone=phone,
        experience=0,
        resume_path=file_path
    )

    db.add(candidate)

    db.commit()

    db.refresh(candidate)

    return {
        "candidate_id": candidate.id,
        "name": candidate.name,
        "email": candidate.email,
        "phone": candidate.phone,
        "resume_path": candidate.resume_path
    }