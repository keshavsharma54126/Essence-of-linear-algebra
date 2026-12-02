/* Figures for Module 3: Probability, Statistics & Information Theory. Every key starts with "prob". */

/* ---------- shared helpers (prefixed so they can't clash with other modules) ---------- */
// seeded random numbers, so every figure looks the same on every load
function probRng(seed){let a=seed>>>0;return function(){a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function probNormal(r){let u=0;while(u<1e-12)u=r();const v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
function probErf(x){const s=x<0?-1:1;x=Math.abs(x);const t=1/(1+0.3275911*x);
  const y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);return s*y;}
const probPhi=z=>0.5*(1+probErf(z/Math.SQRT2));
const probGpdf=(x,m,s)=>Math.exp(-0.5*((x-m)/s)**2)/(s*Math.sqrt(2*Math.PI));
const probLog2=x=>Math.log(x)/Math.LN2;
const probH=p=>p.reduce((s,x)=>x>0?s-x*probLog2(x):s,0);
const probSci=x=>{if(x===0)return '0';if(x>=0.001&&x<1e4)return fmt(x,4);const e=Math.floor(Math.log10(x));return fmt(x/Math.pow(10,e),3)+' × 10<sup>'+fmt(e,0)+'</sup>';};
// a chart frame inside a Plane: maps data coordinates (x0..x1, y0..y1) to pixels with margins
function probFrame(p,o){
  const m=k=>o[k]==null?{l:46,r:16,t:34,b:30}[k]:o[k];
  const F={o,
    x:x=>m('l')+(x-o.x0)/(o.x1-o.x0)*(p.W-m('l')-m('r')),
    y:y=>p.H-m('b')-(y-o.y0)/(o.y1-o.y0)*(p.H-m('t')-m('b')),
    ix:px=>o.x0+(px-m('l'))/(p.W-m('l')-m('r'))*(o.x1-o.x0),
    iy:py=>o.y0+(p.H-m('b')-py)/(p.H-m('t')-m('b'))*(o.y1-o.y0)};
  F.toPlane=(x,y)=>p.inv(F.x(x),F.y(y));
  F.fromPlane=(X,Y)=>{const q=p.P([X,Y]);return[F.ix(q[0]),F.iy(q[1])];};
  F.axes=(xt,yt,xf,yf)=>{const c=p.ctx,col=p.col;c.save();c.strokeStyle=col.gridaxis;c.lineWidth=1.2;c.beginPath();
    c.moveTo(F.x(o.x0),F.y(Math.max(o.y0,0)));c.lineTo(F.x(o.x1),F.y(Math.max(o.y0,0)));c.moveTo(F.x(o.x0),F.y(o.y0));c.lineTo(F.x(o.x0),F.y(o.y1));c.stroke();
    c.strokeStyle=col.grid;c.lineWidth=1;c.beginPath();(yt||[]).forEach(v=>{c.moveTo(F.x(o.x0),F.y(v));c.lineTo(F.x(o.x1),F.y(v));});c.stroke();c.restore();
    (xt||[]).forEach(v=>p.text(F.x(v),F.y(Math.max(o.y0,0))+14,xf?xf(v):fmt(v),col.muted,{size:11,weight:'500'}));
    (yt||[]).forEach(v=>p.text(F.x(o.x0)-6,F.y(v),yf?yf(v):fmt(v),col.muted,{size:11,weight:'500',align:'right'}));};
  F.curve=(f,a,b,color,lw,opt)=>{opt=opt||{};const c=p.ctx,N=opt.N||300;c.save();c.beginPath();
    for(let i=0;i<=N;i++){const x=a+(b-a)*i/N;const y=clamp(f(x),o.y0-1e3,o.y1+1e3);const X=F.x(x),Y=F.y(y);i?c.lineTo(X,Y):c.moveTo(X,Y);}
    if(opt.fill){c.lineTo(F.x(b),F.y(0));c.lineTo(F.x(a),F.y(0));c.closePath();c.globalAlpha=opt.alpha==null?.25:opt.alpha;c.fillStyle=opt.fill;c.fill();c.globalAlpha=1;}
    else{c.strokeStyle=color;c.lineWidth=lw||2.5;if(opt.dash)c.setLineDash(opt.dash);c.stroke();}c.restore();};
  F.bar=(x,w,h,fill,alpha,stroke)=>{const c=p.ctx,X0=F.x(x-w/2),X1=F.x(x+w/2),Y0=F.y(0),Y1=F.y(h);c.save();
    if(fill){c.globalAlpha=alpha==null?.8:alpha;c.fillStyle=fill;c.fillRect(X0,Math.min(Y0,Y1),X1-X0,Math.abs(Y1-Y0));}
    if(stroke){c.globalAlpha=1;c.strokeStyle=stroke;c.lineWidth=1.5;c.strokeRect(X0,Math.min(Y0,Y1),X1-X0,Math.abs(Y1-Y0));}c.restore();};
  F.vline=(x,color,lw,dash,y0,y1)=>{const c=p.ctx;c.save();c.strokeStyle=color;c.lineWidth=lw||1.5;if(dash)c.setLineDash(dash);c.beginPath();
    c.moveTo(F.x(x),F.y(y0==null?o.y0:y0));c.lineTo(F.x(x),F.y(y1==null?o.y1:y1));c.stroke();c.restore();};
  return F;
}
// change one entry of a probability vector and rescale the others so the total stays 1
function probSetMass(arr,k,h,floor){floor=floor||0;h=clamp(h,floor,1-floor*(arr.length-1));const rest=arr.reduce((s,x,i)=>i===k?s:s+x,0);
  for(let i=0;i<arr.length;i++)if(i!==k)arr[i]=rest>1e-12?arr[i]*(1-h)/rest:(1-h)/(arr.length-1);
  arr[k]=h;if(floor)for(let i=0;i<arr.length;i++)arr[i]=Math.max(arr[i],floor);const s=arr.reduce((a,b)=>a+b,0);for(let i=0;i<arr.length;i++)arr[i]/=s;}
function probSelect(parent,label,options,value,fn){const l=document.createElement('label');const s=document.createElement('span');s.textContent=label;
  const sel=document.createElement('select');options.forEach((o,i)=>{const op=document.createElement('option');op.value=i;op.textContent=o;sel.appendChild(op);});
  sel.value=value;sel.addEventListener('change',()=>fn(+sel.value));l.append(s,sel);parent.appendChild(l);return sel;}

/* ============================== CH1: two dice, events, long-run frequency ============================== */
FIG.probDice=function(fig){
  const EV=[['sum = k',(a,b,k)=>a+b===k],['sum ≥ k',(a,b,k)=>a+b>=k],['doubles',(a,b)=>a===b],['at least one 6',(a,b)=>a===6||b===6],['first die even',a=>a%2===0]];
  const st={ev:0,k:7,n:0,hits:0,hist:[],last:null,auto:false};const rng=probRng(11);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const inA=(a,b)=>EV[st.ev][1](a,b,st.k);
  const reset=()=>{st.n=0;st.hits=0;st.hist=[];st.last=null;};
  const roll=m=>{for(let i=0;i<m&&st.n<5000;i++){const a=1+Math.floor(rng()*6),b=1+Math.floor(rng()*6);st.n++;if(inA(a,b))st.hits++;st.last=[a,b];st.hist.push(st.hits/st.n);}if(st.n>=5000)st.auto=false;};
  const P=new Plane(fig,{range:5,draw:p=>{
    const col=p.col,c=p.ctx;let fav=0;for(let a=1;a<=6;a++)for(let b=1;b<=6;b++)if(inA(a,b))fav++;const pr=fav/36;
    const G=Math.min(p.H-70,p.W*0.44),cs=G/6,gx=40,gy=40;
    p.text(gx+G/2,gy-26,'second die →',col.muted,{size:11});
    p.text(gx-24,gy+G/2,'1st',col.muted,{size:11});
    for(let a=1;a<=6;a++){p.text(gx-10,gy+(a-.5)*cs,String(a),col.muted,{size:11});p.text(gx+(a-.5)*cs,gy-10,String(a),col.muted,{size:11});
      for(let b=1;b<=6;b++){const x=gx+(b-1)*cs,y=gy+(a-1)*cs,on=inA(a,b);
        c.save();c.fillStyle=on?col.v:col.grid;c.globalAlpha=on?.55:1;c.fillRect(x+1.5,y+1.5,cs-3,cs-3);c.restore();
        if(st.last&&st.last[0]===a&&st.last[1]===b){c.save();c.strokeStyle=col.w;c.lineWidth=3;c.strokeRect(x+1,y+1,cs-2,cs-2);c.restore();}
        if(cs>22)p.text(x+cs/2,y+cs/2,String(a+b),on?col.ink:col.muted,{size:Math.min(14,cs*0.4)});}}
    // running frequency chart on the right
    const N=Math.max(50,st.n);const F=probFrame(p,{x0:0,x1:N,y0:0,y1:1,l:gx+G+48,r:14,t:40,b:30});
    F.axes([0,N],[0,0.25,0.5,0.75,1]);
    const cc=p.ctx;cc.save();cc.strokeStyle=col.k;cc.lineWidth=2;cc.setLineDash([6,5]);cc.beginPath();cc.moveTo(F.x(0),F.y(pr));cc.lineTo(F.x(N),F.y(pr));cc.stroke();cc.restore();
    if(st.hist.length){cc.save();cc.strokeStyle=col.w;cc.lineWidth=2;cc.beginPath();const step=Math.max(1,Math.floor(st.hist.length/500));
      for(let i=0;i<st.hist.length;i+=step){const X=F.x(i+1),Y=F.y(st.hist[i]);i?cc.lineTo(X,Y):cc.moveTo(X,Y);}cc.stroke();cc.restore();}
    p.text((F.x(0)+F.x(N))/2,22,'fraction of rolls in the event'.slice(0,p.W<500?17:99),col.muted,{size:11});
    p.text(F.x(N)-4,F.y(pr)-10,'P = '+fmt(pr,3),col.k,{size:12,align:'right'});
    read.innerHTML='Event “<b>'+EV[st.ev][0].replace('k',st.k)+'</b>”: <span class="cv">'+fav+'</span> of 36 equally likely outcomes, so P = '+fav+'/36 = <span class="big">'+fmt(pr,4)+'</span>'+
      '<br>Rolled <b>'+st.n+'</b> times'+(st.last?' (last: '+st.last[0]+' + '+st.last[1]+')':'')+': the event happened '+st.hits+' times, a fraction of <b class="cw">'+(st.n?fmt(st.hits/st.n,4):'—')+'</b>'+
      (st.n?' <span class="muted">(off by '+fmt(Math.abs(st.hits/st.n-pr),4)+')</span>':'');
  }});
  const g=group(ctrl,'Event:');EV.forEach((e,i)=>button(g,e[0],()=>{st.ev=i;reset();P.render();}));
  const g2=group(ctrl);slider(g2,'k',2,12,1,st.k,v=>{st.k=v;reset();P.render();});
  button(g2,'Roll once',()=>{roll(1);P.render();});button(g2,'Roll 100',()=>{roll(100);P.render();},'primary');
  button(g2,'Keep rolling',()=>{st.auto=!st.auto;kick();});button(g2,'Reset',()=>{reset();st.auto=false;P.render();});
  tickers.push({fig,active:()=>st.auto,step:()=>{roll(4);P.render();}});
};

/* ============================== CH2: Bayes population grid ============================== */
FIG.probBayes=function(fig){
  const st={prior:1,sens:90,spec:95,onlyPos:false};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:5,draw:p=>{
    const col=p.col,c=p.ctx,pr=st.prior/100,se=st.sens/100,sp=st.spec/100;
    const S=Math.round(1000*pr),TP=Math.round(S*se),H=1000-S,FP=Math.round(H*(1-sp));
    const cols=40,rows=1000/cols,cs=Math.min((p.W-24)/cols,(p.H-56)/rows),x0=(p.W-cs*cols)/2,y0=14;
    for(let i=0;i<1000;i++){const cI=Math.floor(i/rows),rI=i%rows,sick=i<S,pos=sick?i<TP:(i-S)<FP;
      c.save();c.globalAlpha=pos?1:(st.onlyPos?.06:.22);c.fillStyle=sick?col.j:col.s;c.fillRect(x0+cI*cs+0.8,y0+rI*cs+0.8,cs-1.6,cs-1.6);c.restore();}
    const ly=y0+rows*cs+18;
    p.text(x0,ly,'■ sick',col.j,{size:12,align:'left'});p.text(x0+60,ly,'■ healthy',col.s,{size:12,align:'left'});p.text(x0+cs*cols,ly,'solid = tests positive',col.muted,{size:11,align:'right'});
    const post=pr*se/(pr*se+(1-pr)*(1-sp)),npv=(1-pr)*sp/((1-pr)*sp+pr*(1-se)),lr=se/Math.max(1e-9,1-sp);
    read.innerHTML='Out of 1000 people: <span class="cj">'+S+' sick</span>, of whom '+TP+' test positive; <span style="color:var(--s);font-weight:700">'+H+' healthy</span>, of whom '+FP+' test positive anyway.'+
      '<br>P(sick | positive) = '+TP+' / ('+TP+' + '+FP+') ≈ <span class="big">'+fmt(100*post,1)+'%</span> <span class="muted">(exact formula: '+fmt(100*post,2)+'%)</span>'+
      ' &nbsp; P(healthy | negative) ≈ '+fmt(100*npv,2)+'%'+
      '<br><span class="muted">Odds form: prior odds '+fmt(pr/(1-pr),4)+' × likelihood ratio '+fmt(lr,2)+' = posterior odds '+fmt(pr/(1-pr)*lr,3)+'</span>';
  }});
  const g=group(ctrl);
  slider(g,'prior (% sick)',0.1,50,0.1,st.prior,v=>{st.prior=v;P.render();});
  slider(g,'sensitivity %',50,100,0.5,st.sens,v=>{st.sens=v;P.render();});
  slider(g,'specificity %',50,100,0.5,st.spec,v=>{st.spec=v;P.render();});
  check(group(ctrl),' Fade out the negatives',false,v=>{st.onlyPos=v;P.render();});
};

