from pydantic import BaseModel


class student(BaseModel):
    name:str

new_student={'name':21}

Student=student(**new_student)

print(Student)