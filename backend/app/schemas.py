from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class StudentCreate(BaseModel):
    name: str
    subject: str = "Python Programming"
    goal: str = "Learn Python fundamentals"
    level: str = "Beginner"
    daily_minutes: int = Field(60, ge=15, le=600)
    duration_days: int = Field(30, ge=1, le=365)
    preferred_style: str = "Examples and Practice"

class AnswerInput(BaseModel):
    topic: str
    answer: str

class DiagnosticSubmit(BaseModel):
    student_id: int
    answers: List[AnswerInput]

class TutorRequest(BaseModel):
    student_id: int
    message: str

class QuizSubmit(BaseModel):
    student_id: int
    answers: Dict[str, str]

class QuizQuestion(BaseModel):
    id: str
    question: str
    options: List[str]
    topic: str