/* ============================== CH3: binomial histogram ============================== */
FIG.probBinom=function(fig){
  const st={n:10,p:0.5,k:7,emp:null};const rng=probRng(3);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const pmf=(n,p)=>{const out=[];for(let k=0;k<=n;k++){let lc=0;for(let i=1;i<=k;i++)lc+=Math.log(n-k+i)-Math.log(i);
    out.push(p===0?(k===0?1:0):p===1?(k===n?1:0):Math.exp(lc+k*Math.log(p)+(n-k)*Math.log(1-p)));}return out;};
  const P=new Plane(fig,{range:5,draw:p=>{
    const col=p.col,{n}=st,pm=pmf(n,st.p),mx=Math.max(...pm,...(st.emp||[0]));
    const F=probFrame(p,{x0:-0.7,x1:n+0.7,y0:0,y1:mx*1.18+1e-9});
    const yt=[0,mx/2,mx].map(v=>+v.toFixed(3));F.axes([],yt);
    const step=Math.ceil((n+1)/12);for(let k=0;k<=n;k+=step)p.text(F.x(k),F.y(0)+14,String(k),col.muted,{size:11});
    let tail=0;pm.forEach((q,k)=>{const on=k>=st.k;if(on)tail+=q;F.bar(k,0.8,q,on?col.v:col.s,on?.85:.55);});
    if(st.emp)st.emp.forEach((q,k)=>{if(q<=0)return;const c=p.ctx;c.save();c.fillStyle=col.w;c.beginPath();c.arc(F.x(k),F.y(q),3.5,0,7);c.fill();c.restore();});
    const mu=n*st.p,sd=Math.sqrt(n*st.p*(1-st.p));F.vline(mu,col.k,2,[6,4]);
    const yb=mx*1.08;const c=p.ctx;c.save();c.strokeStyle=col.k;c.lineWidth=2;c.beginPath();c.moveTo(F.x(mu-sd),F.y(yb));c.lineTo(F.x(mu+sd),F.y(yb));c.stroke();c.restore();
    p.text(F.x(mu),F.y(yb)-10,'mean ± 1 sd',col.k,{size:11});
    read.innerHTML='X ~ Binomial(n = '+n+', p = '+fmt(st.p)+'): the number of successes in '+n+' independent tries.'+
      '<br>P(X ≥ <b class="cv">'+st.k+'</b>) = <span class="big">'+fmt(tail,4)+'</span> &nbsp; mean np = <b>'+fmt(mu,3)+'</b>, variance np(1−p) = '+fmt(sd*sd,3)+', sd = '+fmt(sd,3)+
      (st.emp?'<br><span class="cw">●</span> = fraction of 500 simulated experiments that gave each count':'');
  }});
  const g=group(ctrl);
  const kS=slider(g,'k (tail starts at)',0,60,1,st.k,v=>{st.k=Math.min(v,st.n);P.render();});
  slider(g,'n',1,60,1,st.n,v=>{st.n=v;st.emp=null;if(st.k>v){st.k=v;kS.set(v);}P.render();});
  slider(g,'p',0,1,0.01,st.p,v=>{st.p=v;st.emp=null;P.render();});
  button(group(ctrl),'Simulate 500 experiments',()=>{const cnt=new Array(st.n+1).fill(0);for(let e=0;e<500;e++){let s=0;for(let i=0;i<st.n;i++)if(rng()<st.p)s++;cnt[s]++;}st.emp=cnt.map(x=>x/500);P.render();},'primary');
};

