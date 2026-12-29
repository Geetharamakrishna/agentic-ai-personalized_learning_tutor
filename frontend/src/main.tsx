import React,{useEffect,useState} from 'react'
import {createRoot} from 'react-dom/client'
import './style.css'

const API=import.meta.env.VITE_API_URL||'http://127.0.0.1:8000'

async function api(path:string,opts:any={}){const r=await fetch(API+path,{headers:{'Content-Type':'application/json',...(opts.headers||{})},...opts}); if(!r.ok) throw new Error(await r.text()); return r.json()}

function App(){
 const [student,setStudent]=useState<any>(null)
 const [form,setForm]=useState({name:'Geetha',subject:'Python Programming',goal:'Learn Python fundamentals',level:'Beginner',daily_minutes:60,duration_days:30,preferred_style:'Examples and Practice'})
 const [scores,setScores]=useState<any>({})
 const [plan,setPlan]=useState<any>(null)
 const [questions,setQuestions]=useState<any[]>([])
 const [answers,setAnswers]=useState<any>({})
 const [quiz,setQuiz]=useState<any>(null)
 const [message,setMessage]=useState('')
 const [chat,setChat]=useState<any[]>([])
 const [tab,setTab]=useState('Dashboard')
 const [loading,setLoading]=useState(false)

 const create=async()=>{setLoading(true);try{const r=await api('/api/students',{method:'POST',body:JSON.stringify(form)});setStudent(r);setTab('Assessment')}finally{setLoading(false)}}
 const assessment=async()=>{const qs=await api('/api/diagnostic/questions');setQuestions(qs);setTab('Assessment')}
 const runDiagnostic=async()=>{const r=await api('/api/diagnostic',{method:'POST',body:JSON.stringify({student_id:student.id,answers:questions.map(q=>({topic:q.topic,answer:answers[q.id]||''}))})});setScores(r.scores);setPlan(r.plan);setTab('Plan')}
 const send=async()=>{if(!message.trim())return; const q=message;setMessage('');setChat(x=>[...x,{role:'user',content:q}]);const r=await api('/api/tutor',{method:'POST',body:JSON.stringify({student_id:student.id,message:q})});setChat(x=>[...x,{role:'assistant',content:r.answer,sources:r.sources}])}
 const loadQuiz=async()=>{setQuestions([]);const q=await api('/api/quiz');setQuiz(q);setAnswers({});setTab('Quiz')}
 const submitQuiz=async()=>{const r=await api('/api/quiz/submit',{method:'POST',body:JSON.stringify({student_id:student.id,answers})});alert(`Quiz score: ${r.result.score}%\\n${r.adaptation.recommendation}`)}
 const download=()=>window.open(`${API}/api/report/${student.id}`,'_blank')

 return <div className="app">
  <header><div><h1>LearnAI</h1><p>Agentic Personalized Learning & Tutoring</p></div>{student&&<span className="badge">{student.profile.level} • {student.profile.subject}</span>}</header>
  <nav>{['Dashboard','Assessment','Plan','Tutor','Quiz','Progress'].map(x=><button className={tab===x?'active':''} onClick={()=>{setTab(x);if(x==='Assessment')assessment();if(x==='Quiz')loadQuiz()}}>{x}</button>)}</nav>
  <main>
   {!student && <section className="card hero"><h2>Start your personalized learning journey</h2><p>Create a student profile to begin the six-agent learning workflow.</p><div className="grid">{Object.entries(form).map(([k,v])=><label>{k.replace('_',' ')}<input value={String(v)} onChange={e=>setForm({...form,[k]:e.target.value})}/></label>)}</div><button className="primary" onClick={create}>{loading?'Creating...':'Create Profile'}</button></section>}
   {student && tab==='Dashboard' && <><section className="hero card"><h2>Welcome, {form.name} 👋</h2><p>Your AI learning system analyzes your knowledge, plans your learning, tutors you, evaluates practice, and adapts the next activities.</p></section><div className="cards"><div className="card"><b>6+</b><span>Specialized Agents</span></div><div className="card"><b>RAG</b><span>Learning Resources</span></div><div className="card"><b>Adaptive</b><span>Learning Plan</span></div><div className="card"><b>PDF</b><span>Progress Report</span></div></div></>}
   {student && tab==='Assessment' && <section className="card"><h2>Diagnostic Assessment</h2>{questions.map(q=><div className="question"><b>{q.topic}</b><p>{q.question}</p>{q.options.map(o=><label className="option"><input type="radio" name={q.id} value={o[0]} onChange={e=>setAnswers({...answers,[q.id]:e.target.value})}/>{o}</label>)}</div>)}<button className="primary" onClick={runDiagnostic}>Evaluate Assessment</button></section>}
   {student && tab==='Plan' && <section className="card"><h2>Personalized Learning Plan</h2><div className="scores">{Object.entries(scores).map(([k,v])=><div><b>{k}</b><span>{String(v)}%</span></div>)}</div>{plan?<><h3>Priority Topics</h3><p>{plan.priority_topics.join(', ')}</p><h3>Schedule</h3>{plan.schedule.map((x:any)=><div className="timeline"><b>{x.day}</b><span>{x.topic} — {x.activity}</span></div>)}</>:<p>Run the diagnostic assessment first.</p>}</section>}
   {student && tab==='Tutor' && <section className="card"><h2>AI Tutor</h2><div className="chat">{chat.map(x=><div className={x.role}><b>{x.role==='user'?'You':'Tutor'}</b><p>{x.content}</p>{x.sources?.length>0&&<small>Sources: {x.sources.join(', ')}</small>}</div>)}</div><div className="composer"><input value={message} onChange={e=>setMessage(e.target.value)} placeholder="Ask a Python question..."/><button className="primary" onClick={send}>Send</button></div></section>}
   {student && tab==='Quiz' && <section className="card"><h2>Quiz Center</h2>{quiz?.map((q:any)=><div className="question"><b>{q.topic}</b><p>{q.question}</p>{q.options.map((o:string)=><label className="option"><input type="radio" name={'quiz'+q.id} value={o[0]} onChange={e=>setAnswers({...answers,[q.id]:e.target.value})}/>{o}</label>)}</div>)}<button className="primary" onClick={submitQuiz}>Submit Quiz</button></section>}
   {student && tab==='Progress' && <section className="card"><h2>Progress & Report</h2><p>Topic performance and adaptive recommendations are stored across sessions.</p><div className="scores">{Object.entries(scores).map(([k,v])=><div><b>{k}</b><span>{String(v)}%</span></div>)}</div><button className="primary" onClick={download}>Download PDF Report</button></section>}
  </main>
 </div>
}
createRoot(document.getElementById('root')!).render(<App/>)
