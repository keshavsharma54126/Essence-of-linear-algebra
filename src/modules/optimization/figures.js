/* Figures for Module 4: Optimization. Every key starts with "opt". The engine (Plane, Scene3D, panel, group,
   button, slider, check, tween, fmt, vs, clamp, lerp, tickers, kick, V) is in scope. */

/* ------------------------------------------------------------------ shared helpers */
// Shaded "loss landscape": lower values are darker teal, with contour lines. Cached per size / function key / theme.
function optHeat(p,f,o){
  o=o||{};const key=[o.key,p.W,p.H,p.s,p.d,p.col.s,p.col.canvas].join('|');
  if(!p._heat||p._heat.key!==key){
    const cv=p._heat&&p._heat.cv||document.createElement('canvas');cv.width=Math.round(p.W*p.d);cv.height=Math.round(p.H*p.d);
    const c=cv.getContext('2d');c.setTransform(p.d,0,0,p.d,0,0);c.clearRect(0,0,p.W,p.H);
    const cs=o.cell||6,nx=Math.ceil(p.W/cs)+1,ny=Math.ceil(p.H/cs)+1,T=new Float64Array(nx*ny);
    let lo=Infinity;const raw=new Float64Array(nx*ny);
    for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const q=p.inv(i*cs,j*cs);let v=f(q[0],q[1]);if(!isFinite(v))v=1e12;raw[j*nx+i]=v;if(v<lo)lo=v;}
    if(o.min!=null)lo=Math.min(lo,o.min);
    const sc=o.scale||1;let hi=0;
    for(let k=0;k<raw.length;k++){const t=Math.log(1+(raw[k]-lo)/sc);T[k]=t;if(t>hi)hi=t;}
    hi=Math.max(hi,1e-9);const top=o.top?Math.log(1+(o.top-lo)/sc):hi;
    c.fillStyle=p.col.s;
    for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const t=Math.min(1,T[j*nx+i]/top);c.globalAlpha=0.04+0.40*Math.pow(1-t,1.6);c.fillRect(i*cs-cs/2,j*cs-cs/2,cs,cs);}
    c.globalAlpha=0.55;c.strokeStyle=p.col.s;c.lineWidth=1;c.beginPath();
    const nl=o.levels||12;
    for(let l=1;l<=nl;l++){const L=top*l/(nl+1);optMarch(c,T,nx,ny,cs,L);}
    c.stroke();c.globalAlpha=1;
    p._heat={key,cv};
  }
  p.ctx.drawImage(p._heat.cv,0,0,p.W,p.H);
}
// marching squares on a grid of values T (nx by ny, spacing cs pixels): adds the level-L contour to the current path
function optMarch(c,T,nx,ny,cs,L){
  for(let j=0;j<ny-1;j++)for(let i=0;i<nx-1;i++){
    const a=T[j*nx+i]-L,b=T[j*nx+i+1]-L,d=T[(j+1)*nx+i]-L,e=T[(j+1)*nx+i+1]-L;
    if((a>0)===(b>0)&&(a>0)===(d>0)&&(a>0)===(e>0))continue;
    const pts=[],x=i*cs,y=j*cs;
    if((a>0)!==(b>0))pts.push([x+cs*a/(a-b),y]);
    if((b>0)!==(e>0))pts.push([x+cs,y+cs*b/(b-e)]);
    if((d>0)!==(e>0))pts.push([x+cs*d/(d-e),y+cs]);
    if((a>0)!==(d>0))pts.push([x,y+cs*a/(a-d)]);
    for(let k=0;k+1<pts.length;k+=2){c.moveTo(pts[k][0],pts[k][1]);c.lineTo(pts[k+1][0],pts[k+1][1]);}
  }
}
// one contour of f at value L, drawn directly (used to highlight a single level curve)
function optLevel(p,f,L,color,lw,dash){
  const c=p.ctx,cs=4,nx=Math.ceil(p.W/cs)+1,ny=Math.ceil(p.H/cs)+1,T=new Float64Array(nx*ny);
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const q=p.inv(i*cs,j*cs);T[j*nx+i]=f(q[0],q[1]);}
  c.save();c.strokeStyle=color;c.lineWidth=lw||2;if(dash)c.setLineDash(dash);c.beginPath();optMarch(c,T,nx,ny,cs,L);c.stroke();c.restore();
}
// polyline through plane points, with small dots
function optPath(p,pts,color,lw,dots){
  if(!pts.length)return;const c=p.ctx;c.save();c.strokeStyle=color;c.lineWidth=lw||2;c.lineJoin='round';c.beginPath();
  pts.forEach((q,i)=>{const X=clamp(p.X(q[0]),-5000,5000),Y=clamp(p.Y(q[1]),-5000,5000);i?c.lineTo(X,Y):c.moveTo(X,Y);});c.stroke();c.restore();
  if(dots!==false)pts.forEach((q,i)=>{if(i<pts.length-1&&pts.length<160)p.dot(q,color,2.4);});
  p.dot(pts[pts.length-1],color,5);
}
// a curve y = g(x) across the visible plane
function optCurve(p,g,color,lw,dash){
  const c=p.ctx,x0=-p.W/2/p.s,x1=p.W/2/p.s;c.save();c.strokeStyle=color;c.lineWidth=lw||2.5;if(dash)c.setLineDash(dash);c.beginPath();let pen=false;
  for(let i=0;i<=400;i++){const x=x0+(x1-x0)*i/400,y=g(x);if(!isFinite(y)||Math.abs(y)>1e3){pen=false;continue;}const X=p.X(x),Y=clamp(p.Y(y),-2000,2000);pen?c.lineTo(X,Y):c.moveTo(X,Y);pen=true;}
  c.stroke();c.restore();
}
function optAxisLabels(p,xl,yl){const col=p.col;p.text(p.W-14,p.Y(0)-12,xl,col.muted,{size:12,align:'right'});p.text(p.X(0)+8,12,yl,col.muted,{size:12,align:'left'});}
const optFinite=q=>isFinite(q[0])&&isFinite(q[1])&&Math.abs(q[0])<1e6&&Math.abs(q[1])<1e6;
// small seeded random generator, so every reload shows the same "random" data
function optRng(seed){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function optGauss(r){let u=0,v=0;while(u===0)u=r();v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
// a toggle-button row: options [[label, value]], calls fn(value) and highlights the active one
function optChoice(parent,opts,val,fn){const bs=[];const set=v=>{bs.forEach((b,i)=>b.classList.toggle('primary',opts[i][1]===v));};
  opts.forEach(([l,v])=>bs.push(button(parent,l,()=>{set(v);fn(v);})));set(val);return{set};}
// run fn every `ms` milliseconds while st.run is true
function optTicker(fig,st,ms,fn,after){let acc=0;tickers.push({fig,active:()=>st.run,step:dt=>{acc+=dt;let n=0;while(acc>=ms&&n<40){acc-=ms;n++;if(fn()===false){st.run=false;break;}}after();}});}

/* ------------------------------------------------------------------ CH1: the loss landscape of a line fit */
FIG.optLandscape=function(fig){
  const X=[-2,-1,0,1,2],Y=[-1.9,-0.4,0.6,1.5,2.9];
  const L=(w,b)=>X.reduce((s,x,i)=>s+(w*x+b-Y[i])**2,0)/X.length;
  const G=(w,b)=>{let gw=0,gb=0;X.forEach((x,i)=>{const r=w*x+b-Y[i];gw+=2*r*x/X.length;gb+=2*r/X.length;});return[gw,gb];};
  const best=[1.15,0.54];const st={w:-1,b:2,grad:true};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.6,hint:'drag the gold dot: every spot is a different line',draw:p=>{
    const col=p.col,c=p.ctx;optHeat(p,L,{key:'land',scale:0.5});optAxisLabels(p,'slope w →','intercept b ↑');
    p.dot(best,col.i,5);p.label([best[0]+0.05,best[1]-0.28],'best',col.i,{size:12});
    if(st.grad){const g=G(st.w,st.b),n=Math.hypot(g[0],g[1]);if(n>1e-6){const k=Math.min(1.2,0.25*n)/n;p.arrow([st.w,st.b],[st.w-k*g[0],st.b-k*g[1]],col.j,2.5,'−∇L');}}
    // inset: the data and the current line
    const bw=Math.min(170,p.W*0.36),bh=bw*0.72,ox=p.W-bw-10,oy=10;c.save();c.fillStyle=col.canvas;c.globalAlpha=0.92;c.fillRect(ox,oy,bw,bh);c.globalAlpha=1;c.strokeStyle=col.line;c.strokeRect(ox+.5,oy+.5,bw,bh);
    const mx=x=>ox+bw/2+x*bw/6,my=y=>oy+bh/2-y*bh/8;c.beginPath();c.rect(ox,oy,bw,bh);c.clip();
    c.strokeStyle=col.gridaxis;c.lineWidth=1;c.beginPath();c.moveTo(ox,my(0));c.lineTo(ox+bw,my(0));c.moveTo(mx(0),oy);c.lineTo(mx(0),oy+bh);c.stroke();
    X.forEach((x,i)=>{const yh=st.w*x+st.b;c.strokeStyle=col.j;c.globalAlpha=.6;c.beginPath();c.moveTo(mx(x),my(Y[i]));c.lineTo(mx(x),my(yh));c.stroke();c.globalAlpha=1;
      c.fillStyle=col.k;c.beginPath();c.arc(mx(x),my(Y[i]),3.5,0,7);c.fill();});
    c.strokeStyle=col.v;c.lineWidth=2.5;c.beginPath();c.moveTo(mx(-3),my(-3*st.w+st.b));c.lineTo(mx(3),my(3*st.w+st.b));c.stroke();c.restore();
    p.text(ox+bw/2,oy+bh+12,'the data and your line',col.muted,{size:11});
    read.innerHTML='Your model: ŷ = <span class="cv">'+fmt(st.w)+'</span>·x + <span class="cv">'+fmt(st.b)+'</span> &nbsp; loss (mean squared error) L = <span class="big">'+fmt(L(st.w,st.b),3)+'</span>'+
      '<br><span class="muted">Best possible: w = 1.15, b = 0.54, L = '+fmt(L(1.15,0.54),3)+'. The red bars in the inset are the errors being squared.</span>';
  }});
  P.handles.push({get:()=>[st.w,st.b],set:(x,y)=>{st.w=x;st.b=y;},color:'v',snap:false});
  const g=group(ctrl);check(g,' show downhill arrow (−gradient)',true,v=>{st.grad=v;P.render();});
  button(g,'Jump to the best line',()=>{const a=[st.w,st.b];tween(800,t=>{st.w=lerp(a[0],best[0],t);st.b=lerp(a[1],best[1],t);P.render();});},'primary');
  button(g,'Reset',()=>{st.w=-1;st.b=2;P.render();});
};