/* ============================== CH4: expectation as a balance point ============================== */
FIG.probBalance=function(fig){
  const PRE={Uniform:[1,1,1,1,1,1,1],Skewed:[8,6,4,2,1,0.5,0.3],'Two lumps':[4,5,0.4,0.2,0.4,5,4],'Point mass':[0.001,0.001,0.001,1,0.001,0.001,0.001]};
  const norm=a=>{const s=a.reduce((x,y)=>x+y,0);return a.map(x=>x/s);};
  const st={p:norm(PRE.Skewed),f:1};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const stats=()=>{const m=st.p.reduce((s,q,k)=>s+q*k,0),v=st.p.reduce((s,q,k)=>s+q*(k-m)**2,0);return[m,v];};
  let F=null;
  const P=new Plane(fig,{range:5,hint:'drag the bar tops or the triangle',draw:p=>{
    const col=p.col,c=p.ctx,[m,v]=stats(),sd=Math.sqrt(v);
    F=probFrame(p,{x0:-0.8,x1:6.8,y0:-0.42,y1:1.1,b:24});
    F.axes([],[0,0.5,1]);for(let k=0;k<=6;k++)p.text(F.x(k),F.y(0)+12,String(k),col.muted,{size:11});
    st.p.forEach((q,k)=>{F.bar(k,0.62,q,col.s,.7);p.text(F.x(k),F.y(q)-22,fmt(q,2),col.ink2,{size:11});});
    // beam tilts according to the torque about the fulcrum
    const tq=st.p.reduce((s,q,k)=>s+q*(k-st.f),0),ang=clamp(-tq*0.22,-0.32,0.32),yb=F.y(-0.25),xf=F.x(st.f),half=(F.x(6.6)-F.x(-0.6))/2;
    c.save();c.translate(xf,yb);c.rotate(ang);c.strokeStyle=col.ink2;c.lineWidth=5;c.lineCap='round';c.beginPath();c.moveTo(F.x(-0.6)-xf,0);c.lineTo(F.x(6.6)-xf,0);c.stroke();
    st.p.forEach((q,k)=>{const x=F.x(k)-xf;c.fillStyle=col.s;c.globalAlpha=.85;const r=3+14*Math.sqrt(q);c.beginPath();c.arc(x,-r-3,r,0,7);c.fill();});c.restore();
    const bal=Math.abs(tq)<0.02;
    c.save();c.fillStyle=bal?col.good:col.v;c.beginPath();c.moveTo(xf,yb+3);c.lineTo(xf-11,yb+22);c.lineTo(xf+11,yb+22);c.closePath();c.fill();c.restore();
    F.vline(m,col.k,1.6,[5,4],0,1.02);p.text(F.x(m),F.y(1.02)-8,'μ = '+fmt(m,2),col.k,{size:12});
    const yv=0.93;c.save();c.strokeStyle=col.w;c.lineWidth=2.5;c.beginPath();c.moveTo(F.x(m-sd),F.y(yv));c.lineTo(F.x(m+sd),F.y(yv));c.stroke();c.restore();
    p.text(F.x(m+sd)+6,F.y(yv),'σ',col.w,{size:13,align:'left'});
    read.innerHTML='E[X] = Σ x·p(x) = '+st.p.map((q,k)=>k+'·'+fmt(q,2)).join(' + ')+' = <span class="big">'+fmt(m,3)+'</span>'+
      '<br>Var(X) = Σ (x − μ)²·p(x) = <b>'+fmt(v,3)+'</b>, &nbsp; σ = √Var = <b class="cw">'+fmt(sd,3)+'</b>'+
      '<br>Fulcrum at '+fmt(st.f,2)+': '+(bal?'<span class="good">balanced, the fulcrum is at the mean</span>':'<span class="warn">the beam tips '+(tq>0?'right':'left')+' (torque Σ p(x)(x − fulcrum) = '+fmt(tq,3)+')</span>');
  }});
  for(let k=0;k<7;k++)P.handles.push({get:()=>F?F.toPlane(k,st.p[k]):[0,0],set:(X,Y)=>{if(!F)return;probSetMass(st.p,k,clamp(F.fromPlane(X,Y)[1],0,0.98),0.0005);},color:'s',snap:false});
  P.handles.push({get:()=>F?F.toPlane(st.f,-0.33):[0,0],set:(X,Y)=>{if(!F)return;st.f=clamp(F.fromPlane(X,Y)[0],-0.5,6.5);},color:'v',snap:false,start:()=>{cancel&&cancel();}});
  const g=group(ctrl,'Presets:');Object.keys(PRE).forEach(k=>button(g,k,()=>{st.p=norm(PRE[k]);P.render();}));
  button(group(ctrl),'Balance it',()=>{cancel&&cancel();const f0=st.f,m=stats()[0];cancel=tween(900,t=>{st.f=f0+(m-f0)*t;P.render();});},'primary');
};

