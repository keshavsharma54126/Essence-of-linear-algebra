/* Figures for Module 6: Deep Learning & Transformer Math. Keys are prefixed "dl". */
/* ---------- small helpers shared by the figures below ---------- */
function dlRng(seed){let s=seed>>>0||1;return()=>{s=(s+0x6D2B79F5)>>>0;let t=s;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)/4294967296;};}
function dlGauss(r){let u=0,v=0;while(u===0)u=r();v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
function dlErf(x){const s=x<0?-1:1;x=Math.abs(x);const t=1/(1+0.3275911*x);
  const y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);return s*y;}
const dlSig=z=>1/(1+Math.exp(-z));
function dlSoftmax(z){const m=Math.max(...z);const e=z.map(v=>Math.exp(v-m));const s=e.reduce((a,b)=>a+b,0);return e.map(v=>v/s);}
/* fill a rectangle in pixel coordinates */
function dlRect(p,x,y,w,h,color,alpha){const c=p.ctx;c.save();if(alpha!=null)c.globalAlpha=alpha;c.fillStyle=color;c.fillRect(x,y,w,h);c.restore();}
function dlStroke(p,x,y,w,h,color,lw){const c=p.ctx;c.save();c.strokeStyle=color;c.lineWidth=lw||1.5;c.strokeRect(x,y,w,h);c.restore();}
function dlSeg(p,x0,y0,x1,y1,color,lw,dash,alpha){const c=p.ctx;c.save();c.strokeStyle=color;c.lineWidth=lw||1.5;if(dash)c.setLineDash(dash);if(alpha!=null)c.globalAlpha=alpha;c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.restore();}
/* draw y=f(x) in plane coordinates */
function dlCurve(p,f,color,lw,dash){const c=p.ctx,x0=-p.W/2/p.s,x1=p.W/2/p.s;c.save();c.strokeStyle=color;c.lineWidth=lw||2.5;if(dash)c.setLineDash(dash);c.beginPath();let pen=false;
  for(let i=0;i<=400;i++){const x=x0+(x1-x0)*i/400,y=f(x);if(!isFinite(y)||Math.abs(y)>50){pen=false;continue;}const X=p.X(x),Y=p.Y(y);pen?c.lineTo(X,Y):c.moveTo(X,Y);pen=true;}c.stroke();c.restore();}
/* toggle-button group: options = [[label, value], ...] */
function dlChoice(parent,label,options,value,fn){const g=group(parent,label);const bs=[];
  options.forEach(([l,v])=>{const b=button(g,l,()=>{bs.forEach(x=>x.classList.remove('on'));b.classList.add('on');fn(v);});if(v===value)b.classList.add('on');bs.push(b);});return bs;}

/* ============================== CH1: a tiny network that trains live ============================== */
FIG.dlNet=function(fig){
  const DATA={
    xor:[[-2,-2,0],[-2.6,-1.2,0],[-1.3,-2.6,0],[2,2,0],[2.6,1.3,0],[1.2,2.6,0],[-2,2,1],[-1.3,2.6,1],[-2.6,1.2,1],[2,-2,1],[2.6,-1.3,1],[1.3,-2.6,1]],
    ring:[[0,0.6,0],[0.6,-0.3,0],[-0.6,-0.3,0],[0.2,-0.6,0],[-0.4,0.3,0],[0,2.7,1],[2.5,1,1],[2.3,-1.5,1],[0,-2.7,1],[-2.4,-1.4,1],[-2.6,1,1],[1.4,2.3,1]],
    blobs:[[-2,-1,0],[-2.5,0,0],[-1.6,0.6,0],[-1.2,-1.8,0],[-2.8,-1.4,0],[2,1,1],[2.5,0,1],[1.6,-0.6,1],[1.2,1.8,1],[2.8,1.4,1]]};
  const st={data:'xor',H:4,nl:true,run:false,steps:0,lr:0.4};
  let pts=[],net=null;
  function load(k){st.data=k;pts=DATA[k].map(a=>({x:a[0],y:a[1],c:a[2]}));}
  function init(seed){const r=dlRng(seed||7),H=st.H;net={W:[],b:[],v:[],c:0};
    for(let j=0;j<H;j++){net.W.push([dlGauss(r)*1.2,dlGauss(r)*1.2]);net.b.push(dlGauss(r)*0.3);net.v.push(dlGauss(r)*0.8);}st.steps=0;}
  const act=z=>st.nl?Math.tanh(z):z, dact=z=>st.nl?1-Math.tanh(z)**2:1;
  function fwd(x,y){const H=st.H,z=[],h=[];let o=net.c;for(let j=0;j<H;j++){z[j]=net.W[j][0]*x/2+net.W[j][1]*y/2+net.b[j];h[j]=act(z[j]);o+=net.v[j]*h[j];}return{z,h,o,p:dlSig(o)};}
  function lossAcc(){let L=0,ok=0;for(const q of pts){const f=fwd(q.x,q.y),p=clamp(f.p,1e-7,1-1e-7);L-=q.c?Math.log(p):Math.log(1-p);if((f.p>0.5)===(q.c===1))ok++;}return[L/pts.length,ok/pts.length];}
  function step(){const H=st.H,gW=net.W.map(()=>[0,0]),gb=new Array(H).fill(0),gv=new Array(H).fill(0);let gc=0;
    for(const q of pts){const f=fwd(q.x,q.y),d=f.p-q.c;gc+=d;
      for(let j=0;j<H;j++){gv[j]+=d*f.h[j];const dz=d*net.v[j]*dact(f.z[j]);gW[j][0]+=dz*q.x/2;gW[j][1]+=dz*q.y/2;gb[j]+=dz;}}
    const n=pts.length,lr=st.lr;net.c-=lr*gc/n;for(let j=0;j<H;j++){net.v[j]-=lr*gv[j]/n;net.b[j]-=lr*gb[j]/n;net.W[j][0]-=lr*gW[j][0]/n;net.W[j][1]-=lr*gW[j][1]/n;}st.steps++;}
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3.4,hint:'drag the points',draw:p=>{
    const col=p.col,c=p.ctx,cell=8,nx=Math.ceil(p.W/cell),ny=Math.ceil(p.H/cell),grid=[];
    for(let i=0;i<=nx;i++){grid[i]=[];for(let j=0;j<=ny;j++){const[x,y]=p.inv(i*cell,j*cell);grid[i][j]=fwd(x,y).p;}}
    for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const v=(grid[i][j]+grid[i+1][j+1])/2;c.fillStyle=v>0.5?col.j:col.i;c.globalAlpha=0.05+0.32*Math.abs(2*v-1);c.fillRect(i*cell,j*cell,cell,cell);}
    c.globalAlpha=1;p.bg();
    c.fillStyle=col.ink;for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const a=grid[i][j]>0.5;if(a!==(grid[i+1][j]>0.5)||a!==(grid[i][j+1]>0.5))c.fillRect(i*cell+cell/2-1.5,j*cell+cell/2-1.5,3,3);}
    for(const q of pts)p.dot([q.x,q.y],q.c?col.j:col.i,6);
    const[L,A]=lossAcc();
    read.innerHTML='steps: <b>'+st.steps+'</b> &nbsp; loss (cross-entropy) = <b>'+fmt(L,3)+'</b> &nbsp; accuracy = <b class="'+(A===1?'good':'')+'">'+Math.round(A*100)+'%</b><br>'+
      '<span class="muted">2 inputs → '+st.H+' hidden '+(st.nl?'tanh':'<b>linear</b>')+' neurons → 1 sigmoid output. Parameters: '+(3*st.H+st.H+1)+'.'+(st.nl?'':' With no bend, the whole network is one linear map, so the boundary is a straight line.')+'</span>';
  }});
  function addHandles(){P.handles.length=0;pts.forEach(q=>P.handles.push({get:()=>[q.x,q.y],set:(x,y)=>{q.x=x;q.y=y;},color:q.c?'j':'i',snap:false}));}
  load('xor');init();addHandles();
  tickers.push({fig,active:()=>st.run,step:()=>{for(let k=0;k<8;k++)step();P.render();}});
  const g=group(ctrl);
  const tb=button(g,'▶ Train',()=>{st.run=!st.run;tb.textContent=st.run?'❚❚ Pause':'▶ Train';if(st.run)kick();},'primary');
  button(g,'Step',()=>{step();P.render();});
  button(g,'New weights',()=>{init(1+Math.floor(Math.random()*1e6));P.render();});
  dlChoice(ctrl,'data',[['XOR','xor'],['ring','ring'],['blobs','blobs']],'xor',k=>{load(k);addHandles();init();P.render();});
  const g2=group(ctrl);
  slider(g2,'hidden',1,8,1,st.H,v=>{st.H=v;init();P.render();});
  check(g2,' nonlinear (tanh)',true,v=>{st.nl=v;P.render();});
};

