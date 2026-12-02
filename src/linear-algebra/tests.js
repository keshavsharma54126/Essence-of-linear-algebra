/* ============================== final tests ============================== */
const TESTS=__TESTS__;
const chName=id=>{const h=$('#'+id+' h2');return h?h.textContent.trim():id;};
const chShort=id=>'Ch '+id.slice(2);
const chLinks=chs=>chs.map(c=>'<a href="#'+c+'" class="tq-ch" title="'+esc(chName(c))+'">'+chShort(c)+': '+esc(chName(c))+'</a>').join(' <span class="muted">+</span> ');
const kindBadge=k=>k==='multi'?'<span class="kbadge multi">Multi-concept</span>':'<span class="kbadge single">Single concept</span>';
let tstore={};try{tstore=JSON.parse(store.get('la-tests')||'{}')||{};}catch(e){tstore={};}
const hub=$('#testHub'),trun=$('#testRun');let tTimer=0;
const LIMIT=75*60,NMCQ=25,NCODE=3,TOTAL=NMCQ+NCODE;
const mmss=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
function renderHub(){
  hub.innerHTML=TESTS.map((t,i)=>{const s=tstore['t'+(i+1)];const valid=s&&s.of===TOTAL;
    return '<div class="tcard"><div class="tc-n">Test '+(i+1)+'</div><div class="tc-m">20 single-concept + 5 multi-concept MCQs · 3 coding problems · 75 min</div>'+
      '<div class="tc-s">'+(valid?'Best: <b>'+s.best+' / '+TOTAL+'</b> · last: '+s.last+' / '+TOTAL:'<span class="muted">Not attempted yet</span>')+'</div>'+
      '<button type="button" class="btn primary" data-start="'+i+'">'+(valid?'Retake':'Start test')+'</button></div>';}).join('');
  $$('[data-start]',hub).forEach(b=>b.addEventListener('click',()=>intro(+b.dataset.start)));}
function show(el){hub.hidden=el!==hub;trun.hidden=el!==trun;}
function toTop(){window.scrollTo({top:$('#tests').getBoundingClientRect().top+scrollY-60,behavior:'instant'});}
function intro(i){clearInterval(tTimer);const t=TESTS[i];show(trun);
  trun.innerHTML='<div class="box"><h3 style="margin-top:0">'+t.title+'</h3>'+
    '<p><b>Part A</b>: 20 single-concept multiple-choice questions, one per idea, covering all 16 chapters.<br><b>Part B</b>: 5 multi-concept multiple-choice questions that need two or three chapters together.<br><b>Part C</b>: 3 Python problems (1 single-concept, 2 multi-concept). While you work you can run your code against the test cases as often as you like; when you submit the test, each one is graded pass or fail.</p>'+
    '<p class="muted">Score: 1 point per MCQ, 1 point per coding problem that passes all its tests, '+TOTAL+' in total. Every question has exactly one correct answer, and none are repeats of chapter questions. Part C needs internet (Python downloads into your browser).</p>'+
    '<label class="ui" style="display:flex;gap:8px;align-items:center;margin:10px 0"><input type="checkbox" id="tUseTimer" checked> Use a 75-minute timer (the test submits itself when time runs out)</label>'+
    '<div class="qrow"><button type="button" class="btn primary" id="tBegin">Begin test</button><button type="button" class="btn" id="tBack">Back to all tests</button></div></div>';
  $('#tBegin').addEventListener('click',()=>begin(i,$('#tUseTimer').checked));$('#tBack').addEventListener('click',()=>{show(hub);renderHub();toTop();});toTop();}