/* ============================== CH5: Gaussian with area under the curve ============================== */
FIG.probGauss=function(fig){
  const st={mu:0,s:1,a:-1,b:1,std:false};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');let F=null;
  const P=new Plane(fig,{range:5,hint:'drag the two ends of the shaded interval',draw:p=>{
    const col=p.col,{mu,s}=st,pk=1/(s*Math.sqrt(2*Math.PI)),y1=Math.max(0.5,pk*1.12);
    F=probFrame(p,{x0:-6,x1:6,y0:0,y1});F.axes([-6,-4,-2,0,2,4,6],[0,+(y1/2).toFixed(2),+y1.toFixed(2)]);
    const a=Math.min(st.a,st.b),b=Math.max(st.a,st.b);
    F.curve(x=>probGpdf(x,mu,s),a,b,null,0,{fill:col.v,alpha:.35});
    if(st.std)F.curve(x=>probGpdf(x,0,1),-6,6,col.muted,1.8,{dash:[6,5]});
    F.curve(x=>probGpdf(x,mu,s),-6,6,col.v,3);
    F.vline(mu,col.k,1.5,[5,4],0,pk);p.text(F.x(mu),F.y(pk)-12,'μ',col.k,{size:13});
    const area=probPhi((b-mu)/s)-probPhi((a-mu)/s);
    p.text(F.x((a+b)/2),F.y(Math.min(pk*0.4,y1*0.3)),fmt(100*area,1)+'%',col.ink,{size:15,weight:'700'});
    read.innerHTML='X ~ 𝒩(μ = '+fmt(mu)+', σ² = '+fmt(s*s,3)+'), peak height 1/(σ√(2π)) = '+fmt(pk,3)+
      '<br>P('+fmt(a)+' ≤ X ≤ '+fmt(b)+') = area = <span class="big">'+fmt(area,4)+'</span>'+
      ' &nbsp; <span class="muted">in z-scores: from '+fmt((a-mu)/s)+'σ to '+fmt((b-mu)/s)+'σ</span>';
  }});
  P.handles.push({get:()=>F?F.toPlane(st.a,0):[0,0],set:(X,Y)=>{st.a=clamp(F.fromPlane(X,Y)[0],-6,6);},color:'v',snap:false},
                 {get:()=>F?F.toPlane(st.b,0):[0,0],set:(X,Y)=>{st.b=clamp(F.fromPlane(X,Y)[0],-6,6);},color:'v',snap:false});
  const g=group(ctrl);
  slider(g,'μ',-3,3,0.1,st.mu,v=>{st.mu=v;P.render();});slider(g,'σ',0.3,3,0.05,st.s,v=>{st.s=v;P.render();});
  const g2=group(ctrl,'Interval:');[1,2,3].forEach(k=>button(g2,'μ ± '+k+'σ',()=>{st.a=st.mu-k*st.s;st.b=st.mu+k*st.s;P.render();}));
  check(g2,' Show 𝒩(0, 1) for comparison',false,v=>{st.std=v;P.render();});
};

