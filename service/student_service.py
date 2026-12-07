from dao.studentDAO import StudentDAO
from models.student import StudentDTO, StudentCreateDTO 
from models.student_data import StudentData


class StudentService:
    def __init__(self, student_dao: StudentDAO):
        self.student_dao = student_dao

    @staticmethod
    def _to_entity(student: StudentCreateDTO) -> StudentData:
        return StudentData(**student.model_dump())

    @staticmethod
    def _to_dto(entity: StudentData) -> StudentDTO:
        return StudentDTO.model_validate(entity, from_attributes=True)


    def save_student(self, student: StudentCreateDTO) -> StudentDTO:
        if self.student_dao.find_by_email(student.email) is not None:
            raise ValueError("Student already exists")

        saved = self.student_dao.save_data(self._to_entity(student))
        return self._to_dto(saved)

    def get_student(self, student_id: int) -> StudentDTO:
        entity = self.student_dao.find_by_id(student_id)
        if entity is None:
            raise ValueError("Student not found")
        return self._to_dto(entity)

    def update_student(self, student_id: int, student: StudentCreateDTO) -> StudentDTO:
        entity = self.student_dao.find_by_id(student_id)
        if entity is None:
            raise ValueError("Student not found")

        other = self.student_dao.find_by_email(student.email)
        if other is not None and other.student_id != student_id:
            raise ValueError("A student with this email already exists")

        entity.full_name = student.full_name
        entity.email = student.email
        entity.age = student.age
        entity.course = student.course

        return self._to_dto(self.student_dao.update(entity))

    def delete_student(self, student_id: int) -> dict:
        entity = self.student_dao.find_by_id(student_id)
        if entity is None:
            raise ValueError("Student not foud")

        self.student_dao.delete(entity)
        return {"message": "Student deleted successfully"}