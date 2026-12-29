# 5-Minute Technical Demo

1. Open the React dashboard.
2. Create a Beginner Python student profile.
3. Open Diagnostic Assessment.
4. Answer Variables and Conditional Statements correctly; answer Loops and Functions incorrectly.
5. Submit. Explain that the Diagnostic Agent calculates topic scores and the Planner Agent prioritizes weak topics.
6. Open Plan. Show Loops and Functions as priority topics.
7. Open Tutor and ask: "Explain Python loops with an example." Show the retrieved source topics.
8. Open Quiz. Answer the three questions and submit.
9. Open Progress and download the PDF report.
10. Explain the six-agent architecture and the optional verification agent.

## Questions the HR/technical reviewer may ask

**Why multi-agent?**  
Each agent has a focused responsibility, making the workflow easier to test, explain and adapt.

**How are learning gaps identified?**  
The diagnostic agent stores topic-level scores; this MVP uses a 70% threshold and bases recommendations on those observed scores.

**How is RAG used?**  
The tutor retrieves relevant approved learning material before composing an explanation and returns the source topics.

**How is grading reliable?**  
Objective quiz questions use predefined answer keys. Programming exercises should use isolated test cases in a production sandbox.

**How does adaptation work?**  
The progress agent compares diagnostic topic scores and the latest quiz score, then recommends revision or moving forward.

**How is memory maintained?**  
Student profiles, topic scores, plans, quiz attempts and tutor messages are persisted in the database.

**Why SQLite instead of PostgreSQL for the demo?**  
SQLite makes local setup simple. The code accepts a PostgreSQL `DATABASE_URL`, so the persistence layer can be moved to PostgreSQL for deployment.

**Is an LLM mandatory?**  
The architecture supports an OpenAI-compatible model, while deterministic fallback responses keep the demonstration functional without an API key.
