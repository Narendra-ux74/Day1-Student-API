
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Temporary database
students = {}

# Student data structure
class Student(BaseModel):
    name: str
    age: int
    course: str


# 1. CREATE - Add a student
@app.post("/students", status_code=201)
def create_student(student: Student):

    student_id = len(students) + 1

    students[student_id] = student

    return {
        "message": "Student created successfully",
        "id": student_id,
        "student": student
    }


# 2. READ - Get all students
@app.get("/students")
def get_students():

    return students


# READ - Get one student
@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# 3. UPDATE - Replace student details
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student

    return {
        "message": "Student updated successfully",
        "student": student
    }


# 4. DELETE - Remove a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    del students[student_id]

    return {
        "message": "Student deleted successfully"
    }


# TEST STATUS CODE 400
@app.get("/test/400")
def bad_request():

    raise HTTPException(
        status_code=400,
        detail="This is a bad request"
    )


# TEST STATUS CODE 500
@app.get("/test/500")
def server_error():

    raise HTTPException(
        status_code=500,
        detail="This is a test server error"
    )
