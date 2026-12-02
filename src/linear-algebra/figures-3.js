
/* ============================== CH12: Cramer's rule ============================== */
FIG.cramer=function(fig){
  const st={A:[2,1,-1,1],x:[1,1],t:1,which:'y'};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>M2.lerp(M2.I,st.A,st.t);
  const P=new Plane(fig,{range:4.2,hint:'drag the gold vector',draw:p=>{
    const col=p.col,M=cur(),X=M2.ap(M,st.x),e1=M2.ap(M,[1,0]),e2=M2.ap(M,[0,1]),Dt=M2.det(M);p.bg();p.tgrid(M,col.tgrid,.8);
    const area=st.which==='y'?Dt*st.x[1]:Dt*st.x[0];
    const pts=st.which==='y'?[[0,0],e1,V.add(e1,X),X]:[[0,0],X,V.add(X,e2),e2];
    p.poly(pts,area>=0?col.fill:col.fillneg,area>=0?col.v:col.w,1.5,1);
    p.arrow([0,0],e1,col.i,st.which==='y'?4:2.5,'î');p.arrow([0,0],e2,col.j,st.which==='x'?4:2.5,'ĵ');p.arrow([0,0],X,col.v,3.5,st.t>0.5?'b = Ax':'x');
    const ctr=V.sc(V.add(pts[1],pts[3]),.5);if(Math.abs(area)>0.2)p.label(ctr,'area '+fmt(area),area>=0?col.v:col.w,{size:13,weight:'700'});
    const A=st.A,b=M2.ap(A,st.x),DA=M2.det(A);
    let h='A = '+m2h(A)+', &nbsp;det A = '+fmt(DA)+', &nbsp;x = '+vs(st.x)+' → b = Ax = <b class="cv">'+vs(b)+'</b><br>';
    if(Math.abs(DA)<1e-9)h+='<span class="bad">det A = 0: Cramer\'s rule divides by zero, so it can\'t be used.</span>';
    else if(st.which==='y'){const num=A[0]*b[1]-b[0]*A[2];
      h+='Before: area(î, x) = <b>y</b> = '+fmt(st.x[1])+'. After: area(col₁, b) = det'+mat([[A[0],b[0]],[A[2],b[1]]])+' = '+fmt(num)+' = det A · y.<br>So <b>y</b> = '+fmt(num)+' / '+fmt(DA)+' = <span class="big">'+fmt(num/DA)+'</span>';}
    else{const num=b[0]*A[3]-A[1]*b[1];
      h+='Before: area(x, ĵ) = <b>x</b> = '+fmt(st.x[0])+'. After: area(b, col₂) = det'+mat([[b[0],A[1]],[b[1],A[3]]])+' = '+fmt(num)+' = det A · x.<br>So <b>x</b> = '+fmt(num)+' / '+fmt(DA)+' = <span class="big">'+fmt(num/DA)+'</span>';}
    read.innerHTML=h;
  }});
  P.handles.push({get:()=>M2.ap(cur(),st.x),set:(x,y)=>{const iv=M2.inv(cur());if(!iv)return;const q=M2.ap(iv,[x,y]);st.x=[snap(q[0]),snap(q[1])];},color:'v',snap:false});
  matInput(group(ctrl,'A ='),2,2,st.A,v=>{cancel&&cancel();st.A=v;P.render();},['ci','cj']);
  const g=group(ctrl);
  button(g,'▶ Play',()=>{cancel&&cancel();cancel=tween(1700,t=>{st.t=t;sl.set(t);P.render();});},'primary');
  const sl=slider(g,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;P.render();});
  const by=button(g,'Find y',()=>{st.which='y';by.classList.add('on');bx.classList.remove('on');P.render();}),bx=button(g,'Find x',()=>{st.which='x';bx.classList.add('on');by.classList.remove('on');P.render();});
  by.classList.add('on');
};