/* ============================== CH6: central limit theorem ============================== */
FIG.probCLT=function(fig){
  const xs=[...Array(11)].map((_,i)=>i/10);const nrm=a=>{const s=a.reduce((x,y)=>x+y,0);return a.map(x=>x/s);};
  const SRC=[['Uniform',nrm(xs.map(()=>1))],['Skewed',nrm(xs.map((_,i)=>Math.pow(0.6,i)))],['Coin (0 or 1)',nrm(xs.map((_,i)=>i===0?0.7:i===10?0.3:0))],['Two bumps',nrm(xs.map((_,i)=>[2,5,2,0.2,0.2,0.2,0.2,0.2,2,5,2][i]))]];
  const st={src:1,n:5,run:false,means:[]};const rng=probRng(5);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cdf=()=>{const p=SRC[st.src][1],c=[];let s=0;p.forEach(q=>{s+=q;c.push(s);});return c;};
  const draw1=c=>{const u=rng();let i=0;while(i<10&&u>c[i])i++;return i;};
  const add=m=>{const c=cdf();for(let j=0;j<m&&st.means.length<20000;j++){let s=0;for(let i=0;i<st.n;i++)s+=draw1(c);st.means.push(s);}if(st.means.length>=20000)st.run=false;};
  const P=new Plane(fig,{range:5,draw:p=>{
    const col=p.col,src=SRC[st.src][1],mu=src.reduce((s,q,i)=>s+q*xs[i],0),v=src.reduce((s,q,i)=>s+q*(xs[i]-mu)**2,0),n=st.n,sdn=Math.sqrt(v/n);
    const m=Math.max(1,Math.ceil(n/8)),w=m/(10*n),nb=Math.floor(10*n/m)+1,cnt=new Array(nb).fill(0);
    st.means.forEach(s=>cnt[Math.floor(s/m)]++);const N=st.means.length,dens=cnt.map(c=>N?c/(N*w):0);
    const pk=1/(sdn*Math.sqrt(2*Math.PI)),y1=Math.max(pk,...dens)*1.12;
    const F=probFrame(p,{x0:-0.04,x1:1.04,y0:0,y1});F.axes([0,0.25,0.5,0.75,1],[]);
    dens.forEach((d,b)=>{if(d>0){const left=b*m/(10*n);F.bar(left+(m-1)/(20*n),w*0.92,d,col.s,.6);}});
    F.curve(x=>probGpdf(x,mu,sdn),-0.04,1.04,col.v,2.5);F.vline(mu,col.k,1.4,[5,4]);
    // the source distribution, as a small inset
    const c=p.ctx,ix=p.W-150,iy=40,iw=130,ih=46,mx=Math.max(...src);c.save();c.fillStyle=col.canvas;c.globalAlpha=.85;c.fillRect(ix-6,iy-22,iw+12,ih+30);c.restore();
    p.text(ix+iw/2,iy-12,'one draw looks like:',col.muted,{size:11});
    src.forEach((q,i)=>{c.save();c.fillStyle=col.w;c.globalAlpha=.8;const h=ih*q/mx;c.fillRect(ix+i*iw/11+1,iy+ih-h,iw/11-2,h);c.restore();});
    read.innerHTML='Each sample = the <b>mean of n = '+n+'</b> draws from the “'+SRC[st.src][0]+'” distribution (μ = '+fmt(mu,3)+', σ = '+fmt(Math.sqrt(v),3)+').'+
      '<br><b>'+N+'</b> sample means so far. <span class="cv">Gold curve</span>: the CLT prediction 𝒩(μ, σ²/n), with sd σ/√n = <b>'+fmt(sdn,4)+'</b>'+
      (N>1?' &nbsp; measured sd of the means: <b>'+fmt(Math.sqrt(st.means.reduce((s,x)=>s+(x/(10*n)-mu)**2,0)/N),4)+'</b>':'');
  }});
  const g=group(ctrl,'Draw from:');const sel=probSelect(g,'',SRC.map(s=>s[0]),st.src,v=>{st.src=v;st.means=[];P.render();});
  slider(g,'n (draws averaged)',1,50,1,st.n,v=>{st.n=v;st.means=[];P.render();});
  const g2=group(ctrl);button(g2,'▶ Run / pause',()=>{st.run=!st.run;kick();},'primary');button(g2,'+1000 now',()=>{add(1000);P.render();});button(g2,'Clear',()=>{st.means=[];st.run=false;P.render();});
  tickers.push({fig,active:()=>st.run,step:()=>{add(60);P.render();}});
  add(1500);
};

/* ============================== CH7: covariance ellipse and its eigenvectors ============================== */
FIG.probEllipse=function(fig){
  const st={mu:[0,0],u:[1.8,1.1],b:0.7,pts:true};const r=probRng(17);const Z=[...Array(400)].map(()=>[probNormal(r),probNormal(r)]);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const geom=()=>{const L=Math.max(0.15,V.norm(st.u)),e1=V.sc(st.u,1/L),e2=[-e1[1],e1[0]];return{L,e1,e2};};
  const sigma=()=>{const{L,e1,e2}=geom(),l1=L*L,l2=st.b*st.b;return[l1*e1[0]*e1[0]+l2*e2[0]*e2[0],l1*e1[0]*e1[1]+l2*e2[0]*e2[1],l1*e1[1]*e1[0]+l2*e2[1]*e2[0],l1*e1[1]*e1[1]+l2*e2[1]*e2[1]];};
  let mi=null;
  const P=new Plane(fig,{range:4.2,hint:'drag the centre and the two axis tips',draw:p=>{
    const col=p.col,{L,e1,e2}=geom(),mu=st.mu,S=sigma();p.bg();
    if(st.pts)Z.forEach(z=>p.dot(V.add(mu,V.add(V.sc(e1,L*z[0]),V.sc(e2,st.b*z[1]))),col.s,2.2,.55));
    [1,2].forEach(k=>{const pts=[];for(let i=0;i<=80;i++){const t=i/80*2*Math.PI;pts.push(V.add(mu,V.add(V.sc(e1,k*L*Math.cos(t)),V.sc(e2,k*st.b*Math.sin(t)))));}
      p.poly(pts,k===1?col.fill:null,col.v,k===1?2.5:1.5,1,k===2?[6,5]:null);});
    p.arrow(mu,V.add(mu,V.sc(e1,L)),col.i,3.2,'√λ₁ v₁');p.arrow(mu,V.add(mu,V.sc(e2,st.b)),col.j,3.2,'√λ₂ v₂');
    const rho=S[1]/Math.sqrt(S[0]*S[3]);
    read.innerHTML='Σ = '+mat([[S[0],S[1]],[S[2],S[3]]])+' &nbsp; μ = '+vs(mu)+' &nbsp; correlation ρ = '+fmt(rho,3)+
      '<br>Eigenvalues of Σ: <span class="ci">λ₁ = '+fmt(L*L,3)+'</span>, <span class="cj">λ₂ = '+fmt(st.b*st.b,3)+'</span> (variances along the axes); eigenvectors <span class="ci">v₁ = '+vs(e1)+'</span>, <span class="cj">v₂ = '+vs(e2)+'</span>'+
      '<br><span class="muted">The solid ellipse is 1 standard deviation out in every direction (Mahalanobis distance 1), the dashed one 2. det Σ = λ₁λ₂ = '+fmt(L*L*st.b*st.b,3)+'</span>';
    if(mi)mi.set(S);
  }});
  P.handles.push({get:()=>st.mu,set:(x,y)=>{st.mu=[x,y];},color:'ink',snap:false},
    {get:()=>V.add(st.mu,st.u),set:(x,y)=>{st.u=V.sub([x,y],st.mu);if(V.norm(st.u)<0.15)st.u=V.sc(geom().e1,0.15);},color:'i',snap:false},
    {get:()=>V.add(st.mu,V.sc(geom().e2,st.b)),set:(x,y)=>{st.b=clamp(Math.abs(V.dot(V.sub([x,y],st.mu),geom().e2)),0.12,3.5);},color:'j',snap:false});
  const g=group(ctrl,'Type Σ:');
  mi=matInput(g,2,2,sigma(),v=>{const a=v[0],b=(v[1]+v[2])/2,d=v[3],tr=a+d,det=a*d-b*b,disc=Math.sqrt(Math.max(0,tr*tr/4-det)),l1=tr/2+disc,l2=tr/2-disc;
    if(l2<0.0144||!isFinite(l1))return;let e=Math.abs(b)>1e-9?[l1-d,b]:(a>=d?[1,0]:[0,1]);e=V.sc(e,1/V.norm(e));st.u=V.sc(e,Math.sqrt(l1));st.b=Math.sqrt(l2);P.render();});
  const g2=group(ctrl);check(g2,' Show 400 samples',true,v=>{st.pts=v;P.render();});
  [['Round',[1.2,0],1.2],['Correlated',[1.8,1.1],0.7],['Anti-correlated',[1.6,-1.6],0.5],['Axis-aligned',[2.2,0],0.8]].forEach(([n,u,b])=>button(g2,n,()=>{st.u=u.slice();st.b=b;P.render();}));
};