/* ------------------------------------------------------------------ CH2: gradient descent on a 4-valley surface */
FIG.optGD=function(fig){
  const H=(x,y)=>(x*x+y-11)**2+(x+y*y-7)**2;
  const f=(u,v)=>H(2*u,2*v)/50;
  const g=(u,v)=>{const x=2*u,y=2*v,hx=4*x*(x*x+y-11)+2*(x+y*y-7),hy=2*(x*x+y-11)+4*y*(x+y*y-7);return[hx*2/50,hy*2/50];};
  const st={s:[-0.3,0.2],path:[[-0.3,0.2]],lr:0.03,run:false,arrow:true,status:''};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const step=()=>{const q=st.path[st.path.length-1];if(!optFinite(q)){st.status='diverged';return false;}const d=g(q[0],q[1]);
    if(Math.hypot(d[0],d[1])<1e-4){st.status='converged';return false;}
    const nq=[q[0]-st.lr*d[0],q[1]-st.lr*d[1]];st.path.push(nq);if(!optFinite(nq)||Math.hypot(nq[0],nq[1])>40){st.status='diverged';return false;}
    if(st.path.length>600){st.status='stopped after 600 steps';return false;}return true;};
  const P=new Plane(fig,{range:2.7,hint:'drag the start point',draw:p=>{
    const col=p.col;optHeat(p,f,{key:'himm',scale:0.3});
    optPath(p,st.path,col.v,2.2);
    const q=st.path[st.path.length-1];
    if(st.arrow&&optFinite(q)){const d=g(q[0],q[1]),n=Math.hypot(d[0],d[1]);if(n>1e-6){const k=Math.min(0.9,0.25+0.2*n)/n;p.arrow(q,[q[0]-k*d[0],q[1]-k*d[1]],col.j,2.2);}}
    const fv=optFinite(q)?f(q[0],q[1]):Infinity,d=optFinite(q)?g(q[0],q[1]):[NaN,NaN];
    const sts=st.status==='diverged'?'<span class="bad">diverged: the steps overshoot and grow. Lower η.</span>':st.status==='converged'?'<span class="good">converged: the gradient is (almost) zero, so the steps have stopped.</span>':st.status?'<span class="warn">'+st.status+'</span>':'';
    read.innerHTML='step <b>'+(st.path.length-1)+'</b> &nbsp; position '+(optFinite(q)?vs(q):'off the map')+' &nbsp; loss f = <span class="big">'+fmt(fv,4)+'</span> &nbsp; |∇f| = '+fmt(Math.hypot(d[0],d[1]),4)+
      '<br>update: <b>x ← x − η∇f(x)</b> with η = '+fmt(st.lr,3)+' '+sts;
  }});
  const reset=()=>{st.path=[st.s.slice()];st.status='';};
  P.handles.push({get:()=>st.s,set:(x,y)=>{st.s=[x,y];st.run=false;reset();},color:'v',snap:false});
  optTicker(fig,st,70,step,()=>P.render());
  const g1=group(ctrl);
  button(g1,'Step',()=>{st.run=false;step();P.render();},'primary');
  const rb=button(g1,'▶ Run',()=>{st.run=!st.run;if(st.run)kick();});
  button(g1,'Reset path',()=>{st.run=false;reset();P.render();});
  check(g1,' arrow = −∇f',true,v=>{st.arrow=v;P.render();});
  slider(group(ctrl),'learning rate η',0.005,0.4,0.005,st.lr,v=>{st.lr=v;st.run=false;reset();P.render();});
};

/* ------------------------------------------------------------------ CH3a: one parabola, four learning rates */
FIG.optLR1D=function(fig){
  const st={x0:2.4,lr:0.15};const sh=y=>0.45*y-2.5; // f(x)=x², drawn shifted so it fits
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3,hint:'drag the start point along the curve',draw:p=>{
    const col=p.col;p.bg();optCurve(p,x=>sh(x*x),col.k,2.5);
    const pts=[st.x0];for(let k=0;k<25;k++){const x=pts[pts.length-1];const nx=x-st.lr*2*x;if(Math.abs(nx)>60)break;pts.push(nx);}
    for(let k=0;k+1<pts.length&&k<14;k++)p.arrow([pts[k],sh(pts[k]**2)],[pts[k+1],sh(pts[k+1]**2)],col.v,1.8,null,{alpha:Math.max(.25,1-k*0.06)});
    pts.slice(0,15).forEach((x,k)=>p.dot([x,sh(x*x)],k?col.v:col.j,k?3:5));
    const r=1-2*st.lr,a=Math.abs(r);
    const kind=st.lr<0.08?['crawls: each step only shrinks x a little','warn']:a<1e-9?['one step lands exactly on the minimum','good']:r>0?['smooth: x shrinks the same way every step','good']:a<1?['zig-zags across the bottom but still shrinks','good']:a===1?['bounces forever between ±x','warn']:['diverges: every step overshoots by more','bad'];
    const x10=st.x0*Math.pow(r,10);
    read.innerHTML='f(x) = x², f′(x) = 2x, so one step is x ← x − η·2x = <b>(1 − 2η)·x = '+fmt(r,3)+'·x</b><br>'+
      '|1 − 2η| = '+fmt(a,3)+' → <span class="'+kind[1]+'">'+kind[0]+'</span> &nbsp; after 10 steps x = '+(Math.abs(x10)<1e5?fmt(x10,4):'huge')+
      '<br><span class="muted">Stable when 0 &lt; η &lt; 2/f″ = 1; fastest at η = 1/f″ = 0.5.</span>';
  }});
  P.handles.push({get:()=>[st.x0,sh(st.x0**2)],set:(x,y)=>{st.x0=clamp(x,-2.8,2.8);},color:'j',snap:false});
  const sl=slider(group(ctrl),'η',0.02,1.1,0.01,st.lr,v=>{st.lr=v;P.render();});
  const g=group(ctrl,'Try:');
  [['too small',0.05],['good',0.3],['ideal',0.5],['zig-zag',0.8],['too big',1.05]].forEach(([n,v])=>button(g,n+' ('+v+')',()=>{st.lr=v;sl.set(v);P.render();}));
};

