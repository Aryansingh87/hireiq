from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.services.gemini_extractor import ExtractionError, extract_resume_data

from app.database import get_db
from app.models import Candidate
from app.services.resume_parser import ResumeParseError, extract_text_from_pdf

router = APIRouter(prefix="/candidates", tags=["candidates"])

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


@router.post("/upload", status_code=201)
def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    data = file.file.read(MAX_FILE_SIZE + 1)
    if len(data) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large (max 5 MB)")
    if not data.startswith(b"%PDF"):
        raise HTTPException(status_code=400, detail="File is not a valid PDF")

    try:
        text = extract_text_from_pdf(data)
    except ResumeParseError as exc:
        raise HTTPException(status_code=422, detail=str(exc))

    candidate = Candidate(resume_text=text)
    db.add(candidate)
    db.commit()
    db.refresh(candidate)

    return {"id": candidate.id, "characters": len(text), "preview": text[:300]}


@router.get("")
def list_candidates(db: Session = Depends(get_db)):
    rows = db.scalars(select(Candidate).order_by(Candidate.id.desc()).limit(50)).all()
    return [
        {"id": c.id, "characters": len(c.resume_text), "created_at": c.created_at}
        for c in rows
    ]


@router.get("/{candidate_id}")
def get_candidate(candidate_id: int, db: Session = Depends(get_db)):
    candidate = db.get(Candidate, candidate_id)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return {
        "id": candidate.id,
        "resume_text": candidate.resume_text,
        "created_at": candidate.created_at,
    }
@router.post("/{candidate_id}/parse")
def parse_candidate(candidate_id: int, db: Session = Depends(get_db)):
    candidate = db.get(Candidate, candidate_id)
    if candidate is None:
        raise HTTPException(status_code=404, detail="Candidate not found")

    try:
        parsed = extract_resume_data(candidate.resume_text)
    except ExtractionError as exc:
        raise HTTPException(status_code=502, detail=str(exc))

    candidate.parsed_data = parsed.model_dump()
    candidate.name = parsed.name
    candidate.email = parsed.email
    db.commit()

    return {"id": candidate.id, "parsed_data": candidate.parsed_data}