/* ============================== CH2: activation functions and their slopes ============================== */
FIG.dlAct=function(fig){
  const Phi=z=>0.5*(1+dlErf(z/Math.SQRT2)),phi=z=>Math.exp(-z*z/2)/Math.sqrt(2*Math.PI);
  const F={relu:[z=>Math.max(0,z),z=>z>0?1:0,'ReLU(z) = max(0, z)'],
    leaky:[z=>z>0?z:0.1*z,z=>z>0?1:0.1,'Leaky ReLU(z) = max(0.1z, z)  (slope 0.1 drawn large so you can see it)'],
    sigmoid:[dlSig,z=>dlSig(z)*(1-dlSig(z)),'σ(z) = 1 / (1 + e^(−z))'],
    tanh:[Math.tanh,z=>1-Math.tanh(z)**2,'tanh(z)'],
    gelu:[z=>z*Phi(z),z=>Phi(z)+z*phi(z),'GELU(z) = z·Φ(z)']};
  const st={f:'relu',x:1,deriv:true};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.6,hint:'drag the gold point',draw:p=>{
    const col=p.col,[f,df,name]=F[st.f];
    const x0=-p.W/2/p.s,x1=p.W/2/p.s,c=p.ctx;
    c.save();c.fillStyle=col.bad;c.globalAlpha=0.12;const n=400;let start=null;
    for(let i=0;i<=n;i++){const a=x0+(x1-x0)*i/n,flat=i<n&&Math.abs(df(a))<0.05;if(flat&&start===null)start=a;if(!flat&&start!==null){c.fillRect(p.X(start),0,p.X(a)-p.X(start),p.H);start=null;}}
    c.restore();p.bg();
    if(st.deriv)dlCurve(p,df,col.s,2.2,[7,5]);
    dlCurve(p,f,col.v,3);
    const x=st.x,y=f(x),m=df(x);
    p.line([1,m],col.ink2,1.5,[3,4],0.8,[x,y]);
    if(st.deriv)p.dot([x,m],col.s,5);
    const zone=Math.abs(m)<0.05?(st.f==='relu'?' <span class="bad">dead zone: slope 0, no gradient flows</span>':' <span class="bad">saturated: slope ≈ 0</span>'):'';
    read.innerHTML=name+'<br>z = <b>'+fmt(x)+'</b> &nbsp; value = <b class="cv">'+fmt(y,3)+'</b> &nbsp; slope = <b>'+fmt(m,3)+'</b>'+zone+
      '<br><span class="muted">Through 10 layers sitting at this point, the slopes alone would scale a gradient by '+fmt(m,3)+'¹⁰ = '+(Math.abs(m)>0?Math.pow(Math.abs(m),10).toExponential(1):'0')+'.</span>';
  }});
  P.handles.push({get:()=>[st.x,F[st.f][0](st.x)],set:(x,y)=>{st.x=clamp(x,-6,6);},color:'v',snap:false});
  dlChoice(ctrl,'',[['ReLU','relu'],['Leaky ReLU','leaky'],['sigmoid','sigmoid'],['tanh','tanh'],['GELU','gelu']],'relu',v=>{st.f=v;P.render();});
  check(group(ctrl),' show slope',true,v=>{st.deriv=v;P.render();});
};

/* ============================== CH3: softmax, temperature and cross-entropy ============================== */
FIG.dlSoftmax=function(fig){
  const names=['cat','dog','fox','owl'];
  const st={z:[2,1,0,-1],T:1,y:0};
  const LX=[-3.3,-2.5,-1.7,-0.9],PX=[0.9,1.7,2.5,3.3];
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3.9,draw:p=>{
    const col=p.col,pr=dlSoftmax(st.z.map(v=>v/st.T)),base=-3.2,top=3.2,ph=v=>base+v*(top-base);
    p.bg();
    p.label([-2.1,3.6],'logits z',col.ink2,{size:13});p.label([2.1,3.6],'probabilities p',col.ink2,{size:13});
    dlSeg(p,p.X(0),0,p.X(0),p.H,col.line,1.5);
    for(let i=0;i<4;i++){const cl=i===st.y?col.good:col.v;
      p.poly([[LX[i]-0.28,0],[LX[i]+0.28,0],[LX[i]+0.28,st.z[i]],[LX[i]-0.28,st.z[i]]],cl,cl,1.5,0.35);
      p.label([LX[i],st.z[i]>=0?-0.35:0.35],names[i],col.ink2,{size:12});
      p.label([LX[i],st.z[i]+(st.z[i]>=0?0.45:-0.45)],fmt(st.z[i],1),col.ink,{size:12});
      p.poly([[PX[i]-0.28,base],[PX[i]+0.28,base],[PX[i]+0.28,ph(pr[i])],[PX[i]-0.28,ph(pr[i])]],cl,i===st.y?col.good:null,i===st.y?3:1,0.55);
      p.label([PX[i],base-0.3],names[i],col.ink2,{size:12});p.label([PX[i],ph(pr[i])+0.3],fmt(pr[i],2),col.ink,{size:12});}
    dlSeg(p,p.X(0.5),p.Y(base),p.X(3.8),p.Y(base),col.ink2,1);
    dlSeg(p,p.X(0.5),p.Y(ph(0.25)),p.X(3.8),p.Y(ph(0.25)),col.muted,1,[4,4]);
    const L=-Math.log(Math.max(pr[st.y],1e-300)),g=pr.map((v,i)=>v-(i===st.y?1:0));
    read.innerHTML='p = softmax(z / T) = ('+pr.map(v=>fmt(v,3)).join(', ')+') &nbsp; <span class="muted">(T = '+fmt(st.T)+')</span><br>'+
      'true class <b class="good">'+names[st.y]+'</b>: loss = −ln p = −ln '+fmt(pr[st.y],3)+' = <span class="big">'+fmt(L,3)+'</span> &nbsp; <span class="muted">(uniform guess: ln 4 = 1.386)</span><br>'+
      'gradient ∂L/∂(z/T) = p − y = ('+g.map(v=>fmt(v,3)).join(', ')+')';
  }});
  for(let i=0;i<4;i++)P.handles.push({get:()=>[LX[i],st.z[i]],set:(x,y)=>{st.z[i]=clamp(Math.round(y*10)/10,-3.4,3.4);},color:'v',snap:false});
  dlChoice(ctrl,'true class',names.map((n,i)=>[n,i]),0,v=>{st.y=v;P.render();});
  const g=group(ctrl);
  const sl=slider(g,'temperature T',0.1,5,0.05,1,v=>{st.T=v;P.render();});
  button(g,'all +1',()=>{st.z=st.z.map(v=>Math.min(3.4,v+1));P.render();});
  button(g,'all −1',()=>{st.z=st.z.map(v=>Math.max(-3.4,v-1));P.render();});
  button(g,'Reset',()=>{st.z=[2,1,0,-1];st.T=1;sl.set(1);P.render();});
};

