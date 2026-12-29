import json
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

from .database import SessionLocal, init_db
from .models import Student, TopicScore, LearningPlan, QuizAttempt, TutorMessage
from .schemas import StudentCreate, DiagnosticSubmit, TutorRequest, QuizSubmit
from .agents import AgentOrchestrator, TOPICS

init_db()
app = FastAPI(title="Agentic AI Personalized Learning & Tutoring System", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
orch = AgentOrchestrator()

def db():
    s = SessionLocal()
    try: yield s
    finally: s.close()

@app.get("/")
def root():
    return {"message":"Agentic AI Learning Tutor API","docs":"/docs"}

@app.get("/api/health")
def health():
    return {"status":"healthy"}

@app.post("/api/students")
def create_student(data: StudentCreate, session: Session = Depends(db)):
    student = Student(**data.model_dump())
    session.add(student); session.commit(); session.refresh(student)
    return {"id":student.id, "profile":orch.profile.run(data.model_dump())}

@app.get("/api/students/{student_id}")
def get_student(student_id:int, session:Session=Depends(db)):
    s=session.get(Student,student_id)
    if not s: raise HTTPException(404,"Student not found")
    scores=session.query(TopicScore).filter_by(student_id=student_id).all()
    return {"student":s.__dict__, "scores":{x.topic:x.score for x in scores}}

@app.get("/api/diagnostic/questions")
def diagnostic_questions():
    return orch.diagnostic.generate()

@app.post("/api/diagnostic")
def submit_diagnostic(data:DiagnosticSubmit, session:Session=Depends(db)):
    student=session.get(Student,data.student_id)
    if not student: raise HTTPException(404,"Student not found")
    scores=orch.diagnostic.evaluate([a.model_dump() for a in data.answers])
    session.query(TopicScore).filter_by(student_id=data.student_id, source="diagnostic").delete()
    for topic,score in scores.items():
        session.add(TopicScore(student_id=data.student_id,topic=topic,score=score,source="diagnostic"))
    plan=orch.initial_plan(student.__dict__,scores)
    session.add(LearningPlan(student_id=data.student_id,plan_json=json.dumps(plan)))
    session.commit()
    return {"scores":scores,"gaps":[t for t,s in scores.items() if s<70],"plan":plan}

@app.get("/api/plan/{student_id}")
def get_plan(student_id:int, session:Session=Depends(db)):
    p=session.query(LearningPlan).filter_by(student_id=student_id).order_by(LearningPlan.id.desc()).first()
    return json.loads(p.plan_json) if p else {"message":"Run diagnostic first."}

@app.post("/api/tutor")
def tutor(data:TutorRequest, session:Session=Depends(db)):
    student=session.get(Student,data.student_id)
    if not student: raise HTTPException(404,"Student not found")
    history=session.query(TutorMessage).filter_by(student_id=data.student_id).order_by(TutorMessage.id.desc()).limit(10).all()
    result=orch.tutor.run(data.message,student.__dict__,[h.__dict__ for h in history])
    session.add(TutorMessage(student_id=data.student_id,role="user",content=data.message))
    session.add(TutorMessage(student_id=data.student_id,role="assistant",content=result["answer"]))
    session.commit()
    return result

@app.get("/api/quiz")
def quiz():
    return orch.quiz.generate()

@app.post("/api/quiz/submit")
def submit_quiz(data:QuizSubmit, session:Session=Depends(db)):
    result=orch.quiz.evaluate(data.answers)
    session.add(QuizAttempt(student_id=data.student_id,score=result["score"],total=result["total"],answers_json=json.dumps(data.answers)))
    scores={x.topic:x.score for x in session.query(TopicScore).filter_by(student_id=data.student_id,source="diagnostic").all()}
    adaptation=orch.progress.run(scores,result["score"])
    session.commit()
    return {"result":result,"adaptation":adaptation}

@app.get("/api/progress/{student_id}")
def progress(student_id:int, session:Session=Depends(db)):
    scores={x.topic:x.score for x in session.query(TopicScore).filter_by(student_id=student_id).all()}
    attempts=session.query(QuizAttempt).filter_by(student_id=student_id).order_by(QuizAttempt.id.desc()).all()
    return {"topic_scores":scores,"quiz_attempts":[{"score":a.score,"total":a.total,"created_at":a.created_at.isoformat()} for a in attempts]}

@app.get("/api/report/{student_id}")
def report(student_id:int, session:Session=Depends(db)):
    s=session.get(Student,student_id)
    if not s: raise HTTPException(404,"Student not found")
    scores={x.topic:x.score for x in session.query(TopicScore).filter_by(student_id=student_id,source="diagnostic").all()}
    attempts=session.query(QuizAttempt).filter_by(student_id=student_id).order_by(QuizAttempt.id.desc()).all()
    plan=session.query(LearningPlan).filter_by(student_id=student_id).order_by(LearningPlan.id.desc()).first()
    buf=BytesIO()
    c=canvas.Canvas(buf,pagesize=A4)
    y=800
    c.setFont("Helvetica-Bold",16); c.drawString(50,y,"Agentic AI Learning Progress Report"); y-=35
    c.setFont("Helvetica",10)
    for line in [f"Student: {s.name}",f"Subject: {s.subject}",f"Goal: {s.goal}",f"Level: {s.level}", "", "Diagnostic Topic Scores:"]:
        c.drawString(50,y,line); y-=18
    for topic,score in scores.items():
        c.drawString(70,y,f"{topic}: {score:.0f}%"); y-=16
    y-=8; c.drawString(50,y,"Learning Gaps:"); y-=18
    gaps=[t for t,v in scores.items() if v<70]
    c.drawString(70,y,", ".join(gaps) if gaps else "No major gaps identified"); y-=30
    c.drawString(50,y,"Quiz Attempts:"); y-=18
    for a in attempts[:5]:
        c.drawString(70,y,f"{a.score:.0f}%"); y-=16
    y-=10; c.drawString(50,y,"Recommended next step:"); y-=18
    c.drawString(70,y,"Practice identified gaps, complete exercises, and reassess."); y-=25
    c.showPage(); c.save(); buf.seek(0)
    return StreamingResponse(buf,media_type="application/pdf",headers={"Content-Disposition":f'attachment; filename="learning_report_{student_id}.pdf"'})