/* ------------------------------------------------------------------ CH3b: zig-zag on an elongated bowl */
FIG.optZigzag=function(fig){
  const st={k:10,lr:0.15,s:[-3.3,1.4]};
  const f=(x,y)=>0.5*(x*x+st.k*y*y);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.2,hint:'drag the start point',draw:p=>{
    const col=p.col;optHeat(p,f,{key:'zz'+st.k,scale:0.2});
    const pts=[st.s.slice()];let n=null;const f0=f(...st.s);
    for(let k=0;k<400;k++){const q=pts[pts.length-1];const nq=[q[0]*(1-st.lr),q[1]*(1-st.lr*st.k)];if(!optFinite(nq))break;pts.push(nq);if(n===null&&f(...nq)<1e-4*f0)n=k+1;if(Math.abs(nq[1])>50)break;}
    optPath(p,pts.slice(0,120),col.v,2);
    const r1=Math.abs(1-st.lr),r2=Math.abs(1-st.lr*st.k),rate=Math.max(r1,r2),eb=2/(1+st.k),rb=(st.k-1)/(st.k+1);
    read.innerHTML='Hessian eigenvalues λ = 1 (along x) and '+fmt(st.k)+' (along y); condition number κ = '+fmt(st.k)+
      '<br>shrink factor per step: along x |1 − η·1| = '+fmt(r1,3)+', along y |1 − η·'+fmt(st.k)+'| = <span class="'+(r2>=1?'bad':r2>r1?'warn':'good')+'">'+fmt(r2,3)+'</span>'+
      (rate>=1?' → <span class="bad">diverges along y (η &gt; 2/λmax = '+fmt(2/st.k,3)+')</span>':' → loss below 10⁻⁴ of the start after <b>'+(n||'&gt;400')+'</b> steps')+
      '<br><span class="muted">Best fixed η = 2/(λmin + λmax) = '+fmt(eb,3)+', which shrinks both directions by (κ − 1)/(κ + 1) = '+fmt(rb,3)+' per step.</span>';
  }});
  P.handles.push({get:()=>st.s,set:(x,y)=>{st.s=[x,y];},color:'j',snap:false});
  const g=group(ctrl);
  const s1=slider(g,'κ = λmax/λmin',1,25,0.5,st.k,v=>{st.k=v;P.render();});
  const s2=slider(g,'η',0.01,0.6,0.005,st.lr,v=>{st.lr=v;P.render();});
  button(group(ctrl),'Use the best η',()=>{st.lr=2/(1+st.k);s2.set(st.lr);P.render();},'primary');
};

/* ------------------------------------------------------------------ CH4: full-batch vs mini-batch paths */
FIG.optSGD=function(fig){
  const r=optRng(7),N=60,X=[],Y=[];for(let i=0;i<N;i++){const x=-2+4*r();X.push(x);Y.push(1.5*x-0.5+0.8*optGauss(r));}
  let sx=0,sy=0,sxx=0,sxy=0;X.forEach((x,i)=>{sx+=x;sy+=Y[i];sxx+=x*x;sxy+=x*Y[i];});
  const wst=(N*sxy-sx*sy)/(N*sxx-sx*sx),bst=(sy-wst*sx)/N;
  const L=(w,b)=>{let s=0;for(let i=0;i<N;i++)s+=(w*X[i]+b-Y[i])**2;return s/N;};
  const grad=(w,b,idx)=>{let gw=0,gb=0;idx.forEach(i=>{const e=w*X[i]+b-Y[i];gw+=2*e*X[i];gb+=2*e;});return[gw/idx.length,gb/idx.length];};
  const all=[...Array(N).keys()];
  const st={s:[-1.8,1.8],B:4,lr:0.1,run:false,seed:1,full:[],mini:[],order:[],pos:0,rng:null};
  const reset=()=>{st.full=[st.s.slice()];st.mini=[st.s.slice()];st.rng=optRng(st.seed);st.order=[];st.pos=N;};
  const nextBatch=()=>{const out=[];for(let k=0;k<st.B;k++){if(st.pos>=N){st.order=all.slice();for(let i=N-1;i>0;i--){const j=Math.floor(st.rng()*(i+1));[st.order[i],st.order[j]]=[st.order[j],st.order[i]];}st.pos=0;}out.push(st.order[st.pos++]);}return out;};
  const step=()=>{if(st.full.length>150)return false;const q=st.full[st.full.length-1],m=st.mini[st.mini.length-1];
    const g1=grad(q[0],q[1],all),g2=grad(m[0],m[1],nextBatch());st.full.push([q[0]-st.lr*g1[0],q[1]-st.lr*g1[1]]);st.mini.push([m[0]-st.lr*g2[0],m[1]-st.lr*g2[1]]);return true;};
  reset();
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.5,hint:'drag the start point',draw:p=>{
    const col=p.col;optHeat(p,L,{key:'sgd',scale:0.4});optAxisLabels(p,'w →','b ↑');
    p.dot([wst,bst],col.i,5);
    optPath(p,st.full,col.k,2.2);optPath(p,st.mini,col.v,2);
    const q=st.full[st.full.length-1],m=st.mini[st.mini.length-1];
    read.innerHTML='step '+(st.full.length-1)+' &nbsp; <span class="ck">full batch (all 60 points)</span>: loss '+fmt(L(...q),4)+' &nbsp; <span class="cv">mini-batch of '+st.B+'</span>: loss '+fmt(L(...m),4)+
      '<br><span class="muted">Best possible loss '+fmt(L(wst,bst),4)+' at the green dot. One mini-batch step costs '+st.B+'/60 of a full step.</span>';
  }});
  P.handles.push({get:()=>st.s,set:(x,y)=>{st.s=[x,y];st.run=false;reset();},color:'j',snap:false});
  optTicker(fig,st,60,step,()=>P.render());
  const g=group(ctrl);
  button(g,'▶ Run',()=>{if(st.full.length>150)reset();st.run=!st.run;if(st.run)kick();},'primary');
  button(g,'Step',()=>{st.run=false;step();P.render();});
  button(g,'New random batches',()=>{st.seed++;st.run=false;reset();P.render();});
  const g2=group(ctrl);
  slider(g2,'batch size',1,60,1,st.B,v=>{st.B=v;st.run=false;reset();P.render();});
  slider(g2,'η',0.01,0.4,0.01,st.lr,v=>{st.lr=v;st.run=false;reset();P.render();});
};