/* ============================== CH4: step-through backprop on a 2-2-1 network ============================== */
FIG.dlBackprop=function(fig){
  const st={x:[1,2],t:1,W:[[1,-1],[0.5,1]],b:[2,0],v:[2,-1],c:0.5,step:0,lr:0.1};
  const STEPS=['Inputs x₁, x₂ enter on the left.','Hidden 1: z₁ = w₁₁x₁ + w₁₂x₂ + b₁, then h₁ = ReLU(z₁).','Hidden 2: z₂ = w₂₁x₁ + w₂₂x₂ + b₂, then h₂ = ReLU(z₂).',
    'Output: y = v₁h₁ + v₂h₂ + c.','Loss: L = ½(y − t)².','Backward starts: ∂L/∂y = y − t.',
    'Output layer: ∂L/∂vᵢ = ∂L/∂y · hᵢ, ∂L/∂c = ∂L/∂y, and the gradient sent back is ∂L/∂hᵢ = ∂L/∂y · vᵢ.',
    'Through ReLU: ∂L/∂zᵢ = ∂L/∂hᵢ if zᵢ > 0, else 0.',
    'Hidden weights: ∂L/∂wᵢⱼ = ∂L/∂zᵢ · xⱼ and ∂L/∂bᵢ = ∂L/∂zᵢ. Every parameter now has its gradient.'];
  function comp(){const{x,W,b,v,c,t}=st;const z=[W[0][0]*x[0]+W[0][1]*x[1]+b[0],W[1][0]*x[0]+W[1][1]*x[1]+b[1]],h=z.map(q=>Math.max(0,q));
    const y=v[0]*h[0]+v[1]*h[1]+c,L=0.5*(y-t)**2,dy=y-t,dv=h.map(q=>dy*q),dh=v.map(q=>dy*q),dz=dh.map((q,i)=>z[i]>0?q:0),dW=dz.map(q=>[q*x[0],q*x[1]]);
    return{z,h,y,L,dy,dv,dc:dy,dh,dz,dW,db:dz};}
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,W=p.W,H=p.H,s=st.step,r=comp(),R=Math.max(17,Math.min(26,W/26)),fs=Math.max(10,Math.min(13,W/50));
    const N={x1:[0.09*W,0.3*H],x2:[0.09*W,0.72*H],h1:[0.4*W,0.3*H],h2:[0.4*W,0.72*H],y:[0.7*W,0.51*H],L:[0.91*W,0.51*H]};
    const edge=(a,b,on,lab,grad)=>{const[x0,y0]=N[a],[x1,y1]=N[b];dlSeg(p,x0,y0,x1,y1,on?col.ink2:col.line,on?2:1.2);
      if(lab!=null){const f=Math.abs(y1-y0)>H*0.3?0.24:0.5,mx=x0+(x1-x0)*f,my=y0+(y1-y0)*f-9;p.text(mx,my,lab,col.ink2,{size:fs});if(grad!=null)p.text(mx,my+fs+3,grad,col.bad,{size:fs,weight:'700'});}};
    const node=(k,txt,on,sub,grad)=>{const[x,y]=N[k],c=p.ctx;c.save();c.beginPath();c.arc(x,y,R,0,Math.PI*2);c.fillStyle=on?col.fill:col.canvas;c.fill();c.lineWidth=2;c.strokeStyle=on?col.v:col.line;c.stroke();c.restore();
      p.text(x,y-R-9,sub,col.ink2,{size:fs});if(on)p.text(x,y,txt,col.ink,{size:fs+1,weight:'700'});if(grad!=null)p.text(x,y+R+11,grad,col.bad,{size:fs,weight:'700'});};
    const g=(cond,v)=>cond?'∇ '+fmt(v,2):null;
    edge('x1','h1',s>=1,'w₁₁='+fmt(st.W[0][0]),g(s>=8,r.dW[0][0]));edge('x2','h1',s>=1,'w₁₂='+fmt(st.W[0][1]),g(s>=8,r.dW[0][1]));
    edge('x1','h2',s>=2,'w₂₁='+fmt(st.W[1][0]),g(s>=8,r.dW[1][0]));edge('x2','h2',s>=2,'w₂₂='+fmt(st.W[1][1]),g(s>=8,r.dW[1][1]));
    edge('h1','y',s>=3,'v₁='+fmt(st.v[0]),g(s>=6,r.dv[0]));edge('h2','y',s>=3,'v₂='+fmt(st.v[1]),g(s>=6,r.dv[1]));edge('y','L',s>=4,null);
    node('x1',fmt(st.x[0]),true,'x₁');node('x2',fmt(st.x[1]),true,'x₂');
    node('h1',fmt(r.h[0],2),s>=1,'z₁='+(s>=1?fmt(r.z[0],2):'?')+(W<520?'':' b₁='+fmt(st.b[0])),s>=7?'∇z '+fmt(r.dz[0],2):(s>=6?'∇h '+fmt(r.dh[0],2):null));
    node('h2',fmt(r.h[1],2),s>=2,'z₂='+(s>=2?fmt(r.z[1],2):'?')+(W<520?'':' b₂='+fmt(st.b[1])),s>=7?'∇z '+fmt(r.dz[1],2):(s>=6?'∇h '+fmt(r.dh[1],2):null));
    node('y',fmt(r.y,2),s>=3,W<520?'y':'y (c='+fmt(st.c)+')',s>=5?'∇ '+fmt(r.dy,2):null);
    node('L',fmt(r.L,3),s>=4,'L (t='+fmt(st.t)+')',s>=5?'∇ 1':null);
    let h='<b>Step '+s+' / 8.</b> '+STEPS[s];
    if(s>=8)h+='<br>∇W₁ = [['+fmt(r.dW[0][0],2)+', '+fmt(r.dW[0][1],2)+'], ['+fmt(r.dW[1][0],2)+', '+fmt(r.dW[1][1],2)+']], ∇b₁ = '+vs(r.db)+', ∇v = '+vs(r.dv)+', ∇c = '+fmt(r.dc,2);
    h+='<br><span class="muted">loss now: '+fmt(r.L,4)+'. Biases b = '+vs(st.b)+', c = '+fmt(st.c)+'. Red numbers (∇) are gradients ∂L/∂(that quantity).</span>';
    read.innerHTML=h;
  }});
  const g=group(ctrl);
  button(g,'◀ Back',()=>{st.step=Math.max(0,st.step-1);P.render();});
  button(g,'Next ▶',()=>{st.step=Math.min(8,st.step+1);P.render();},'primary');
  button(g,'Run all',()=>{st.step=8;P.render();});
  button(g,'Gradient step',()=>{const r=comp(),lr=st.lr;for(let i=0;i<2;i++){for(let j=0;j<2;j++)st.W[i][j]-=lr*r.dW[i][j];st.b[i]-=lr*r.db[i];st.v[i]-=lr*r.dv[i];}st.c-=lr*r.dc;st.step=8;P.render();});
  button(g,'Reset',()=>{st.W=[[1,-1],[0.5,1]];st.b=[2,0];st.v=[2,-1];st.c=0.5;st.step=0;P.render();});
  const g2=group(ctrl);
  slider(g2,'x₁',-2,2,0.5,1,v=>{st.x[0]=v;P.render();});slider(g2,'x₂',-2,2,0.5,2,v=>{st.x[1]=v;P.render();});slider(g2,'target t',-2,3,0.5,1,v=>{st.t=v;P.render();});
};

