<script>
(function(){
'use strict';
/* ============================== utilities ============================== */
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>Array.from(r.querySelectorAll(s));
const root=document.documentElement;
const REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
function fmt(x,d=2){if(!isFinite(x))return '—';if(Math.abs(x)<5e-10)x=0;let s=String(+x.toFixed(d));if(s==='-0')s='0';return s.replace('-','−');}
const lerp=(a,b,t)=>a+(b-a)*t, clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
function snap(v){const r=Math.round(v);if(Math.abs(v-r)<0.13)return r;return Math.round(v*10)/10;}
// 2x2 matrices: [a,b,c,d] = [[a,b],[c,d]]  (columns (a,c) and (b,d))
const M2={I:[1,0,0,1],
  mul:(A,B)=>[A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3]],
  ap:(A,v)=>[A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1]],
  det:A=>A[0]*A[3]-A[1]*A[2],
  inv:A=>{const d=A[0]*A[3]-A[1]*A[2];if(Math.abs(d)<1e-9)return null;return[A[3]/d,-A[1]/d,-A[2]/d,A[0]/d]},
  lerp:(A,B,t)=>A.map((x,i)=>lerp(x,B[i],t))};
// 3x3 row-major
const M3={I:[1,0,0,0,1,0,0,0,1],
  ap:(M,v)=>[M[0]*v[0]+M[1]*v[1]+M[2]*v[2],M[3]*v[0]+M[4]*v[1]+M[5]*v[2],M[6]*v[0]+M[7]*v[1]+M[8]*v[2]],
  det:M=>M[0]*(M[4]*M[8]-M[5]*M[7])-M[1]*(M[3]*M[8]-M[5]*M[6])+M[2]*(M[3]*M[7]-M[4]*M[6]),
  lerp:(A,B,t)=>A.map((x,i)=>lerp(x,B[i],t))};
const V={add:(a,b)=>a.map((x,i)=>x+b[i]),sub:(a,b)=>a.map((x,i)=>x-b[i]),sc:(a,k)=>a.map(x=>x*k),
  dot:(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm:a=>Math.hypot(...a),
  cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]};
const fp=x=>x<0?'('+fmt(x)+')':fmt(x);
const vs=v=>'('+v.map(x=>fmt(x)).join(', ')+')';
function mat(rows,cls){const n=rows[0].length;return '<span class="mat '+(cls||'')+'"><span class="mg" style="grid-template-columns:repeat('+n+',auto)">'+rows.flat().map(x=>'<span>'+(typeof x==='number'?fmt(x):x)+'</span>').join('')+'</span></span>';}
const m2h=A=>mat([[A[0],A[1]],[A[2],A[3]]]);
const vh=v=>mat(v.map(x=>[x]));
function tween(dur,step,done){let start=null,id=0,dead=false;const f=ts=>{if(dead)return;if(start===null)start=ts;const t=REDUCE?1:Math.min(1,(ts-start)/dur);step(ease(t));if(t<1)id=requestAnimationFrame(f);else if(done)done();};id=requestAnimationFrame(f);return()=>{dead=true;cancelAnimationFrame(id)};}

/* ============================== static content: math + questions ============================== */
$$('m').forEach(el=>{
  const t=el.textContent.trim(), comma=t.includes(',');
  const rows=t.split(';').map(r=>comma?r.split(',').map(s=>s.trim()):r.trim().split(/\s+/));
  const span=document.createElement('span');
  span.innerHTML=mat(rows,el.hasAttribute('det')?'det':'');
  el.replaceWith(span.firstChild);
});
const LV={1:['Warm-up','lv1'],2:['Practice','lv2'],3:['Think','lv3'],4:['Challenge','lv4']};
$$('.q').forEach(q=>{
  const l=LV[q.dataset.l]||LV[2];
  const h=document.createElement('div');h.className='qhead';h.innerHTML='<span class="badge '+l[1]+'">'+l[0]+'</span>';q.prepend(h);
  const sol=$('.sol',q);if(!sol)return;
  const d=document.createElement('details');d.innerHTML='<summary>Show solution</summary>';sol.replaceWith(d);d.appendChild(sol);
});