function begin(i,useTimer){
  const t=TESTS[i],ans=new Array(t.questions.length).fill(null);let left=LIMIT,done=false;const t0=Date.now();
  const orders=t.questions.map(q=>{const o=q.opts.map((_,k)=>k);for(let a=o.length-1;a>0;a--){const b=Math.floor(Math.random()*(a+1));[o[a],o[b]]=[o[b],o[a]];}return o;});
  trun.innerHTML='<div class="tbar"><b>'+t.title+'</b><span id="tCount">0 / 25 answered</span><span class="ttimer" id="tClock">'+(useTimer?mmss(left):'no timer')+'</span>'+
    '<button type="button" class="btn primary" id="tSubmitTop">Submit</button><button type="button" class="btn" id="tQuit">Quit</button></div><div id="tResult"></div>'+
    '<h3 class="tpart">Part A: single-concept questions</h3><div id="tQsA"></div><h3 class="tpart">Part B: multi-concept questions</h3><div id="tQsB"></div>'+
    '<h3 class="tpart">Part C: coding</h3><div id="tCode"></div>'+
    '<div class="qrow" style="margin:18px 0"><button type="button" class="btn primary" id="tSubmit">Submit test</button></div>';
  const qboxes=[];
  t.questions.forEach((q,qi)=>{const d=document.createElement('div');d.className='tq';
    d.innerHTML='<div class="tq-h"><span class="tq-n">Q'+(qi+1)+'</span>'+kindBadge(q.kind)+'<span class="tq-chs">'+chLinks(q.chs)+'</span></div><div class="tq-s">'+q.stem+'</div>';
    const box=document.createElement('div');box.className='choices';
    orders[qi].forEach(k=>{const lab=document.createElement('label');lab.className='choice';const r=document.createElement('input');r.type='radio';r.name='t'+i+'q'+qi;r.value=k;
      r.addEventListener('change',()=>{ans[qi]=k;$('#tCount').textContent=ans.filter(x=>x!==null).length+' / 25 answered';});
      const sp=document.createElement('span');sp.innerHTML=q.opts[k];lab.append(r,sp);box.appendChild(lab);});
    d.appendChild(box);(q.kind==='multi'?$('#tQsB'):$('#tQsA')).appendChild(d);qboxes.push(d);});
  const handles=t.code.map((p,ci)=>{const box=document.createElement('div');box.className='codeprob';$('#tCode').appendChild(box);
    return mountCode(box,p,{tag:'<span class="cp-tag">Coding '+(ci+1)+'</span>'+kindBadge(p.kind)+'<span class="tq-chs">'+chLinks(p.chs)+'</span>',hideSolution:true,noSolvedBadge:true,keyPrefix:'test-',fresh:true,submitLabel:'Run tests'});});
  const clock=$('#tClock');
  if(useTimer)tTimer=setInterval(()=>{left--;clock.textContent=mmss(Math.max(left,0));clock.classList.toggle('low',left<=300);if(left<=0)submit(true);},1000);
  async function submit(auto){if(done)return;const blank=ans.filter(x=>x===null).length;
    if(!auto&&blank&&!confirm(blank+' multiple-choice question'+(blank>1?'s are':' is')+' unanswered. Submit anyway?'))return;
    done=true;clearInterval(tTimer);$('#tSubmit').parentElement.remove();$('#tSubmitTop').remove();$('#tQuit').remove();
    let mcq=0;const per={},kind={single:[0,0],multi:[0,0],csingle:[0,0],cmulti:[0,0]};
    const addCh=(chs,ok)=>chs.forEach(c=>{per[c]=per[c]||[0,0];per[c][1]++;if(ok)per[c][0]++;});
    qboxes.forEach((d,qi)=>{const q=t.questions[qi],ok=ans[qi]===0;if(ok)mcq++;addCh(q.chs,ok);kind[q.kind][1]++;if(ok)kind[q.kind][0]++;
      $$('label.choice',d).forEach(lb=>{const r=$('input',lb);r.disabled=true;lb.classList.toggle('right',r.value==='0');lb.classList.toggle('wrong',r.checked&&r.value!=='0');});
      d.classList.add(ok?'ok':'no');
      const e=document.createElement('div');e.className='tq-e';e.innerHTML=(ok?'<span class="good">✓ Correct.</span> ':ans[qi]===null?'<span class="warn">Not answered.</span> ':'<span class="bad">✗ Wrong.</span> ')+'<b>Answer:</b> '+q.opts[0]+'<br><span class="muted">'+q.exp+'</span>';d.appendChild(e);});
    $('#tResult').innerHTML='<div class="box tres"><div class="tscore">'+mcq+' / 25 <span>multiple choice. Grading your code…</span></div></div>';clock.textContent='grading…';toTop();
    let code=0,ungraded=0;
    for(let ci=0;ci<handles.length;ci++){const h=handles[ci],p=t.code[ci];h.lock();let r=null;try{r=await h.grade();}catch(e){r={ran:false};}
      const ok=!!(r&&r.passed);if(r&&!r.ran)ungraded++;if(ok)code++;addCh(p.chs,ok);const kk=p.kind==='multi'?'cmulti':'csingle';kind[kk][1]++;if(ok)kind[kk][0]++;h.reveal();}
    const score=mcq+code;
    const key='t'+(i+1),prev=tstore[key];tstore[key]={best:Math.max(score,prev&&prev.of===TOTAL?prev.best:0),last:score,of:TOTAL,date:new Date().toISOString().slice(0,10)};store.set('la-tests',JSON.stringify(tstore));
    const pct=Math.round(score/TOTAL*100),used=Math.round((Date.now()-t0)/1000);
    const verdict=pct>=90?'Excellent. You really own this material.':pct>=75?'Strong result. Review the misses below.':pct>=50?'Decent foundation. Revisit the chapters flagged below, then retake.':'Worth another pass: re-read the flagged chapters, then try again.';
    const krow=(n,k)=>'<tr><td>'+n+'</td><td>'+kind[k][0]+' / '+kind[k][1]+'</td></tr>';
    const rows=Object.keys(per).sort((a,b)=>+a.slice(2)-+b.slice(2)).map(c=>'<tr><td><a href="#'+c+'">'+chShort(c)+': '+esc(chName(c))+'</a></td><td>'+per[c][0]+' / '+per[c][1]+'</td><td>'+(per[c][0]<per[c][1]?'<span class="warn">review</span>':'<span class="good">✓</span>')+'</td></tr>').join('');
    $('#tResult').innerHTML='<div class="box tres"><div class="tscore">'+score+' / '+TOTAL+' <span>('+pct+'%)</span></div>'+
      '<p>Multiple choice <b>'+mcq+' / 25</b> · Coding <b>'+code+' / '+NCODE+'</b>'+(ungraded?' <span class="warn">('+ungraded+' not graded: Python couldn\'t load, so check your internet and retake)</span>':'')+'</p>'+
      '<p>'+(auto?'<b>Time\'s up!</b> ':'')+verdict+' Time used: '+mmss(Math.min(used,LIMIT))+'.</p>'+
      '<details open><summary>Single vs multi-concept</summary><div class="tblwrap"><table><tr><th>Part</th><th>Score</th></tr>'+krow('Single-concept MCQs','single')+krow('Multi-concept MCQs','multi')+krow('Single-concept coding','csingle')+krow('Multi-concept coding','cmulti')+'</table></div></details>'+
      '<details><summary>Chapter breakdown (multi-concept questions count for each chapter they use)</summary><div class="tblwrap"><table><tr><th>Chapter</th><th>Score</th><th></th></tr>'+rows+'</table></div></details>'+
      '<p class="muted">Scroll down to see every answer with its working. In Part C the reference solutions are now unlocked.</p>'+
      '<div class="qrow"><button type="button" class="btn primary" id="tRetake">Retake this test</button><button type="button" class="btn" id="tHub">Back to all tests</button></div></div>';
    $('#tRetake').addEventListener('click',()=>intro(i));$('#tHub').addEventListener('click',()=>{show(hub);renderHub();toTop();});
    clock.textContent='score '+score+' / '+TOTAL;clock.classList.remove('low');toTop();}
  $('#tSubmit').addEventListener('click',()=>submit(false));$('#tSubmitTop').addEventListener('click',()=>submit(false));
  $('#tQuit').addEventListener('click',()=>{if(!confirm('Quit this test? Your answers will be lost.'))return;clearInterval(tTimer);done=true;show(hub);renderHub();toTop();});
  toTop();}
if(hub){renderHub();show(hub);}