/* log-scale line chart helper: series = [{vals, color, label}], values are log10 numbers */
function dlLogChart(p,series,lo,hi,xlab,ylab){
  const col=p.col,W=p.W,H=p.H,L0=44,R0=W-14,T0=26,B0=H-30,n=Math.max(...series.map(s=>s.vals.length));
  const X=i=>L0+(R0-L0)*(n<=1?0.5:i/(n-1)),Y=v=>B0-(B0-T0)*(clamp(v,lo,hi)-lo)/(hi-lo);
  const sup=k=>String(k).replace('-','⁻').split('').map(ch=>({'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'}[ch]||ch)).join('');
  for(let k=lo;k<=hi;k++){dlSeg(p,L0,Y(k),R0,Y(k),k===0?col.gridaxis:col.grid,k===0?1.5:1);if((hi-lo<=10)||k%2===0)p.text(L0-20,Y(k),'10'+sup(k),col.muted,{size:11});}
  p.text((L0+R0)/2,H-10,xlab,col.muted,{size:12});
  if(ylab)p.text(L0+60,12,ylab,col.muted,{size:12,align:'left'});
  for(const s of series){const c=p.ctx;c.save();c.strokeStyle=s.color;c.lineWidth=2.5;c.beginPath();
    s.vals.forEach((v,i)=>{const yy=Y(isFinite(v)?v:lo);i?c.lineTo(X(i),yy):c.moveTo(X(i),yy);});c.stroke();c.restore();
    s.vals.forEach((v,i)=>{if(s.vals.length<=30||i%2===0){const c=p.ctx;c.save();c.beginPath();c.arc(X(i),Y(isFinite(v)?v:lo),3,0,7);c.fillStyle=s.color;c.fill();c.restore();}});}
  return{X,Y};
}

/* ============================== CH5: activations and gradients through 20 layers ============================== */
FIG.dlInit=function(fig){
  const n=100,B=50,L=20;const st={init:'he',act:'relu'};
  const STD={big:()=>1,small:()=>0.01,xavier:()=>Math.sqrt(1/n),he:()=>Math.sqrt(2/n)};
  const NAME={big:'N(0, 1)',small:'N(0, 0.01²)',xavier:'Xavier/LeCun, std √(1/n) = 0.1',he:'He, std √(2/n) ≈ 0.141'};
  let res=null;
  function run(){const r=dlRng(42),s=STD[st.init](),relu=st.act==='relu';
    const Ws=[];for(let l=0;l<L;l++){const W=new Float64Array(n*n);for(let k=0;k<n*n;k++)W[k]=dlGauss(r)*s;Ws.push(W);}
    let h=new Float64Array(B*n);for(let k=0;k<B*n;k++)h[k]=dlGauss(r);
    const Zs=[],aR=[],rms=a=>{let q=0;for(const v of a)q+=v*v;return Math.sqrt(q/a.length);};
    for(let l=0;l<L;l++){const W=Ws[l],z=new Float64Array(B*n),out=new Float64Array(B*n);
      for(let b=0;b<B;b++)for(let i=0;i<n;i++){const hv=h[b*n+i];if(hv===0)continue;const wo=i*n,zo=b*n;for(let j=0;j<n;j++)z[zo+j]+=hv*W[wo+j];}
      for(let k=0;k<B*n;k++)out[k]=relu?Math.max(0,z[k]):Math.tanh(z[k]);Zs.push(z);aR.push(rms(out));h=out;}
    let d=new Float64Array(B*n);for(let k=0;k<B*n;k++)d[k]=dlGauss(r);const gR=new Array(L);
    for(let l=L-1;l>=0;l--){gR[l]=rms(d);const z=Zs[l],W=Ws[l],dz=new Float64Array(B*n),dn=new Float64Array(B*n);
      for(let k=0;k<B*n;k++)dz[k]=d[k]*(relu?(z[k]>0?1:0):1-Math.tanh(z[k])**2);
      for(let b=0;b<B;b++)for(let i=0;i<n;i++){let q=0;const wo=i*n,zo=b*n;for(let j=0;j<n;j++)q+=dz[zo+j]*W[wo+j];dn[b*n+i]=q;}d=dn;}
    res={a:aR.map(v=>Math.log10(v||1e-300)),g:gR.map(v=>Math.log10(v||1e-300)),aR,gR,s};}
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    if(!res)run();const col=p.col;
    dlLogChart(p,[{vals:res.a,color:col.v},{vals:res.g,color:col.w}],-8,8,'layer 1 → 20','size (RMS), log scale');
    p.text(p.W-120,40,'● activations',col.v,{size:12,align:'left'});p.text(p.W-120,58,'● gradients',col.w,{size:12,align:'left'});
    const f=n*res.s*res.s*(st.act==='relu'?0.5:1),e=v=>v>1e4||v<1e-3?v.toExponential(1):fmt(v,3);
    read.innerHTML=NAME[st.init]+' with '+(st.act==='relu'?'ReLU':'tanh')+'. Per-layer variance factor n·Var(w)'+(st.act==='relu'?'·½':'')+' = <b>'+e(f)+'</b>'+(st.act==='tanh'&&f>1.5?' <span class="muted">(tanh saturates, so the activations stop at about 1, but the slopes there are ≈ 0)</span>':'')+
      '<br>activation size at layer 20: <b class="cv">'+e(res.aR[L-1])+'</b> &nbsp; gradient size at layer 1: <b class="cw">'+e(res.gR[0])+'</b> &nbsp; '+
      (Math.abs(res.a[L-1])<1&&Math.abs(res.g[0])<1?'<span class="good">healthy: both stay near 1</span>':'<span class="bad">unhealthy: something vanished or exploded</span>');
  }});
  dlChoice(ctrl,'init',[['N(0,1)','big'],['N(0,0.01²)','small'],['Xavier','xavier'],['He','he']],'he',v=>{st.init=v;run();P.render();});
  dlChoice(ctrl,'activation',[['ReLU','relu'],['tanh','tanh']],'relu',v=>{st.act=v;run();P.render();});
};