/* ============================== CH8: likelihood of coin flips ============================== */
FIG.probLik=function(fig){
  const st={h:7,t:3,th:0.5,log:false};const rng=probRng(8);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');let F=null,hS=null,tS=null;
  const ll=th=>(st.h?st.h*Math.log(th):0)+(st.t?st.t*Math.log(1-th):0);
  const P=new Plane(fig,{range:5,hint:'drag the gold point along the curve',draw:p=>{
    const col=p.col,n=st.h+st.t,mle=n?st.h/n:null,llm=n?ll(clamp(mle,1e-9,1-1e-9)):0;
    const f=th=>st.log?Math.max(-12,ll(th)-llm):Math.exp(ll(th)-llm);
    F=probFrame(p,{x0:0,x1:1,y0:st.log?-12:0,y1:st.log?0.8:1.12,l:52,t:40});
    F.axes([0,0.2,0.4,0.6,0.8,1],st.log?[-12,-8,-4,0]:[0,0.5,1]);
    F.curve(f,0.0005,0.9995,col.s,3,{N:400});
    if(n)F.vline(mle,col.k,1.6,[5,4]);if(n)p.text(F.x(mle),F.y(F.o.y1)+12,'MLE θ̂ = '+fmt(mle,3),col.k,{size:12});
    p.dot(F.toPlane(st.th,f(st.th)),col.v,4);
    p.text(F.x(1),14,'θ = chance of heads →',col.muted,{size:11,align:'right'});
    const L=Math.exp(ll(st.th));
    read.innerHTML='Data: <b>'+st.h+' heads, '+st.t+' tails</b>. &nbsp; L(θ) = θ<sup>'+st.h+'</sup> (1 − θ)<sup>'+st.t+'</sup>'+
      '<br>At θ = <b class="cv">'+fmt(st.th,3)+'</b>: L = '+probSci(L)+', log L = '+fmt(ll(st.th),3)+(n?', which is '+fmt(Math.exp(ll(st.th)-llm),3)+' × the maximum':'')+
      '<br>'+(n?'Maximum at θ̂ = heads / flips = '+st.h+'/'+n+' = <span class="big">'+fmt(mle,3)+'</span>':'<span class="warn">No data yet: every θ explains “nothing” equally well.</span>')+
      ' <span class="muted">(curve is scaled so its peak is '+(st.log?'0':'1')+')</span>';
  }});
  P.handles.push({get:()=>{if(!F)return[0,0];const n=st.h+st.t,llm=n?ll(clamp(st.h/n,1e-9,1-1e-9)):0;const y=st.log?Math.max(-12,ll(st.th)-llm):Math.exp(ll(st.th)-llm);return F.toPlane(st.th,y);},
    set:(X,Y)=>{st.th=clamp(F.fromPlane(X,Y)[0],0.001,0.999);},color:'v',snap:false});
  const g=group(ctrl);hS=slider(g,'heads',0,40,1,st.h,v=>{st.h=v;P.render();});tS=slider(g,'tails',0,40,1,st.t,v=>{st.t=v;P.render();});
  const g2=group(ctrl);button(g2,'Flip a coin with true θ = 0.3',()=>{if(rng()<0.3)st.h=Math.min(40,st.h+1);else st.t=Math.min(40,st.t+1);hS.set(st.h);tS.set(st.t);P.render();},'primary');
  button(g2,'Clear data',()=>{st.h=0;st.t=0;hS.set(0);tS.set(0);P.render();});check(g2,' Log-likelihood',false,v=>{st.log=v;P.render();});
};

/* ============================== CH9: prior × likelihood → posterior ============================== */
FIG.probPost=function(fig){
  const st={a:4,b:4,h:9,t:1};const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:5,draw:p=>{
    const col=p.col,N=400,th=[...Array(N+1)].map((_,i)=>Math.min(0.9995,Math.max(0.0005,i/N)));
    const mk=f=>{const lv=th.map(f),mx=Math.max(...lv),e=lv.map(x=>Math.exp(x-mx)),s=e.reduce((a,b)=>a+b,0)/N;return e.map(x=>x/s);};
    const pri=mk(t=>(st.a-1)*Math.log(t)+(st.b-1)*Math.log(1-t)),lik=mk(t=>st.h*Math.log(t)+st.t*Math.log(1-t)),post=mk(t=>(st.a-1+st.h)*Math.log(t)+(st.b-1+st.t)*Math.log(1-t));
    const y1=Math.min(14,Math.max(...pri,...lik,...post))*1.1;const F=probFrame(p,{x0:0,x1:1,y0:0,y1});
    F.axes([0,0.25,0.5,0.75,1],[0,Math.round(y1/2),Math.floor(y1)]);
    const curve=(arr,color,lw,o)=>F.curve(x=>arr[Math.round(x*N)],0,1,color,lw,Object.assign({N},o||{}));
    curve(post,null,0,{fill:col.v,alpha:.28});curve(pri,col.w,2.2,{dash:[7,5]});curve(lik,col.s,2.2,{dash:[2,4]});curve(post,col.v,3);
    const n=st.h+st.t,mle=n?st.h/n:null,A=st.a+st.h,B=st.b+st.t,map=(A-1)/(A+B-2),pm=A/(A+B);
    if(n)F.vline(mle,col.s,1.5,[3,3]);F.vline(map,col.v,1.5,[6,4]);
    const lx=F.x(0.02);p.text(lx,F.y(y1)-14,'— — prior',col.w,{size:12,align:'left'});p.text(lx+80,F.y(y1)-14,'· · · likelihood',col.s,{size:12,align:'left'});p.text(lx+190,F.y(y1)-14,'—— posterior',col.v,{size:12,align:'left'});
    read.innerHTML='Prior Beta('+fmt(st.a)+', '+fmt(st.b)+') &nbsp;×&nbsp; data '+st.h+' heads, '+st.t+' tails &nbsp;→&nbsp; posterior Beta('+fmt(A)+', '+fmt(B)+')'+
      '<br>MLE (data only) = '+(n?'<b style="color:var(--s);font-weight:700">'+fmt(mle,3)+'</b>':'—')+' &nbsp; MAP (posterior peak) = (h + a − 1)/(n + a + b − 2) = <span class="big">'+fmt(map,3)+'</span> &nbsp; posterior mean = '+fmt(pm,3)+
      '<br><span class="muted">The prior acts like '+fmt(st.a-1)+' imaginary heads and '+fmt(st.b-1)+' imaginary tails added to the data.</span>';
  }});
  const g=group(ctrl,'Prior:');slider(g,'a',1,20,0.5,st.a,v=>{st.a=v;P.render();});slider(g,'b',1,20,0.5,st.b,v=>{st.b=v;P.render();});
  const g2=group(ctrl,'Data:');slider(g2,'heads',0,60,1,st.h,v=>{st.h=v;P.render();});slider(g2,'tails',0,60,1,st.t,v=>{st.t=v;P.render();});
};