/* ============================== theme ============================== */
let colorCache=null;
function COL(){if(colorCache)return colorCache;const cs=getComputedStyle(root);colorCache={};
  ['ink','ink2','muted','line','acc','i','j','k','v','w','s','grid','grid-axis','tgrid','fill','fillneg','canvas','halo','good','bad','warn'].forEach(n=>{colorCache[n.replace('-','')]=cs.getPropertyValue('--'+n).trim();});return colorCache;}
const drawables=[];
function redrawAll(){colorCache=null;drawables.forEach(p=>p.render());}
const themeBtn=$('#themeBtn');let mode=store.get('la-theme')||'auto';
function applyTheme(){if(mode==='auto')root.removeAttribute('data-theme');else root.setAttribute('data-theme',mode);
  themeBtn.textContent={auto:'◐ Auto',light:'☀ Light',dark:'☾ Dark'}[mode];redrawAll();}
themeBtn.addEventListener('click',()=>{mode={auto:'light',light:'dark',dark:'auto'}[mode]||'auto';store.set('la-theme',mode);applyTheme();});
applyTheme();
if(window.matchMedia){const mq=matchMedia('(prefers-color-scheme: dark)');const h=()=>{if(mode==='auto')redrawAll();};mq.addEventListener?mq.addEventListener('change',h):mq.addListener(h);}

/* ============================== visibility + ticker ============================== */
const io=('IntersectionObserver' in window)?new IntersectionObserver(es=>es.forEach(e=>{e.target._vis=e.isIntersecting;if(e.isIntersecting)kick();}),{rootMargin:'100px'}):null;
const tickers=[];let looping=false,lastTs=0;
function kick(){if(!looping){looping=true;lastTs=0;requestAnimationFrame(loop);}}
function loop(ts){const dt=lastTs?Math.min(50,ts-lastTs):16;lastTs=ts;let any=false;
  tickers.forEach(t=>{if(t.active()){any=true;if(t.fig._vis!==false)t.step(dt);}});
  if(any)requestAnimationFrame(loop);else looping=false;}

/* ============================== UI helpers ============================== */
function makeStage(fig,hint,cls){const st=document.createElement('div');st.className='stage';const cv=document.createElement('canvas');if(cls)cv.className=cls;
  cv.setAttribute('role','img');cv.setAttribute('aria-label',($('figcaption',fig)||{}).textContent||'interactive figure');st.appendChild(cv);
  if(hint){const h=document.createElement('div');h.className='hint';h.textContent=hint;st.appendChild(h);}
  fig.insertBefore(st,fig.firstChild);if(io)io.observe(fig);return cv;}
function panel(fig,cls){const d=document.createElement('div');d.className=cls;fig.insertBefore(d,$('figcaption',fig));return d;}
function group(parent,label){const g=document.createElement('div');g.className='grp';if(label){const s=document.createElement('span');s.className='muted';s.textContent=label;g.appendChild(s);}parent.appendChild(g);return g;}
function button(parent,label,fn,cls){const b=document.createElement('button');b.type='button';b.className='btn'+(cls?' '+cls:'');b.textContent=label;b.addEventListener('click',fn);parent.appendChild(b);return b;}
function slider(parent,label,min,max,step,val,fn){const l=document.createElement('label');const s=document.createElement('span');s.innerHTML=label;
  const r=document.createElement('input');r.type='range';r.min=min;r.max=max;r.step=step;r.value=val;r.setAttribute('aria-label',label.replace(/<[^>]+>/g,''));
  const o=document.createElement('span');o.style.minWidth='2.8em';o.style.fontVariantNumeric='tabular-nums';const upd=()=>{o.textContent=fmt(+r.value)};
  r.addEventListener('input',()=>{upd();fn(+r.value)});upd();l.append(s,r,o);parent.appendChild(l);return{el:r,set(v){r.value=v;upd()}};}