/* ============================== CH13: change of basis ============================== */
FIG.basis=function(fig){
  const st={b1:[2,1],b2:[-1,1],v:[1,2],grid:true};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4.5,hint:'drag b₁, b₂ or v',draw:p=>{
    const col=p.col,{b1,b2,v}=st,A=[b1[0],b2[0],b1[1],b2[1]],iv=M2.inv(A);p.bg();
    if(st.grid)p.tgrid(A,col.w,.45);
    let h='In <b>our</b> coordinates: v = <b class="cv">'+vs(v)+'</b><br>';
    if(iv){const c=M2.ap(iv,v),p1=V.sc(b1,c[0]);p.arrow([0,0],p1,col.i,2.5,null,{dash:[6,5]});p.arrow(p1,v,col.j,2.5,null,{dash:[6,5]});
      const R=[0,-1,1,0],RJ=M2.mul(iv,M2.mul(R,A));
      h+='In <b>Jennifer\'s</b> coordinates: v = <b class="cw">'+vs(c)+'</b>, because '+fmt(c[0])+'·<span class="ci">'+vs(b1)+'</span> + '+fmt(c[1])+'·<span class="cj">'+vs(b2)+'</span> = '+vs(v)+
        '<br>A = '+m2h(A)+' (hers → ours), &nbsp;A⁻¹ = '+m2h(iv)+' (ours → hers). &nbsp;Her version of a 90° rotation: A⁻¹RA = '+m2h(RJ);}
    else h+='<span class="bad">b₁ and b₂ line up, so they are not a basis.</span> Jennifer couldn\'t describe most vectors.';
    p.arrow([0,0],b1,col.i,3.5,'b₁');p.arrow([0,0],b2,col.j,3.5,'b₂');p.arrow([0,0],v,col.v,3.5,'v');
    read.innerHTML=h;
  }});
  P.handles.push({get:()=>st.b1,set:(x,y)=>{st.b1=[x,y]},color:'i'},{get:()=>st.b2,set:(x,y)=>{st.b2=[x,y]},color:'j'},{get:()=>st.v,set:(x,y)=>{st.v=[x,y]},color:'v'});
  const g=group(ctrl);
  check(g,' show Jennifer\'s grid',true,x=>{st.grid=x;P.render();});
  button(g,'Reset',()=>{st.b1=[2,1];st.b2=[-1,1];st.v=[1,2];P.render();});
};

