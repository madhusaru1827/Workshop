from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import crud
from database import engine, SessionLocal

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create - Add a student
@app.post("/students")
def create_student(student: dict, db: Session = Depends(get_db)):
    class StudentData:
        pass

    data = StudentData()
    data.name = student["name"]
    data.email = student["email"]
    data.department = student["department"]

    return crud.create_student(db, data)


# Read - Get all students
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


# Update - Update a student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict, db: Session = Depends(get_db)):
    class StudentData:
        pass

    data = StudentData()
    data.name = student["name"]
    data.email = student["email"]
    data.department = student["department"]

    return crud.update_student(db, student_id, data)


# Delete - Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    return crud.delete_student(db, student_id)
