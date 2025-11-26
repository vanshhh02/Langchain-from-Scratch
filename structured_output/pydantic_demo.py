from pydantic import BaseModel , EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email :EmailStr
    cgpa : float =Field(gt=0,lt=10)

new_student = { 'name':'vansh','email':'aba@gmail.com','cgpa':5}

student = Student(**new_student)

print(student.model_dump_json)
