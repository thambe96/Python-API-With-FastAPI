from sqlalchemy.orm import Session
from models.student_data import StudentData

class StudentDAO:
    def __init__(self, db: Session):
        self.db = db

    # save data
    def save_data(self, student: StudentData) -> StudentData:
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    # get student data
    def find_by_id(self, student_id: str) -> StudentData | None:
        return self.db.get(StudentData, student_id)

    # update student
    def update(self, student: StudentData) -> StudentData: 
        self.db.commit()
        self.db.refresh(student)
        return student

    # delete student
    def delete(self, student: StudentData) -> None:
        self.db.delete(student)
        self.db.commit()

