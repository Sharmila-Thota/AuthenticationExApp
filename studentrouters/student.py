
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from utils.helpers import is_authenticated
from utils.database import get_db

from studentschemas import (
    StudentCreate,
    StudentUpdate,
    StudentResponse
)

from users.services import student_service
from models import UserModel

router = APIRouter(prefix="/students")


# CREATE STUDENT
@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    student = student_service.create_student(
        db,
        student_data,
        user.id
    )

    return student


# GET ALL STUDENTS OF LOGGED-IN USER
@router.get("/", response_model=list[StudentResponse])
def get_all_students(
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    students = student_service.get_all_students(
        db,
        user.id
    )

    return students


# GET SINGLE STUDENT OF LOGGED-IN USER
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    student = student_service.get_student_by_id(
        db,
        student_id,
        user.id
    )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# # UPDATE STUDENT
# @router.patch("/{student_id}", response_model=StudentResponse)
# def update_student(
#     student_id: int,
#     student_data: StudentUpdate,
#     db: Session = Depends(get_db),
#     user: UserModel = Depends(is_authenticated)
# ):
#     student = student_service.get_student_by_id(
#         db,
#         student_id,
#         user.id
#     )

#     if student is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Student not found"
#         )

#     try:
#         student = student_service.update_student(
#             db,
#             student_id,
#             student_data
#         )
#     except ValueError as error:
#         raise HTTPException(
#             status_code=400,
#             detail=str(error)
#         )

#     return student



# UPDATE STUDENT
@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    try:
        student = student_service.update_student(
            db,
            student_id,
            student_data,
            user.id
        )
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# # DELETE STUDENT
# @router.delete("/{student_id}")
# def delete_student(
#     student_id: int,
#     db: Session = Depends(get_db),
#     user: UserModel = Depends(is_authenticated)
# ):
#     student = student_service.get_student_by_id(
#         db,
#         student_id,
#         user.id
#     )

#     if student is None:
#         raise HTTPException(
#             status_code=404,
#             detail="Student not found"
#         )

#     try:
#         result = student_service.delete_student(
#             db,
#             student_id
#         )
#     except ValueError as error:
#         raise HTTPException(
#             status_code=409,
#             detail=str(error)
#         )

#     return {
#         "message": "Student deleted successfully"
#     }

# DELETE STUDENT
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
    user: UserModel = Depends(is_authenticated)
):
    try:
        result = student_service.delete_student(
            db,
            student_id,
            user.id
        )
    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }
