from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from app.db import SessionLocal
from app.models.models import Assignment

router = APIRouter(prefix="/assignments", tags=["Assignments"])

class AssignmentOut(BaseModel):
    id: int
    title: str
    score: int

    class Config:
        orm_mode = True

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[AssignmentOut])
def get_assignments(db: Session = Depends(get_db)):
    return db.query(Assignment).all()
