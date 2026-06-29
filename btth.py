from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import status

app = FastAPI(title="Mini API danh sách khóa học với flastAPI")

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000,
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000,
    },
]


@app.get("/health")
def health():
    return {"message": "API is running"}


@app.get("/courses")
def get_all_courses():
    return courses


@app.get("/courses/{course_id}")
def show_detail_sourses(course_id :int):
    if course_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="ID khóa học phải lớn hơn 0"
        )

    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Không tìm thấy khóa học có ID bằng {course_id}.",
    )