/* ============================== CH6: batch norm vs layer norm ============================== */
FIG.dlNorm=function(fig){
  const SC=[1,10,0.1,5,2],OF=[0,50,1,-20,3],R=4,C=5;let seed=3;
  const st={mode:'bn',g:1,b:0,X:[]};
  function gen(keepFirst){const r=dlRng(seed);const rows=[];for(let i=0;i<R;i++)rows.push(SC.map((s,j)=>OF[j]+s*dlGauss(r)));if(keepFirst&&st.X.length)rows[0]=st.X[0];st.X=rows;}
  gen(false);
  function norm(){const X=st.X,Y=X.map(r=>r.slice()),stats=[];
    if(st.mode==='bn'){for(let j=0;j<C;j++){const v=X.map(r=>r[j]),m=v.reduce((a,b)=>a+b)/R,s=Math.sqrt(v.reduce((a,b)=>a+(b-m)**2,0)/R+1e-5);for(let i=0;i<R;i++)Y[i][j]=(X[i][j]-m)/s;stats.push([m,s]);}}
    else{for(let i=0;i<R;i++){const v=X[i],m=v.reduce((a,b)=>a+b)/C,s=Math.sqrt(v.reduce((a,b)=>a+(b-m)**2,0)/C+1e-5);for(let j=0;j<C;j++)Y[i][j]=(X[i][j]-m)/s;stats.push([m,s]);}}
    return{Y:Y.map(r=>r.map(v=>st.g*v+st.b)),stats};}
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,W=p.W,H=p.H,side=W>=560,{Y,stats}=norm();
    const tw=side?(W-90)/2:W-50,cw=tw/C,ch=Math.min(46,side?(H-80)/R:(H-110)/(2*R)),fs=Math.max(9,Math.min(12,cw/5));
    const ox=[[36,40],[side?W/2+30:36,side?40:40+R*ch+44]];
    const maxRaw=Math.max(...st.X.flat().map(Math.abs));
    const tbl=(o,M,title,scale,raw)=>{p.text(o[0]+tw/2,o[1]-14,title,col.ink2,{size:13});
      for(let i=0;i<R;i++){p.text(o[0]-14,o[1]+i*ch+ch/2,'#'+(i+1),col.muted,{size:11});
        for(let j=0;j<C;j++){const v=M[i][j],x=o[0]+j*cw,y=o[1]+i*ch;dlRect(p,x,y,cw,ch,v>=0?col.v:col.w,Math.min(0.75,Math.abs(v)/scale*0.75));
          dlStroke(p,x,y,cw,ch,col.line,1);p.text(x+cw/2,y+ch/2,raw?(Math.abs(v)>=10?fmt(v,0):fmt(v,1)):fmt(v,2),col.ink,{size:fs});}}
      for(let j=0;j<C;j++)p.text(o[0]+j*cw+cw/2,o[1]+R*ch+10,'f'+(j+1),col.muted,{size:11});
      for(let k=0;k<(st.mode==='bn'?C:R);k++){if(st.mode==='bn')dlStroke(p,o[0]+k*cw+2,o[1]+1,cw-4,R*ch-2,col.v,2.5);else dlStroke(p,o[0]+1,o[1]+k*ch+2,C*cw-2,ch-4,col.v,2.5);}};
    tbl(ox[0],st.X,'raw activations',maxRaw,true);
    tbl(ox[1],Y,(st.mode==='bn'?'batch norm':'layer norm')+' (γ = '+fmt(st.g)+', β = '+fmt(st.b)+')',2,false);
    const lbl=st.mode==='bn'?'feature':'example';
    read.innerHTML='<b>'+(st.mode==='bn'?'Batch norm: each column (feature) uses the mean and std of its 4 values across the batch.':'Layer norm: each row (example) uses the mean and std of its own 5 features.')+'</b><br>'+
      stats.map((s,k)=>lbl+' '+(k+1)+': μ = '+fmt(s[0],2)+', σ = '+fmt(s[1],2)).join(' · ')+
      '<br><span class="muted">After normalizing (before γ, β) every '+lbl+' has mean 0 and std 1. Row 1 after '+(st.mode==='bn'?'batch':'layer')+' norm: ('+Y[0].map(v=>fmt(v,2)).join(', ')+')</span>';
  }});
  dlChoice(ctrl,'',[['Batch norm (columns)','bn'],['Layer norm (rows)','ln']],'bn',v=>{st.mode=v;P.render();});
  const g=group(ctrl);
  button(g,'New batch (keep row 1)',()=>{seed++;gen(true);P.render();});
  slider(g,'γ',0.2,3,0.1,1,v=>{st.g=v;P.render();});slider(g,'β',-2,2,0.1,0,v=>{st.b=v;P.render();});
};

/* ============================== CH7: residual vs plain gradients ============================== */
FIG.dlResid=function(fig){
  const n=32;const st={L:30,g:0.6,plain:true,res:true,scaled:false};
  function run(resid){const r=dlRng(11),L=st.L,a=resid&&st.scaled?1/Math.sqrt(L):1,Ws=[];
    for(let l=0;l<L;l++){const W=new Float64Array(n*n);for(let k=0;k<n*n;k++)W[k]=dlGauss(r)*st.g/Math.sqrt(n);Ws.push(W);}
    let x=new Float64Array(n);for(let i=0;i<n;i++)x[i]=dlGauss(r);const Zs=[];
    for(const W of Ws){const z=new Float64Array(n);for(let i=0;i<n;i++){let q=0;for(let j=0;j<n;j++)q+=W[i*n+j]*x[j];z[i]=q;}Zs.push(z);
      const nx=new Float64Array(n);for(let i=0;i<n;i++)nx[i]=resid?x[i]+a*Math.tanh(z[i]):Math.tanh(z[i]);x=nx;}
    let d=new Float64Array(n);let s=0;for(let i=0;i<n;i++){d[i]=dlGauss(r);s+=d[i]*d[i];}s=Math.sqrt(s);for(let i=0;i<n;i++)d[i]/=s;
    const norms=new Array(L+1);norms[L]=0;
    for(let l=L-1;l>=0;l--){const z=Zs[l],W=Ws[l],u=new Float64Array(n);for(let i=0;i<n;i++)u[i]=d[i]*(1-Math.tanh(z[i])**2);
      const nd=new Float64Array(n);let q2=0;for(let j=0;j<n;j++){let q=0;for(let i=0;i<n;i++)q+=W[i*n+j]*u[i];nd[j]=resid?d[j]+a*q:q;q2+=nd[j]*nd[j];}d=nd;norms[l]=Math.log10(Math.sqrt(q2)||1e-300);}
    return norms;}
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,pl=run(false),rs=run(true),ser=[];
    if(st.plain)ser.push({vals:pl,color:col.w});if(st.res)ser.push({vals:rs,color:col.good});
    dlLogChart(p,ser,-12,4,'layer 1 (input side) → layer '+st.L+' (loss side)','gradient size, log scale');
    p.text(p.W-130,40,'● plain',col.w,{size:12,align:'left'});p.text(p.W-130,58,'● residual',col.good,{size:12,align:'left'});
    const e=v=>{const x=Math.pow(10,v);return x>1e4||x<1e-3?x.toExponential(1):fmt(x,3);};
    read.innerHTML='Gradient size reaching layer 1, after '+st.L+' layers (weight scale '+fmt(st.g)+'): plain <b class="cw">'+e(pl[0])+'</b> &nbsp; residual <b class="good">'+e(rs[0])+'</b>'+
      (st.scaled?' <span class="muted">(residual branches scaled by 1/√L)</span>':'')+'<br><span class="muted">Plain: a product of '+st.L+' Jacobians. Residual: a product of (I + Jacobian), which always contains the identity path.</span>';
  }});
  const g=group(ctrl);
  slider(g,'depth L',5,60,1,st.L,v=>{st.L=v;P.render();});slider(g,'weight scale',0.2,2,0.05,st.g,v=>{st.g=v;P.render();});
  const g2=group(ctrl);
  check(g2,' plain',true,v=>{st.plain=v;P.render();});check(g2,' residual',true,v=>{st.res=v;P.render();});check(g2,' scale branches by 1/√L',false,v=>{st.scaled=v;P.render();});
};

