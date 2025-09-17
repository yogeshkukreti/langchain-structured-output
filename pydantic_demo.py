from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = "Yogesh Kukreti"
    age: Optional[int] = None
    grade: Optional[str] = None
    email: EmailStr
    cgpa: float = Field(..., gt=0.0, lt=4.0, description="CGPA must be between 0.0 and 4.0")

new_student = {"age": 21, "grade": "A", "email": "yogesh@example.com", "cgpa": 3.8}

student = Student(**new_student)

print(student.model_dump())

print(student.model_dump_json())