/* ============================== CH9: L2 vs L1 penalties ============================== */
FIG.probPenalty=function(fig){
  const st={a:1.5,lam:1};const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');let F=null;
  const P=new Plane(fig,{range:5,hint:'drag the teal point: where the data alone would put w',draw:p=>{
    const col=p.col,{a,lam}=st;F=probFrame(p,{x0:-3.5,x1:3.5,y0:0,y1:10});F.axes([-3,-2,-1,0,1,2,3],[0,5,10]);
    const L2=w=>(w-a)**2+lam*w*w,L1=w=>(w-a)**2+lam*Math.abs(w);
    const w2=a/(1+lam),w1=Math.sign(a)*Math.max(0,Math.abs(a)-lam/2);
    F.curve(w=>(w-a)**2,-3.5,3.5,col.muted,1.5,{dash:[3,4]});F.curve(L2,-3.5,3.5,col.k,2.8);F.curve(L1,-3.5,3.5,col.v,2.8);
    p.dot(F.toPlane(w2,L2(w2)),col.k,6);p.dot(F.toPlane(w1,L1(w1)),col.v,6);
    p.text(F.x(-3.4),F.y(8.9),p.W<500?'—— L2: + λw²':'—— (w − w_data)² + λw²   (Gaussian prior, L2)',col.k,{size:12,align:'left'});
    p.text(F.x(-3.4),F.y(8.0),p.W<500?'—— L1: + λ|w|':'—— (w − w_data)² + λ|w|   (Laplace prior, L1)',col.v,{size:12,align:'left'});
    read.innerHTML='Data alone: w = <b style="color:var(--s);font-weight:700">'+fmt(a,3)+'</b>. &nbsp; With L2 (ridge): w = w_data/(1 + λ) = <b class="ck">'+fmt(w2,3)+'</b> &nbsp; With L1 (lasso): w = <b class="cv">'+fmt(w1,3)+'</b>'+
      (w1===0?' <span class="good">exactly zero!</span>':'')+'<br><span class="muted">L1 snaps w to 0 whenever |w_data| ≤ λ/2 = '+fmt(lam/2,3)+'. L2 only ever shrinks it by a factor.</span>';
  }});
  P.handles.push({get:()=>F?F.toPlane(st.a,0):[0,0],set:(X,Y)=>{st.a=clamp(F.fromPlane(X,Y)[0],-3.2,3.2);},color:'s',snap:false});
  slider(group(ctrl),'λ (strength of the prior)',0,4,0.05,st.lam,v=>{st.lam=v;P.render();});
};

/* ============================== CH10: entropy of a categorical distribution ============================== */
FIG.probEntropy=function(fig){
  const st={K:4,p:[0.5,0.25,0.125,0.125]};const rng=probRng(21);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');let F=null;
  const P=new Plane(fig,{range:5,hint:'drag the bar tops',draw:p=>{
    const col=p.col,K=st.K;F=probFrame(p,{x0:-0.6,x1:K-0.4,y0:0,y1:1.18});F.axes([],[0,0.5,1]);
    st.p.forEach((q,k)=>{F.bar(k,0.62,q,col.k,.65);p.text(F.x(k),F.y(0)+13,String.fromCharCode(65+k),col.muted,{size:12});
      const b=q>0?-probLog2(q):Infinity;p.text(F.x(k),F.y(q)-36,fmt(q,3),col.ink,{size:12});p.text(F.x(k),F.y(q)-21,isFinite(b)?fmt(b,2)+(Math.abs(b-1)<0.005?' bit':' bits'):'∞',col.w,{size:11});});
    const H=probH(st.p),Hm=probLog2(K);
    read.innerHTML='Entropy H = −Σ p log₂ p = <span class="big">'+fmt(H,3)+' bits</span> &nbsp; (maximum for '+K+' outcomes: log₂ '+K+' = '+fmt(Hm,3)+' bits, reached when all are equally likely)'+
      '<br><span class="cw">Purple</span> labels: the surprise −log₂ p of each outcome. Entropy is the average surprise, weighted by how often each outcome happens.';
  }});
  for(let k=0;k<8;k++)P.handles.push({hidden:()=>k>=st.K,get:()=>F&&k<st.K?F.toPlane(k,st.p[k]):[0,0],set:(X,Y)=>{if(!F||k>=st.K)return;probSetMass(st.p,k,clamp(F.fromPlane(X,Y)[1],0,1));},color:'k',snap:false});
  const g=group(ctrl);slider(g,'outcomes',2,8,1,st.K,v=>{st.K=v;st.p=new Array(v).fill(1/v);P.render();});
  const g2=group(ctrl,'Set:');button(g2,'Uniform',()=>{st.p=new Array(st.K).fill(1/st.K);P.render();});
  button(g2,'Peaked',()=>{const a=[...Array(st.K)].map((_,i)=>Math.pow(0.25,i));const s=a.reduce((x,y)=>x+y,0);st.p=a.map(x=>x/s);P.render();});
  button(g2,'Certain',()=>{st.p=new Array(st.K).fill(0);st.p[0]=1;P.render();});
  button(g2,'Random',()=>{const a=[...Array(st.K)].map(()=>rng());const s=a.reduce((x,y)=>x+y,0);st.p=a.map(x=>x/s);P.render();});
};

