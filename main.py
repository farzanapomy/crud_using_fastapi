import json
from fastapi import Body, FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field
from typing import Annotated


app = FastAPI()

    
class Student(BaseModel):
    id: Annotated[str, Field(..., description="The ID of the student", example="S001")]
    name: Annotated[str, Field(..., description="The name of the student", example="Rahim")]
    age: Annotated[int, Field(..., gt = 0,lt = 50, description="The age of the student", example=22)]
    std_class: Annotated[str, Field(..., gt = 0,lt = 13, description="The class of the student", example="CSE")]
    roll: Annotated[int, Field(..., gt = 0,lt = 101, description="The roll number of the student", example=1)]
    math_marks: Annotated[int, Field(..., gt = 0,lt = 101, description="The math marks of the student", example=85)]
    english_marks: Annotated[int, Field(..., gt = 0,lt = 101, description="The English marks of the student", example=90)]
    phone: Annotated[str, Field(..., description="The phone number of the student", example="01712345678")]


def load_data():
    with open('student.json','r') as file:
        data = json.load(file)
        return data

def save_data(data):
    with open('student.json','w') as f:
        json.dump(data,f)


@app.get("/")
def hello():
    return {"message": "Hello, World!"}

@app.get("/about")
def about():
    return {"message": "This is the about page!"}


@app.get("/students")
def get_students():
    data = load_data()
    return data


@app.get("/students/{student_id}")
def get_student(student_id : str =  Path (..., description="The ID of the student to retrieve" , example="S001")):
 data = load_data()
 if student_id in data:
     return data[student_id]
 else:
     raise HTTPException(status_code = 404 , detail =  "Student not found")


@app.get("/sort")
def sort_students(sorted_by : str = Query(..., description = 'Sort the students by a specific attribute'),order : str = Query('asc', description = 'Sort order: asc or desc')):

    # check field validity
    valid_attributes = ["age" , "std_class" , "roll" , "math_marks" , "english_marks"]

    if sorted_by not in valid_attributes:
        raise HTTPException(status_code = 400 , detail = f"Invalid attribute. Valid attributes are: {', '.join(valid_attributes)}")


    # # check order validity
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code = 400 , detail = "Invalid order. Valid orders are: asc, desc")

    sorted_order = True if order == 'desc' else False

    data = load_data()
    sorted_students = list(data.values())
    sorted_students.sort(key=lambda x: x[sorted_by],reverse=sorted_order)  # Sort in descending order)
    return sorted_students 



#  using Body() to get the student data from the request body
# @app.post("/student")
# def create_student(student:dict = Body()) :
    
#     data = load_data()

#     student_id = student["id"]
#     data[student_id] = student
#     del data[student_id]["id"]

#     save_data(data)
#     return {"message": "Student created successfully", "student": student}



@app.post("/student")
def create_student(student:dict = Body()) :
    
    data = load_data()

    student_id = student["id"]
    data[student_id] = student
    del data[student_id]["id"]

    save_data(data)
    return {"message": "Student created successfully", "student": student}