/* ============================== CH8: 1D convolution with an editable kernel ============================== */
FIG.dlConv=function(fig){
  const N=40,M=5;const st={sig:'step',k:[0,0,-1,1,0],i:17,x:[]};
  function gen(){const r=dlRng(5);st.x=[];for(let i=0;i<N;i++){let v=0;
    if(st.sig==='step')v=(i>=20?1:0)+0.08*dlGauss(r);else if(st.sig==='spikes')v=(i===8||i===22?1:0)+(i===30?-1:0);else v=Math.sin(i/2.5)+0.15*dlGauss(r);st.x.push(v);}}
  gen();
  const conv=()=>{const y=[];for(let i=0;i<=N-M;i++){let s=0;for(let j=0;j<M;j++)s+=st.k[j]*st.x[i+j];y.push(s);}return y;};
  let geo=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,hint:'drag the gold marker',draw:p=>{
    const col=p.col,W=p.W,H=p.H,y=conv(),L0=30,R0=W-14,dx=(R0-L0)/(N-1),X=i=>L0+i*dx;
    const top=[0.1*H,0.44*H],bot=[0.58*H,0.92*H];
    const sx=Math.max(1,...st.x.map(Math.abs)),sy=Math.max(1,...y.map(Math.abs));
    const Yt=v=>(top[0]+top[1])/2-v/sx*(top[1]-top[0])/2,Yb=v=>(bot[0]+bot[1])/2-v/sy*(bot[1]-bot[0])/2;
    geo={X,yb:(bot[0]+bot[1])/2,dx};
    dlRect(p,X(st.i)-dx/2,top[0]-6,dx*M,top[1]-top[0]+12,col.v,0.13);dlStroke(p,X(st.i)-dx/2,top[0]-6,dx*M,top[1]-top[0]+12,col.v,1.5);
    dlSeg(p,L0,Yt(0),R0,Yt(0),col.gridaxis,1);dlSeg(p,L0,Yb(0),R0,Yb(0),col.gridaxis,1);
    p.text(R0,top[0]-14,'input x',col.ink2,{size:12,align:'right'});p.text(R0,bot[0]-14,'output y = x ⋆ k  (length '+(N-M+1)+')',col.ink2,{size:12,align:'right'});
    for(let i=0;i<N;i++){const on=i>=st.i&&i<st.i+M;dlSeg(p,X(i),Yt(0),X(i),Yt(st.x[i]),on?col.v:col.i,2);const c=p.ctx;c.beginPath();c.arc(X(i),Yt(st.x[i]),on?4:3,0,7);c.fillStyle=on?col.v:col.i;c.fill();}
    for(let i=0;i<y.length;i++){const xx=X(i+2),on=i===st.i;dlSeg(p,xx,Yb(0),xx,Yb(y[i]),on?col.v:col.s,on?3:2);const c=p.ctx;c.beginPath();c.arc(xx,Yb(y[i]),on?5:3,0,7);c.fillStyle=on?col.v:col.s;c.fill();}
    dlSeg(p,X(st.i+2),Yt(0)+4,X(st.i+2),Yb(y[st.i])-6,col.v,1.2,[4,4]);
    const terms=st.k.map((k,j)=>fmt(k,2)+'·'+fmt(st.x[st.i+j],2));
    read.innerHTML='y<sub>'+st.i+'</sub> = Σⱼ kⱼ·x<sub>'+st.i+'+j</sub> = '+terms.join(' + ')+' = <span class="big">'+fmt(y[st.i],3)+'</span><br>'+
      '<span class="muted">Same 5 weights at every position (weight sharing), each output sees only 5 inputs (locality). As a matrix this is '+(N-M+1)+' × '+N+' with '+((N-M+1)*M)+' nonzero entries but only 5 parameters; a dense layer of that shape would have '+((N-M+1)*N)+'.</span>';
  }});
  P.handles.push({get:()=>geo?P.inv(geo.X(st.i+2),geo.yb):[0,0],set:(x,y)=>{if(!geo)return;const px=P.X(x);st.i=clamp(Math.round((px-geo.X(0))/geo.dx)-2,0,N-M);},color:'v',snap:false});
  const g=group(ctrl,'kernel k =');
  const mi=matInput(g,1,M,st.k,v=>{st.k=v;P.render();});
  const pre={edge:[0,0,-1,1,0],blur:[0.2,0.2,0.2,0.2,0.2],sharpen:[0,-1,3,-1,0],identity:[0,0,1,0,0]};
  dlChoice(ctrl,'preset',[['edge','edge'],['blur','blur'],['sharpen','sharpen'],['identity','identity']],'edge',v=>{st.k=pre[v].slice();mi.set(st.k);P.render();});
  dlChoice(ctrl,'signal',[['step','step'],['spikes','spikes'],['wave','sine']],'step',v=>{st.sig=v;gen();P.render();});
};

/* ============================== CH9: word embeddings and cosine similarity ============================== */
FIG.dlEmbed=function(fig){
  const W0=[['man',[1,-0.5]],['woman',[1,0.5]],['king',[2.4,-0.5]],['queen',[2.4,0.5]],['prince',[1.9,-1]],['apple',[-1.5,1.4]],['banana',[-1.9,0.9]],['cherry',[-1.1,1.8]]];
  const st={w:W0.map(([n,v])=>({n,v:v.slice()})),q:[2.1,0.6],an:false};
  const cos=(a,b)=>{const na=Math.hypot(...a),nb=Math.hypot(...b);return na&&nb?V.dot(a,b)/(na*nb):0;};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.7,hint:'drag q (purple) or any word',draw:p=>{
    const col=p.col;p.bg();
    const ranked=st.w.map(w=>({n:w.n,c:cos(st.q,w.v)})).sort((a,b)=>b.c-a.c);
    for(const w of st.w){const c=cos(st.q,w.v),best=w.n===ranked[0].n;p.arrow([0,0],w.v,best?col.good:col.v,best?3:2,null,{alpha:best?1:0.55});p.label([w.v[0],w.v[1]+0.28],w.n,best?col.good:col.ink2,{size:13,weight:best?'700':'600'});}
    p.arrow([0,0],st.q,col.w,3.5,'q');
    let h='';
    if(st.an){const g=n=>st.w.find(w=>w.n===n).v,a=V.add(V.sub(g('king'),g('man')),g('woman'));
      p.arrow(g('man'),g('woman'),col.s,2,null,{dash:[5,4]});p.arrow(g('king'),a,col.s,2,null,{dash:[5,4]});p.dot(a,col.s,6);p.label([a[0]+0.15,a[1]-0.3],'king − man + woman',col.s,{size:12,align:'left'});
      const r=st.w.filter(w=>!['king','man','woman'].includes(w.n)).map(w=>({n:w.n,c:cos(a,w.v)})).sort((x,y)=>y.c-x.c);
      h='<br>king − man + woman = '+vs(a)+' → nearest (excluding the three inputs): <b class="good">'+r[0].n+'</b> (cos '+fmt(r[0].c,3)+'), then '+r[1].n+' ('+fmt(r[1].c,3)+')';}
    read.innerHTML='cosine similarity with q: '+ranked.map((r,i)=>(i===0?'<b class="good">':'')+r.n+' '+fmt(r.c,2)+(i===0?'</b>':'')).join(' · ')+h+
      '<br><span class="muted">q = '+vs(st.q)+'. Making q longer or shorter changes no cosine: only its direction matters.</span>';
  }});
  P.handles.push({get:()=>st.q,set:(x,y)=>{st.q=[x,y];},color:'w',snap:false});
  st.w.forEach(w=>P.handles.push({get:()=>w.v,set:(x,y)=>{w.v=[x,y];},color:'v',snap:false}));
  const g=group(ctrl);
  check(g,' analogy: king − man + woman',false,v=>{st.an=v;P.render();});
  button(g,'Reset',()=>{st.w.forEach((w,i)=>w.v=W0[i][1].slice());st.q=[2.1,0.6];P.render();});
};