/* ============================== CH14: eigenvectors ============================== */
FIG.eigen=function(fig){
  const st={M:[3,1,0,2],t:1,v:[1,1.5]};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>M2.lerp(M2.I,st.M,st.t);
  function eig(M){const tr=M[0]+M[3],D=M2.det(M),m=tr/2,disc=m*m-D;if(disc<-1e-9)return{complex:true,m,im:Math.sqrt(-disc)};
    const r=Math.sqrt(Math.max(disc,0)),ls=r<1e-9?[m]:[m+r,m-r];
    return{ls:ls.map(l=>{const r1=[M[0]-l,M[1]],r2=[M[2],M[3]-l],row=V.norm(r1)>=V.norm(r2)?r1:r2;if(V.norm(row)<1e-9)return{l,all:true};const v=[-row[1],row[0]];return{l,v:V.sc(v,1/V.norm(v))};})};}
  const P=new Plane(fig,{range:4,hint:'drag the gold vector',draw:p=>{
    const col=p.col,A=cur();p.bg();p.tgrid(A,col.tgrid,.5);
    const E=eig(st.M);
    if(!E.complex)E.ls.forEach(o=>{if(o.v){p.line(o.v,col.s,1.5,[7,5],.9);p.label(V.sc(o.v,3.3),'λ = '+fmt(o.l),col.s,{size:12,weight:'700'});}});
    for(let k=0;k<36;k++){const a=k/36*Math.PI*2,u=[Math.cos(a),Math.sin(a)],w=M2.ap(A,u),nw=V.norm(w);const al=nw<1e-9||Math.abs(u[0]*w[1]-u[1]*w[0])/nw<0.035;
      p.arrow([0,0],w,al?col.s:col.muted,al?2.5:1.2,null,{alpha:al?1:.55});}
    const v=st.v,Av=M2.ap(A,v),Mv=M2.ap(st.M,v),nv=V.norm(v),cr=(v[0]*Mv[1]-v[1]*Mv[0]),aligned=nv>1e-6&&Math.abs(cr)/(nv*Math.max(V.norm(Mv),1e-9))<0.02;
    p.arrow([0,0],v,col.v,2,'v',{alpha:.5});p.arrow([0,0],Av,aligned?col.s:col.v,3.5,st.t>0.5?'Av':'');
    let h='det(A − λI) = λ² − '+fmt(st.M[0]+st.M[3])+'λ + '+fmt(M2.det(st.M))+' = 0 &nbsp;⇒ &nbsp;';
    if(E.complex)h+='λ = '+fmt(E.m)+' ± '+fmt(E.im)+'i: <span class="warn">complex, so no real eigenvectors</span> (some rotation is going on).';
    else h+=E.ls.map(o=>'<b>λ = '+fmt(o.l)+'</b>'+(o.all?' (every vector)':' along '+vs(o.v))).join(', &nbsp;')+(E.ls.length===1&&!E.ls[0].all?' <span class="muted">(only one eigen-line, so no eigenbasis)</span>':'');
    h+='<br>Your v = '+vs(v)+' → Av = '+vs(Mv)+': '+(nv<1e-6?'zero vector (not allowed as an eigenvector)':aligned?'<span class="good">eigenvector! Av = '+fmt(V.dot(Mv,v)/V.dot(v,v))+'·v</span>':'knocked off its line, so not an eigenvector');
    read.innerHTML=h;
  }});
  P.handles.push({get:()=>st.v,set:(x,y)=>{st.v=[x,y]},color:'v'});
  const mi=matInput(group(ctrl,'A ='),2,2,st.M,v=>{cancel&&cancel();st.M=v;st.t=1;sl.set(1);P.render();},['ci','cj']);
  const play=()=>{cancel&&cancel();cancel=tween(1700,t=>{st.t=t;sl.set(t);P.render();});};
  const g=group(ctrl);button(g,'▶ Play',play,'primary');
  const sl=slider(g,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;P.render();});
  const pre=group(ctrl,'Presets:');
  [['[3 1; 0 2]',[3,1,0,2]],['Symmetric',[2,1,1,2]],['Flip one way',[1,2,2,1]],['Rotation',[0,-1,1,0]],['Shear',[1,1,0,1]],['Scale ×2',[2,0,0,2]]]
    .forEach(([n,M])=>button(pre,n,()=>{st.M=M.slice();mi.set(st.M);st.t=0;play();}));
};

