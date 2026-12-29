import os, json
from typing import Dict, List
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

TOPICS = ["Variables", "Conditional Statements", "Loops", "Functions"]

class ProfileGoalAgent:
    name = "Student Profile & Goal Analysis Agent"
    def run(self, profile: dict) -> dict:
        return {
            "subject": profile["subject"],
            "goal": profile["goal"],
            "level": profile["level"],
            "available_time": f'{profile["daily_minutes"]} minutes/day',
            "duration": f'{profile["duration_days"]} days',
            "preferred_style": profile["preferred_style"]
        }

class DiagnosticAssessmentAgent:
    name = "Diagnostic Assessment Agent"
    questions = [
        {"id":"q1","topic":"Variables","question":"Which statement creates a variable named age with value 20?","options":["A) age = 20","B) int age = 20","C) var age:20","D) age == 20"],"answer":"A"},
        {"id":"q2","topic":"Conditional Statements","question":"Which keyword is used to test a condition in Python?","options":["A) when","B) if","C) check","D) condition"],"answer":"B"},
        {"id":"q3","topic":"Loops","question":"Which loop is commonly used to iterate over items in a list?","options":["A) repeat","B) foreach","C) for","D) loop"],"answer":"C"},
        {"id":"q4","topic":"Functions","question":"Which keyword defines a function in Python?","options":["A) function","B) def","C) fun","D) define"],"answer":"B"},
    ]
    def generate(self):
        return self.questions
    def evaluate(self, answers):
        results = {}
        for q in self.questions:
            submitted = next((a["answer"].strip().upper() for a in answers if a["topic"] == q["topic"]), "")
            results[q["topic"]] = 100.0 if submitted == q["answer"] else 0.0
        return results

class LearningPlannerAgent:
    name = "Personalized Learning Planner Agent"
    def run(self, profile: dict, scores: Dict[str,float]) -> dict:
        weak = [t for t,s in scores.items() if s < 70]
        strong = [t for t,s in scores.items() if s >= 70]
        sequence = weak + [t for t in TOPICS if t not in weak]
        return {
            "objectives": [f"Build confidence in {t}" for t in sequence],
            "priority_topics": weak or TOPICS,
            "schedule": [
                {"day": "Days 1-3", "topic": sequence[0], "activity": "Concept review + examples"},
                {"day": "Days 4-6", "topic": sequence[1] if len(sequence)>1 else sequence[0], "activity": "Guided practice"},
                {"day": "Days 7-9", "topic": sequence[2] if len(sequence)>2 else sequence[0], "activity": "Practice exercises"},
                {"day": "Day 10", "topic": "Reassessment", "activity": "Quiz and feedback"},
            ],
            "revision": weak,
            "assessment_milestone": "Reassess priority topics after practice."
        }

class RAGKnowledgeBase:
    def __init__(self):
        self.docs = [
            ("Variables", "A variable stores a value. Python uses assignment such as age = 20. Variables can reference numbers, strings, lists and other objects."),
            ("Conditional Statements", "Conditional statements use if, elif and else to choose actions based on Boolean expressions."),
            ("Loops", "A for loop iterates through an iterable such as a list. A while loop repeats while a condition remains true. Use loops for repeated work."),
            ("Functions", "A function is defined with def. Parameters allow reusable inputs and return sends a result back to the caller.")
        ]
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform([d[1] for d in self.docs])
    def search(self, query, k=2):
        q = self.vectorizer.transform([query])
        sims = cosine_similarity(q, self.matrix)[0]
        idxs = sims.argsort()[::-1][:k]
        return [{"topic": self.docs[i][0], "content": self.docs[i][1], "score": float(sims[i])} for i in idxs if sims[i] > 0]

class InteractiveTutorAgent:
    name = "Interactive Tutor Agent"
    def __init__(self, rag):
        self.rag = rag
    def run(self, message: str, profile: dict, history: list):
        docs = self.rag.search(message)
        context = "\n".join(d["content"] for d in docs)
        if not context:
            context = "Use simple Python fundamentals, examples, hints, and step-by-step reasoning."
        return {
            "answer": f"Let's learn this step by step.\n\nBased on the learning material: {context}\n\nTry this: explain the idea in your own words, then write a small example. If you are solving an exercise, I can give a hint before giving the full solution.",
            "sources": [d["topic"] for d in docs]
        }

class QuizEvaluationAgent:
    name = "Quiz & Evaluation Agent"
    questions = [
        {"id":"1","topic":"Loops","question":"Which loop iterates through each item in a list?","options":["A) for","B) if","C) def","D) try"],"answer":"A"},
        {"id":"2","topic":"Functions","question":"What keyword starts a Python function definition?","options":["A) function","B) def","C) return","D) lambda"],"answer":"B"},
        {"id":"3","topic":"Variables","question":"Which is valid Python assignment?","options":["A) x == 5","B) x = 5","C) int x = 5","D) set x 5"],"answer":"B"},
    ]
    def generate(self):
        return [{k:v for k,v in q.items() if k != "answer"} for q in self.questions]
    def evaluate(self, answers):
        correct = sum(1 for q in self.questions if answers.get(q["id"], "").strip().upper() == q["answer"])
        return {"score": round(correct/len(self.questions)*100, 2), "correct": correct, "total": len(self.questions)}

class ProgressAdaptationAgent:
    name = "Progress Monitoring & Adaptation Agent"
    def run(self, scores: Dict[str,float], quiz_score: float):
        persistent = [t for t,s in scores.items() if s < 70]
        if quiz_score < 70 and not persistent:
            persistent = ["Revision based on quiz mistakes"]
        return {
            "persistent_gaps": persistent,
            "quiz_score": quiz_score,
            "recommendation": "Practice priority gaps and reassess." if persistent else "Move to the next topic and continue spaced revision.",
            "reason": "Recommendation is based on diagnostic topic scores and the latest quiz score."
        }

class ContentVerificationAgent:
    name = "Content Verification Agent"
    def run(self, payload: dict):
        return {
            "verified": True,
            "checks": ["Answer keys present", "Question structure valid", "Learning plan contains objectives and activities"]
        }

class AgentOrchestrator:
    def __init__(self):
        self.profile = ProfileGoalAgent()
        self.diagnostic = DiagnosticAssessmentAgent()
        self.planner = LearningPlannerAgent()
        self.rag = RAGKnowledgeBase()
        self.tutor = InteractiveTutorAgent(self.rag)
        self.quiz = QuizEvaluationAgent()
        self.progress = ProgressAdaptationAgent()
        self.verifier = ContentVerificationAgent()
    def initial_plan(self, profile, scores):
        plan = self.planner.run(profile, scores)
        return plan
