from app.agents import DiagnosticAssessmentAgent, LearningPlannerAgent, QuizEvaluationAgent

def test_diagnostic():
    a=DiagnosticAssessmentAgent()
    scores=a.evaluate([
        {"topic":"Variables","answer":"A"},
        {"topic":"Conditional Statements","answer":"B"},
        {"topic":"Loops","answer":"C"},
        {"topic":"Functions","answer":"B"},
    ])
    assert all(v == 100 for v in scores.values())

def test_plan():
    p=LearningPlannerAgent().run({"daily_minutes":60}, {"Variables":80,"Loops":30,"Functions":20,"Conditional Statements":60})
    assert "Loops" in p["priority_topics"]
    assert "Functions" in p["priority_topics"]

def test_quiz():
    q=QuizEvaluationAgent()
    result=q.evaluate({"1":"A","2":"B","3":"B"})
    assert result["score"] == 100