/* ============================== CH15: quick eigenvalue trick ============================== */
FIG.trick=function(fig){
  const st={M:[8,4,2,6],quiz:false};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{cls:'short',draw:p=>{
    const col=p.col,[a,b,c,d]=st.M,m=(a+d)/2,pr=a*d-b*c,q=m*m-pr,cx=p.ctx;
    const real=q>=-1e-12,dd=real?Math.sqrt(Math.max(q,0)):Math.sqrt(-q);
    const span=Math.max(4,dd*1.35+1),lo=m-span,hi=m+span,W=p.W,H=p.H,y0=H*0.58,X=x=>24+(x-lo)/(hi-lo)*(W-48);
    cx.save();cx.strokeStyle=col.gridaxis;cx.lineWidth=1.5;cx.beginPath();cx.moveTo(10,y0);cx.lineTo(W-10,y0);cx.stroke();
    const step=(hi-lo)>40?5:(hi-lo)>16?2:1;
    for(let k=Math.ceil(lo/step)*step;k<=hi;k+=step){cx.beginPath();cx.moveTo(X(k),y0-5);cx.lineTo(X(k),y0+5);cx.stroke();p.text(X(k),y0+18,String(k).replace('-','−'),col.muted,{size:11});}
    cx.restore();
    p.text(X(m),y0-46,'m = '+fmt(m),col.ink2,{size:12});cx.save();cx.fillStyle=col.ink2;cx.beginPath();cx.moveTo(X(m),y0-6);cx.lineTo(X(m)-6,y0-16);cx.lineTo(X(m)+6,y0-16);cx.closePath();cx.fill();cx.restore();
    const hide=st.quiz;
    if(real){[m-dd,m+dd].forEach(l=>{cx.save();cx.fillStyle=col.v;cx.beginPath();cx.arc(X(l),y0,7,0,7);cx.fill();cx.restore();p.text(X(l),y0-24,hide?'λ = ?':'λ = '+fmt(l),col.v,{size:13,weight:'700'});});
      if(dd>1e-9){cx.save();cx.strokeStyle=col.s;cx.lineWidth=2;cx.beginPath();cx.moveTo(X(m-dd),y0+34);cx.lineTo(X(m+dd),y0+34);cx.stroke();cx.restore();
        p.text(X(m-dd/2),y0+46,hide?'d = ?':'d = '+fmt(dd),col.s,{size:11});p.text(X(m+dd/2),y0+46,hide?'d = ?':'d = '+fmt(dd),col.s,{size:11});}}
    else p.text(W/2,y0+40,hide?'?':'m² < p: complex eigenvalues '+fmt(m)+' ± '+fmt(dd)+'i (no real eigenvectors)',col.warn,{size:13,weight:'700'});
    read.innerHTML='m = (a + d)/2 = ('+fmt(a)+' + '+fmt(d)+')/2 = <b>'+fmt(m)+'</b>, &nbsp; p = ad − bc = '+fmt(a*d)+' − '+fmt(b*c)+' = <b>'+fmt(pr)+'</b><br>'+
      (hide?'<span class="muted">Work out m ± √(m² − p), then press Reveal.</span>':real?'λ = m ± √(m² − p) = '+fmt(m)+' ± √'+fmt(q)+' = '+fmt(m)+' ± '+fmt(dd)+' = <span class="big">'+fmt(m+dd)+', '+fmt(m-dd)+'</span>':
      'λ = '+fmt(m)+' ± √('+fmt(q)+') = <span class="big">'+fmt(m)+' ± '+fmt(dd)+'i</span>');
  }});
  const mi=matInput(group(ctrl,'A ='),2,2,st.M,v=>{st.M=v;st.quiz=false;P.render();});
  const g=group(ctrl);
  button(g,'Random quiz',()=>{const ri=(a,b)=>a+Math.floor(Math.random()*(b-a+1));let l1=ri(-3,9),l2=ri(-3,9),a=ri(-2,8),d=l1+l2-a,q=a*d-l1*l2,divs=[];
    for(let k=-6;k<=6;k++)if(k&&(q===0||q%k===0))divs.push(k);const bb=divs[ri(0,divs.length-1)],cc=q/bb;st.M=[a,bb,cc,d];mi.set(st.M);st.quiz=true;P.render();},'primary');
  button(g,'Reveal',()=>{st.quiz=false;P.render();});
};

/* ============================== CH16: functions as vectors ============================== */
FIG.functions=function(fig){
  const st={c:[0.5,-1,-0.5,0.5]};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const f=(c,x)=>c[0]+c[1]*x+c[2]*x*x+c[3]*x*x*x;
  const poly=c=>{const t=[];const n=['','x','x²','x³'];c.forEach((k,i)=>{if(Math.abs(k)<1e-9)return;const s=fmt(Math.abs(k));t.push({neg:k<0,s:(i&&s==='1'?'':s)+n[i]});});
    if(!t.length)return '0';return t.map((o,i)=>(i?(o.neg?' − ':' + '):(o.neg?'−':''))+(o.s||'1')).join('');};
  const P=new Plane(fig,{draw:p=>{
    const col=p.col,cx=p.ctx,W=p.W,H=p.H,xr=2.5,yr=6,X=x=>W/2+x/xr*(W/2-10),Y=y=>H/2-y/yr*(H/2-10);
    cx.save();cx.strokeStyle=col.grid;cx.lineWidth=1;cx.beginPath();for(let k=-2;k<=2;k++){cx.moveTo(X(k),0);cx.lineTo(X(k),H);}for(let k=-6;k<=6;k+=2){cx.moveTo(0,Y(k));cx.lineTo(W,Y(k));}cx.stroke();
    cx.strokeStyle=col.gridaxis;cx.beginPath();cx.moveTo(X(0),0);cx.lineTo(X(0),H);cx.moveTo(0,Y(0));cx.lineTo(W,Y(0));cx.stroke();cx.restore();
    for(let k=-2;k<=2;k++)if(k)p.text(X(k),Y(0)+14,String(k).replace('-','−'),col.muted,{size:11});
    for(let k=-6;k<=6;k+=2)if(k)p.text(X(0)-14,Y(k),String(k).replace('-','−'),col.muted,{size:11});
    const c=st.c,dc=[c[1],2*c[2],3*c[3],0];
    const curve=(cc,color,lw)=>{cx.save();cx.strokeStyle=color;cx.lineWidth=lw;cx.beginPath();for(let i=0;i<=200;i++){const x=-xr+2*xr*i/200,y=clamp(f(cc,x),-50,50);i?cx.lineTo(X(x),Y(y)):cx.moveTo(X(x),Y(y));}cx.stroke();cx.restore();};
    cx.save();cx.beginPath();cx.rect(0,0,W,H);cx.clip();curve(dc,col.s,2.5);curve(c,col.v,3.5);cx.restore();
    p.text(14,16,'f(x) = '+poly(c),col.v,{align:'left',size:13,weight:'700'});p.text(14,36,"f′(x) = "+poly(dc),col.s,{align:'left',size:13,weight:'700'});
    read.innerHTML='f ↔ '+vh(c)+' &nbsp;&nbsp; D·f = '+mat([[0,1,0,0],[0,0,2,0],[0,0,0,3],[0,0,0,0]])+vh(c)+' = '+vh(dc)+' ↔ <b class="cs" style="color:var(--s)">'+poly(dc)+'</b>';
  }});
  const g=group(ctrl);
  ['a (·1)','b (·x)','c (·x²)','d (·x³)'].forEach((n,i)=>slider(g,n,-2,2,0.1,st.c[i],v=>{st.c[i]=v;P.render();}));
};

