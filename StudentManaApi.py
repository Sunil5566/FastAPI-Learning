from fastapi import FastAPI

app = FastAPI()

@app.get("/student/{student_id}")
async def get_student(student_id: int):
    return {"messasge": student_id}

@app.get("/students")
def searchStudent(name: str, age:int, course:str = "BCA"):
    return {
        "name":name,
        "age":age,
        "course":course
    }

@app.get("/course/{course_name}/students")
def get_stu_course(course_name:str, limit:int= 10):
    return{
        "course":course_name,
        "limit":limit
    }



