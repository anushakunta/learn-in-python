from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import Base, engine
from app.routers import students, assignments

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Learning Progress API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(students.router)
app.include_router(assignments.router)

@app.get("/")
def root():
    return {"message": "API running"}
