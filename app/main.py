from __future__ import annotations

from datetime import datetime
from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.database import Base, engine, SessionLocal
from app.models import Student, Course, Enrollment
from app.routes.query import router as query_router
from app.routes.stats import router as stats_router


app = FastAPI(title="EdTech NLP to SQL API", version="1.0.0")
app.include_router(query_router)
app.include_router(stats_router)


def seed_data_if_needed(db: Session) -> None:
    if db.query(Student).count() > 0:
        return

    students = [
        Student(name="Aarav", grade="9", created_at=datetime(2024, 1, 10)),
        Student(name="Diya", grade="10", created_at=datetime(2024, 1, 12)),
        Student(name="Kabir", grade="11", created_at=datetime(2024, 2, 1)),
        Student(name="Meera", grade="12", created_at=datetime(2024, 2, 15)),
        Student(name="Ishaan", grade="9", created_at=datetime(2024, 3, 5)),
        Student(name="Saanvi", grade="10", created_at=datetime(2024, 3, 20)),
        Student(name="Arjun", grade="11", created_at=datetime(2024, 4, 2)),
        Student(name="Anaya", grade="12", created_at=datetime(2024, 5, 11)),
        Student(name="Rohan", grade="9", created_at=datetime(2024, 6, 9)),
        Student(name="Tara", grade="10", created_at=datetime(2024, 6, 14)),
    ]
    db.add_all(students)
    db.flush()

    courses = [
        Course(name="Python Basics", category="Programming"),
        Course(name="Advanced Python", category="Programming"),
        Course(name="Data Science 101", category="Data"),
        Course(name="English Grammar", category="Language"),
        Course(name="Algebra Mastery", category="Mathematics"),
    ]
    db.add_all(courses)
    db.flush()

    enrollments = [
        Enrollment(student_id=1, course_id=1, enrolled_at=datetime(2024, 1, 21)),
        Enrollment(student_id=2, course_id=1, enrolled_at=datetime(2024, 2, 8)),
        Enrollment(student_id=3, course_id=2, enrolled_at=datetime(2024, 2, 19)),
        Enrollment(student_id=4, course_id=2, enrolled_at=datetime(2024, 3, 1)),
        Enrollment(student_id=5, course_id=3, enrolled_at=datetime(2024, 3, 12)),
        Enrollment(student_id=6, course_id=4, enrolled_at=datetime(2024, 3, 15)),
        Enrollment(student_id=7, course_id=5, enrolled_at=datetime(2024, 4, 7)),
        Enrollment(student_id=8, course_id=1, enrolled_at=datetime(2024, 4, 21)),
        Enrollment(student_id=9, course_id=3, enrolled_at=datetime(2024, 5, 2)),
        Enrollment(student_id=10, course_id=1, enrolled_at=datetime(2024, 5, 9)),
        Enrollment(student_id=1, course_id=3, enrolled_at=datetime(2024, 5, 20)),
        Enrollment(student_id=2, course_id=4, enrolled_at=datetime(2024, 6, 1)),
        Enrollment(student_id=3, course_id=5, enrolled_at=datetime(2024, 6, 14)),
        Enrollment(student_id=4, course_id=1, enrolled_at=datetime(2024, 6, 22)),
        Enrollment(student_id=5, course_id=2, enrolled_at=datetime(2024, 7, 3)),
        Enrollment(student_id=6, course_id=3, enrolled_at=datetime(2024, 7, 18)),
        Enrollment(student_id=7, course_id=1, enrolled_at=datetime(2024, 8, 4)),
        Enrollment(student_id=8, course_id=2, enrolled_at=datetime(2024, 8, 19)),
        Enrollment(student_id=9, course_id=4, enrolled_at=datetime(2024, 9, 10)),
        Enrollment(student_id=10, course_id=5, enrolled_at=datetime(2024, 9, 25)),
    ]
    db.add_all(enrollments)
    db.commit()


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_data_if_needed(db)
    finally:
        db.close()


@app.get("/")
def health():
    return {"status": "ok", "service": "edtech-nlp-sql-api"}
