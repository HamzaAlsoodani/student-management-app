from pydantic import BaseModel
from datetime import date


class Student(BaseModel):
    id: str
    first_name: str
    last_name: str
    date_of_birth: str

class CreateStudentInput(BaseModel):
    first_name: str
    last_name: str
    date_of_birth: str
