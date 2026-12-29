from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from datetime import datetime
from .database import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    subject = Column(String(120), nullable=False)
    goal = Column(Text, nullable=False)
    level = Column(String(40), default="Beginner")
    daily_minutes = Column(Integer, default=60)
    duration_days = Column(Integer, default=30)
    preferred_style = Column(String(80), default="Examples and Practice")
    created_at = Column(DateTime, default=datetime.utcnow)

class TopicScore(Base):
    __tablename__ = "topic_scores"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, nullable=False)
    topic = Column(String(120), nullable=False)
    score = Column(Float, nullable=False)
    source = Column(String(40), default="diagnostic")

class LearningPlan(Base):
    __tablename__ = "learning_plans"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, nullable=False)
    plan_json = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class QuizAttempt(Base):
    __tablename__ = "quiz_attempts"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, nullable=False)
    score = Column(Float, nullable=False)
    total = Column(Integer, nullable=False)
    answers_json = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class TutorMessage(Base):
    __tablename__ = "tutor_messages"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, nullable=False)
    role = Column(String(20), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
