from pydantic import BaseModel, ConfigDict


class StudentCreateDTO(BaseModel):
    full_name: str
    email: str
    age: int
    course: str


class StudentDTO(StudentCreateDTO):
    model_config = ConfigDict(from_attributes=True)
    student_id: int
    