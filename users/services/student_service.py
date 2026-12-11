
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from models import Student
from studentschemas import StudentCreate, StudentUpdate


# CREATE STUDENT
def create_student(
    db: Session,
    student_data: StudentCreate,
    user_id: int
):
    student = Student(
        name=student_data.name,
        email=student_data.email,
        user_id=user_id
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


# GET ALL STUDENTS OF LOGGED-IN USER
def get_all_students(db: Session, user_id: int):
    students = db.query(Student).filter(
        Student.user_id == user_id
    ).all()

    return students


# GET SINGLE STUDENT OF LOGGED-IN USER
def get_student_by_id(
    db: Session,
    student_id: int,
    user_id: int
):
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.user_id == user_id
    ).first()

    return student


# # UPDATE STUDENT
# def update_student(
#     db: Session,
#     student_id: int,
#     student_data: StudentUpdate
# ):
#     student = db.query(Student).filter(
#         Student.id == student_id
#     ).first()

#     if not student:
#         return None

#     update_data = student_data.model_dump(
#         exclude_unset=True
#     )

#     if any(value is None for value in update_data.values()):
#         raise ValueError("Student fields cannot be null")

#     if "email" in update_data:
#         existing_student = db.query(Student).filter(
#             Student.email == update_data["email"],
#             Student.id != student_id
#         ).first()

#         if existing_student:
#             raise ValueError("Student email already exists")

#     for key, value in update_data.items():
#         setattr(student, key, value)

#     try:
#         db.commit()
#         db.refresh(student)
#     except IntegrityError:
#         db.rollback()
#         raise ValueError("Student update caused a database conflict")

#     return student


# UPDATE STUDENT
def update_student(
    db: Session,
    student_id: int,
    student_data: StudentUpdate,
    user_id: int
):
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.user_id == user_id
    ).first()

    if not student:
        return None

    update_data = student_data.model_dump(
        exclude_unset=True
    )

    if any(value is None for value in update_data.values()):
        raise ValueError("Student fields cannot be null")

    if "email" in update_data:
        existing_student = db.query(Student).filter(
            Student.email == update_data["email"],
            Student.id != student_id
        ).first()

        if existing_student:
            raise ValueError("Student email already exists")

    for key, value in update_data.items():
        setattr(student, key, value)

    try:
        db.commit()
        db.refresh(student)
    except IntegrityError:
        db.rollback()
        raise ValueError("Student update caused a database conflict")

    return student



# # DELETE STUDENT
# def delete_student(db: Session, student_id: int):
#     student = db.query(Student).filter(
#         Student.id == student_id
#     ).first()

#     if not student:
#         return None

#     try:
#         db.delete(student)
#         db.commit()
#     except IntegrityError:
#         db.rollback()
#         raise ValueError(
#             "Cannot delete student because enrollment records exist"
#         )

#     return True

# DELETE STUDENT
def delete_student(
    db: Session,
    student_id: int,
    user_id: int
):
    student = db.query(Student).filter(
        Student.id == student_id,
        Student.user_id == user_id
    ).first()

    if not student:
        return None

    try:
        db.delete(student)
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError(
            "Cannot delete student because enrollment records exist"
        )

    return True