/* ------------------------------------------------------------------ CH5: plain GD vs momentum */
const optBowl=(l1,l2,th)=>{const c=Math.cos(th),s=Math.sin(th);return{
  f:(x,y)=>{const u=c*x+s*y,v=-s*x+c*y;return 0.5*(l1*u*u+l2*v*v);},
  g:(x,y)=>{const u=c*x+s*y,v=-s*x+c*y,gu=l1*u,gv=l2*v;return[c*gu-s*gv,s*gu+c*gv];}};};
FIG.optMomentum=function(fig){
  const B=optBowl(0.5,8,0.4);
  const st={s:[-3.2,1.2],lr:0.1,beta:0.9,run:false,gd:[],mo:[],v:[0,0]};
  const reset=()=>{st.gd=[st.s.slice()];st.mo=[st.s.slice()];st.v=[0,0];};reset();
  const step=()=>{if(st.gd.length>200)return false;const q=st.gd[st.gd.length-1],m=st.mo[st.mo.length-1];
    const g1=B.g(...q);st.gd.push([q[0]-st.lr*g1[0],q[1]-st.lr*g1[1]]);
    const g2=B.g(...m);st.v=[st.beta*st.v[0]+g2[0],st.beta*st.v[1]+g2[1]];st.mo.push([m[0]-st.lr*st.v[0],m[1]-st.lr*st.v[1]]);
    return optFinite(st.gd[st.gd.length-1])&&optFinite(st.mo[st.mo.length-1]);};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.3,hint:'drag the start point',draw:p=>{
    const col=p.col;optHeat(p,B.f,{key:'mom',scale:0.2});
    optPath(p,st.gd,col.k,2);optPath(p,st.mo,col.v,2.2);
    const q=st.gd[st.gd.length-1],m=st.mo[st.mo.length-1];
    read.innerHTML='step '+(st.gd.length-1)+' &nbsp; <span class="ck">plain GD</span> loss '+fmt(B.f(...q),5)+' &nbsp; <span class="cv">momentum (β = '+fmt(st.beta)+')</span> loss '+fmt(B.f(...m),5)+
      '<br><span class="muted">Momentum: v ← βv + ∇f, x ← x − ηv. Along the long valley the velocity builds up to about 1/(1 − β) = '+fmt(1/(1-st.beta),1)+' times a single gradient; across it the alternating gradients cancel.</span>';
  }});
  P.handles.push({get:()=>st.s,set:(x,y)=>{st.s=[x,y];st.run=false;reset();},color:'j',snap:false});
  optTicker(fig,st,55,step,()=>P.render());
  const g=group(ctrl);
  button(g,'▶ Run',()=>{if(st.gd.length>200)reset();st.run=!st.run;if(st.run)kick();},'primary');
  button(g,'Step',()=>{st.run=false;step();P.render();});
  button(g,'Reset',()=>{st.run=false;reset();P.render();});
  const g2=group(ctrl);
  slider(g2,'η',0.01,0.24,0.005,st.lr,v=>{st.lr=v;st.run=false;reset();P.render();});
  slider(g2,'β',0,0.98,0.01,st.beta,v=>{st.beta=v;st.run=false;reset();P.render();});
};

/* ------------------------------------------------------------------ CH6a: exponentially weighted averages and bias correction */
FIG.optEWA=function(fig){
  const r=optRng(11),N=70,D=[];for(let i=0;i<N;i++)D.push(5+1.2*Math.sin(i/9)+0.9*optGauss(r));
  const st={beta:0.9,corr:true};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3,draw:p=>{
    const col=p.col,c=p.ctx,l=34,rgt=p.W-12,top=14,bot=p.H-26,mx=i=>l+(rgt-l)*i/(N-1),my=y=>bot-(bot-top)*y/8;
    c.save();c.strokeStyle=col.gridaxis;c.lineWidth=1;c.beginPath();c.moveTo(l,top);c.lineTo(l,bot);c.lineTo(rgt,bot);c.stroke();
    c.strokeStyle=col.grid;c.beginPath();for(let y=2;y<=8;y+=2){c.moveTo(l,my(y));c.lineTo(rgt,my(y));}c.stroke();c.restore();
    for(let y=0;y<=8;y+=2)p.text(l-12,my(y),String(y),col.muted,{size:11});p.text((l+rgt)/2,p.H-9,'step t →',col.muted,{size:11});
    D.forEach((y,i)=>{c.fillStyle=col.muted;c.globalAlpha=.55;c.beginPath();c.arc(mx(i),my(y),2.6,0,7);c.fill();c.globalAlpha=1;});
    let v=0;const raw=[],cor=[];D.forEach((y,i)=>{v=st.beta*v+(1-st.beta)*y;raw.push(v);cor.push(v/(1-Math.pow(st.beta,i+1)));});
    const line=(arr,color,lw,dash)=>{c.save();c.strokeStyle=color;c.lineWidth=lw;if(dash)c.setLineDash(dash);c.beginPath();arr.forEach((y,i)=>i?c.lineTo(mx(i),my(y)):c.moveTo(mx(i),my(y)));c.stroke();c.restore();};
    line(raw,col.j,2.2,st.corr?[6,4]:null);if(st.corr)line(cor,col.i,2.6);
    read.innerHTML='v<sub>t</sub> = β·v<sub>t−1</sub> + (1 − β)·g<sub>t</sub>, starting from v₀ = 0, with β = '+fmt(st.beta)+' (it averages roughly the last 1/(1 − β) ≈ '+fmt(1/(1-st.beta),0)+' values)'+
      '<br><span class="cj">raw average</span> at t = 1: '+fmt(raw[0],3)+' (data ≈ '+fmt(D[0],2)+'), at t = 5: '+fmt(raw[4],3)+
      (st.corr?' &nbsp; <span class="ci">bias-corrected v/(1 − βᵗ)</span> at t = 1: '+fmt(cor[0],3)+', at t = 5: '+fmt(cor[4],3):'')+
      '<br><span class="muted">The raw average starts at 0 and needs many steps to climb to the data. Dividing by 1 − βᵗ undoes exactly that start-up shrinkage.</span>';
  }});
  const g=group(ctrl);slider(g,'β',0.5,0.98,0.01,st.beta,v=>{st.beta=v;P.render();});check(g,' bias correction',true,v=>{st.corr=v;P.render();});
};

