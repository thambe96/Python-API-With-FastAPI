from pydantic import BaseModel

class StudentDTO(BaseModel):
    student_id: int
    full_name: str
    email: str
    age: int
    course: str