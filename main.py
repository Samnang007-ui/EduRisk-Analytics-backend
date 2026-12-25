
# ==========================================
# STEP 1: Import required libraries
# ==========================================

from fastapi import FastAPI
from pydantic import BaseModel, Field

# ==========================================
# STEP 2: Create the FastAPI application
# ==========================================

app = FastAPI(
    title="EduRisk Analytics API",
    description="A beginner FastAPI backend for EduRisk Analytics.",
    version="1.0.0"
)

# ==========================================
# STEP 3: Create Pydantic request schema
# ==========================================

# This class defines and validates the input data
# received from the user in the POST request.

class RiskCheckRequest(BaseModel):

    # Student name cannot be empty
    student_name: str = Field(
        min_length=1,
        description="Student full name"
    )

    # Course name cannot be empty
    course: str = Field(
        min_length=1,
        description="Course name"
    )

    # Score must be between 0 and 100
    score: int = Field(
        ge=0,
        le=100,
        description="Student score from 0 to 100"
    )

    # Attendance must be between 0 and 100
    attendance: int = Field(
        ge=0,
        le=100,
        description="Attendance percentage from 0 to 100"
    )

    # Study hours cannot be negative
    study_hours: int = Field(
        ge=0,
        description="Weekly study hours"
    )

    # Notes are optional
    notes: str | None = Field(
        default=None,
        description="Optional note about the student"
    )

# ==========================================
# STEP 4: Create sample student data
# ==========================================

# This list stores sample student information.
# We use it for our GET endpoints.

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

# ==========================================
# STEP 5: Home endpoint
# ==========================================

# This endpoint checks whether the API is running.

@app.get("/")
def home():
    return {
        "message": "EduRisk Analytics API is running",
        "version": "Lab 09",
        "status": "success",
        "available_endpoints": [
            "/students",
            "/summary",
            "/students/{student_id}",
            "/courses/{course_name}",
            "/filter-students",
            "/risk-check",
            "/docs"
        ]
    }

# ==========================================
# STEP 6: Get all students
# ==========================================

# This endpoint returns all student records.

@app.get("/students")
def get_students():
    return {
        "status": "success",
        "count": len(students),
        "students": students
    }

# ==========================================
# STEP 7: Get student summary
# ==========================================

# This endpoint calculates the average score,
# average attendance, and number of high-risk students.

@app.get("/summary")
def get_summary():

    total_students = len(students)

    # Calculate average score
    average_score = sum(
        s["score"] for s in students
    ) / total_students

    # Calculate average attendance
    average_attendance = sum(
        s["attendance"] for s in students
    ) / total_students

    # Count high-risk students
    high_risk_count = sum(
        1 for s in students
        if s["risk_level"] == "High Risk"
    )

    return {
        "status": "success",
        "total_students": total_students,
        "average_score": round(average_score, 2),
        "average_attendance": round(average_attendance, 2),
        "high_risk_students": high_risk_count
    }

# ==========================================
# STEP 8: Find student by ID
# ==========================================

# This endpoint searches for a student
# using their student ID.

@app.get("/students/{student_id}")
def get_student_by_id(student_id: str):

    for student in students:

        if student["student_id"] == student_id:
            return {
                "status": "success",
                "student": student
            }

    # Return an error if the student does not exist
    return {
        "status": "error",
        "message": "Student not found"
    }

# ==========================================
# STEP 9: Find students by course
# ==========================================

# This endpoint returns students from a specific course.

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

# ==========================================
# STEP 10: Filter students
# ==========================================

# This endpoint filters students by course,
# risk level, or both.
# Both query parameters are optional.

@app.get("/filter-students")
def filter_students(
    course: str | None = None,
    risk_level: str | None = None
):

    # Start with all students
    results = students

    # Filter by course if provided
    if course:
        results = [
            student for student in results
            if student["course"].lower() == course.lower()
        ]

    # Filter by risk level if provided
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

# ==========================================
# STEP 11: POST risk-check endpoint
# ==========================================

# This endpoint receives student information
# and determines the student's risk level.
#
# The risk rules are:
# High Risk: score < 60 OR attendance < 70
# Medium Risk: score < 75 OR attendance < 80
# Low Risk: otherwise

@app.post("/risk-check")
def risk_check(data: RiskCheckRequest):

    # Check whether the student is at high risk
    if data.score < 60 or data.attendance < 70:

        risk_level = "High Risk"

        message = "Student needs urgent academic support."

        recommendation = "Schedule advising and review attendance."

    # Check whether the student is at medium risk
    elif data.score < 75 or data.attendance < 80:

        risk_level = "Medium Risk"

        message = "Student may need additional monitoring."

        recommendation = "Encourage study planning and follow-up."

    # Otherwise, the student is at low risk
    else:

        risk_level = "Low Risk"

        message = "Student appears on track."

        recommendation = "Continue regular monitoring."

    # Return the student's information and risk result
    return {
        "status": "success",
        "student_name": data.student_name,
        "course": data.course,
        "score": data.score,
        "attendance": data.attendance,
        "study_hours": data.study_hours,
        "risk_level": risk_level,
        "message": message,
        "recommendation": recommendation,
        "notes": data.notes
    }