/* ------------------------------------------------------------------ CH6b: the optimizer race */
FIG.optRace=function(fig){
  const ros={f:(x,y)=>(1-x)**2+100*(y-x*x)**2,g:(x,y)=>[-2*(1-x)-400*x*(y-x*x),200*(y-x*x)],start:[-1.2,1],min:[1,1],range:2.1,lr:{gd:0.0015,mo:0.001,rms:0.005,adam:0.1},scale:1,top:400};
  const bw=optBowl(0.2,10,0.5);const bowl={f:bw.f,g:bw.g,start:[-3,1.2],min:[0,0],range:2.1,lr:{gd:0.18,mo:0.04,rms:0.05,adam:0.1},scale:0.1};
  const S={ros,bowl};
  const opts=[['gd','GD','k'],['mo','Momentum','w'],['rms','RMSProp','j'],['adam','Adam','v']];
  const st={surf:'ros',mult:1,run:false,show:{gd:true,mo:true,rms:true,adam:true},runs:{},t:0,s:null};
  const reset=()=>{const s=S[st.surf];if(!st.s)st.s=s.start.slice();st.t=0;opts.forEach(([k])=>{st.runs[k]={path:[st.s.slice()],m:[0,0],v:[0,0]};});};
  const step=()=>{const s=S[st.surf];if(st.t>=800)return false;st.t++;const t=st.t;
    opts.forEach(([k])=>{const R=st.runs[k],q=R.path[R.path.length-1];if(!optFinite(q))return;const g=s.g(...q),lr=s.lr[k]*st.mult;let d;
      if(k==='gd')d=g;
      else if(k==='mo'){R.m=[0.9*R.m[0]+g[0],0.9*R.m[1]+g[1]];d=R.m;}
      else if(k==='rms'){R.v=R.v.map((v,i)=>0.9*v+0.1*g[i]*g[i]);d=g.map((gi,i)=>gi/(Math.sqrt(R.v[i])+1e-8));}
      else{R.m=R.m.map((m,i)=>0.9*m+0.1*g[i]);R.v=R.v.map((v,i)=>0.999*v+0.001*g[i]*g[i]);d=R.m.map((m,i)=>(m/(1-Math.pow(0.9,t)))/(Math.sqrt(R.v[i]/(1-Math.pow(0.999,t)))+1e-8));}
      const nq=[q[0]-lr*d[0],q[1]-lr*d[1]];R.path.push(Math.hypot(nq[0],nq[1])>1e4?[NaN,NaN]:nq);});
    return true;};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.1,hint:'drag the start point',draw:p=>{
    const col=p.col,s=S[st.surf];optHeat(p,s.f,{key:'race'+st.surf,scale:s.scale,top:s.top});
    p.dot(s.min,col.i,5);
    const rows=[];
    opts.forEach(([k,name,cc])=>{const R=st.runs[k],path=R.path.filter(optFinite);if(st.show[k])optPath(p,path,col[cc],2,false);
      const q=R.path[R.path.length-1];rows.push('<span class="c'+cc+'">'+name+'</span> '+(optFinite(q)?fmt(s.f(...q),4):'<span class="bad">blew up</span>')+' <span class="muted">(η = '+fmt(s.lr[k]*st.mult,4)+')</span>');});
    read.innerHTML='step <b>'+st.t+'</b> &nbsp; loss: '+rows.join(' &nbsp; ')+'<br><span class="muted">Each optimizer uses a learning rate that works well for it here; the multiplier scales all four. Green dot = the minimum.</span>';
  }});
  reset();
  P.handles.push({get:()=>st.s,set:(x,y)=>{st.s=[x,y];st.run=false;reset();},color:'ink2',snap:false});
  optTicker(fig,st,16,()=>{for(let i=0;i<3;i++)if(step()===false)return false;return true;},()=>P.render());
  const g=group(ctrl);
  button(g,'▶ Race',()=>{if(st.t>=800)reset();st.run=!st.run;if(st.run)kick();},'primary');
  button(g,'Reset',()=>{st.run=false;reset();P.render();});
  optChoice(group(ctrl,'Surface:'),[['Rosenbrock banana',('ros')],['Stretched bowl','bowl']],'ros',v=>{st.surf=v;st.s=null;st.run=false;reset();P.render();});
  const g3=group(ctrl,'Show:');opts.forEach(([k,name])=>check(g3,' '+name,true,v=>{st.show[k]=v;P.render();}));
  slider(group(ctrl),'learning-rate multiplier',0.25,3,0.05,1,v=>{st.mult=v;st.run=false;reset();P.render();});
};

/* ------------------------------------------------------------------ CH7: the chord test for convexity */
FIG.optConvex=function(fig){
  const F={
    sq:{n:'x²/2',f:x=>0.5*x*x-2,cv:true},
    abs:{n:'|x| + x/3',f:x=>Math.abs(x)+x/3-2,cv:true},
    exp:{n:'eˣ/4',f:x=>Math.exp(x)/4-2.3,cv:true},
    w:{n:'x⁴/4 − x² + x/3',f:x=>x**4/4-x*x+x/3-0.5,cv:false},
    sin:{n:'sin(2x) + x²/6',f:x=>Math.sin(2*x)+x*x/6-1,cv:false}};
  const st={k:'w',a:-2,b:1.5};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.8,hint:'drag the two ends of the chord',draw:p=>{
    const col=p.col,f=F[st.k].f,c=p.ctx;p.bg();
    const a=Math.min(st.a,st.b),b=Math.max(st.a,st.b),fa=f(a),fb=f(b);
    // where does the curve poke above the chord?
    let worst=0,wx=null;const bad=[];
    for(let i=0;i<=300;i++){const x=a+(b-a)*i/300,ch=fa+(fb-fa)*(x-a)/((b-a)||1),gap=f(x)-ch;if(gap>1e-9){bad.push(x);if(gap>worst){worst=gap;wx=x;}}}
    c.save();c.fillStyle=col.bad;c.globalAlpha=.22;
    bad.forEach(x=>{const ch=fa+(fb-fa)*(x-a)/((b-a)||1);c.fillRect(p.X(x)-1,p.Y(f(x)),Math.max(2,(b-a)*p.s/300+1),p.Y(ch)-p.Y(f(x)));});c.restore();
    optCurve(p,f,col.k,2.6);
    p.poly([[a,fa],[b,fb]],null,worst>1e-9?col.bad:col.good,3);
    const m=(a+b)/2;p.dot([m,f(m)],col.k,4);p.dot([m,(fa+fb)/2],worst>1e-9?col.bad:col.good,4);
    read.innerHTML='f(x) = '+F[st.k].n+' &nbsp; chord from x = '+fmt(a)+' to x = '+fmt(b)+'<br>'+
      'midpoint test: f((a+b)/2) = '+fmt(f(m),3)+' vs. average of the ends (f(a)+f(b))/2 = '+fmt((fa+fb)/2,3)+'<br>'+
      (worst>1e-9?'<span class="bad">The curve pokes above the chord (by up to '+fmt(worst,3)+' near x = '+fmt(wx)+'), so f is not convex.</span>':
       '<span class="good">The chord lies on or above the curve.</span> '+(F[st.k].cv?'<span class="muted">This f is convex: every chord passes this test.</span>':'<span class="muted">This chord passes, but try others: f is not convex.</span>'));
  }});
  const F2=()=>F[st.k].f;
  P.handles.push({get:()=>[st.a,F2()(st.a)],set:(x,y)=>{st.a=clamp(x,-3.4,3.4);},color:'v',snap:false},{get:()=>[st.b,F2()(st.b)],set:(x,y)=>{st.b=clamp(x,-3.4,3.4);},color:'v',snap:false});
  optChoice(group(ctrl,'f(x) ='),Object.keys(F).map(k=>[F[k].n,k]),st.k,v=>{st.k=v;P.render();});
};