function check(parent,label,val,fn){const l=document.createElement('label');const c=document.createElement('input');c.type='checkbox';c.checked=val;c.addEventListener('change',()=>fn(c.checked));l.append(c,document.createTextNode(label));parent.appendChild(l);return c;}
function matInput(parent,rows,cols,vals,onch,colClasses){const w=document.createElement('span');w.className='minput';const g=document.createElement('span');g.className='mg';g.style.gridTemplateColumns='repeat('+cols+',auto)';const ins=[];
  for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const i=document.createElement('input');i.type='number';i.step='0.1';i.value=vals[r*cols+c];
    if(colClasses&&colClasses[c])i.className=colClasses[c]+'-in';i.setAttribute('aria-label','row '+(r+1)+', column '+(c+1));
    i.addEventListener('input',()=>{const v=ins.map(x=>parseFloat(x.value));if(v.every(isFinite))onch(v);});ins.push(i);g.appendChild(i);}
  w.appendChild(g);parent.appendChild(w);
  return{set(v){v.forEach((x,k)=>{if(document.activeElement!==ins[k])ins[k].value=+(+x).toFixed(2)})}};}

/* ============================== 2D plane ============================== */
class Plane{
  constructor(fig,o){o=o||{};this.fig=fig;this.cv=makeStage(fig,o.hint,o.cls);this.ctx=this.cv.getContext('2d');this.range=o.range||5;this.drawFn=o.draw;this.handles=[];this.drag=null;
    const cv=this.cv;
    cv.addEventListener('pointerdown',e=>{const[px,py]=this.pos(e);const h=this.hit(px,py);if(!h)return;this.drag=h;try{cv.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault();if(h.start)h.start();this.moveTo(px,py);});
    cv.addEventListener('pointermove',e=>{const[px,py]=this.pos(e);if(this.drag){e.preventDefault();this.moveTo(px,py);}else if(e.pointerType==='mouse'){cv.style.cursor=this.hit(px,py)?'grab':'default';}});
    const end=()=>{if(this.drag){const h=this.drag;this.drag=null;if(h.end)h.end();this.render();}};
    cv.addEventListener('pointerup',end);cv.addEventListener('pointercancel',end);
    cv.addEventListener('touchstart',e=>{if(e.touches.length!==1)return;const r=cv.getBoundingClientRect(),t=e.touches[0];if(this.hit(t.clientX-r.left,t.clientY-r.top))e.preventDefault();},{passive:false});
    cv.addEventListener('touchmove',e=>{if(this.drag)e.preventDefault();},{passive:false});
    if('ResizeObserver' in window)new ResizeObserver(()=>this.resize()).observe(cv);else window.addEventListener('resize',()=>this.resize());
    drawables.push(this);requestAnimationFrame(()=>this.resize());}
  pos(e){const r=this.cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top];}
  hit(px,py){let best=null,bd=1e9;for(const h of this.handles){if(h.hidden&&h.hidden())continue;const[hx,hy]=this.P(h.get());const d=Math.hypot(hx-px,hy-py);if(d<bd){bd=d;best=h;}}return bd<28?best:null;}
  moveTo(px,py){let[x,y]=this.inv(px,py);const hx=this.W/2/this.s-0.15,hy=this.H/2/this.s-0.15;x=clamp(x,-hx,hx);y=clamp(y,-hy,hy);
    if(this.drag.snap!==false){x=snap(x);y=snap(y);}this.drag.set(x,y);this.render();}
  resize(){const r=this.cv.getBoundingClientRect();if(r.width<10)return;const d=window.devicePixelRatio||1;this.W=r.width;this.H=r.height;this.d=d;
    this.cv.width=Math.round(r.width*d);this.cv.height=Math.round(r.height*d);this.s=Math.min(this.W,this.H)/(2*this.range);this.render();}
  render(){if(!this.W)return;const c=this.ctx;c.setTransform(this.d,0,0,this.d,0,0);this.col=COL();c.fillStyle=this.col.canvas;c.fillRect(0,0,this.W,this.H);
    try{this.drawFn(this);}catch(err){console.error(err);}
    for(const h of this.handles){if(h.hidden&&h.hidden())continue;this.knob(h.get(),this.col[h.color]||h.color);}}
  X(x){return this.W/2+x*this.s} Y(y){return this.H/2-y*this.s} P(p){return[this.X(p[0]),this.Y(p[1])]}
  inv(px,py){return[(px-this.W/2)/this.s,(this.H/2-py)/this.s]}
  bg(){const c=this.ctx,s=this.s,nx=Math.ceil(this.W/2/s)+1,ny=Math.ceil(this.H/2/s)+1;c.lineWidth=1;c.strokeStyle=this.col.grid;c.beginPath();
    for(let k=-nx;k<=nx;k++){const X=Math.round(this.X(k))+.5;c.moveTo(X,0);c.lineTo(X,this.H);}
    for(let k=-ny;k<=ny;k++){const Y=Math.round(this.Y(k))+.5;c.moveTo(0,Y);c.lineTo(this.W,Y);}c.stroke();
    c.strokeStyle=this.col.gridaxis;c.lineWidth=1.2;c.beginPath();c.moveTo(this.X(0),0);c.lineTo(this.X(0),this.H);c.moveTo(0,this.Y(0));c.lineTo(this.W,this.Y(0));c.stroke();}
  seg(p,q){this.ctx.moveTo(this.X(p[0]),this.Y(p[1]));this.ctx.lineTo(this.X(q[0]),this.Y(q[1]));}
  tgrid(A,color,alpha,N){N=N||20;const c=this.ctx;c.save();c.globalAlpha=alpha==null?1:alpha;c.strokeStyle=color||this.col.tgrid;c.lineWidth=1;c.beginPath();
    for(let k=-N;k<=N;k++){this.seg(M2.ap(A,[k,-N]),M2.ap(A,[k,N]));this.seg(M2.ap(A,[-N,k]),M2.ap(A,[N,k]));}c.stroke();
    c.lineWidth=2;c.beginPath();this.seg(M2.ap(A,[-N,0]),M2.ap(A,[N,0]));this.seg(M2.ap(A,[0,-N]),M2.ap(A,[0,N]));c.stroke();c.restore();}
  line(dir,color,lw,dash,alpha,through){const n=Math.hypot(dir[0],dir[1]);if(n<1e-9)return;const k=400/n,o=through||[0,0];const c=this.ctx;c.save();c.strokeStyle=color;c.lineWidth=lw||1.5;if(dash)c.setLineDash(dash);c.globalAlpha=alpha==null?1:alpha;
    c.beginPath();this.seg([o[0]-dir[0]*k,o[1]-dir[1]*k],[o[0]+dir[0]*k,o[1]+dir[1]*k]);c.stroke();c.restore();}
  arrow(p0,p1,color,lw,label,o){o=o||{};lw=lw||3;const c=this.ctx;const[x0,y0]=this.P(p0),[x1,y1]=this.P(p1);const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy);if(L<1.5)return;
    c.save();c.strokeStyle=c.fillStyle=color;c.lineWidth=lw;c.lineCap='round';if(o.alpha!=null)c.globalAlpha=o.alpha;
    const hl=Math.min(10+lw*1.6,L*0.45),ux=dx/L,uy=dy/L;if(o.dash)c.setLineDash(o.dash);
    c.beginPath();c.moveTo(x0,y0);c.lineTo(x1-ux*hl*0.7,y1-uy*hl*0.7);c.stroke();c.setLineDash([]);
    c.beginPath();c.moveTo(x1,y1);c.lineTo(x1-ux*hl-uy*hl*0.45,y1-uy*hl+ux*hl*0.45);c.lineTo(x1-ux*hl+uy*hl*0.45,y1-uy*hl-ux*hl*0.45);c.closePath();c.fill();c.restore();
    if(label)this.text(x1+ux*25,y1+uy*22,label,color,{size:o.size||14,weight:'700'});}
  text(x,y,str,color,o){o=o||{};const c=this.ctx;c.save();c.font=(o.weight||'600')+' '+(o.size||13)+'px ui-sans-serif,system-ui,-apple-system,sans-serif';c.textAlign=o.align||'center';c.textBaseline='middle';
    c.lineWidth=4;c.lineJoin='round';c.strokeStyle=this.col.halo;c.strokeText(str,x,y);c.fillStyle=color;c.fillText(str,x,y);c.restore();}
  label(p,str,color,o){this.text(this.X(p[0]),this.Y(p[1]),str,color,o);}
  poly(pts,fill,stroke,lw,alpha,dash){const c=this.ctx;c.save();if(alpha!=null)c.globalAlpha=alpha;c.beginPath();pts.forEach((p,i)=>{const X=this.X(p[0]),Y=this.Y(p[1]);i?c.lineTo(X,Y):c.moveTo(X,Y);});c.closePath();
    if(fill){c.fillStyle=fill;c.fill();}if(stroke){c.globalAlpha=1;c.strokeStyle=stroke;c.lineWidth=lw||1.5;if(dash)c.setLineDash(dash);c.stroke();}c.restore();}
  dot(p,color,r,alpha){const c=this.ctx;c.save();if(alpha!=null)c.globalAlpha=alpha;c.beginPath();c.arc(this.X(p[0]),this.Y(p[1]),r||4,0,Math.PI*2);c.fillStyle=color;c.fill();c.restore();}
  knob(p,color){const c=this.ctx,[x,y]=this.P(p);c.save();c.beginPath();c.arc(x,y,10,0,Math.PI*2);c.lineWidth=2.5;c.strokeStyle=color;c.stroke();c.globalAlpha=.18;c.fillStyle=color;c.fill();c.restore();}
}

