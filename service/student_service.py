from uuid import uuid4

from models import CreateStudentInput, Student
from repositories.student_interface import StudentRepository


class StudentService:
    
    def __init__(self, repository : StudentRepository):
        self._repository = repository

    def create_student(self, student_input : CreateStudentInput):
        
        student = Student (
            id=str(uuid4()),
            first_name=student_input.first_name,
            last_name=student_input.last_name,
            date_of_birth=student_input.date_of_birth,
        )
        return self._repository.save(student)

    def list_students(self):
        return self._repository.list()
    
    def get_student(self, student_id : str):
            return self._repository.get(student_id)
        



    



   