/* ------------------------------------------------------------------ CH8: minimum, maximum or saddle? (Hessian in 3D) */
FIG.optSaddle=function(fig){
  const st={a:1,b:-1,c:0};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const eig=()=>{const m=(st.a+st.b)/2,d=Math.sqrt(((st.a-st.b)/2)**2+st.c*st.c);const l1=m+d,l2=m-d;
    let v1=Math.abs(st.c)>1e-9?[l1-st.b,st.c]:(st.a>=st.b?[1,0]:[0,1]);const n=Math.hypot(...v1);v1=[v1[0]/n,v1[1]/n];return{l1,l2,v1,v2:[-v1[1],v1[0]]};};
  const S=new Scene3D(fig,{range:3,draw:s=>{
    const col=s.col,f=(x,y)=>clamp(0.5*(st.a*x*x+2*st.c*x*y+st.b*y*y)*0.6,-2.4,2.4),n=14,R=2;
    s.floor(null,col.grid,.6,2);
    for(let i=0;i<=n;i++){const u=-R+2*R*i/n;for(let j=0;j<n;j++){const t0=-R+2*R*j/n,t1=-R+2*R*(j+1)/n;
      s.line([u,t0,f(u,t0)],[u,t1,f(u,t1)],col.k,1.3,{alpha:.75});s.line([t0,u,f(t0,u)],[t1,u,f(t1,u)],col.k,1.3,{alpha:.75});}}
    const E=eig();
    [[E.v1,E.l1],[E.v2,E.l2]].forEach(([v,l])=>{const cc=l>1e-9?col.good:l<-1e-9?col.bad:col.warn;
      s.arrow([0,0,0],[1.8*v[0],1.8*v[1],0],cc,3,'λ = '+fmt(l));s.line([0,0,0],[-1.8*v[0],-1.8*v[1],0],cc,2,{dash:[5,4]});
      // the slice of the surface along this eigen-direction
      for(let k=0;k<24;k++){const t0=-2+4*k/24,t1=-2+4*(k+1)/24;s.line([t0*v[0],t0*v[1],f(t0*v[0],t0*v[1])],[t1*v[0],t1*v[1],f(t1*v[0],t1*v[1])],cc,3);}});
    const kind=E.l2>1e-9?'<span class="good">both eigenvalues positive → a minimum (bowl)</span>':E.l1<-1e-9?'<span class="bad">both negative → a maximum (cap)</span>':
      (E.l1>1e-9&&E.l2<-1e-9)?'<span class="warn">opposite signs → a saddle: up along one eigenvector, down along the other</span>':'<span class="muted">an eigenvalue is 0 → the second-derivative test can’t decide (flat direction)</span>';
    read.innerHTML='f(x, y) = ½(a x² + 2c xy + b y²) &nbsp; Hessian H = '+mat([[st.a,st.c],[st.c,st.b]])+' &nbsp; eigenvalues '+fmt(E.l1,3)+' and '+fmt(E.l2,3)+'<br>'+kind+
      '<br><span class="muted">det H = '+fmt(st.a*st.b-st.c*st.c,3)+', trace H = '+fmt(st.a+st.b,3)+'. The coloured curves are slices of the surface along the two eigenvectors.</span>';
  }});
  const g=group(ctrl);
  const sa=slider(g,'a',-2,2,0.1,st.a,v=>{st.a=v;S.render();}),sb=slider(g,'b',-2,2,0.1,st.b,v=>{st.b=v;S.render();}),sc=slider(g,'c',-1.5,1.5,0.1,st.c,v=>{st.c=v;S.render();});
  const pr=group(ctrl,'Presets:');
  [['Bowl',[1,1,0]],['Saddle',[1,-1,0]],['Tilted saddle',[0.5,0.5,1]],['Cap',[-1,-0.6,0]],['Valley floor',[1,0,0]]].forEach(([n,v])=>button(pr,n,()=>{[st.a,st.b,st.c]=v;sa.set(v[0]);sb.set(v[1]);sc.set(v[2]);S.render();}));
  check(group(ctrl),' spin',false,v=>S.setSpin(v));
};

/* ------------------------------------------------------------------ CH9: L1 diamond vs L2 circle */
FIG.optL1L2=function(fig){
  const th=0.45,c0=Math.cos(th),s0=Math.sin(th);
  const st={c:[2.6,0.5],t:1.2,mode:'l1',stat:''};
  const f=(x,y)=>{const dx=x-st.c[0],dy=y-st.c[1],u=c0*dx+s0*dy,v=-s0*dx+c0*dy;return u*u+3*v*v;};
  const solve=(c,t,mode)=>{const ff=(x,y)=>{const dx=x-c[0],dy=y-c[1],u=c0*dx+s0*dy,v=-s0*dx+c0*dy;return u*u+3*v*v;};
    const inside=mode==='l1'?Math.abs(c[0])+Math.abs(c[1])<=t:Math.hypot(c[0],c[1])<=t;if(inside)return c.slice();
    let best=null,bv=Infinity;
    if(mode==='l1'){const V=[[t,0],[0,t],[-t,0],[0,-t]];
      for(let e=0;e<4;e++){const A=V[e],Bv=V[(e+1)%4],g=s=>ff(A[0]+(Bv[0]-A[0])*s,A[1]+(Bv[1]-A[1])*s);
        let lo=0,hi=1;for(let k=0;k<80;k++){const m1=lo+(hi-lo)/3,m2=hi-(hi-lo)/3;if(g(m1)<g(m2))hi=m2;else lo=m1;}let s=(lo+hi)/2;if(s<1e-7)s=0;if(s>1-1e-7)s=1;
        const q=[A[0]+(Bv[0]-A[0])*s,A[1]+(Bv[1]-A[1])*s];const v=ff(...q);if(v<bv){bv=v;best=q;}}}
    else{let ba=0;for(let i=0;i<720;i++){const a=2*Math.PI*i/720,v=ff(t*Math.cos(a),t*Math.sin(a));if(v<bv){bv=v;ba=a;}}
      let lo=ba-0.01,hi=ba+0.01;for(let k=0;k<60;k++){const m1=lo+(hi-lo)/3,m2=hi-(hi-lo)/3;if(ff(t*Math.cos(m1),t*Math.sin(m1))<ff(t*Math.cos(m2),t*Math.sin(m2)))hi=m2;else lo=m1;}
      best=[t*Math.cos((lo+hi)/2),t*Math.sin((lo+hi)/2)];}
    return best;};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.6,hint:'drag the purple centre (the unregularized best fit)',draw:p=>{
    const col=p.col,t=st.t;p.bg();optAxisLabels(p,'w₁','w₂');
    const reg=st.mode==='l1'?[[t,0],[0,t],[-t,0],[0,-t]]:[...Array(90).keys()].map(i=>[t*Math.cos(i*Math.PI/45),t*Math.sin(i*Math.PI/45)]);
    p.poly(reg,col.fill,col.v,2.2);
    const w=solve(st.c,t,st.mode),fv=f(...w);
    [0.25,1,2.25,4,6.25].forEach(k=>optLevel(p,f,k,col.w,1,[4,4]));
    if(fv>1e-9)optLevel(p,f,fv,col.w,2.4);
    p.dot(st.c,col.w,4);p.dot(w,col.j,6);p.label([w[0]+0.25,w[1]+0.25],'w*',col.j,{size:13});
    const z=w.map(x=>Math.abs(x)<1e-9);
    read.innerHTML=(st.mode==='l1'?'<span class="cv">L1 budget</span> |w₁| + |w₂| ≤ ':'<span class="cv">L2 budget</span> w₁² + w₂² ≤ ')+fmt(t)+(st.mode==='l2'?'²':'')+
      ' &nbsp; best allowed point w* = <b>('+(z[0]?'<span class="good">0</span>':fmt(w[0],3))+', '+(z[1]?'<span class="good">0</span>':fmt(w[1],3))+')</b>'+
      (z[0]||z[1]?' <span class="good">→ sparse: a weight is exactly zero (a corner of the diamond)</span>':'')+
      '<br><span class="muted">The highlighted ellipse is the lowest loss contour that still touches the region.</span>'+(st.stat?'<br>'+st.stat:'');
  }});
  P.handles.push({get:()=>st.c,set:(x,y)=>{st.c=[x,y];st.stat='';},color:'w',snap:false});
  const g=group(ctrl);optChoice(g,[['L1 diamond','l1'],['L2 circle','l2']],st.mode,v=>{st.mode=v;st.stat='';P.render();});
  slider(g,'budget t',0.3,2.4,0.05,st.t,v=>{st.t=v;st.stat='';P.render();});
  button(group(ctrl),'Try 500 random problems',()=>{const r=optRng(Math.floor(Math.random()*1e9));const res={l1:0,l2:0};let n=0;
    for(let i=0;i<500;i++){const c=[-3+6*r(),-3+6*r()];if(Math.abs(c[0])+Math.abs(c[1])<=st.t)continue;n++;
      ['l1','l2'].forEach(m=>{const w=solve(c,st.t,m);if(Math.abs(w[0])<1e-9||Math.abs(w[1])<1e-9)res[m]++;});}
    st.stat='Out of '+n+' random centres outside the region: <span class="cv">L1</span> gave a zero weight in <b>'+res.l1+'</b>, <span class="cv">L2</span> in <b>'+res.l2+'</b>.';P.render();},'primary');
};

