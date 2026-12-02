/* ============================== coding problems (Pyodide) ============================== */
const PROBLEMS=__PROBLEMS__;
const RUNNER_PY=__RUNNER__;
const PYO='https://cdn.jsdelivr.net/pyodide/v0.26.4/full/';
let pyReady=null,pyWorker=null,mainPy=null,pyMode=null,pyId=0;const pyPending={};
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
/* --- tiny Python syntax highlighter (no external library) --- */
const PY_KW=new Set('False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield'.split(' '));
const PY_BI=new Set('abs all any bool complex dict enumerate filter float int isinstance len list map max min print range reversed round set sorted str sum tuple type zip self'.split(' '));
const PY_RE=/(#[^\n]*)|((?:[rRbBfFuU]{1,2})?(?:"""[\s\S]*?(?:"""|$)|'''[\s\S]*?(?:'''|$)|"(?:\\.|[^"\\\n])*"?|'(?:\\.|[^'\\\n])*'?))|((?:\b\d+\.?\d*|\B\.\d+)(?:[eE][+-]?\d+)?j?\b)|([A-Za-z_]\w*)|(@[A-Za-z_][\w.]*)/g;
function hlPy(src){let out='',last=0,m,afterDef=false;PY_RE.lastIndex=0;
  while((m=PY_RE.exec(src))){const t=m[0];let cls='';
    if(m[1])cls='c';else if(m[2])cls='s';else if(m[3])cls='n';else if(m[5])cls='f';
    else if(m[4]){if(PY_KW.has(t))cls='k';else if(afterDef)cls='f';else if(PY_BI.has(t))cls='b';else if(/^\s*\(/.test(src.slice(PY_RE.lastIndex,PY_RE.lastIndex+3)))cls='fc';}
    afterDef=!!m[4]&&(t==='def'||t==='class');
    out+=esc(src.slice(last,m.index))+(cls?'<span class="tk-'+cls+'">'+esc(t)+'</span>':esc(t));last=PY_RE.lastIndex;}
  return out+esc(src.slice(last));}
function workerSource(){return "importScripts('"+PYO+"pyodide.js');\n"+
  "let py;const ready=(async()=>{py=await loadPyodide({indexURL:'"+PYO+"'});await py.loadPackage('numpy');py.runPython("+JSON.stringify(RUNNER_PY)+");})();\n"+
  "ready.then(()=>postMessage({type:'ready'}),e=>postMessage({type:'fatal',error:String(e)}));\n"+
  "onmessage=async e=>{await ready;const d=e.data;let r;try{py.globals.set('__code',d.code);py.globals.set('__tests',JSON.stringify(d.tests));r=py.runPython('_la_run(__code, __tests)');}catch(err){r=JSON.stringify({error:String(err),stdout:'',tests:[]});}postMessage({type:'result',id:d.id,result:r});};";}
function mainThreadPy(){return new Promise((res,rej)=>{const go=async()=>{try{mainPy=await loadPyodide({indexURL:PYO});await mainPy.loadPackage('numpy');mainPy.runPython(RUNNER_PY);res('main');}catch(e){rej(e);}};
  if(window.loadPyodide)return go();const s=document.createElement('script');s.src=PYO+'pyodide.js';s.onload=go;s.onerror=()=>rej(new Error('could not download Python. Are you offline?'));document.head.appendChild(s);});}
function startPy(){if(pyReady)return pyReady;
  pyReady=new Promise((resolve,reject)=>{let settled=false;const ok=m=>{if(!settled){settled=true;pyMode=m;resolve(m);}},bad=e=>{if(!settled){settled=true;reject(e);}};
    const fallback=()=>{if(pyWorker){pyWorker.terminate();pyWorker=null;}mainThreadPy().then(ok,bad);};
    try{const url=URL.createObjectURL(new Blob([workerSource()],{type:'text/javascript'}));pyWorker=new Worker(url);
      pyWorker.onmessage=e=>{const m=e.data;if(m.type==='ready')ok('worker');else if(m.type==='fatal')bad(new Error(m.error));else if(m.type==='result'){const f=pyPending[m.id];if(f){delete pyPending[m.id];f(m.result);}}};
      pyWorker.onerror=e=>{if(!settled){e.preventDefault&&e.preventDefault();fallback();}};}
    catch(err){fallback();}});
  pyReady.catch(()=>{pyReady=null;});return pyReady;}
async function runPy(code,tests){await startPy();
  if(pyMode==='main'){mainPy.globals.set('__code',code);mainPy.globals.set('__tests',JSON.stringify(tests));return JSON.parse(mainPy.runPython('_la_run(__code, __tests)'));}
  return new Promise(res=>{const id=++pyId;const timer=setTimeout(()=>{delete pyPending[id];if(pyWorker)pyWorker.terminate();pyWorker=null;pyReady=null;
      res({error:'Time limit (10 s) exceeded. Is there an infinite loop? Python was restarted; press Submit again.',stdout:'',tests:[]});},10000);
    pyPending[id]=r=>{clearTimeout(timer);res(JSON.parse(r));};pyWorker.postMessage({id,code,tests});});}
let solved=[];try{solved=JSON.parse(store.get('la-solved')||'[]')||[];}catch(e){solved=[];}
function mountCode(box,p,opt){opt=opt||{};
  const key='la-code-'+(opt.keyPrefix||'')+p.id;
  box.innerHTML='<div class="cp-head">'+(opt.tag||'<span class="cp-tag">Python</span>')+'<h4>'+p.title+'</h4><span class="cp-solved"></span></div><div class="cp-prompt">'+p.prompt+'</div>';
  const badge=$('.cp-solved',box);const mark=()=>{badge.textContent=!opt.noSolvedBadge&&solved.includes(p.id)?'✓ Solved':'';};mark();
  const ta=document.createElement('textarea');ta.className='cp-ed';ta.spellcheck=false;ta.setAttribute('autocapitalize','off');ta.setAttribute('autocomplete','off');ta.setAttribute('aria-label','Python code for '+p.title);
  const wrap=document.createElement('div');wrap.className='cp-wrap';const hl=document.createElement('pre');hl.className='cp-hl';hl.setAttribute('aria-hidden','true');
  wrap.append(hl,ta);box.appendChild(wrap);
  const paint=()=>{hl.innerHTML=hlPy(ta.value)+(ta.value.endsWith('\n')||!ta.value?' ':'');hl.scrollTop=ta.scrollTop;hl.scrollLeft=ta.scrollLeft;};
  const setCode=v=>{ta.value=v;store.set(key,v);paint();};
  ta.value=(opt.fresh?null:store.get(key))||p.starter;ta.rows=Math.min(18,Math.max(9,ta.value.split('\n').length+2));paint();
  ta.addEventListener('scroll',()=>{hl.scrollTop=ta.scrollTop;hl.scrollLeft=ta.scrollLeft;});
  let saveT=0;ta.addEventListener('input',()=>{paint();clearTimeout(saveT);saveT=setTimeout(()=>store.set(key,ta.value),300);});
  ta.addEventListener('keydown',e=>{if(ta.readOnly)return;
    if(e.key==='Tab'&&!e.shiftKey){e.preventDefault();const s=ta.selectionStart,en=ta.selectionEnd;ta.setRangeText('    ',s,en,'end');ta.dispatchEvent(new Event('input'));}
    else if(e.key==='Enter'&&(e.ctrlKey||e.metaKey)){e.preventDefault();submit(true);}
    else if(e.key==='Enter'){const s=ta.selectionStart,line=ta.value.slice(0,s).split('\n').pop(),ind=(line.match(/^\s*/)||[''])[0]+(/:\s*$/.test(line)?'    ':'');
      if(ind){e.preventDefault();ta.setRangeText('\n'+ind,s,ta.selectionEnd,'end');ta.dispatchEvent(new Event('input'));}}});
  const ctrl=document.createElement('div');ctrl.className='cp-ctrl';box.appendChild(ctrl);
  const out=document.createElement('div');out.className='cp-out';out.setAttribute('aria-live','polite');
  const bSub=button(ctrl,opt.submitLabel||'Submit (run tests)',()=>submit(true),'primary');
  const bRun=button(ctrl,'Run only',()=>submit(false));
  const bReset=button(ctrl,'Reset code',()=>{if(ta.value!==p.starter&&!confirm('Replace your code with the starter code?'))return;setCode(p.starter);out.innerHTML='';});
  const hint=document.createElement('span');hint.textContent='Ctrl/⌘ + Enter runs the tests';ctrl.appendChild(hint);
  box.appendChild(out);
  const sol=document.createElement('details');sol.className='cp-sol';sol.innerHTML='<summary>Show reference solution</summary><pre>'+hlPy(p.solution)+'</pre>';
  const bCopy=document.createElement('button');bCopy.type='button';bCopy.className='btn';bCopy.textContent='Copy into the editor';
  bCopy.addEventListener('click',()=>setCode(p.solution));sol.appendChild(bCopy);box.appendChild(sol);sol.hidden=!!opt.hideSolution;
  let busy=false;
  async function submit(withTests){
    if(busy)return null;busy=true;bSub.disabled=bRun.disabled=true;
    out.innerHTML=pyMode?'Running…':'Loading Python in your browser… (the first time takes about 10–20 seconds and needs an internet connection)';
    let r;try{r=await runPy(ta.value,withTests?p.tests:[]);}
    catch(e){out.innerHTML='<span class="no">Couldn\'t start Python:</span> '+esc(e.message||e)+'<br><span class="msg">The coding problems download Python (Pyodide) from cdn.jsdelivr.net, so they need internet. Everything else on the page works offline.</span>';
      busy=false;if(!ta.readOnly)bSub.disabled=bRun.disabled=false;return {ran:false,passed:false};}
    busy=false;if(!ta.readOnly)bSub.disabled=bRun.disabled=false;
    let h='',all=false;
    if(r.error)h+='<div><span class="no">Your code raised an error</span><pre>'+esc(r.error)+'</pre></div>';
    if(withTests&&!r.error){const n=r.tests.filter(t=>t.ok).length;all=n===r.tests.length;
      h+='<div class="'+(all?'ok':'no')+'">'+(all?'✓ All '+n+' tests passed!':n+' / '+r.tests.length+' tests passed')+'</div>';
      h+=r.tests.map(t=>'<div class="t">'+(t.ok?'<span class="ok">✓</span> ':'<span class="no">✗</span> ')+esc(t.name)+(t.ok?'':' <span class="msg">: '+esc(t.msg)+'</span>')+'</div>').join('');
      if(all&&!opt.noSolvedBadge&&!solved.includes(p.id)){solved.push(p.id);store.set('la-solved',JSON.stringify(solved));mark();}}
    if(!withTests&&!r.error)h+='<div class="ok">Ran without errors.</div>';
    h+=r.stdout?'<div>Printed output:</div><pre>'+esc(r.stdout)+'</pre>':(!withTests&&!r.error?'<div class="msg">(No printed output. Add print(...) calls to see values.)</div>':'');
    out.innerHTML=h;return {ran:true,passed:all,tests:r.tests,error:r.error};}
  return {grade:()=>submit(true),lock(){ta.readOnly=true;bSub.disabled=bRun.disabled=bReset.disabled=true;bCopy.hidden=true;},reveal(){sol.hidden=false;},code:()=>ta.value};
}
$$('.codeprob').forEach(box=>{const p=PROBLEMS.find(x=>x.id===box.dataset.prob);if(p)mountCode(box,p);});
