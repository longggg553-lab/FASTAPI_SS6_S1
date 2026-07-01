from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]


class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: int


@app.get("/courses")
def get_courses(
    keyword: str = None,
    min_fee: int = None,
    max_fee: int = None
):
    result = courses

    if keyword:
        keyword = keyword.lower()
        result = [
            course for course in result
            if keyword in course["name"].lower()
            or keyword in course["code"].lower()
        ]

    if min_fee is not None:
        result = [
            course for course in result
            if course["fee"] >= min_fee
        ]

    if max_fee is not None:
        result = [
            course for course in result
            if course["fee"] <= max_fee
        ]

    return result


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(status_code=404, detail="Course not found")


@app.post("/courses")
def create_course(course: Course):

    if course.name.strip() == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")

    if course.duration <= 0:
        raise HTTPException(status_code=400, detail="Duration must be greater than 0")

    if course.fee < 0:
        raise HTTPException(status_code=400, detail="Fee must be greater than or equal to 0")

    for c in courses:
        if c["code"] == course.code:
            raise HTTPException(status_code=400, detail="Code already exists")

    new_course = {
        "id": len(courses) + 1,
        "code": course.code,
        "name": course.name,
        "duration": course.duration,
        "fee": course.fee
    }

    courses.append(new_course)

    return new_course


@app.put("/courses/{course_id}")
def update_course(course_id: int, updated_course: Course):

    if updated_course.name.strip() == "":
        raise HTTPException(status_code=400, detail="Name cannot be empty")

    if updated_course.duration <= 0:
        raise HTTPException(status_code=400, detail="Duration must be greater than 0")

    if updated_course.fee < 0:
        raise HTTPException(status_code=400, detail="Fee must be greater than or equal to 0")

    for c in courses:
        if c["code"] == updated_course.code and c["id"] != course_id:
            raise HTTPException(status_code=400, detail="Code already exists")

    for course in courses:
        if course["id"] == course_id:
            course["code"] = updated_course.code
            course["name"] = updated_course.name
            course["duration"] = updated_course.duration
            course["fee"] = updated_course.fee
            return course

    raise HTTPException(status_code=404, detail="Course not found")


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            return {"message": "Course deleted successfully"}

    raise HTTPException(status_code=404, detail="Course not found")