/* ------------------------------------------------------------------ CH10: Lagrange multipliers */
FIG.optLagrange=function(fig){
  const st={c:[1.6,1.2],th:-0.6,mode:'circle'};const R=1.5;
  const f=(x,y)=>(x-st.c[0])**2+2*(y-st.c[1])**2,gf=(x,y)=>[2*(x-st.c[0]),4*(y-st.c[1])];
  // constraint g(x,y) = 0 with a parameterisation, its gradient, and how to drag along it
  const C={circle:{pt:t=>[R*Math.cos(t),R*Math.sin(t)],gg:(x,y)=>[2*x,2*y],name:'x² + y² = '+fmt(R*R),lo:-Math.PI,hi:Math.PI},
           line:{pt:t=>[t,1-0.5*t],gg:()=>[0.5,1],name:'x/2 + y = 1',lo:-3.5,hi:3.5}};
  const best=()=>{const K=C[st.mode];let bt=K.lo,bv=Infinity;for(let i=0;i<=4000;i++){const t=K.lo+(K.hi-K.lo)*i/4000,v=f(...K.pt(t));if(v<bv){bv=v;bt=t;}}return bt;};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.4,hint:'slide the gold point along the constraint; drag the purple centre',draw:p=>{
    const col=p.col,K=C[st.mode];p.bg();
    [0.5,1.5,3,5,8].forEach(k=>optLevel(p,f,k,col.w,1,[4,4]));
    const q=K.pt(st.th),fv=f(...q);optLevel(p,f,fv,col.w,2.4);
    if(st.mode==='circle'){const pts=[...Array(120).keys()].map(i=>K.pt(i*Math.PI/60));p.poly(pts,null,col.v,3);}else p.line([1,-0.5],col.v,3,null,1,[0,1]);
    const a=gf(...q),b=K.gg(...q),na=Math.hypot(...a),nb=Math.hypot(...b);
    if(na>1e-6)p.arrow(q,[q[0]+0.9*a[0]/na,q[1]+0.9*a[1]/na],col.w,3,'∇f');
    if(nb>1e-6)p.arrow(q,[q[0]+0.9*b[0]/nb,q[1]+0.9*b[1]/nb],col.v,3,'∇g');
    p.dot(st.c,col.w,4);
    const cross=(a[0]*b[1]-a[1]*b[0])/((na*nb)||1),ang=Math.asin(clamp(Math.abs(cross),0,1))*180/Math.PI;const lam=(a[0]*b[0]+a[1]*b[1])/(nb*nb);
    read.innerHTML='constraint g: '+K.name+' &nbsp; point '+vs(q)+' &nbsp; f = <span class="big">'+fmt(fv,3)+'</span><br>'+
      'angle between the lines of ∇f and ∇g: '+fmt(ang,1)+'° '+(ang<0.6?'<span class="good">→ parallel: ∇f = λ∇g with λ ≈ '+fmt(lam,2)+'. The level curve just touches the constraint.</span>':'<span class="muted">→ not parallel, so sliding along the constraint can still lower f</span>');
  }});
  P.handles.push({get:()=>C[st.mode].pt(st.th),set:(x,y)=>{const K=C[st.mode];st.th=st.mode==='circle'?Math.atan2(y,x):clamp((x-0.5*(y-1))/1.25,K.lo,K.hi);},color:'v',snap:false},
    {get:()=>st.c,set:(x,y)=>{st.c=[x,y];},color:'w',snap:false});
  const g=group(ctrl);
  button(g,'Slide to the best point',()=>{const t0=st.th;let t1=best();if(st.mode==='circle'){while(t1-t0>Math.PI)t1-=2*Math.PI;while(t0-t1>Math.PI)t1+=2*Math.PI;}tween(900,u=>{st.th=lerp(t0,t1,u);P.render();});},'primary');
  optChoice(group(ctrl,'Constraint:'),[['circle','circle'],['line','line']],st.mode,v=>{st.mode=v;st.th=v==='circle'?-0.6:-1.5;P.render();});
};

/* ------------------------------------------------------------------ CH11a: Newton's method in 1D */
FIG.optNewton1D=function(fig){
  const F={
    quad:{n:'(x − 1)² + 0.5',f:x=>(x-1)**2+0.5,d:x=>2*(x-1),dd:x=>2,x0:-2},
    lc:{n:'log cosh(x)',f:x=>Math.log(Math.cosh(x)),d:x=>Math.tanh(x),dd:x=>1/Math.cosh(x)**2,x0:0.9},
    quart:{n:'x⁴/4 − x² + x/2',f:x=>x**4/4-x*x+x/2,d:x=>x**3-2*x+0.5,dd:x=>3*x*x-2,x0:2}};
  const st={k:'lc',x:0.9,hist:[0.9]};const sh=-1.2;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.6,hint:'drag the start point',draw:p=>{
    const col=p.col,K=F[st.k],x=st.x;p.bg();optCurve(p,t=>K.f(t)+sh,col.k,2.6);
    const d=K.d(x),dd=K.dd(x),nx=Math.abs(dd)>1e-12?x-d/dd:NaN;
    optCurve(p,t=>K.f(x)+d*(t-x)+0.5*dd*(t-x)**2+sh,col.v,2,[6,4]);
    st.hist.slice(0,-1).forEach(h=>p.dot([h,K.f(h)+sh],col.muted,3));
    if(isFinite(nx)){p.dot([nx,K.f(x)+d*(nx-x)+0.5*dd*(nx-x)**2+sh],col.v,4);p.line([0,1],col.v,1,[3,4],.6,[nx,0]);}
    const warn=dd<=0?'<span class="bad">f″ ≤ 0: the model is a hill (or flat), so the Newton step heads to its top, not a minimum.</span>':Math.abs(nx-x)>2?'<span class="warn">a big jump: the quadratic model is only trusted near x, so this step can overshoot.</span>':'';
    read.innerHTML='f(x) = '+K.n+' &nbsp; x = '+fmt(x,4)+' &nbsp; f′(x) = '+fmt(d,4)+' &nbsp; f″(x) = '+fmt(dd,4)+'<br>Newton step: x − f′/f″ = <b>'+(isFinite(nx)?fmt(nx,4):'undefined')+'</b> &nbsp; (dashed gold = the local quadratic model, its lowest point is where Newton jumps) '+warn+
      '<br><span class="muted">steps taken: '+(st.hist.length-1)+'</span>';
  }});
  P.handles.push({get:()=>[st.x,F[st.k].f(st.x)+sh],set:(x,y)=>{st.x=clamp(x,-3,3);st.hist=[st.x];},color:'j',snap:false});
  const g=group(ctrl);
  button(g,'Newton step',()=>{const K=F[st.k],dd=K.dd(st.x);if(Math.abs(dd)<1e-12)return;const nx=st.x-K.d(st.x)/dd;if(!isFinite(nx)||Math.abs(nx)>1e3)return;st.x=nx;st.hist.push(nx);P.render();},'primary');
  button(g,'Reset',()=>{st.x=F[st.k].x0;st.hist=[st.x];P.render();});
  optChoice(group(ctrl,'f(x) ='),Object.keys(F).map(k=>[F[k].n,k]),st.k,v=>{st.k=v;st.x=F[v].x0;st.hist=[st.x];P.render();});
};