/* ============================== init figures ============================== */
$$('figure.fig[data-fig]').forEach(f=>{const fn=FIG[f.dataset.fig];if(!fn){console.warn('missing figure',f.dataset.fig);return;}try{fn(f);}catch(e){console.error('figure '+f.dataset.fig,e);}});

/* ============================== TOC + progress ============================== */
const nav=$('#toc'),secs=$$('section[data-toc]');let done=[];try{done=JSON.parse(store.get('la-done')||'[]')||[];}catch(e){done=[];}
let html='',lastG='';secs.forEach(s=>{const g=s.dataset.group;if(g!==lastG){if(lastG)html+='</ol>';html+='<div class="toc-h">'+g+'</div><ol>';lastG=g;}
  html+='<li data-id="'+s.id+'"><a href="#'+s.id+'">'+(s.hasAttribute('data-progress')?'<span class="tick">✓</span>':'<span class="tick" style="border-style:dotted"></span>')+'<span>'+s.dataset.toc+'</span></a></li>';});
nav.innerHTML=html+'</ol>';
const tracked=secs.filter(s=>s.hasAttribute('data-progress')).map(s=>s.id);
function updateProgress(){const n=tracked.filter(id=>done.includes(id)).length;$('#progTxt').textContent=n+' / '+tracked.length;$('#progFill').style.width=(100*n/tracked.length)+'%';
  $$('li[data-id]',nav).forEach(li=>li.classList.toggle('done',done.includes(li.dataset.id)));
  $$('input[data-done]').forEach(c=>{c.checked=done.includes(c.dataset.done);});}
$$('input[data-done]').forEach(c=>c.addEventListener('change',()=>{const id=c.dataset.done;done=done.filter(x=>x!==id);if(c.checked)done.push(id);store.set('la-done',JSON.stringify(done));updateProgress();}));
updateProgress();
const links=$$('a',nav);
if('IntersectionObserver' in window){const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id));}}),{rootMargin:'-30% 0px -65% 0px'});secs.forEach(s=>spy.observe(s));}
const scrim=$('#scrim'),tocBtn=$('#tocBtn');
const setNav=o=>{nav.classList.toggle('open',o);scrim.classList.toggle('on',o);tocBtn.setAttribute('aria-expanded',String(o));};
tocBtn.addEventListener('click',()=>setNav(!nav.classList.contains('open')));scrim.addEventListener('click',()=>setNav(false));
links.forEach(a=>a.addEventListener('click',()=>setNav(false)));
document.addEventListener('keydown',e=>{if(e.key==='Escape')setNav(false);});
})();
</script>
</body>
</html>
