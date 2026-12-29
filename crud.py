from sqlalchemy.orm import Session
from models import Student

# Create - Add a student
def create_student(db: Session, student):
    new_student = Student(
        name=student.name,
        email=student.email,
        department=student.department
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


# Read - Get all students
def get_students(db: Session):
    return db.query(Student).all()


# Update - Update a student
def update_student(db: Session, student_id: int, student):
    existing_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if existing_student:
        existing_student.name = student.name
        existing_student.email = student.email
        existing_student.department = student.department

        db.commit()
        db.refresh(existing_student)

    return existing_student


# Delete - Delete a student
def delete_student(db: Session, student_id: int):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student:
        db.delete(student)
        db.commit()

    return student