/* ============================== CH11: KL divergence between two distributions ============================== */
FIG.probKL=function(fig){
  const st={P:[0.4,0.3,0.15,0.1,0.05],Q:[0.2,0.2,0.2,0.2,0.2]};const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');let F=null;
  const KL=(a,b)=>a.reduce((s,x,i)=>x>0?s+x*probLog2(x/b[i]):s,0),CE=(a,b)=>a.reduce((s,x,i)=>x>0?s-x*probLog2(b[i]):s,0);
  const P=new Plane(fig,{range:5,hint:'drag the gold (p) and purple (q) bar tops',draw:p=>{
    const col=p.col;F=probFrame(p,{x0:-0.6,x1:4.6,y0:0,y1:1.08});F.axes([],[0,0.5,1]);
    for(let k=0;k<5;k++){F.bar(k-0.17,0.32,st.P[k],col.v,.75);F.bar(k+0.17,0.32,st.Q[k],col.w,.6);p.text(F.x(k),F.y(0)+13,'outcome '+(k+1),col.muted,{size:11});}
    const kpq=KL(st.P,st.Q),kqp=KL(st.Q,st.P);
    read.innerHTML='<span class="cv">H(p)</span> = '+fmt(probH(st.P),3)+' bits &nbsp; cross-entropy H(p, q) = −Σ p log₂ q = '+fmt(CE(st.P,st.Q),3)+' bits'+
      '<br>D<sub>KL</sub>(<span class="cv">p</span> ‖ <span class="cw">q</span>) = H(p, q) − H(p) = <span class="big">'+fmt(kpq,3)+'</span> bits &nbsp; but D<sub>KL</sub>(<span class="cw">q</span> ‖ <span class="cv">p</span>) = <span class="big">'+fmt(kqp,3)+'</span> bits'+
      (Math.abs(kpq-kqp)>0.005?' <span class="muted">(not the same: KL is not symmetric)</span>':'');
  }});
  for(let k=0;k<5;k++){P.handles.push({get:()=>F?F.toPlane(k-0.17,st.P[k]):[0,0],set:(X,Y)=>{probSetMass(st.P,k,clamp(F.fromPlane(X,Y)[1],0,1),0.002);},color:'v',snap:false},
    {get:()=>F?F.toPlane(k+0.17,st.Q[k]):[0,0],set:(X,Y)=>{probSetMass(st.Q,k,clamp(F.fromPlane(X,Y)[1],0,1),0.002);},color:'w',snap:false});}
  const g=group(ctrl);button(g,'Swap p and q',()=>{const t=st.P;st.P=st.Q;st.Q=t;P.render();});button(g,'Make q = p',()=>{st.Q=st.P.slice();P.render();},'primary');
  button(g,'q nearly misses outcome 1',()=>{probSetMass(st.Q,0,0.002,0.002);P.render();});
  button(g,'Reset',()=>{st.P=[0.4,0.3,0.15,0.1,0.05];st.Q=[0.2,0.2,0.2,0.2,0.2];P.render();});
};

/* ============================== CH12: softmax with temperature, sampling and the loss ============================== */
FIG.probSoftmax=function(fig){
  const TOK=['cat','dog','mat','sat','the','ran'];
  const st={z:[2.5,1.6,0.8,0.2,-0.5,-1.5],T:1,target:0,counts:null};const rng=probRng(12);
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');let F1=null;
  const sm=()=>{const s=st.z.map(x=>x/st.T),m=Math.max(...s),e=s.map(x=>Math.exp(x-m)),t=e.reduce((a,b)=>a+b,0);return e.map(x=>x/t);};
  const P=new Plane(fig,{range:5,hint:'drag the logits (top)',draw:p=>{
    const col=p.col,q=sm(),half=p.H/2;
    F1=probFrame(p,{x0:-0.6,x1:5.6,y0:-4,y1:4,t:28,b:half+8});F1.axes([],[-4,0,4]);
    const F2=probFrame(p,{x0:-0.6,x1:5.6,y0:0,y1:1,t:half+22,b:26});F2.axes([],[0,0.5,1]);
    p.text(F1.x(5.6),14,'logits z (scores)',col.muted,{size:11,align:'right'});p.text(F2.x(-0.55),half+12,'probabilities softmax(z / T)',col.muted,{size:11,align:'left'});
    for(let k=0;k<6;k++){F1.bar(k,0.5,st.z[k],col.k,.55);F2.bar(k,0.5,q[k],k===st.target?col.v:col.s,.75);
      p.text(F2.x(k),F2.y(0)+13,TOK[k],k===st.target?col.v:col.muted,{size:12,weight:k===st.target?'700':'500'});p.text(F2.x(k),F2.y(q[k])-10,fmt(q[k],3),col.ink2,{size:11});
      if(st.counts)p.dot(F2.toPlane(k,st.counts[k]/200),col.w,4);}
    const H=-q.reduce((s,x)=>x>0?s+x*Math.log(x):s,0),loss=-Math.log(q[st.target]);
    read.innerHTML='Temperature T = <b>'+fmt(st.T)+'</b>: '+(st.T<0.35?'nearly greedy, almost always the top token':st.T>1.6?'flattened, more random':'sampling roughly as trained')+
      '. Entropy of the next-token distribution = '+fmt(H,3)+' nats.'+
      '<br>If the true next token is “<b class="cv">'+TOK[st.target]+'</b>”, the cross-entropy loss is −ln q = −ln '+fmt(q[st.target],4)+' = <span class="big">'+fmt(loss,3)+'</span>'+
      (st.counts?'<br><span class="cw">●</span> = fraction of 200 sampled tokens: '+TOK.map((t,k)=>t+' '+st.counts[k]).join(', '):'');
  }});
  for(let k=0;k<6;k++)P.handles.push({get:()=>F1?F1.toPlane(k,st.z[k]):[0,0],set:(X,Y)=>{st.z[k]=clamp(F1.fromPlane(X,Y)[1],-4,4);st.counts=null;},color:'k',snap:false});
  const g=group(ctrl);slider(g,'temperature T',0.05,3,0.05,st.T,v=>{st.T=v;st.counts=null;P.render();});
  probSelect(g,'true next token',TOK,st.target,v=>{st.target=v;P.render();});
  button(group(ctrl),'Sample 200 tokens',()=>{const q=sm(),c=new Array(6).fill(0);for(let i=0;i<200;i++){let u=rng(),k=0;while(k<5&&u>q[k]){u-=q[k];k++;}c[k]++;}st.counts=c;P.render();},'primary');
};
