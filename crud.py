from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import List
 
app=FastAPI()
students = []
class Student(BaseModel):
    id:int
    name:str
    age:int

@app.post("/students")
def add_student(student:Student):
    students.append(student)
    return {"message":"student added successfully"}

@app.get("/students")
def get_student():
    return students

@app.get("/students/{student_id}")
def get_student_by_id(student_id:int):
    for student in students:
        if student.id==student_id:
           return student 
    raise HTTPException(status_code=404,detail="student not found")

@app.put("/students/{student_id}")
def update_student(student_id:int,updated_student:Student):
    for index, student in enumerate(students):
        if student.id==student_id:
            students[index]=updated_student
            return {"message":"student updated successfully"}
    raise HTTPException(status_code=404,detail="student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for student in students:
        if student.id==student_id:
            students.remove(student)
            return {"message":"student deleted successfully"}
    raise HTTPException(status_code=404,detail="student not found")
