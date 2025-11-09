from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from app.db import SessionLocal
from app.models.models import Student

router = APIRouter(prefix="/students", tags=["Students"])

class StudentOut(BaseModel):
    id: int
    name: str
    grade: str

    class Config:
        orm_mode = True

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[StudentOut])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()
