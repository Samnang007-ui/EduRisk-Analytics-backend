
from fastapi import FastAPI

# ==================================
# 1. Create FastAPI application
# ==================================

app = FastAPI(
    title="EduRisk Analytics API",
    description="A beginner FastAPI backend for EduRisk Analytics.",
    version="1.0.0"
)


# ==================================
# 2. Student data
# ==================================

students = [
    {
        "student_id": "S001",
        "student_name": "Sok Dara",
        "course": "Web App",
        "score": 85,
        "attendance": 90,
        "study_hours": 12,
        "risk_level": "Low Risk"
    },
    {
        "student_id": "S002",
        "student_name": "Chan Sophea",
        "course": "Python",
        "score": 68,
        "attendance": 75,
        "study_hours": 8,
        "risk_level": "Medium Risk"
    },
    {
        "student_id": "S003",
        "student_name": "Vuthy",
        "course": "Statistics",
        "score": 45,
        "attendance": 55,
        "study_hours": 4,
        "risk_level": "High Risk"
    },
    {
        "student_id": "S004",
        "student_name": "Malis",
        "course": "Python",
        "score": 92,
        "attendance": 95,
        "study_hours": 15,
        "risk_level": "Low Risk"
    },
    {
        "student_id": "S005",
        "student_name": "Rithy",
        "course": "Web App",
        "score": 52,
        "attendance": 58,
        "study_hours": 5,
        "risk_level": "High Risk"
    }
]


# ==================================
# 3. Summary API
# ==================================

@app.get("/summary")
def get_summary():

    # Count total students
    total_students = len(students)

    # Calculate average score
    average_score = sum(
        student["score"] for student in students
    ) / total_students

    # Calculate average attendance
    average_attendance = sum(
        student["attendance"] for student in students
    ) / total_students

    # Count high-risk students
    high_risk_count = sum(
        1 for student in students
        if student["risk_level"] == "High Risk"
    )

    # Return summary results
    return {
        "status": "success",
        "total_students": total_students,
        "average_score": round(average_score, 2),
        "average_attendance": round(average_attendance, 2),
        "high_risk_students": high_risk_count
    }


# ==================================
# 4. Get all students API
# ==================================

@app.get("/students")
def get_students():

    return {
        "status": "success",
        "count": len(students),
        "students": students
    }


# ==================================
# 5. Get student by ID API
# ==================================

@app.get("/students/{student_id}")
def get_student_by_id(student_id: str):

    for student in students:
        if student["student_id"] == student_id:
            return {
                "status": "success",
                "student": student
            }

    return {
        "status": "error",
        "message": "Student not found"
    }


# ==================================
# 6. Get students by course API
# ==================================

@app.get("/courses/{course_name}")
def get_students_by_course(course_name: str):

    results = [
        student for student in students
        if student["course"].lower() == course_name.lower()
    ]

    return {
        "status": "success",
        "course": course_name,
        "count": len(results),
        "students": results
    }


# ==================================
# 7. Filter students API
# ==================================

@app.get("/filter-students")
def filter_students(
    course: str | None = None,
    risk_level: str | None = None
):

    results = students

    # Filter by course
    if course:
        results = [
            student for student in results
            if student["course"].lower() == course.lower()
        ]

    # Filter by risk level
    if risk_level:
        results = [
            student for student in results
            if student["risk_level"].lower() == risk_level.lower()
        ]

    return {
        "status": "success",
        "filters": {
            "course": course,
            "risk_level": risk_level
        },
        "count": len(results),
        "students": results
    }



# ==================================
# 8. Home API
# ==================================

@app.get("/")
def home():

    return {
        "message": "EduRisk Analytics API is running",
        "version": "Lab 08",
        "status": "success",
        "available_endpoints": [
            "/students",
            "/summary",
            "/students/{student_id}",
            "/courses/{course_name}",
            "/filter-students",
            "/docs"
        ]
    }