/* ============================== 3D scene ============================== */
class Scene3D{
  constructor(fig,o){o=o||{};this.fig=fig;this.cv=makeStage(fig,o.hint||'drag to turn the view',o.cls);this.ctx=this.cv.getContext('2d');this.range=o.range||3.4;this.drawFn=o.draw;
    this.yaw=o.yaw!=null?o.yaw:-2.2;this.pitch=0.42;this.spin=false;const cv=this.cv;cv.style.cursor='grab';
    cv.addEventListener('pointerdown',e=>{this.rot=[e.clientX,e.clientY];try{cv.setPointerCapture(e.pointerId)}catch(_){}cv.style.cursor='grabbing';});
    cv.addEventListener('pointermove',e=>{if(!this.rot)return;const dx=e.clientX-this.rot[0],dy=e.clientY-this.rot[1];this.rot=[e.clientX,e.clientY];this.yaw-=dx*0.01;this.pitch=clamp(this.pitch+dy*0.008,-1.35,1.35);this.render();});
    const end=()=>{this.rot=null;cv.style.cursor='grab';};cv.addEventListener('pointerup',end);cv.addEventListener('pointercancel',end);
    if('ResizeObserver' in window)new ResizeObserver(()=>this.resize()).observe(cv);else window.addEventListener('resize',()=>this.resize());
    drawables.push(this);tickers.push({fig,active:()=>this.spin,step:dt=>{if(!this.rot){this.yaw+=dt*0.00035;this.render();}}});requestAnimationFrame(()=>this.resize());}
  resize(){const r=this.cv.getBoundingClientRect();if(r.width<10)return;const d=window.devicePixelRatio||1;this.W=r.width;this.H=r.height;this.d=d;this.cv.width=Math.round(r.width*d);this.cv.height=Math.round(r.height*d);this.s=Math.min(this.W,this.H)/(2*this.range);this.render();}
  render(){if(!this.W)return;const c=this.ctx;c.setTransform(this.d,0,0,this.d,0,0);this.col=COL();c.fillStyle=this.col.canvas;c.fillRect(0,0,this.W,this.H);try{this.drawFn(this);}catch(err){console.error(err);}}
  setSpin(v){this.spin=v;if(v)kick();}
  proj(p){const cy=Math.cos(this.yaw),sy=Math.sin(this.yaw),cp=Math.cos(this.pitch),sp=Math.sin(this.pitch);const x1=p[0]*cy-p[1]*sy,y1=p[0]*sy+p[1]*cy;
    const up=p[2]*cp+y1*sp,dep=y1*cp-p[2]*sp,f=1/(1+dep*0.05);return[this.W/2+x1*this.s*f,this.H/2+this.H*0.05-up*this.s*f,dep];}
  line(a,b,color,lw,o){o=o||{};const c=this.ctx,[x0,y0]=this.proj(a),[x1,y1]=this.proj(b);c.save();c.strokeStyle=color;c.lineWidth=lw||1;if(o.alpha!=null)c.globalAlpha=o.alpha;if(o.dash)c.setLineDash(o.dash);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.restore();}
  arrow(a,b,color,lw,label){lw=lw||3;const c=this.ctx,[x0,y0]=this.proj(a),[x1,y1]=this.proj(b);const dx=x1-x0,dy=y1-y0,L=Math.hypot(dx,dy);if(L<1.5)return;const hl=Math.min(10+lw*1.6,L*0.45),ux=dx/L,uy=dy/L;
    c.save();c.strokeStyle=c.fillStyle=color;c.lineWidth=lw;c.lineCap='round';c.beginPath();c.moveTo(x0,y0);c.lineTo(x1-ux*hl*0.7,y1-uy*hl*0.7);c.stroke();
    c.beginPath();c.moveTo(x1,y1);c.lineTo(x1-ux*hl-uy*hl*0.45,y1-uy*hl+ux*hl*0.45);c.lineTo(x1-ux*hl+uy*hl*0.45,y1-uy*hl-ux*hl*0.45);c.closePath();c.fill();c.restore();
    if(label)this.text(x1+ux*16,y1+uy*16,label,color,{weight:'700',size:14});}
  text(x,y,str,color,o){Plane.prototype.text.call(this,x,y,str,color,o);}
  label(p,str,color,o){const[x,y]=this.proj(p);this.text(x,y,str,color,o);}
  poly(pts,fill,alpha,stroke){const c=this.ctx;c.save();c.globalAlpha=alpha==null?.2:alpha;c.beginPath();pts.forEach((p,i)=>{const[x,y]=this.proj(p);i?c.lineTo(x,y):c.moveTo(x,y);});c.closePath();c.fillStyle=fill;c.fill();
    if(stroke){c.globalAlpha=.9;c.strokeStyle=stroke;c.lineWidth=1.2;c.stroke();}c.restore();}
  faces(list){list.map(f=>({f,d:f.pts.reduce((s,p)=>s+this.proj(p)[2],0)/f.pts.length})).sort((a,b)=>b.d-a.d).forEach(o=>this.poly(o.f.pts,o.f.fill,o.f.alpha,o.f.stroke));}
  axes(n){n=n||3;const col=this.col;[[1,0,0,'x'],[0,1,0,'y'],[0,0,1,'z']].forEach(a=>{const p=[a[0]*n,a[1]*n,a[2]*n];this.line(V.sc(p,-1),p,col.gridaxis,1,{alpha:.7});this.label(V.sc(p,1.08),a[3],col.muted,{size:12});});}
  floor(map,color,alpha,n){n=n||3;map=map||(p=>p);for(let k=-n;k<=n;k++){this.line(map([k,-n,0]),map([k,n,0]),color,1,{alpha});this.line(map([-n,k,0]),map([n,k,0]),color,1,{alpha});}}
  box(o,a,b,c,fill,stroke,alpha){const P=(i,j,k)=>[o[0]+i*a[0]+j*b[0]+k*c[0],o[1]+i*a[1]+j*b[1]+k*c[1],o[2]+i*a[2]+j*b[2]+k*c[2]];
    const F=[[P(0,0,0),P(1,0,0),P(1,1,0),P(0,1,0)],[P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1)],[P(0,0,0),P(1,0,0),P(1,0,1),P(0,0,1)],[P(0,1,0),P(1,1,0),P(1,1,1),P(0,1,1)],[P(0,0,0),P(0,1,0),P(0,1,1),P(0,0,1)],[P(1,0,0),P(1,1,0),P(1,1,1),P(1,0,1)]];
    this.faces(F.map(pts=>({pts,fill,alpha:alpha==null?.14:alpha,stroke})));}
}
const FIG={};