/* ============================== CH10: attention heatmap with draggable queries and keys ============================== */
FIG.dlAttn=function(fig){
  const T=['the','fluffy','blue','cat','sat'];
  const K0=[[0.3,-1.1],[1.3,0.5],[1,1],[-0.8,1.1],[-1.2,-0.5]],Q0=[[0.3,-0.9],[-0.6,1],[-0.8,1.1],[1.3,0.9],[-1,1]];
  const st={K:K0.map(v=>v.slice()),Q:Q0.map(v=>v.slice()),sel:3,causal:false,scale:true,s:1};
  const weights=()=>st.Q.map((q,i)=>{const sc=st.K.map((k,j)=>(st.causal&&j>i)?-Infinity:st.s*st.s*V.dot(q,k)/(st.scale?Math.SQRT2:1));const m=Math.max(...sc),e=sc.map(v=>v===-Infinity?0:Math.exp(v-m)),z=e.reduce((a,b)=>a+b);return{sc,w:e.map(v=>v/z)};});
  let O=[0,0];
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3.1,hint:'drag q or the keys',draw:p=>{
    const col=p.col,W=p.W,H=p.H;O=[-(W/2/p.s)/2,-0.1];const at=v=>V.add(O,v),A=weights();
    p.bg();dlRect(p,W/2,0,W/2,H,col.canvas,0.85);dlSeg(p,W/2,0,W/2,H,col.line,1.5);
    const cx=p.X(O[0]),cy=p.Y(O[1]);p.dot(O,col.ink2,3);
    st.K.forEach((k,j)=>{p.arrow(O,at(k),col.v,2.5,null,{alpha:0.5+0.5*A[st.sel].w[j]});p.label(at(V.sc(k,1.18)),'k:'+T[j],col.v,{size:12});});
    const q=st.Q[st.sel];p.arrow(O,at(q),col.w,3.5,null);p.label(at(V.sc(q,1.2)),'q:'+T[st.sel],col.w,{size:13,weight:'700'});
    const narrow=W<560,lw=narrow?40:56,c=Math.min((W/2-lw-18)/5,(H-60)/5),x0=W/2+lw+6,y0=36;
    for(let i=0;i<5;i++){p.text(x0-6,y0+i*c+c/2,T[i],i===st.sel?col.w:col.ink2,{size:narrow?10:12,align:'right',weight:i===st.sel?'700':'600'});
      p.text(x0+i*c+c/2,y0-12,narrow?String(i+1):T[i],col.ink2,{size:narrow?10:11});
      for(let j=0;j<5;j++){const w=A[i].w[j],masked=A[i].sc[j]===-Infinity;dlRect(p,x0+j*c,y0+i*c,c,c,masked?col.line:col.v,masked?0.35:0.08+0.92*w);dlStroke(p,x0+j*c,y0+i*c,c,c,col.canvas,1);
        if(c>26&&!masked)p.text(x0+j*c+c/2,y0+i*c+c/2,fmt(w,2),col.ink,{size:10});}}
    dlStroke(p,x0,y0+st.sel*c,5*c,c,col.w,2.5);
    p.text(x0+2.5*c,y0+5*c+14,narrow?'row looks at column':'rows: who looks · columns: looked at',col.muted,{size:11});
    const r=A[st.sel];
    read.innerHTML='<b class="cw">'+T[st.sel]+'</b> scores q·k'+(st.scale?'/√2':'')+(st.s!==1?' (× '+fmt(st.s*st.s,2)+')':'')+': '+r.sc.map((v,j)=>T[j]+' '+(v===-Infinity?'−∞':fmt(v,2))).join(', ')+
      '<br>weights (softmax of the row): '+r.w.map((v,j)=>T[j]+' <b>'+fmt(v,2)+'</b>').join(', ')+'<br><span class="muted">Each row sums to 1. The output for '+T[st.sel]+' is Σ weight × value of each token.</span>';
  }});
  P.handles.push({get:()=>V.add(O,st.Q[st.sel]),set:(x,y)=>{st.Q[st.sel]=[clamp(x-O[0],-2.2,2.2),clamp(y-O[1],-2.2,2.2)];},color:'w',snap:false});
  for(let j=0;j<5;j++)P.handles.push({get:()=>V.add(O,st.K[j]),set:(x,y)=>{st.K[j]=[clamp(x-O[0],-2.2,2.2),clamp(y-O[1],-2.2,2.2)];},color:'v',snap:false});
  dlChoice(ctrl,'query of',T.map((t,i)=>[t,i]),3,v=>{st.sel=v;P.render();});
  const g=group(ctrl);
  check(g,' causal mask',false,v=>{st.causal=v;P.render();});check(g,' ÷√d (d = 2)',true,v=>{st.scale=v;P.render();});
  slider(g,'vector length ×',0.5,3,0.1,1,v=>{st.s=v;P.render();});
  button(g,'Reset',()=>{st.K=K0.map(v=>v.slice());st.Q=Q0.map(v=>v.slice());P.render();});
};

/* ============================== CH10: why divide by sqrt(d) ============================== */
FIG.dlSqrtD=function(fig){
  const NK=8,DMAX=1024;const st={lg:6,scale:false,seed:1,q:null,K:null};
  function gen(){const r=dlRng(st.seed*977);st.q=[];for(let i=0;i<DMAX;i++)st.q.push(dlGauss(r));st.K=[];for(let j=0;j<NK;j++){const k=[];for(let i=0;i<DMAX;i++)k.push(dlGauss(r));st.K.push(k);}}
  gen();
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,cls:'short',draw:p=>{
    const col=p.col,W=p.W,H=p.H,d=Math.pow(2,st.lg);
    const sc=st.K.map(k=>{let s=0;for(let i=0;i<d;i++)s+=st.q[i]*k[i];return st.scale?s/Math.sqrt(d):s;}),w=dlSoftmax(sc);
    const L0=30,R0=W-16,bw=(R0-L0)/NK,base=H-30,top=34;
    dlSeg(p,L0,base,R0,base,col.ink2,1);dlSeg(p,L0,base-(base-top)/NK,R0,base-(base-top)/NK,col.muted,1,[4,4]);
    p.text(R0,top-18,'uniform = 1/8',col.muted,{size:11,align:'right'});
    for(let j=0;j<NK;j++){const x=L0+j*bw,h=(base-top)*w[j];dlRect(p,x+bw*0.15,base-h,bw*0.7,h,col.v,0.75);
      p.text(x+bw/2,base-h-10,fmt(w[j],2),col.ink,{size:11});p.text(x+bw/2,base+12,'s='+fmt(sc[j],1),col.muted,{size:10});}
    const sd=Math.sqrt(sc.reduce((a,b)=>a+b*b,0)/NK);
    read.innerHTML='d = <b>'+d+'</b> &nbsp; scores '+(st.scale?'q·k / √d':'q·k')+': typical size ≈ '+fmt(sd,2)+' <span class="muted">(theory: '+(st.scale?'1':'√d = '+fmt(Math.sqrt(d),1))+')</span> &nbsp; largest weight = <b class="'+(Math.max(...w)>0.9?'bad':'good')+'">'+fmt(Math.max(...w),3)+'</b>'+
      (Math.max(...w)>0.9?'<br><span class="bad">Saturated: almost one-hot, so the softmax gradient is nearly zero.</span>':'');
  }});
  const g=group(ctrl);
  const lab=slider(g,'log₂ d',1,10,1,st.lg,v=>{st.lg=v;P.render();});
  check(g,' ÷√d',false,v=>{st.scale=v;P.render();});
  button(g,'New vectors',()=>{st.seed++;gen();P.render();});
};

