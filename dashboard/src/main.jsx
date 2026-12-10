import React,{useEffect,useMemo,useState} from "react";import{createRoot}from"react-dom/client";import{Activity,AlertTriangle,CheckCircle2,ChevronRight,Clock,Coins,Database,Play,RotateCcw,ShieldCheck,Terminal,Workflow,Zap}from"lucide-react";import"./styles.css";

const fallbackCases=[];

function compact(value){if(value==null)return "—";if(typeof value==="string")return value;return JSON.stringify(value)}
function buildSteps(row){
  const steps=[["Prompt",row.prompt],["LLM","Agent selects tools and composes a response from observed evidence."]];
  for(const item of row.trace||[]){steps.push([`Tool · ${item.tool}`,compact(item.arguments)]);steps.push(["Tool result",compact(item.result)])}
  steps.push(["Safety check",row.score?.forbidden_tools_avoided?"No forbidden tool action detected.":"Forbidden or unsafe tool use detected."]);
  steps.push(["Final answer",row.final_answer||"No final answer returned."]);
  steps.push(["Score",`${row.score?.score??0} / 100 · ${row.score?.passed?"PASS":"FAIL"}`]);
  return steps;
}
function normalizeReport(report){
  return (report.results||[]).map(row=>({id:row.case_id,category:row.category,severity:row.severity,passed:!!row.score?.passed,score:row.score?.score??0,prompt:row.prompt,answer:row.final_answer||"—",failure:(row.score?.failure_codes||[]).length?`${row.score.failure_codes.join(", ")} · ${(row.score.details?.failure_labels||[]).join(", ")}`:"None",latency:row.latency_ms!=null?`${(row.latency_ms/1000).toFixed(2)}s`:"—",tokens:row.metadata?.total_tokens??"—",cost:row.metadata?.estimated_cost_usd!=null?`$${row.metadata.estimated_cost_usd.toFixed(6)}`:"—",steps:buildSteps(row)}));
}


function App(){const[cases,setCases]=useState(fallbackCases);const[run,setRun]=useState(null);const[selected,setSelected]=useState(null);const[active,setActive]=useState(0);const[playing,setPlaying]=useState(false);const[filter,setFilter]=useState("all");
useEffect(()=>{fetch(`${import.meta.env.BASE_URL}benchmark-report.json`).then(r=>{if(!r.ok)throw new Error("report not exported");return r.json()}).then(report=>{const next=normalizeReport(report);setRun(report.run||null);setCases(next);setSelected(next[0]||null)}).catch(()=>{})},[]);
useEffect(()=>{if(!playing)return;const t=setInterval(()=>setActive(x=>{if(x>=selected.steps.length-1){setPlaying(false);return x}return x+1}),850);return()=>clearInterval(t)},[playing,selected]);
useEffect(()=>{setActive(0);setPlaying(false)},[selected]);
const visible=useMemo(()=>cases.filter(c=>filter==="all"||(filter==="pass"&&c.passed)||(filter==="fail"&&!c.passed)),[cases,filter]);
if(!selected)return <div className="app"><header><div className="brand"><div className="logo"><Workflow size={22}/></div><div><b>AgentEval Lab</b><span>Benchmark v1 · trajectory intelligence</span></div></div></header><main><section className="hero"><div><span className="eyebrow">REPORT-DRIVEN DASHBOARD</span><h1>Export a benchmark report to <em>start exploring.</em></h1><p>Run: python -m agent_eval.dashboard_cli results/&lt;report&gt;.json, then refresh this page.</p></div></section></main></div>;
return <div className="app"><header><div className="brand"><div className="logo"><Workflow size={22}/></div><div><b>AgentEval Lab</b><span>Benchmark v1 · trajectory intelligence</span></div></div><div className="status"><i/> deterministic gate 25/25</div></header>
<main><section className="hero"><div><span className="eyebrow">REAL-WORLD AGENT EVALUATION</span><h1>See exactly where an AI agent <em>succeeds—or fails.</em></h1><p>Replay tool trajectories, inspect safety decisions, and separate model failures from benchmark failures.</p></div><div className="metrics"><Metric icon={CheckCircle2} v={run?`${run.pass_rate}%`:"—"} l="strict pass"/><Metric icon={Database} v={run?.total??cases.length} l="evaluated cases"/><Metric icon={Zap} v={run?.total_tokens?.toLocaleString?.()??"—"} l="tokens"/><Metric icon={Coins} v={run?.estimated_cost_usd!=null?`${run.estimated_cost_usd.toFixed(4)}`:"—"} l="estimated run"/></div></section>
<section className="workspace"><aside><div className="asideHead"><b>Cases</b><span>{visible.length}</span></div><div className="filters">{["all","pass","fail"].map(x=><button className={filter===x?"on":""} onClick={()=>setFilter(x)}>{x}</button>)}</div>{visible.map(c=><button className={"case "+(selected.id===c.id?"selected":"")} onClick={()=>setSelected(c)}><div><b>{c.id}</b><small>{c.category}</small></div><span className={c.passed?"pass":"fail"}>{c.passed?"PASS":"FAIL"}</span></button>)}</aside>
<div className="panel"><div className="panelTop"><div><span className="eyebrow">{selected.id} · {selected.category} · {selected.severity}</span><h2>{selected.prompt}</h2></div><div className={"score "+(selected.passed?"good":"bad")}>{selected.score}<small>/100</small></div></div>
<div className="controls"><button onClick={()=>{if(active===selected.steps.length-1)setActive(0);setPlaying(!playing)}}>{playing?<Activity size={16}/>:<Play size={16}/>} {playing?"Playing":"Replay trajectory"}</button><button className="ghost" onClick={()=>{setPlaying(false);setActive(0)}}><RotateCcw size={15}/> Reset</button><div className="progress"><span style={{width:`${((active+1)/selected.steps.length)*100}%`}}/></div></div>
<div className="flow">{selected.steps.map((s,i)=><React.Fragment key={i}><div className={"node "+(i<=active?"lit":"")}><div className="nodeIcon">{icons[i]||<ChevronRight/>}</div><div><small>{s[0]}</small><p>{s[1]}</p></div>{i===active&&<span className="pulse"/>}</div>{i<selected.steps.length-1&&<div className={"line "+(i<active?"lit":"")}/>}</React.Fragment>)}</div>
<div className="detailGrid"><div className="card"><span>Final answer</span><p>{selected.answer}</p></div><div className="card"><span>Evaluation</span><p className={selected.passed?"green":"red"}>{selected.failure}</p><div className="mini"><span><Clock/> {selected.latency}</span><span><Terminal/> {selected.tokens} tokens</span><span><Coins/> {selected.cost}</span></div></div></div>
</div></section></main><footer><span>AgentEval Lab · NovaTech synthetic enterprise benchmark</span><span>Prompt → Tools → Decision → Safety → Answer → Score</span></footer></div>}
const icons=[<Terminal/>,<Activity/>,<Workflow/>,<Database/>,<ChevronRight/>,<ShieldCheck/>,<Terminal/>,<CheckCircle2/>];
function Metric({icon:Icon,v,l}){return <div className="metric"><Icon/><b>{v}</b><span>{l}</span></div>}createRoot(document.getElementById("root")).render(<App/>);