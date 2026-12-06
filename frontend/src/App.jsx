import {useState} from "react";
const API="http://localhost:8000/api/v1";
export default function App(){
 const [question,setQuestion]=useState("");const [result,setResult]=useState(null);
 const [busy,setBusy]=useState(false);const [notice,setNotice]=useState("");const [file,setFile]=useState(null);
 async function ask(e){e.preventDefault();setBusy(true);setNotice("");setResult(null);
  try{const r=await fetch(API+"/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question})});
   const d=await r.json();if(!r.ok)throw Error(d.detail||"Request failed");setResult(d);
  }catch(err){setNotice(err.message)}finally{setBusy(false)}}
 async function upload(e){e.preventDefault();if(!file)return;setBusy(true);setNotice("");
  try{const b=new FormData();b.append("file",file);const r=await fetch(API+"/documents",{method:"POST",body:b});
   const d=await r.json();if(!r.ok)throw Error(d.detail||"Upload failed");setNotice(`Indexed ${d.filename}: ${d.chunks} chunks (${d.status})`);
  }catch(err){setNotice(err.message)}finally{setBusy(false)}}
 return <main className="shell"><header><div className="logo">IF</div><div><small>INSIGHTFLOW AI</small><h1>Your data. One conversation.</h1><p>Explore databases and documents with an AI analyst.</p></div></header>
 <section className="panel"><h2>Ask a question</h2><form onSubmit={ask}><textarea value={question} onChange={e=>setQuestion(e.target.value)} placeholder="What are our top products by revenue?" minLength={3} required/><button disabled={busy||!question.trim()}>{busy?"Working…":"Analyze →"}</button></form><small>Ask about structured data, documents, or both.</small></section>
 <section className="panel"><h2>Knowledge sources</h2><form className="upload" onSubmit={upload}><input type="file" accept=".pdf,.txt,.md" onChange={e=>setFile(e.target.files?.[0]||null)}/><button className="secondary" disabled={busy||!file}>Upload document</button></form></section>
 {notice&&<p className="notice">{notice}</p>}
 {result&&<section className="panel"><span className="route">{result.route} route</span><h2>Answer</h2><p className="answer">{result.answer}</p>
 {result.sql&&<><h3>Generated SQL</h3><pre>{result.sql}</pre></>}
 {result.rows?.length>0&&<><h3>Results</h3><div className="scroll"><table><thead><tr>{Object.keys(result.rows[0]).map(k=><th key={k}>{k}</th>)}</tr></thead><tbody>{result.rows.map((row,i)=><tr key={i}>{Object.values(row).map((v,j)=><td key={j}>{String(v)}</td>)}</tr>)}</tbody></table></div></>}
 {result.evidence?.length>0&&<><h3>Document evidence</h3>{result.evidence.map((x,i)=><blockquote key={i}><b>{x.source}</b><p>{x.content}</p></blockquote>)}</>}</section>}
 <footer>Groq · SQLAlchemy · Retrieval augmented generation</footer></main>
}
