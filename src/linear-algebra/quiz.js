const LV={1:['Warm-up','lv1'],2:['Practice','lv2'],3:['Think','lv3'],4:['Challenge','lv4']};
let quiz={};try{quiz=JSON.parse(store.get('la-quiz')||'{}')||{};}catch(e){quiz={};}
function updateScores(){$$('.quizscore').forEach(el=>{const qs=$$('#'+el.dataset.sec+' .q');const right=qs.filter(q=>quiz[q.dataset.qid]===true).length,tried=qs.filter(q=>q.dataset.qid in quiz).length;
  el.innerHTML='Quiz score: <b>'+right+' / '+qs.length+'</b> correct'+(tried<qs.length?' <span class="muted">('+(qs.length-tried)+' not tried yet)</span>':'');});}
$$('section.chapter').forEach(sec=>$$('.q',sec).forEach((q,i)=>{q.dataset.qid=sec.id+'-'+(i+1);}));
$$('.q').forEach(q=>{
  const l=LV[q.dataset.l]||LV[2];
  const h=document.createElement('div');h.className='qhead';h.innerHTML='<span class="badge '+l[1]+'">'+l[0]+'</span>';q.prepend(h);
  const sol=$('.sol',q);let det=null;
  if(sol){det=document.createElement('details');det.innerHTML='<summary>Show full solution</summary>';sol.replaceWith(det);det.appendChild(sol);}
  const ol=$('ol.opts',q);if(!ol)return;
  const items=Array.from(ol.children);
  for(let i=items.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[items[i],items[j]]=[items[j],items[i]];}
  const box=document.createElement('div');box.className='choices';box.setAttribute('role','radiogroup');
  items.forEach(li=>{const lab=document.createElement('label');lab.className='choice';const r=document.createElement('input');r.type='radio';r.name='r-'+q.dataset.qid;r.value=li.hasAttribute('data-c')?'1':'0';
    const sp=document.createElement('span');sp.innerHTML=li.innerHTML;lab.append(r,sp);box.appendChild(lab);});
  const row=document.createElement('div');row.className='qrow';
  const btn=document.createElement('button');btn.type='button';btn.className='btn primary';btn.textContent='Check answer';
  const fb=document.createElement('span');row.append(btn,fb);
  ol.replaceWith(box);box.after(row);
  let checked=false;
  btn.addEventListener('click',()=>{
    if(checked){checked=false;btn.textContent='Check answer';fb.innerHTML='';if(det)det.open=false;
      $$('label.choice',box).forEach(lb=>{lb.classList.remove('right','wrong');const r=$('input',lb);r.disabled=false;r.checked=false;});return;}
    const sel=$('input:checked',box);if(!sel){fb.innerHTML='<span class="warn">Pick an option first.</span>';return;}
    const ok=sel.value==='1';checked=true;
    $$('label.choice',box).forEach(lb=>{const r=$('input',lb);lb.classList.toggle('right',r.value==='1');lb.classList.toggle('wrong',r.checked&&r.value!=='1');r.disabled=true;});
    fb.innerHTML=ok?'<span class="good">✓ Correct!</span> The worked solution is below.':'<span class="bad">✗ Not quite.</span> The correct answer is highlighted in green; read the worked solution below.';
    quiz[q.dataset.qid]=ok;store.set('la-quiz',JSON.stringify(quiz));updateScores();
    if(det)det.open=true;btn.textContent='Try again';});
});
updateScores();