/* ------------------------------------------------------------------ CH11b: Newton vs GD on Rosenbrock */
FIG.optNewton2D=function(fig){
  const f=(x,y)=>(1-x)**2+100*(y-x*x)**2,g=(x,y)=>[-2*(1-x)-400*x*(y-x*x),200*(y-x*x)];
  const st={s:[-1.2,1],gd:[],nt:[]};
  const reset=()=>{st.gd=[st.s.slice()];st.nt=[st.s.slice()];};reset();
  const step=()=>{const q=st.gd[st.gd.length-1];for(let i=0;i<1;i++){const d=g(...q);st.gd.push([q[0]-0.0015*d[0],q[1]-0.0015*d[1]]);}
    const m=st.nt[st.nt.length-1];if(!optFinite(m))return;const [x,y]=m,d=g(x,y),a=2-400*y+1200*x*x,b=-400*x,c=200,det=a*c-b*b;
    if(Math.abs(det)<1e-12){st.nt.push(m);return;}st.nt.push([x-(c*d[0]-b*d[1])/det,y-(-b*d[0]+a*d[1])/det]);};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.1,hint:'drag the start point',draw:p=>{
    const col=p.col;optHeat(p,f,{key:'nt',scale:1,top:400});p.dot([1,1],col.i,5);
    optPath(p,st.gd,col.k,2);optPath(p,st.nt.filter(optFinite),col.v,2.4);
    const q=st.gd[st.gd.length-1],m=st.nt[st.nt.length-1];
    read.innerHTML='steps: '+(st.gd.length-1)+' &nbsp; <span class="ck">gradient descent (η = 0.0015)</span> loss '+fmt(f(...q),5)+' &nbsp; <span class="cv">Newton</span> loss '+(optFinite(m)?fmt(f(...m),8):'—')+
      (optFinite(m)&&(Math.abs(m[0])>2.5||Math.abs(m[1])>2.2)?' <span class="warn">(Newton jumped off the map: its model was bad far from the start)</span>':'')+
      '<br><span class="muted">Newton step: x ← x − H⁻¹∇f. It rescales every direction by its curvature, so the narrow banana valley doesn’t slow it down.</span>';
  }});
  P.handles.push({get:()=>st.s,set:(x,y)=>{st.s=[x,y];reset();},color:'j',snap:false});
  const gg=group(ctrl);
  button(gg,'One step each',()=>{step();P.render();},'primary');
  button(gg,'10 steps each',()=>{for(let i=0;i<10;i++)step();P.render();});
  button(gg,'Reset',()=>{reset();P.render();});
};

/* ------------------------------------------------------------------ CH12a: learning-rate schedules */
FIG.optSchedule=function(fig){
  const T=1000;const st={mode:'cos',warm:5,floor:0,t:400};
  const lr=t=>{const w=st.warm/100*T;if(w>0&&t<w)return t/w;const u=w>=T?1:(t-w)/(T-w),m=st.floor/100;
    if(st.mode==='const')return 1;if(st.mode==='step')return t<0.5*T?1:t<0.75*T?0.1:0.01;
    if(st.mode==='exp')return Math.max(m,Math.pow(0.01,u));if(st.mode==='lin')return m+(1-m)*(1-u);return m+(1-m)*0.5*(1+Math.cos(Math.PI*u));};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  let geo=null;
  const P=new Plane(fig,{range:2.2,hint:'drag the dot along the time axis',draw:p=>{
    const col=p.col,c=p.ctx,l=46,r=p.W-14,top=16,bot=p.H-30,mx=t=>l+(r-l)*t/T,my=v=>bot-(bot-top)*v/1.05;geo={l,r,top,bot};
    c.save();c.strokeStyle=col.gridaxis;c.lineWidth=1;c.beginPath();c.moveTo(l,top);c.lineTo(l,bot);c.lineTo(r,bot);c.stroke();
    c.strokeStyle=col.grid;c.beginPath();[0.25,0.5,0.75,1].forEach(v=>{c.moveTo(l,my(v));c.lineTo(r,my(v));});c.stroke();
    c.fillStyle=col.fill;c.beginPath();c.moveTo(mx(0),my(0));for(let t=0;t<=T;t+=2)c.lineTo(mx(t),my(lr(t)));c.lineTo(mx(T),my(0));c.closePath();c.fill();
    c.strokeStyle=col.v;c.lineWidth=2.6;c.beginPath();for(let t=0;t<=T;t+=2)t?c.lineTo(mx(t),my(lr(t))):c.moveTo(mx(t),my(lr(t)));c.stroke();c.restore();
    [0,0.5,1].forEach(v=>p.text(l-18,my(v),v===1?'peak':String(v),col.muted,{size:11}));[0,250,500,750,1000].forEach(t=>p.text(mx(t),bot+12,String(t),col.muted,{size:11}));
    p.text((l+r)/2,p.H-6,'training step →',col.muted,{size:11});
    const v=lr(st.t);c.save();c.strokeStyle=col.j;c.setLineDash([4,4]);c.beginPath();c.moveTo(mx(st.t),bot);c.lineTo(mx(st.t),my(v));c.stroke();c.restore();
    c.save();c.beginPath();c.arc(mx(st.t),my(v),7,0,7);c.fillStyle=col.j;c.fill();c.restore();
    let area=0;for(let t=0;t<T;t++)area+=lr(t);
    read.innerHTML='at step <b>'+Math.round(st.t)+'</b> the learning rate is <span class="big">'+fmt(v,3)+'</span> × peak'+
      ' &nbsp; <span class="muted">(warmup '+Math.round(st.warm/100*T)+' steps; average over training '+fmt(area/T,3)+' × peak)</span>';
  }});
  // drag along the time axis (pixel-space chart, so convert from plane coordinates)
  P.handles.push({get:()=>geo?P.inv(geo.l+(geo.r-geo.l)*st.t/T,geo.bot-(geo.bot-geo.top)*lr(st.t)/1.05):[0,0],set:(x,y)=>{if(!geo)return;const px=P.X(x);st.t=clamp((px-geo.l)/(geo.r-geo.l)*T,0,T);},color:'j',snap:false});
  optChoice(group(ctrl,'Schedule:'),[['constant','const'],['step decay','step'],['exponential','exp'],['linear','lin'],['cosine','cos']],st.mode,v=>{st.mode=v;P.render();});
  const g=group(ctrl);slider(g,'warmup %',0,30,1,st.warm,v=>{st.warm=v;P.render();});slider(g,'floor % (cos/lin/exp)',0,30,1,st.floor,v=>{st.floor=v;P.render();});
};

/* ------------------------------------------------------------------ CH12b: gradient clipping */
FIG.optClip=function(fig){
  const st={g:[2.6,1.3],c:1.5,val:false};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3,hint:'drag the gradient’s tip',draw:p=>{
    const col=p.col,g=st.g,c=st.c,n=Math.hypot(...g);p.bg();
    const circ=[...Array(90).keys()].map(i=>[c*Math.cos(i*Math.PI/45),c*Math.sin(i*Math.PI/45)]);p.poly(circ,col.fill,col.v,1.6,1,[5,4]);
    if(st.val)p.poly([[c,c],[-c,c],[-c,-c],[c,-c]],null,col.w,1.6,1,[3,3]);
    const k=n>c?c/n:1,gc=[g[0]*k,g[1]*k],gv=[clamp(g[0],-c,c),clamp(g[1],-c,c)];
    p.arrow([0,0],g,col.j,2.5,'g',{alpha:n>c?.5:1});p.arrow([0,0],gc,col.i,3.5,n>c?'clipped':null);
    if(st.val)p.arrow([0,0],gv,col.w,2.5,'value-clipped',{dash:[6,4]});
    const ang=v=>Math.atan2(v[1],v[0])*180/Math.PI;
    read.innerHTML='‖g‖ = '+fmt(n,3)+', threshold c = '+fmt(c)+' → '+(n>c?'<span class="warn">clip</span>: g ← g · c/‖g‖ = '+vs(gc)+' (length '+fmt(c)+', same direction)':'<span class="good">no change</span> (‖g‖ ≤ c)')+
      (st.val?'<br><span class="cw">value clipping</span> (each entry to [−c, c]) gives '+vs(gv)+': direction '+fmt(ang(gv),1)+'° instead of '+fmt(ang(g),1)+'°'+(Math.abs(ang(gv)-ang(g))>0.5?' <span class="warn">(direction changed)</span>':''):'');
  }});
  P.handles.push({get:()=>st.g,set:(x,y)=>{st.g=[x,y];},color:'j',snap:false});
  const g=group(ctrl);slider(g,'threshold c',0.3,3,0.05,st.c,v=>{st.c=v;P.render();});check(g,' compare value clipping',false,v=>{st.val=v;P.render();});
};