/* ============================== CH11: splitting into heads ============================== */
FIG.dlHeads=function(fig){
  const T=6,D=12;const st={h:3,causal:true};
  const r=dlRng(21),Q=[],K=[];for(let i=0;i<T;i++){Q.push([]);K.push([]);for(let j=0;j<D;j++){Q[i].push(dlGauss(r)*1.4);K[i].push(dlGauss(r)*1.4);}}
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,W=p.W,H=p.H,h=st.h,dk=D/h,HC=[col.v,col.w,col.s,col.i,col.j,col.k];
    const cw=Math.min(24,(W-70)/D),ch=Math.min(20,(H*0.42-30)/T),x0=(W-D*cw)/2,y0=24;
    p.text(x0-8,y0-12,'Q: tokens × d  ('+T+' × '+D+')',col.ink2,{size:12,align:'left'});
    for(let i=0;i<T;i++)for(let j=0;j<D;j++){const v=Q[i][j];dlRect(p,x0+j*cw,y0+i*ch,cw,ch,v>=0?col.v:col.w,Math.min(0.8,Math.abs(v)/3));dlStroke(p,x0+j*cw,y0+i*ch,cw,ch,col.line,0.6);}
    for(let k=0;k<h;k++){dlStroke(p,x0+k*dk*cw+1,y0+1,dk*cw-2,T*ch-2,HC[k%6],2.5);p.text(x0+(k+0.5)*dk*cw,y0+T*ch+11,'head '+(k+1),HC[k%6],{size:11,weight:'700'});}
    const top2=y0+T*ch+34,avail=H-top2-12,sz=Math.min(avail,(W-20)/h-14,130),c=sz/T,gap=(W-h*sz)/(h+1);
    for(let k=0;k<h;k++){const ox=gap+k*(sz+gap);
      for(let i=0;i<T;i++){const sc=[];for(let j=0;j<T;j++){let s=0;for(let m=k*dk;m<(k+1)*dk;m++)s+=Q[i][m]*K[j][m];sc.push(st.causal&&j>i?-Infinity:s/Math.sqrt(dk));}
        const w=dlSoftmax(sc.map(v=>v===-Infinity?-1e9:v));
        for(let j=0;j<T;j++){const masked=st.causal&&j>i;dlRect(p,ox+j*c,top2+i*c,c,c,masked?col.line:HC[k%6],masked?0.3:0.06+0.94*w[j]);}}
      dlStroke(p,ox,top2,sz,sz,HC[k%6],1.5);}
    read.innerHTML='h = <b>'+h+'</b> heads of size d<sub>k</sub> = '+D+'/'+h+' = <b>'+dk+'</b>. Shapes: Q (T, d) = (6, 12) → reshape (6, '+h+', '+dk+') → transpose ('+h+', 6, '+dk+'); scores per head (6, 6), so ('+h+', 6, 6) in all.'+
      '<br><span class="muted">W<sub>Q</sub>, W<sub>K</sub>, W<sub>V</sub>, W<sub>O</sub> together: 4d² = '+(4*D*D)+' weights for any h. Each head scales its scores by 1/√'+dk+'.</span>';
  }});
  dlChoice(ctrl,'heads',[['1',1],['2',2],['3',3],['4',4],['6',6]],3,v=>{st.h=v;P.render();});
  check(group(ctrl),' causal mask',true,v=>{st.causal=v;P.render();});
};

/* ============================== CH12: RoPE rotations ============================== */
FIG.dlRope=function(fig){
  const st={q:[2,0.6],k:[1.2,1.4],m:1,n:3,th:30};let cancel=null;
  const R=(a,v)=>[Math.cos(a)*v[0]-Math.sin(a)*v[1],Math.sin(a)*v[0]+Math.cos(a)*v[1]];
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:2.7,hint:'drag the faint q and k',draw:p=>{
    const col=p.col,t=st.th*Math.PI/180,qm=R(st.m*t,st.q),kn=R(st.n*t,st.k);p.bg();
    p.arrow([0,0],st.q,col.w,2,null,{alpha:0.35,dash:[5,4]});p.arrow([0,0],st.k,col.v,2,null,{alpha:0.35,dash:[5,4]});
    p.arrow([0,0],qm,col.w,3.5,'q at m');p.arrow([0,0],kn,col.v,3.5,'k at n');
    const a1=Math.atan2(qm[1],qm[0]),a2=Math.atan2(kn[1],kn[0]),c=p.ctx;c.save();c.strokeStyle=col.s;c.lineWidth=2;c.beginPath();
    let d=a2-a1;while(d>Math.PI)d-=2*Math.PI;while(d<-Math.PI)d+=2*Math.PI;c.arc(p.X(0),p.Y(0),34,-a1,-(a1+d),d>0);c.stroke();c.restore();
    const dot=V.dot(qm,kn),rel=V.dot(st.q,R((st.n-st.m)*t,st.k));
    read.innerHTML='m = '+st.m+', n = '+st.n+', θ = '+st.th+'° &nbsp; q rotated by '+fmt(st.m*st.th,0)+'°, k by '+fmt(st.n*st.th,0)+'°<br>'+
      'q<sub>m</sub> · k<sub>n</sub> = <span class="big">'+fmt(dot,3)+'</span> &nbsp; = q · R((n − m)θ) k = q · R('+fmt((st.n-st.m)*st.th,0)+'°) k = '+fmt(rel,3)+
      '<br><span class="muted">Lengths unchanged: |q<sub>m</sub>| = '+fmt(Math.hypot(...qm),3)+' = |q|. Unrotated q · k = '+fmt(V.dot(st.q,st.k),3)+'.</span>';
  }});
  P.handles.push({get:()=>st.q,set:(x,y)=>{st.q=[x,y];},color:'w',snap:false},{get:()=>st.k,set:(x,y)=>{st.k=[x,y];},color:'v',snap:false});
  const g=group(ctrl);
  const sm=slider(g,'m',0,12,1,st.m,v=>{st.m=v;P.render();}),sn=slider(g,'n',0,12,1,st.n,v=>{st.n=v;P.render();});
  slider(g,'θ (°)',5,90,5,st.th,v=>{st.th=v;P.render();});
  const g2=group(ctrl);
  button(g2,'Shift both +1',()=>{cancel&&cancel();if(st.m>=12||st.n>=12){st.m-=Math.min(st.m,st.n);st.n-=Math.min(st.m,st.n);}const m0=st.m,n0=st.n;
    cancel=tween(700,u=>{st.m=m0+u;st.n=n0+u;P.render();},()=>{st.m=m0+1;st.n=n0+1;sm.set(st.m);sn.set(st.n);P.render();});},'primary');
  button(g2,'Reset',()=>{cancel&&cancel();st.q=[2,0.6];st.k=[1.2,1.4];st.m=1;st.n=3;sm.set(1);sn.set(3);P.render();});
};

/* ============================== CH12: sinusoidal positional encodings ============================== */
FIG.dlSinus=function(fig){
  const NP=64,D=32;const st={pos:10};
  const pe=(pos,i)=>{const w=Math.pow(10000,-2*Math.floor(i/2)/D);return i%2===0?Math.sin(pos*w):Math.cos(pos*w);};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,W=p.W,H=p.H,L0=40,T0=22,cw=(W-L0-12)/D,ch=(H-T0-26)/NP;
    for(let r=0;r<NP;r++)for(let i=0;i<D;i++){const v=pe(r,i);dlRect(p,L0+i*cw,T0+r*ch,cw+0.5,ch+0.5,v>=0?col.v:col.w,Math.abs(v)*0.85);}
    dlStroke(p,L0-1,T0+st.pos*ch-1,D*cw+2,ch+2,col.ink,2);
    p.text(L0-6,T0+st.pos*ch+ch/2,String(st.pos),col.ink,{size:11,align:'right',weight:'700'});
    p.text(L0-6,T0+ch/2,'0',col.muted,{size:10,align:'right'});p.text(L0-6,T0+(NP-0.5)*ch,String(NP-1),col.muted,{size:10,align:'right'});
    p.text(L0,T0-11,'dim 0 (fast)',col.muted,{size:11,align:'left'});p.text(W-12,T0-11,'dim '+(D-1)+' (slow)',col.muted,{size:11,align:'right'});
    p.text((L0+W)/2,H-10,'position ↓, dimension →',col.muted,{size:11});
    let dot=0;for(let i=0;i<D;i++)dot+=pe(st.pos,i)*pe(0,i);
    read.innerHTML='p<sub>'+st.pos+'</sub> = ('+[0,1,2,3,4,5].map(i=>fmt(pe(st.pos,i),3)).join(', ')+', …) &nbsp; <span class="muted">(pairs: sin, cos at ω = 1, then ω = '+fmt(Math.pow(10000,-2/D),3)+', …)</span>'+
      '<br>p<sub>'+st.pos+'</sub> · p<sub>0</sub> = Σ cos('+st.pos+'·ωᵢ) = <b>'+fmt(dot,3)+'</b> &nbsp; <span class="muted">(p · p = '+D/2+' for every position; nearby positions have larger dot products)</span>';
  }});
  slider(group(ctrl),'position',0,NP-1,1,st.pos,v=>{st.pos=v;P.render();});
};
