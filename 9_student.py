from pydantic import BaseModel, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] =None
    phone_number: Optional[str] = Field(None, description="The contact phone number of the student")

new_student ={'name':'Kuldeep Singh'}
student = Student(**new_student)
print(type(student))
print(student)
student_dict = dict(student)
print(student_dict['age'])
student_json = student.model_dump_json()
print(student_json)
print(type(student_json))