from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from dao.database import get_db
from dao.studentDAO import StudentDAO
from models.student import StudentCreateDTO, StudentDTO
from service.student_service import StudentService

router = APIRouter(prefix="/student", tags=["Student"])

def get_student_servce(db: Session=Depends(get_db)) -> StudentService:
    return StudentService(StudentDAO(db))


@router.post("", status_code=status.HTTP_201_CREATED)
def save_student(student: StudentCreateDTO, service: StudentService=Depends(get_student_servce)):
    try:
        saved = service.save_student(student)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    return {"message": "Student saved successfully", "student": saved}



@router.get("/{student_id}", response_model=StudentDTO)
def get_student(student_id: int, service: StudentService=Depends(get_student_servce)):
    try:
        return service.get_student(student_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404, detail=str(e))

@router.patch("/{student_id}")
def update_student(student_id: int, student: StudentCreateDTO, service: StudentService=Depends(get_student_servce)):
    try:
        updated = service.update_student(student_id, student)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    return {"message": "Student updated successfully", "student": updated}


@router.delete("/{student_id}")
def delete_student(student_id: int, service: StudentService=Depends(get_student_servce)):
    try:
        return service.delete_student(student_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))