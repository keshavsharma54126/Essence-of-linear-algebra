/* Figures for Module 5: Linear Algebra II. Each FIG.la2<Name> matches a <figure data-fig="la2<Name>"> in a chapter. */

/* ---------- small helpers shared by this module's figures ---------- */
const LA2={
  rot:t=>[Math.cos(t),-Math.sin(t),Math.sin(t),Math.cos(t)],
  // eigen-decomposition of a symmetric 2x2 [a,b;b,c]: returns {l1>=l2, v1, v2} with unit eigenvectors
  sym2(a,b,c){const m=(a+c)/2,r=Math.hypot((a-c)/2,b),l1=m+r,l2=m-r;let v1;
    if(Math.abs(b)>1e-12)v1=[l1-c,b];else v1=a>=c?[1,0]:[0,1];const n=Math.hypot(v1[0],v1[1]);v1=[v1[0]/n,v1[1]/n];return{l1,l2,v1,v2:[-v1[1],v1[0]]};},
  // SVD of a 2x2 matrix [a,b,c,d] (row-major). V is a rotation by angle phi; U = rotation(theta) possibly times diag(1,-1).
  svd2(A){const[a,b,c,d]=A;const E=LA2.sym2(a*a+c*c,a*b+c*d,b*b+d*d);const s1=Math.sqrt(Math.max(E.l1,0)),s2=Math.sqrt(Math.max(E.l2,0));
    let v1=E.v1,v2=E.v2;// make V a rotation: v2 = 90deg turn of v1 (already)
    const Av1=M2.ap(A,v1);let u1=s1>1e-12?[Av1[0]/s1,Av1[1]/s1]:[1,0];
    const Av2=M2.ap(A,v2);let u2;if(s2>1e-9)u2=[Av2[0]/s2,Av2[1]/s2];else u2=[-u1[1],u1[0]];
    const flip=(u1[0]*u2[1]-u1[1]*u2[0])<0; // U is a reflection
    return{s1,s2,v1,v2,u1,u2,phi:Math.atan2(v1[1],v1[0]),theta:Math.atan2(u1[1],u1[0]),flip};},
  circle(n,r){const o=[];for(let k=0;k<n;k++){const t=k/n*Math.PI*2;o.push([r*Math.cos(t),r*Math.sin(t)]);}return o;},
  rightAngle(p,at,d1,d2,col,size){const s=(size||0.22);const a=[at[0]+d1[0]*s,at[1]+d1[1]*s],b=[a[0]+d2[0]*s,a[1]+d2[1]*s],c=[at[0]+d2[0]*s,at[1]+d2[1]*s];
    const x=p.ctx;x.save();x.strokeStyle=col;x.lineWidth=1.5;x.beginPath();x.moveTo(p.X(a[0]),p.Y(a[1]));x.lineTo(p.X(b[0]),p.Y(b[1]));x.lineTo(p.X(c[0]),p.Y(c[1]));x.stroke();x.restore();},
  unit:v=>{const n=Math.hypot(v[0],v[1]);return n<1e-12?[0,0]:[v[0]/n,v[1]/n];},
  rng(seed){let s=seed>>>0||1;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296;};},
  gauss(r){let u=0,v=0;while(u===0)u=r();v=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);}
};

/* ============================== CH1: orthonormal coordinates ============================== */
FIG.la2Ortho=function(fig){
  const st={q:[0.6,0.8].map(x=>x*2.5),x:[2,1]};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,hint:'drag the teal tip and the gold x',draw:p=>{
    const col=p.col;p.bg();const q1=LA2.unit(st.q),q2=[-q1[1],q1[0]],x=st.x;
    p.line(q1,col.i,1,[3,5],.5);p.line(q2,col.j,1,[3,5],.5);
    const c1=V.dot(q1,x),c2=V.dot(q2,x),a=V.sc(q1,c1),b=V.sc(q2,c2);
    p.poly([[0,0],a,x,b],col.fill,null,0,.8);
    const cx=p.ctx;cx.save();cx.strokeStyle=col.muted;cx.setLineDash([5,4]);cx.lineWidth=1.5;cx.beginPath();p.seg(x,a);p.seg(x,b);cx.stroke();cx.restore();
    p.arrow([0,0],a,col.i,2.5,null,{alpha:.55});p.arrow([0,0],b,col.j,2.5,null,{alpha:.55});
    if(Math.abs(c1)>0.25)LA2.rightAngle(p,a,V.sc(q1,-Math.sign(c1)),V.sc(q2,Math.sign(c2)||1),col.muted);
    p.arrow([0,0],q1,col.i,4,'q₁');p.arrow([0,0],q2,col.j,4,'q₂');
    p.arrow([0,0],x,col.v,3.5,'x');
    p.label(V.sc(a,0.5),'c₁ = '+fmt(c1),col.i,{size:12});p.label(V.sc(b,0.5),'c₂ = '+fmt(c2),col.j,{size:12});
    read.innerHTML='q₁ = '+vs(q1)+', q₂ = '+vs(q2)+' &nbsp; <span class="muted">(q₁·q₂ = '+fmt(V.dot(q1,q2),3)+', |q₁| = |q₂| = 1)</span><br>'+
      'c₁ = q₁·x = <b>'+fmt(c1)+'</b>, &nbsp; c₂ = q₂·x = <b>'+fmt(c2)+'</b> &nbsp; → &nbsp; x = '+fmt(c1)+'·q₁ + '+fmt(c2)+'·q₂<br>'+
      'Pythagoras: c₁² + c₂² = '+fmt(c1*c1+c2*c2)+' &nbsp; and &nbsp; |x|² = '+fmt(V.dot(x,x))+' <span class="good">✓ equal</span>';
  }});
  P.handles.push({get:()=>st.q,set:(x,y)=>{if(Math.hypot(x,y)>0.3)st.q=[x,y];},color:'s',snap:false},{get:()=>st.x,set:(x,y)=>{st.x=[x,y];},color:'v'});
  const g=group(ctrl);
  button(g,'Standard basis',()=>{st.q=[2.5,0];P.render();});
  button(g,'Tilt 53° (worked example)',()=>{st.q=[1.5,2];st.x=[2,1];P.render();},'primary');
  button(g,'Spin the basis',()=>{const t0=Math.atan2(st.q[1],st.q[0]);tween(2200,t=>{const a=t0+t*Math.PI*2;st.q=[2.5*Math.cos(a),2.5*Math.sin(a)];P.render();});});
};

/* ============================== CH2: projection onto a line ============================== */
FIG.la2Project=function(fig){
  const st={a:[3,1],b:[1,3]};
  const read=panel(fig,'read');
  const P=new Plane(fig,{range:4.2,hint:'drag b (gold) and a (blue)',draw:p=>{
    const col=p.col;p.bg();const{a,b}=st,aa=V.dot(a,a);if(aa<1e-9)return;
    const xh=V.dot(a,b)/aa,pp=V.sc(a,xh),e=V.sub(b,pp),en=Math.hypot(e[0],e[1]);
    p.line(a,col.k,1.5,null,.45);
    const c=p.ctx;c.save();c.strokeStyle=col.muted;c.globalAlpha=.6;c.setLineDash([2,4]);c.beginPath();c.arc(p.X(b[0]),p.Y(b[1]),en*p.s,0,Math.PI*2);c.stroke();c.restore();
    if(en>0.25&&Math.hypot(pp[0],pp[1])>0.05)LA2.rightAngle(p,pp,LA2.unit(V.sc(pp,-1)),LA2.unit(e),col.muted);
    p.arrow([0,0],a,col.k,3.5,'a');p.arrow([0,0],b,col.v,3.5,'b');p.arrow([0,0],pp,col.i,4,'p');
    p.arrow(pp,b,col.j,2.5,null,{dash:[6,4]});if(en>0.4)p.label(V.add(pp,V.sc(e,0.5)),'e',col.j,{size:14,weight:'700'});
    read.innerHTML='x̂ = (a·b)/(a·a) = '+fmt(V.dot(a,b))+' / '+fmt(aa)+' = <b>'+fmt(xh,3)+'</b> &nbsp; p = x̂·a = <span class="ci">'+vs(pp)+'</span><br>'+
      'e = b − p = <span class="cj">'+vs(e)+'</span>, &nbsp; e·a = '+fmt(V.dot(e,a),3)+' <span class="good">(perpendicular)</span> &nbsp; distance |e| = '+fmt(en,3);
  }});
  P.handles.push({get:()=>st.b,set:(x,y)=>{st.b=[x,y]},color:'v'},{get:()=>st.a,set:(x,y)=>{if(Math.hypot(x,y)>0.3)st.a=[x,y]},color:'k'});
};

/* ============================== CH2: least-squares line ============================== */
FIG.la2LSQ=function(fig){
  const st={pts:[[-3,-1.6],[-1.8,-0.2],[-0.5,-0.9],[0.6,0.9],[1.9,0.6],[3.1,2.2]],best:true,c:0,m:0.5};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const fit=()=>{const n=st.pts.length;let St=0,Sy=0,Stt=0,Sty=0;st.pts.forEach(([t,y])=>{St+=t;Sy+=y;Stt+=t*t;Sty+=t*y;});
    const D=n*Stt-St*St;if(Math.abs(D)<1e-9)return{c:Sy/n,m:0,sing:true};return{m:(n*Sty-St*Sy)/D,c:(Stt*Sy-St*Sty)/D,sing:false};};
  const sse=(c,m)=>st.pts.reduce((s,[t,y])=>s+(y-c-m*t)**2,0);
  const P=new Plane(fig,{range:4.2,hint:'drag the data points',draw:p=>{
    const col=p.col;p.bg();const F=fit(),c=st.best?F.c:st.c,m=st.best?F.m:st.m;
    if(!st.best)p.line([1,F.m],col.s,1.5,[5,5],.5,[0,F.c]);
    p.line([1,m],st.best?col.s:col.w,3,null,1,[0,c]);
    const cx=p.ctx;let sumr=0;
    st.pts.forEach(([t,y])=>{const yh=c+m*t;sumr+=y-yh;cx.save();cx.strokeStyle=col.j;cx.lineWidth=2.5;cx.beginPath();p.seg([t,y],[t,yh]);cx.stroke();
      const r=Math.abs(y-yh)*p.s;cx.globalAlpha=.10;cx.fillStyle=col.j;cx.fillRect(p.X(t),Math.min(p.Y(y),p.Y(yh)),r,r);cx.restore();});
    st.pts.forEach(q=>p.dot(q,col.v,5));
    const E=sse(c,m),Eb=sse(F.c,F.m);
    read.innerHTML=(st.best?'Best fit: ':'Your line: ')+'y = '+fmt(c,3)+' + '+fmt(m,3)+'·t &nbsp; sum of squared residuals = <b>'+fmt(E,3)+'</b>'+
      (st.best?' &nbsp; <span class="muted">(residuals sum to '+fmt(sumr,3)+')</span>':'<br>Best possible: '+fmt(Eb,3)+' &nbsp; '+(E-Eb<1e-6?'<span class="good">you found it!</span>':'<span class="warn">yours is '+fmt(E-Eb,3)+' worse</span>'))+
      '<br><span class="muted">Normal equations: [n Σt; Σt Σt²]·(c, m) = (Σy, Σty). The pale squares have area = each squared residual.</span>';
  }});
  st.pts.forEach((q,i)=>P.handles.push({get:()=>st.pts[i],set:(x,y)=>{st.pts[i]=[x,y]},color:'v',snap:false}));
  const g=group(ctrl);
  check(g,' best fit',true,v=>{st.best=v;if(!v){const F=fit();st.c=F.c+0.8;st.m=F.m-0.3;sc.set(st.c);sm.set(st.m);}P.render();});
  const sc=slider(g,'c',-3,3,0.01,0,v=>{st.c=v;if(!st.best)P.render();});
  const sm=slider(g,'m',-2,2,0.01,0.5,v=>{st.m=v;if(!st.best)P.render();});
  button(group(ctrl),'Add an outlier',()=>{if(st.pts.length<9){st.pts.push([2.5,-3]);const i=st.pts.length-1;P.handles.push({get:()=>st.pts[i],set:(x,y)=>{st.pts[i]=[x,y]},color:'v',snap:false});}P.render();});
};

/* ============================== CH3: Gram–Schmidt step by step ============================== */
FIG.la2GS=function(fig){
  const st={a1:[3,1],a2:[1.5,2.5],step:0,t:1};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,hint:'drag a₁ and a₂, then press Next step',draw:p=>{
    const col=p.col;p.bg();const{a1,a2,step,t}=st;const n1=Math.hypot(a1[0],a1[1]);if(n1<1e-6)return;
    const q1=V.sc(a1,1/n1),r12=V.dot(q1,a2),sh=V.sc(q1,r12),v2=V.sub(a2,sh),r22=Math.hypot(v2[0],v2[1]),q2=r22>1e-9?V.sc(v2,1/r22):[0,0];
    p.line(q1,col.i,1,[3,5],.45);
    // a1 / q1
    if(step===0)p.arrow([0,0],a1,col.i,3.5,'a₁');
    else{p.arrow([0,0],a1,col.i,2,null,{alpha:.25});const cur=step===1?V.add(a1,V.sc(V.sub(q1,a1),t)):q1;p.arrow([0,0],cur,col.i,4,'q₁');}
    // a2 / v2 / q2
    if(step<2)p.arrow([0,0],a2,col.j,3.5,'a₂');
    else if(step===2){p.arrow([0,0],a2,col.j,2,null,{alpha:.3});p.arrow([0,0],sh,col.k,3,'shadow',{size:12});
      const cur=V.sub(a2,V.sc(sh,t));p.arrow(V.sc(sh,1-t),a2,col.muted,1.5,null,{dash:[5,4]});p.arrow([0,0],cur,col.j,4,t>0.98?'v₂':null);
      if(t>0.98&&r22>0.3)LA2.rightAngle(p,[0,0],q1,V.sc(v2,1/r22),col.muted,0.3);}
    else{p.arrow([0,0],a2,col.j,2,null,{alpha:.25});p.arrow([0,0],v2,col.j,2,null,{alpha:.35,dash:[5,4]});const cur=V.add(v2,V.sc(V.sub(q2,v2),t));p.arrow([0,0],cur,col.j,4,'q₂');
      if(r22>0.3)LA2.rightAngle(p,[0,0],q1,q2,col.muted,0.3);}
    if(step>=1)p.dot([0,0],col.ink,3);
    const msg=['Start: two independent vectors a₁, a₂.','Step 1: q₁ = a₁ / |a₁| &nbsp; (r₁₁ = |a₁| = '+fmt(n1,3)+')',
      'Step 2: v₂ = a₂ − (q₁·a₂)q₁ &nbsp; (r₁₂ = q₁·a₂ = '+fmt(r12,3)+'), and v₂·q₁ = '+fmt(V.dot(v2,q1),3),'Step 3: q₂ = v₂ / |v₂| &nbsp; (r₂₂ = |v₂| = '+fmt(r22,3)+'). Done: q₁ ⟂ q₂, both unit length.'][step];
    const R=[[step>=1?fmt(n1,3):'?',step>=2?fmt(r12,3):'?'],[0,step>=3?fmt(r22,3):'?']];
    read.innerHTML=msg+'<br>R = '+mat(R)+' &nbsp; '+(step>=3?'<span class="muted">check: column 2 of QR = '+fmt(r12,2)+'·q₁ + '+fmt(r22,2)+'·q₂ = '+vs(V.add(V.sc(q1,r12),V.sc(q2,r22)))+' = a₂ ✓</span>':'')+
      (r22<0.05?'<br><span class="warn">a₂ is (almost) on the line of a₁: v₂ ≈ 0, the vectors are dependent.</span>':'');
  }});
  const reset=()=>{cancel&&cancel();st.t=1;};
  P.handles.push({get:()=>st.a1,set:(x,y)=>{if(Math.hypot(x,y)>0.3)st.a1=[x,y];},color:'i',start:reset},{get:()=>st.a2,set:(x,y)=>{st.a2=[x,y];},color:'j',start:reset,hidden:()=>false});
  const g=group(ctrl);
  button(g,'Next step ▶',()=>{cancel&&cancel();if(st.step>=3){st.step=0;st.t=1;P.render();return;}st.step++;st.t=0;cancel=tween(900,t=>{st.t=t;P.render();});},'primary');
  button(g,'Start over',()=>{reset();st.step=0;P.render();});
  button(g,'Nearly dependent',()=>{reset();st.a1=[3,1];st.a2=[2.4,0.9];st.step=0;P.render();});
};

/* ============================== CH4: symmetric matrix → ellipse with eigenvector axes ============================== */
FIG.la2Spectral=function(fig){
  const st={a:2,b:1,c:2,ang:0.5,sym:true};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const M=()=>st.sym?[st.a,st.b,st.b,st.c]:[st.a,st.b,0,st.c];
  const circ=LA2.circle(120,1);
  const P=new Plane(fig,{range:4.2,hint:'drag the gold point around the circle',draw:p=>{
    const col=p.col;p.bg();const A=M();
    p.poly(circ,null,col.muted,1.2,1,[4,4]);
    p.poly(circ.map(q=>M2.ap(A,q)),col.fill,col.s,2,1);
    const x=[Math.cos(st.ang),Math.sin(st.ang)],y=M2.ap(A,x);
    let h='';
    if(st.sym){const E=LA2.sym2(st.a,st.b,st.c);
      p.line(E.v1,col.i,1,[3,5],.5);p.line(E.v2,col.j,1,[3,5],.5);
      p.arrow([0,0],V.sc(E.v1,E.l1),col.i,3.5,'λ₁q₁');p.arrow([0,0],V.sc(E.v2,E.l2),col.j,3.5,'λ₂q₂');
      if(Math.abs(E.l1)>0.3&&Math.abs(E.l2)>0.3)LA2.rightAngle(p,[0,0],V.sc(E.v1,Math.sign(E.l1)),V.sc(E.v2,Math.sign(E.l2)),col.muted,0.3);
      h='S = '+m2h(A)+' &nbsp; λ₁ = <b class="ci">'+fmt(E.l1,3)+'</b>, q₁ = '+vs(E.v1)+' &nbsp; λ₂ = <b class="cj">'+fmt(E.l2,3)+'</b>, q₂ = '+vs(E.v2)+
        '<br>q₁·q₂ = '+fmt(V.dot(E.v1,E.v2),3)+' <span class="good">(perpendicular)</span> &nbsp; ellipse semi-axes |λ₁| = '+fmt(Math.abs(E.l1),3)+', |λ₂| = '+fmt(Math.abs(E.l2),3)+
        (Math.abs(E.l2)<1e-9||Math.abs(E.l1)<1e-9?' <span class="warn">(an eigenvalue is 0: the circle is flattened to a segment)</span>':'');
    }else{const a=st.a,b=st.b,c=st.c;const e1=[1,0];let e2=LA2.unit([b,c-a]);if(Math.abs(c-a)<1e-9&&Math.abs(b)>1e-9)e2=null;
      p.line(e1,col.i,1.5,[3,5],.7);if(e2)p.line(e2,col.j,1.5,[3,5],.7);
      p.arrow([0,0],V.sc(e1,a),col.i,3.5,'λ₁v₁');if(e2)p.arrow([0,0],V.sc(e2,c),col.j,3.5,'λ₂v₂');
      const ang=e2?Math.acos(Math.abs(V.dot(e1,e2)))*180/Math.PI:0;
      h='A = '+m2h(A)+' <span class="warn">(not symmetric)</span> &nbsp; eigenvalues '+fmt(a,3)+' and '+fmt(c,3)+'<br>'+
        (e2?'eigenvectors '+vs(e1)+' and '+vs(e2)+' meet at <b>'+fmt(ang,1)+'°</b>, not 90°: the ellipse\'s axes are no longer the eigenvectors.':'only one eigenvector direction (a defective matrix).');}
    p.arrow([0,0],x,col.v,2,null,{alpha:.5});p.arrow([0,0],y,col.v,3,'Sx');
    read.innerHTML=h+'<br><span class="muted">x = '+vs(x)+' → Sx = '+vs(y)+'</span>';
  }});
  P.handles.push({get:()=>[Math.cos(st.ang),Math.sin(st.ang)],set:(x,y)=>{st.ang=Math.atan2(y,x);},color:'v',snap:false});
  const g=group(ctrl);
  const sa=slider(g,'a',-3,3,0.1,st.a,v=>{st.a=v;P.render();}),sb=slider(g,'b',-3,3,0.1,st.b,v=>{st.b=v;P.render();}),sc=slider(g,'c',-3,3,0.1,st.c,v=>{st.c=v;P.render();});
  const g2=group(ctrl);
  const tb=button(g2,'Make it non-symmetric',()=>{st.sym=!st.sym;tb.textContent=st.sym?'Make it non-symmetric':'Make it symmetric again';P.render();});
  [['½·[5 2; 2 2]',[2.5,1,1]],['[2 1; 1 2]',[2,1,2]],['[0 1; 1 0]',[0,1,0]],['[1 1; 1 1]',[1,1,1]]].forEach(([n,v])=>button(g2,n,()=>{st.a=v[0];st.b=v[1];st.c=v[2];sa.set(st.a);sb.set(st.b);sc.set(st.c);P.render();}));
  button(g2,'Sweep x around',()=>{const a0=st.ang;tween(2600,t=>{st.ang=a0+t*Math.PI*2;P.render();});});
};

/* ============================== CH5: quadratic form heat map ============================== */
FIG.la2Quad=function(fig){
  const st={a:2,b:-1,c:2,x:[1,1]};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const q=(x,y)=>st.a*x*x+2*st.b*x*y+st.c*y*y;
  const P=new Plane(fig,{range:3,hint:'drag the gold point',draw:p=>{
    const col=p.col,cx=p.ctx,B=6;
    for(let py=0;py<p.H;py+=B)for(let px=0;px<p.W;px+=B){const[x,y]=p.inv(px+B/2,py+B/2),v=q(x,y);if(Math.abs(v)<1e-9)continue;
      const band=Math.floor(Math.sqrt(Math.abs(v))*2)%2;cx.globalAlpha=Math.min(.55,.12+.05*Math.sqrt(Math.abs(v)))+(band?.12:0);cx.fillStyle=v>0?col.k:col.j;cx.fillRect(px,py,B,B);}
    cx.globalAlpha=1;p.bg();
    const E=LA2.sym2(st.a,st.b,st.c);p.line(E.v1,col.ink2,1.2,[6,5],.8);p.line(E.v2,col.ink2,1.2,[6,5],.8);
    // level curve q = 1 (and q = -1) traced in eigen-coordinates
    [1,-1].forEach(lev=>{for(const s1 of[1,-1])for(const s2 of[1,-1]){cx.save();cx.strokeStyle=col.ink;cx.lineWidth=2;cx.beginPath();let started=false;
      for(let k=0;k<=200;k++){const u=-4+8*k/200;// param along q1 coordinate
        let c1,c2;if(Math.abs(E.l2)>1e-9){const r=(lev-E.l1*u*u)/E.l2;if(r<0){started=false;continue;}c1=u;c2=s2*Math.sqrt(r);}else continue;
        if(s1<0)continue;const pt=V.add(V.sc(E.v1,c1),V.sc(E.v2,c2));if(Math.abs(pt[0])>6||Math.abs(pt[1])>6){started=false;continue;}
        if(!started){cx.moveTo(p.X(pt[0]),p.Y(pt[1]));started=true;}else cx.lineTo(p.X(pt[0]),p.Y(pt[1]));}
      cx.stroke();cx.restore();}});
    const x=st.x,g=V.sc(M2.ap([st.a,st.b,st.b,st.c],x),2),gn=Math.hypot(g[0],g[1]);
    if(gn>1e-6)p.arrow(x,V.add(x,V.sc(g,Math.min(1.2,gn)/gn)),col.v,3,'∇q');
    const kind=E.l2>1e-9?['<span class="good">positive definite</span>','a bowl: every direction goes up']:E.l2>-1e-9&&E.l1>1e-9?['<span class="warn">positive semidefinite</span>','a trough: flat along q₂']:
      E.l1<-1e-9?['<span class="bad">negative definite</span>','a dome: every direction goes down']:E.l1<1e-9&&E.l2<-1e-9?['<span class="warn">negative semidefinite</span>','an upside-down trough']:
      E.l1>1e-9&&E.l2<-1e-9?['<span class="bad">indefinite</span>','a saddle: up along q₁, down along q₂']:['zero','flat'];
    const D=st.a*st.c-st.b*st.b;
    read.innerHTML='S = '+m2h([st.a,st.b,st.b,st.c])+' &nbsp; q = '+fmt(st.a)+'x² + '+fmt(2*st.b)+'xy + '+fmt(st.c)+'y² &nbsp; → '+kind[0]+' ('+kind[1]+')<br>'+
      'eigenvalues λ₁ = '+fmt(E.l1,3)+', λ₂ = '+fmt(E.l2,3)+' &nbsp; tests: a = '+fmt(st.a)+(st.a>0?' > 0':' ≤ 0')+', ac − b² = '+fmt(D,3)+(D>0?' > 0':' ≤ 0')+
      '<br>at x = '+vs(x)+': q(x) = <b>'+fmt(q(x[0],x[1]),3)+'</b>, gradient 2Sx = '+vs(g)+' <span class="muted">(black curve: q = ±1)</span>';
  }});
  P.handles.push({get:()=>st.x,set:(x,y)=>{st.x=[x,y];},color:'v',snap:false});
  const g=group(ctrl);
  const sa=slider(g,'a',-3,3,0.1,st.a,v=>{st.a=v;P.render();}),sb=slider(g,'b',-3,3,0.1,st.b,v=>{st.b=v;P.render();}),sc=slider(g,'c',-3,3,0.1,st.c,v=>{st.c=v;P.render();});
  const g2=group(ctrl,'Presets:');
  [['Bowl (PD)',[2,-1,2]],['Trough (PSD)',[1,1,1]],['Saddle',[1,3,1]],['Dome',[-2,0.5,-1]],['Narrow bowl',[3,0,0.3]]].forEach(([n,v])=>button(g2,n,()=>{[st.a,st.b,st.c]=v;sa.set(v[0]);sb.set(v[1]);sc.set(v[2]);P.render();}));
};

/* ============================== CH6: SVD as rotate → stretch → rotate ============================== */
FIG.la2SVD=function(fig){
  const st={A:[1,1,0,1],t:3};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const circ=LA2.circle(120,1);
  const dec=()=>{const S=LA2.svd2(st.A);let{phi,theta}=S;if(phi>Math.PI/2){phi-=Math.PI;theta+=Math.PI;}else if(phi<-Math.PI/2){phi+=Math.PI;theta+=Math.PI;}
    theta=Math.atan2(Math.sin(theta),Math.cos(theta));return Object.assign(S,{phi,theta});};
  const stageM=(S,t)=>{const a=clamp(t,0,1),b=clamp(t-1,0,1),c=clamp(t-2,0,1);
    const R1=LA2.rot(-S.phi*a),D=[lerp(1,S.s1,b),0,0,lerp(1,S.s2,b)],R3=M2.mul(LA2.rot(S.theta*c),S.flip?[1,0,0,1-2*c]:M2.I);
    return M2.mul(R3,M2.mul(D,R1));};
  const P=new Plane(fig,{range:4,hint:'press Play, or type a matrix',draw:p=>{
    const col=p.col;p.bg();const S=dec(),M=stageM(S,st.t);
    p.tgrid(M,col.tgrid,.5,8);
    p.poly(circ.map(q=>M2.ap(st.A,q)),null,col.muted,1.5,1,[6,5]);
    p.poly(circ.map(q=>M2.ap(M,q)),col.fill,col.v,2.5,1);
    const v1=[Math.cos(S.phi),Math.sin(S.phi)],v2=[-v1[1],v1[0]];
    const a1=M2.ap(M,v1),a2=M2.ap(M,v2);
    p.arrow([0,0],a1,col.i,3.5,st.t>2.99?'σ₁u₁':st.t<0.01?'v₁':null);p.arrow([0,0],a2,col.j,3.5,st.t>2.99?'σ₂u₂':st.t<0.01?'v₂':null);
    const stg=st.t<0.01?'Start: the unit circle and the right singular vectors v₁, v₂.':st.t<=1?'Step 1: Vᵀ rotates v₁, v₂ onto the x and y axes.':st.t<=2?'Step 2: Σ stretches the x-axis by σ₁ and the y-axis by σ₂.':
      st.t<2.99?'Step 3: U '+(S.flip?'reflects and ':'')+'rotates the axes onto u₁, u₂.':'Done: UΣVᵀ = A. The ellipse matches A applied to the circle (dashed).';
    const u1=[Math.cos(S.theta),Math.sin(S.theta)],u2=S.flip?[Math.sin(S.theta),-Math.cos(S.theta)]:[-u1[1],u1[0]];
    read.innerHTML=stg+'<br>σ₁ = <b>'+fmt(S.s1,3)+'</b>, σ₂ = <b>'+fmt(S.s2,3)+'</b> &nbsp; v₁ = '+vs(v1)+', v₂ = '+vs(v2)+' &nbsp; u₁ = '+vs(u1)+', u₂ = '+vs(u2)+
      '<br><span class="muted">Vᵀ = rotate by '+fmt(-S.phi*180/Math.PI,1)+'°, &nbsp; U = '+(S.flip?'reflect, then ':'')+'rotate by '+fmt(S.theta*180/Math.PI,1)+'° &nbsp; |det A| = '+fmt(Math.abs(M2.det(st.A)),3)+' = σ₁σ₂ = '+fmt(S.s1*S.s2,3)+
      (S.s2<1e-9?' &nbsp; (σ₂ = 0: rank 1, the circle collapses to a segment)':'')+'</span>';
  }});
  const play=(from,to)=>{cancel&&cancel();st.t=from;cancel=tween(1300*(to-from),u=>{st.t=lerp(from,to,u);sl.set(st.t);P.render();});};
  const mi=matInput(group(ctrl,'A ='),2,2,st.A,v=>{cancel&&cancel();st.A=v;st.t=3;sl.set(3);P.render();});
  const g=group(ctrl);
  button(g,'▶ Play',()=>play(0,3),'primary');
  button(g,'Vᵀ',()=>play(0,1));button(g,'Σ',()=>play(1,2));button(g,'U',()=>play(2,3));
  const sl=slider(g,'t',0,3,0.01,3,v=>{cancel&&cancel();st.t=v;P.render();});
  const pre=group(ctrl,'Presets:');
  [['Shear',[1,1,0,1]],['Worked example ÷ 2',[1.5,0,2,2.5]],['Reflect + stretch',[0,2,1,0]],['Rotation',[0.8,-0.6,0.6,0.8]],['Rank 1',[1,2,0.5,1]],['Symmetric',[2,1,1,2]]]
    .forEach(([n,M])=>button(pre,n,()=>{st.A=M.slice();mi.set(st.A);play(0,3);}));
};

/* ============================== CH7: rank-k image compression ============================== */
LA2.jacobiSVD=function(A,m,n){// A: Float64Array row-major m×n (m ≥ n). Returns {U (m×n col vectors), s, V (n×n)} sorted by s desc.
  const U=[],V=[];for(let j=0;j<n;j++){const c=new Float64Array(m);for(let i=0;i<m;i++)c[i]=A[i*n+j];U.push(c);const v=new Float64Array(n);v[j]=1;V.push(v);}
  for(let sweep=0;sweep<40;sweep++){let off=0;
    for(let p=0;p<n-1;p++)for(let q=p+1;q<n;q++){const up=U[p],uq=U[q];let a=0,b=0,g=0;for(let i=0;i<m;i++){a+=up[i]*up[i];b+=uq[i]*uq[i];g+=up[i]*uq[i];}
      if(Math.abs(g)<=1e-13*Math.sqrt(a*b)||g===0)continue;off=Math.max(off,Math.abs(g)/Math.sqrt(a*b));
      const z=(b-a)/(2*g),t=(z>=0?1:-1)/(Math.abs(z)+Math.sqrt(1+z*z)),c=1/Math.sqrt(1+t*t),s=c*t;
      for(let i=0;i<m;i++){const x=up[i],y=uq[i];up[i]=c*x-s*y;uq[i]=s*x+c*y;}
      const vp=V[p],vq=V[q];for(let i=0;i<n;i++){const x=vp[i],y=vq[i];vp[i]=c*x-s*y;vq[i]=s*x+c*y;}}
    if(off<1e-11)break;}
  const out=U.map((u,j)=>{let s=0;for(let i=0;i<m;i++)s+=u[i]*u[i];s=Math.sqrt(s);const uu=new Float64Array(m);if(s>1e-14)for(let i=0;i<m;i++)uu[i]=u[i]/s;return{s,u:uu,v:V[j]};});
  out.sort((x,y)=>y.s-x.s);return out;};
FIG.la2Compress=function(fig){
  const N=48,st={pic:'smiley',k:5,layer:false,noise:false,img:null,clean:null,svd:null};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const make=pic=>{const cv=document.createElement('canvas');cv.width=N;cv.height=N;const c=cv.getContext('2d');c.fillStyle='#fff';c.fillRect(0,0,N,N);c.fillStyle='#000';c.strokeStyle='#000';
    if(pic==='smiley'){c.lineWidth=3;c.beginPath();c.arc(24,24,20,0,Math.PI*2);c.stroke();c.beginPath();c.arc(17,18,3.2,0,Math.PI*2);c.arc(31,18,3.2,0,Math.PI*2);c.fill();
      c.lineWidth=3;c.beginPath();c.arc(24,25,11,0.15*Math.PI,0.85*Math.PI);c.stroke();}
    else if(pic==='text'){c.font='bold 21px sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('SVD',24,15);c.font='bold 19px sans-serif';c.fillText('ML',24,36);}
    else if(pic==='blocks'){c.fillRect(4,4,16,40);c.fillRect(28,4,16,16);c.fillRect(28,28,16,16);c.fillStyle='#888';c.fillRect(4,24,40,6);}
    else{for(let i=0;i<N;i++)for(let j=0;j<N;j++){const v=0.5+0.5*Math.sin(i/4)*Math.cos(j/6)+0.2*Math.sin((i+j)/3);c.fillStyle='rgb('+Array(3).fill(Math.round(255*(1-clamp(v,0,1)))).join(',')+')';c.fillRect(j,i,1,1);}}
    const d=c.getImageData(0,0,N,N).data,a=new Float64Array(N*N);for(let i=0;i<N*N;i++)a[i]=1-d[4*i]/255;return a;};
  const load=()=>{st.clean=make(st.pic);st.img=Float64Array.from(st.clean);if(st.noise){const r=LA2.rng(7);for(let i=0;i<N*N;i++)st.img[i]+=0.18*LA2.gauss(r);}st.svd=LA2.jacobiSVD(st.img,N,N);};
  const approx=(k,only)=>{const out=new Float64Array(N*N);const L=only?[st.svd[k-1]]:st.svd.slice(0,k);for(const{s,u,v}of L)for(let i=0;i<N;i++){const su=s*u[i];if(su===0)continue;for(let j=0;j<N;j++)out[i*N+j]+=su*v[j];}return out;};
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,c=p.ctx;if(!st.svd)load();
    const narrow=p.W<520,pad=12,chartH=narrow?70:90,size=Math.floor(Math.min((p.W-3*pad)/2,p.H-chartH-3*pad-14)),px=size/N;
    const x0=Math.round((p.W-(2*size+pad))/2),y0=pad+14;
    const B=approx(st.k,st.layer);let mx=1;if(st.layer){mx=0;for(const x of B)mx=Math.max(mx,Math.abs(x));mx=mx||1;}
    const paint=(arr,X,signed)=>{for(let i=0;i<N;i++)for(let j=0;j<N;j++){let v=arr[i*N+j];let g;
      if(signed){const t=clamp(v/mx,-1,1);g=t>=0?'rgb('+Math.round(255-200*t)+','+Math.round(255-120*t)+',255)':'rgb(255,'+Math.round(255+150*t)+','+Math.round(255+200*t)+')';}
      else{const w=Math.round(255*(1-clamp(v,0,1)));g='rgb('+w+','+w+','+w+')';}
      c.fillStyle=g;c.fillRect(X+j*px,y0+i*px,Math.ceil(px),Math.ceil(px));}
      c.strokeStyle=col.line;c.lineWidth=1;c.strokeRect(X-.5,y0-.5,size+1,size+1);};
    paint(st.img,x0,false);paint(B,x0+size+pad,st.layer);
    p.text(x0+size/2,y0-8,st.noise?'original + noise':'original (rank '+st.svd.filter(o=>o.s>1e-8*st.svd[0].s).length+')',col.ink2,{size:12});
    p.text(x0+1.5*size+pad,y0-8,st.layer?'layer '+st.k+' only: σ'+st.k+'u'+st.k+'v'+st.k+'ᵀ (blue +, red −)':'rank-'+st.k+' approximation',col.ink2,{size:12});
    // singular value bars
    const cy=y0+size+pad+chartH,cw=Math.min(p.W-2*pad,2*size+pad),cx0=Math.round((p.W-cw)/2),bw=cw/N,s1=st.svd[0].s||1;
    st.svd.forEach((o,i)=>{const h=Math.max(1,(chartH-14)*o.s/s1);c.fillStyle=(st.layer?i===st.k-1:i<st.k)?col.acc:col.muted;c.globalAlpha=(st.layer?i===st.k-1:i<st.k)?1:.45;c.fillRect(cx0+i*bw+1,cy-h,Math.max(1,bw-2),h);});
    c.globalAlpha=1;p.text(cx0+cw/2,cy-chartH+4,'singular values σ₁ … σ₄₈',col.muted,{size:11});
    const tot=st.svd.reduce((s,o)=>s+o.s*o.s,0),kept=st.svd.slice(0,st.k).reduce((s,o)=>s+o.s*o.s,0),drop=Math.sqrt(Math.max(0,tot-kept));
    const Ak=approx(st.k,false);let e2=0,ec=0,cn=0;for(let i=0;i<N*N;i++){e2+=(st.img[i]-Ak[i])**2;ec+=(st.clean[i]-Ak[i])**2;cn+=st.clean[i]**2;}
    let h='k = <b>'+st.k+'</b> &nbsp; storage k(m+n+1) = '+st.k*(2*N+1)+' numbers vs mn = '+N*N+' ('+fmt(100*st.k*(2*N+1)/(N*N),1)+'%)'+
      '<br>energy kept = '+fmt(100*kept/tot,2)+'% &nbsp; ‖A − Aₖ‖_F = '+fmt(Math.sqrt(e2),3)+' &nbsp; √(σ²ₖ₊₁ + … + σ²₄₈) = '+fmt(drop,3)+' <span class="good">(Eckart–Young: equal)</span>';
    if(st.noise){let en=0;for(let i=0;i<N*N;i++)en+=(st.img[i]-st.clean[i])**2;h+='<br>distance to the <i>clean</i> picture: noisy image '+fmt(Math.sqrt(en),2)+', rank-'+st.k+' version <b>'+fmt(Math.sqrt(ec),2)+'</b>'+(Math.sqrt(ec)<Math.sqrt(en)?' <span class="good">(closer: truncation removed noise)</span>':' <span class="warn">(k is large enough to keep the noise too)</span>');}
    read.innerHTML=h;
  }});
  const g=group(ctrl);
  const sk=slider(g,'k',1,N,1,st.k,v=>{st.k=Math.round(v);P.render();});
  check(g,' Show layer k only',false,v=>{st.layer=v;P.render();});
  check(g,' Add noise',false,v=>{st.noise=v;st.svd=null;P.render();});
  const g2=group(ctrl,'Picture:');
  [['Smiley','smiley'],['Text','text'],['Blocks','blocks'],['Waves','waves']].forEach(([n,k])=>button(g2,n,()=>{st.pic=k;st.svd=null;P.render();}));
  button(g2,'Build up k = 1 → 20',()=>{tween(4000,t=>{st.k=1+Math.round(19*t);sk.set(st.k);P.render();});},'primary');
};

/* ============================== CH8: PCA on draggable points ============================== */
FIG.la2PCA=function(fig){
  const st={pts:[],proj:false,seed:3};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const gen=()=>{const r=LA2.rng(st.seed),ang=r()*Math.PI,a=1.1+r()*0.6,b=0.25+r()*0.35,c=[(r()-.5)*1.5,(r()-.5)*1];
    st.pts=[];for(let i=0;i<16;i++){const u=LA2.gauss(r)*a,v=LA2.gauss(r)*b;st.pts.push([c[0]+u*Math.cos(ang)-v*Math.sin(ang),c[1]+u*Math.sin(ang)+v*Math.cos(ang)].map(x=>clamp(x,-3.6,3.6)));}};
  gen();
  const stats=()=>{const n=st.pts.length,m=[0,0];st.pts.forEach(q=>{m[0]+=q[0]/n;m[1]+=q[1]/n;});let sxx=0,sxy=0,syy=0;
    st.pts.forEach(q=>{const x=q[0]-m[0],y=q[1]-m[1];sxx+=x*x;sxy+=x*y;syy+=y*y;});// these are σ² of the centred data matrix's SVD (XcᵀXc)
    const E=LA2.sym2(sxx,sxy,syy);return{n,m,E,l1:E.l1/(n-1),l2:Math.max(0,E.l2)/(n-1),s1:Math.sqrt(Math.max(E.l1,0)),s2:Math.sqrt(Math.max(E.l2,0))};};
  const P=new Plane(fig,{range:4,hint:'drag the data points',draw:p=>{
    const col=p.col;p.bg();const S=stats(),{m,E}=S;
    p.poly(LA2.circle(90,1).map(([x,y])=>V.add(m,V.add(V.sc(E.v1,2*Math.sqrt(S.l1)*x),V.sc(E.v2,2*Math.sqrt(S.l2)*y)))),col.fill,col.s,1.2,.8,[4,4]);
    p.line(E.v1,col.i,1,[3,5],.5,m);
    if(st.proj){const cx=p.ctx;st.pts.forEach(q=>{const t=V.dot(V.sub(q,m),E.v1),pr=V.add(m,V.sc(E.v1,t));cx.save();cx.strokeStyle=col.j;cx.lineWidth=1.8;cx.beginPath();p.seg(q,pr);cx.stroke();cx.restore();p.dot(pr,col.i,4);});}
    p.arrow(m,V.add(m,V.sc(E.v1,2*Math.sqrt(S.l1))),col.i,4,'PC1');p.arrow(m,V.add(m,V.sc(E.v2,2*Math.sqrt(S.l2))),col.j,4,'PC2');
    p.dot(m,col.ink,4);p.label(V.add(m,[0.25,-0.3]),'mean',col.ink2,{size:11});
    const tot=S.l1+S.l2;let res=0;st.pts.forEach(q=>{const d=V.sub(q,m),t=V.dot(d,E.v2);res+=t*t;});
    read.innerHTML='mean μ = '+vs(m)+' &nbsp; singular values of X_c: σ₁ = '+fmt(S.s1,3)+', σ₂ = '+fmt(S.s2,3)+' (n = '+S.n+')<br>'+
      'PC1 = <span class="ci">'+vs(E.v1)+'</span>, variance λ₁ = σ₁²/(n−1) = <b>'+fmt(S.l1,3)+'</b> &nbsp; PC2 = <span class="cj">'+vs(E.v2)+'</span>, λ₂ = <b>'+fmt(S.l2,3)+'</b><br>'+
      'PC1 explains <b>'+fmt(100*S.l1/(tot||1),1)+'%</b> of the variance'+(st.proj?' &nbsp; <span class="muted">sum of squared residuals = '+fmt(res,3)+' = σ₂² (what a 1-D projection loses)</span>':'');
  }});
  const addH=i=>P.handles.push({get:()=>st.pts[i],set:(x,y)=>{st.pts[i]=[x,y];},color:'v',snap:false});
  st.pts.forEach((_,i)=>addH(i));
  const g=group(ctrl);
  check(g,' project onto PC1',false,v=>{st.proj=v;P.render();});
  button(g,'New cloud',()=>{st.seed++;gen();P.render();},'primary');
  button(g,'Make it round',()=>{const r=LA2.rng(st.seed+99);st.pts=st.pts.map(()=>[LA2.gauss(r)*1.1,LA2.gauss(r)*1.1].map(x=>clamp(x,-3.6,3.6)));P.render();});
  button(g,'Almost a line',()=>{const r=LA2.rng(st.seed+7);st.pts=st.pts.map(()=>{const t=LA2.gauss(r)*1.4;return[t*0.9+LA2.gauss(r)*0.06,t*0.45+LA2.gauss(r)*0.06].map(x=>clamp(x,-3.6,3.6));});P.render();});
};

/* ============================== CH9: pseudoinverse = least squares + minimum norm ============================== */
FIG.la2Pinv=function(fig){
  const st={A:[1,2,0.5,1],b:[1,2.6]};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const pinv=A=>{const S=LA2.svd2(A),tol=1e-6*Math.max(1,S.s1);let R=[0,0,0,0];
    [[S.s1,S.u1,S.v1],[S.s2,S.u2,S.v2]].forEach(([s,u,v])=>{if(s>tol)R=R.map((x,i)=>x+[v[0]*u[0],v[0]*u[1],v[1]*u[0],v[1]*u[1]][i]/s);});return{R,S,rank:(S.s1>tol)+(S.s2>tol)};};
  const P=new Plane(fig,{range:4,hint:'drag b (gold)',draw:p=>{
    const col=p.col;p.bg();const{R,S,rank}=pinv(st.A),b=st.b,x=M2.ap(R,b),pp=M2.ap(st.A,x);
    let h='';
    if(rank===1){p.line(S.u1,col.k,2.5,null,.8);p.line(S.v2,col.muted,1.5,[6,5],.9);
      p.line(S.v2,col.w,2,[7,5],.9,x);// solution set x+ + null space
      p.label(V.sc(S.u1,3.3),'column space',col.k,{size:11});p.label(V.sc(S.v2,-3.3),'null space',col.muted,{size:11});
      if(Math.hypot(x[0],x[1])>0.25)LA2.rightAngle(p,x,LA2.unit(V.sc(x,-1)),S.v2,col.muted);
      const e=V.sub(b,pp);if(Math.hypot(e[0],e[1])>0.25)LA2.rightAngle(p,pp,V.sc(S.u1,-Math.sign(V.dot(pp,S.u1))||1),LA2.unit(e),col.muted);
      const cx=p.ctx;cx.save();cx.strokeStyle=col.j;cx.setLineDash([5,4]);cx.lineWidth=1.8;cx.beginPath();p.seg(b,pp);cx.stroke();cx.restore();
      const alt=V.add(x,V.sc(S.v2,1.5));p.dot(alt,col.w,4);p.label(V.add(alt,[0.35,0.25]),'another solution',col.w,{size:11});
      h='rank 1: σ₁ = '+fmt(S.s1,3)+', σ₂ = 0 &nbsp; A⁺ = '+m2h(R)+'<br>closest reachable output p = AA⁺b = <span class="ci">'+vs(pp)+'</span> (miss |b − p| = '+fmt(Math.hypot(...V.sub(b,pp)),3)+')'+
        '<br>x⁺ = A⁺b = <b>'+vs(x)+'</b>, |x⁺| = '+fmt(Math.hypot(x[0],x[1]),3)+' &nbsp; vs another solution '+vs(alt)+' with length '+fmt(Math.hypot(alt[0],alt[1]),3);}
    else if(rank===2){h='A is invertible (σ₁ = '+fmt(S.s1,3)+', σ₂ = '+fmt(S.s2,3)+'), so A⁺ = A⁻¹ = '+m2h(R)+'<br>x⁺ = A⁻¹b = <b>'+vs(x)+'</b> solves Ax = b exactly: Ax⁺ = '+vs(pp);}
    else h='A is the zero matrix: A⁺ = 0 and x⁺ = 0.';
    p.arrow([0,0],b,col.v,3.5,'b');p.arrow([0,0],pp,col.i,3,rank===2?null:'p');p.arrow([0,0],x,col.s,4,'x⁺');
    read.innerHTML=h;
  }});
  P.handles.push({get:()=>st.b,set:(x,y)=>{st.b=[x,y];},color:'v'});
  const mi=matInput(group(ctrl,'A ='),2,2,st.A,v=>{st.A=v;P.render();});
  const g=group(ctrl,'Presets:');
  [['Rank 1',[1,2,0.5,1]],['[1 1; 1 1]',[1,1,1,1]],['Invertible',[1,0.5,-0.5,1]],['Project to x-axis',[1,0,0,0]]].forEach(([n,M])=>button(g,n,()=>{st.A=M.slice();mi.set(st.A);P.render();}));
};

/* ============================== CH10: condition number as noise amplification ============================== */
FIG.la2Cond=function(fig){
  const st={phi:10,noise:0.03,x:[1,0.6],seed:1};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:3.2,hint:'drag the gold solution point',draw:p=>{
    const col=p.col;p.bg();const ph=st.phi*Math.PI/180,a=-ph/2,d1=[Math.cos(a),Math.sin(a)],d2=[Math.cos(a+ph),Math.sin(a+ph)];
    const n1=[-d1[1],d1[0]],n2=[-d2[1],d2[0]],A=[n1[0],n1[1],n2[0],n2[1]],x=st.x,b=M2.ap(A,x),Ai=M2.inv(A),S=LA2.svd2(A),kap=S.s1/S.s2;
    const nb=Math.hypot(b[0],b[1])||1,eps=st.noise*nb,r=LA2.rng(st.seed);let worst=0;
    for(let k=0;k<260;k++){const t=r()*Math.PI*2,rad=eps*Math.sqrt(r()),db=[rad*Math.cos(t),rad*Math.sin(t)],dx=M2.ap(Ai,db),xx=V.add(x,dx);
      if(rad>1e-12)worst=Math.max(worst,(Math.hypot(dx[0],dx[1])/Math.hypot(x[0],x[1]))/(rad/nb));
      p.dot(xx,col.ink2,2.2,.5);}
    // worst-case ellipse A⁻¹(ball of radius eps)
    p.poly(LA2.circle(90,eps).map(q=>V.add(x,M2.ap(Ai,q))),null,col.w,1.5,1,[5,4]);
    p.line(d1,col.k,2.5,null,.9,x);p.line(d2,col.i,2.5,null,.9,x);
    const v2=S.v2;p.arrow(x,V.add(x,V.sc(v2,0.9)),col.j,2,'v₂',{size:12});
    read.innerHTML='angle between the lines = <b>'+fmt(st.phi,1)+'°</b> &nbsp; A = '+m2h(A)+' &nbsp; σ₁ = '+fmt(S.s1,3)+', σ₂ = '+fmt(S.s2,3)+
      '<br>condition number κ = σ₁/σ₂ = <b>'+fmt(kap,2)+'</b> &nbsp; relative noise in b: '+fmt(100*st.noise,2)+'%'+
      '<br>largest observed amplification (‖δx‖/‖x‖)/(‖δb‖/‖b‖) = <b>'+fmt(worst,2)+'</b> ≤ κ &nbsp; <span class="muted">(purple dashed: every solution for ‖δb‖ ≤ '+fmt(eps,3)+')</span>';
  }});
  P.handles.push({get:()=>st.x,set:(x,y)=>{if(Math.hypot(x,y)>0.2)st.x=[x,y];},color:'v',snap:false});
  const g=group(ctrl);
  slider(g,'angle (°)',2,90,0.5,st.phi,v=>{st.phi=v;P.render();});
  slider(g,'noise in b',0.002,0.06,0.001,st.noise,v=>{st.noise=v;P.render();});
  button(g,'Jiggle again',()=>{st.seed++;P.render();},'primary');
};

/* ============================== CH11: broadcasting & einsum shape playground ============================== */
FIG.la2Broadcast=function(fig){
  const st={mode:'bc',a:'(4, 3)',b:'(3,)',spec:'bij,bjk->bik',ea:'(8, 32, 64)',eb:'(8, 64, 16)'};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const parse=s=>{const t=String(s).replace(/[()\[\]]/g,' ').split(/[\s,x×]+/).filter(Boolean);if(!t.every(x=>/^\d+$/.test(x)))return null;return t.map(Number);};
  const tup=a=>'('+a.join(', ')+(a.length===1?',':'')+')';
  const bc=(A,B)=>{const n=Math.max(A.length,B.length),pa=Array(n-A.length).fill(null).concat(A),pb=Array(n-B.length).fill(null).concat(B),out=[],kind=[];let ok=true;
    for(let i=0;i<n;i++){const x=pa[i],y=pb[i];if(x===null){out.push(y);kind.push('pad');}else if(y===null){out.push(x);kind.push('pad');}
      else if(x===y){out.push(x);kind.push('eq');}else if(x===1||y===1){out.push(Math.max(x,y));kind.push('one');}else{out.push('?');kind.push('bad');ok=false;}}
    return{pa,pb,out,kind,ok};};
  const ein=(spec,A,B)=>{const m=spec.replace(/\s/g,'').match(/^([a-zA-Z]*)(?:,([a-zA-Z]*))?->([a-zA-Z]*)$/);if(!m)return{err:'Write it like ij,jk->ik (one or two inputs, then ->, then the output letters).'};
    const ins=[m[1]].concat(m[2]!==undefined?[m[2]]:[]),outL=m[3],shapes=[A,B].slice(0,ins.length),size={},clash=new Set();
    for(let k=0;k<ins.length;k++){if(!shapes[k])return{err:'Input '+(k+1)+' needs a shape like (3, 4).'};if(ins[k].length!==shapes[k].length)return{err:'Input '+(k+1)+' has '+ins[k].length+' letters but its shape has '+shapes[k].length+' axes.'};
      [...ins[k]].forEach((c,i)=>{if(size[c]!==undefined&&size[c]!==shapes[k][i])clash.add(c);if(size[c]===undefined)size[c]=shapes[k][i];});}
    for(const c of outL)if(size[c]===undefined)return{err:'Output letter "'+c+'" does not appear in any input.'};
    if(new Set(outL).size!==outL.length)return{err:'An output letter is repeated.'};
    const all=Object.keys(size),summed=all.filter(c=>!outL.includes(c));
    return{ins,outL,shapes,size,clash,summed,out:[...outL].map(c=>size[c]),cost:all.reduce((p,c)=>p*size[c],1)};};
  const P=new Plane(fig,{range:4,cls:'short',draw:p=>{
    const col=p.col,c=p.ctx;c.fillStyle=col.canvas;
    const cell=Math.min(54,Math.max(34,(p.W-150)/6)),box=(x,y,txt,color,fill,sub)=>{c.save();c.globalAlpha=.22;c.fillStyle=fill||color;c.fillRect(x,y,cell-6,cell-10);c.globalAlpha=1;c.strokeStyle=color;c.lineWidth=2;c.strokeRect(x+.5,y+.5,cell-7,cell-11);c.restore();
      p.text(x+(cell-6)/2,y+(cell-10)/2,txt,col.ink,{size:15,weight:'700'});if(sub)p.text(x+(cell-6)/2,y+cell-2,sub,color,{size:10});};
    const label=(y,t)=>p.text(10,y,t,col.ink2,{size:13,align:'left',weight:'700'});
    let h='';
    if(st.mode==='bc'){const A=parse(st.a),B=parse(st.b);
      if(!A||!B){p.text(p.W/2,p.H/2,'type shapes like (4, 3) and (3,)',col.muted,{size:14});read.innerHTML='<span class="warn">Shapes must be lists of whole numbers, e.g. (2, 5, 1).</span>';return;}
      const R=bc(A,B),n=R.out.length,x0=Math.max(70,(p.W-n*cell)/2),rows=[R.pa,R.pb,R.out],y0=(p.H-3*cell-10)/2;
      ['A','B','A + B'].forEach((t,r)=>label(y0+r*(cell+5)+(cell-10)/2,t));
      c.save();c.strokeStyle=col.line;c.beginPath();c.moveTo(x0-8,y0+2*(cell+5)-5);c.lineTo(x0+n*cell,y0+2*(cell+5)-5);c.stroke();c.restore();
      for(let i=0;i<n;i++){const k=R.kind[i],kc=k==='eq'?col.i:k==='bad'?col.j:col.k;
        for(let r=0;r<2;r++){const v=rows[r][i],x=x0+i*cell,y=y0+r*(cell+5);if(v===null){c.save();c.setLineDash([4,4]);c.strokeStyle=col.muted;c.strokeRect(x+.5,y+.5,cell-7,cell-11);c.restore();p.text(x+(cell-6)/2,y+(cell-10)/2,'1',col.muted,{size:13});}
          else box(x,y,String(v),(k==='one'&&v===1)?col.k:kc,null,(k==='one'&&v===1)?'stretched':null);}
        box(x0+i*cell,y0+2*(cell+5),String(R.out[i]),kc,null,k==='bad'?'clash':null);}
      h=R.ok?'<span class="good">OK</span>: '+tup(A)+' + '+tup(B)+' → <b>'+tup(R.out)+'</b>'+(R.kind.includes('one')||R.kind.includes('pad')?' &nbsp; <span class="muted">(blue axes are stretched by copying; dashed boxes are missing axes treated as 1)</span>':'')
        :'<span class="bad">Error</span>: '+tup(A)+' and '+tup(B)+' can\'t broadcast: lined up from the right, axis '+(R.kind.indexOf('bad')-n)+' has sizes '+R.pa[R.kind.indexOf('bad')]+' and '+R.pb[R.kind.indexOf('bad')]+' (neither is 1).';
      if(R.ok&&A.length!==B.length&&n>=2&&R.out.length===2&&((A.length===1&&B[B.length-1]===1)||(B.length===1&&A[A.length-1]===1)))h+='<br><span class="warn">Careful: an (n,) vector met an (n, 1) column. This makes an n×n table, the classic silent bug.</span>';
    }else{const A=parse(st.ea),B=parse(st.eb),E=ein(st.spec,A,B);
      if(E.err){p.text(p.W/2,p.H/2,E.err,col.j,{size:13});read.innerHTML='<span class="bad">'+E.err+'</span>';return;}
      const rowsL=E.ins.concat([E.outL]),names=E.ins.map((_,k)=>'input '+(k+1)).concat(['output']),y0=(p.H-rowsL.length*cell-10)/2,x0=90;
      rowsL.forEach((L,r)=>{label(y0+r*(cell+5)+(cell-10)/2,names[r]);[...L].forEach((ch,i)=>{const sz=r<E.ins.length?E.shapes[r][i]:E.size[ch],cc=E.clash.has(ch)?col.j:E.summed.includes(ch)?col.w:col.i;box(x0+i*cell,y0+r*(cell+5),ch,cc,null,String(sz));});
        if(!L.length)p.text(x0+20,y0+r*(cell+5)+(cell-10)/2,'scalar ()',col.ink2,{size:13,align:'left'});});
      if(E.clash.size){h='<span class="bad">Error</span>: letter '+[...E.clash].join(', ')+' has different sizes in different inputs. Matching letters must have matching sizes.';}
      else h='<span class="good">OK</span>: output shape <b>'+tup(E.out)+'</b> &nbsp; summed over: <b>'+(E.summed.length?E.summed.join(', '):'nothing')+'</b> &nbsp; multiply-adds = '+Object.keys(E.size).map(k=>E.size[k]).join('·')+' = <b>'+E.cost.toLocaleString('en-US')+'</b>';
    }
    read.innerHTML=h;
  }});
  const inp=(parent,label,val,fn)=>{const l=document.createElement('label');l.textContent=label;const i=document.createElement('input');i.type='text';i.value=val;i.size=12;i.setAttribute('aria-label',label);
    i.style.cssText='font:14px ui-monospace,Menlo,monospace;padding:4px 6px;border:1px solid var(--line);border-radius:6px;background:var(--bg2);color:var(--ink);width:9.5em';
    i.addEventListener('input',()=>{fn(i.value);P.render();});l.appendChild(i);parent.appendChild(l);return i;};
  const gm=group(ctrl);
  const bBC=button(gm,'Broadcast',()=>setMode('bc'),'primary'),bE=button(gm,'einsum',()=>setMode('ein'));
  const gBC=group(ctrl),gE=group(ctrl);
  const ia=inp(gBC,'A ',st.a,v=>st.a=v),ib=inp(gBC,'B ',st.b,v=>st.b=v);
  const is=inp(gE,'formula ',st.spec,v=>st.spec=v),iea=inp(gE,'input 1 ',st.ea,v=>st.ea=v),ieb=inp(gE,'input 2 ',st.eb,v=>st.eb=v);
  const pBC=group(ctrl,'Try:'),pE=group(ctrl,'Try:');
  [['bias',['(32, 10, 64)','(64,)']],['outer sum',['(5, 1)','(1, 6)']],['row mismatch',['(2, 3)','(2,)']],['keepdims fix',['(2, 3)','(2, 1)']],['(n,) − (n,1) bug',['(100,)','(100, 1)']],['images × channels',['(8, 3, 32, 32)','(3, 1, 1)']]]
    .forEach(([n,[a,b]])=>button(pBC,n,()=>{st.a=ia.value=a;st.b=ib.value=b;P.render();}));
  [['batched matmul',['bij,bjk->bik','(8, 32, 64)','(8, 64, 16)']],['attention',['bhqd,bhkd->bhqk','(2, 4, 10, 16)','(2, 4, 10, 16)']],['dot',['i,i->','(5,)','(5,)']],['outer',['i,j->ij','(3,)','(4,)']],['trace',['ii->','(4, 4)','']],['size clash',['ij,jk->ik','(3, 4)','(5, 2)']]]
    .forEach(([n,[s,a,b]])=>button(pE,n,()=>{st.spec=is.value=s;st.ea=iea.value=a;st.eb=ieb.value=b;P.render();}));
  const setMode=m=>{st.mode=m;bBC.classList.toggle('primary',m==='bc');bE.classList.toggle('primary',m==='ein');gBC.hidden=pBC.hidden=m!=='bc';gE.hidden=pE.hidden=m==='bc';P.render();};
  setMode('bc');
};

/* ============================== CH12: a rank-2 recommender ============================== */
FIG.la2Recsys=function(fig){
  const movies=[['Die Hard',[2.3,0.2]],['Mad Max',[2.5,0.4]],['Alien',[1.8,0.7]],['Heat',[1.6,0.9]],['Titanic',[0.9,2.2]],['Up',[1.1,1.4]],['Amélie',[0.3,2.0]],['Notebook',[0.1,2.4]]];
  const users=[['Ana',[2.1,0.25],'i'],['Ben',[0.15,1.65],'j'],['Cai',[1.3,1.0],'k'],['Dee',[2.0,1.35],'w']];
  const st={you:[0.8,1.6]};
  const read=panel(fig,'read');
  let L={};// layout
  const P=new Plane(fig,{range:4,hint:'drag the gold arrow (You)',draw:p=>{
    const col=p.col,c=p.ctx,narrow=p.W<560,padW=narrow?p.W*0.46:p.W*0.4,sc=Math.min((padW-30)/2.8,(p.H-50)/2.8);
    L={ox:18,oy:p.H-28,sc};const T=v=>[L.ox+v[0]*sc,L.oy-v[1]*sc];
    // taste axes
    c.save();c.strokeStyle=col.gridaxis;c.lineWidth=1.2;c.beginPath();c.moveTo(L.ox,L.oy);c.lineTo(L.ox+2.75*sc,L.oy);c.moveTo(L.ox,L.oy);c.lineTo(L.ox,L.oy-2.75*sc);c.stroke();c.restore();
    p.text(L.ox+2.75*sc,L.oy+14,'action →',col.muted,{size:11,align:'right'});p.text(L.ox+4,L.oy-2.75*sc-8,'↑ romance',col.muted,{size:11,align:'left'});
    movies.forEach(([n,v])=>{const[x,y]=T(v);c.fillStyle=col.muted;c.beginPath();c.arc(x,y,4,0,7);c.fill();if(!narrow||n.length<6)p.text(x,y-11,n,col.ink2,{size:10});});
    const arr=(v,cc,lab)=>{const[x,y]=T(v);c.save();c.strokeStyle=c.fillStyle=cc;c.lineWidth=2.5;c.beginPath();c.moveTo(L.ox,L.oy);c.lineTo(x,y);c.stroke();c.beginPath();c.arc(x,y,3.5,0,7);c.fill();c.restore();p.text(x+10,y-9,lab,cc,{size:11,weight:'700'});};
    users.forEach(([n,v,k])=>arr(v,col[k],n));arr(st.you,col.v,'You');
    // heat map
    const rows=users.map(u=>[u[0],u[1],col[u[2]]]).concat([['You',st.you,col.v]]),hx0=narrow?padW+40:padW+80,hw=p.W-hx0-(narrow?12:44),cw=hw/movies.length,ch=Math.min(34,(p.H-(narrow?30:70))/rows.length),hy0=narrow?18:58;
    rows.forEach(([n,u,cc],i)=>{p.text(hx0-6,hy0+i*ch+ch/2,n,cc,{size:11,weight:'700',align:'right'});
      movies.forEach(([mn,v],j)=>{const r=V.dot(u,v),t=clamp(r/5.5,0,1);c.fillStyle=col.k;c.globalAlpha=0.08+0.8*t;c.fillRect(hx0+j*cw+1,hy0+i*ch+1,cw-2,ch-2);c.globalAlpha=1;
        if(cw>26){c.save();c.font='600 10px ui-sans-serif,system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillStyle=t>0.55?'#fff':col.ink;c.fillText(fmt(r,1),hx0+j*cw+cw/2,hy0+i*ch+ch/2);c.restore();}});});
    if(!narrow)movies.forEach(([mn],j)=>{c.save();c.translate(hx0+j*cw+cw/2,hy0-6);c.rotate(-0.6);p.text(0,0,mn,col.ink2,{size:10,align:'left'});c.restore();});
    c.save();c.strokeStyle=col.v;c.lineWidth=2;c.strokeRect(hx0,hy0+4*ch,hw,ch);c.restore();
    const yr=movies.map(([n,v])=>[n,V.dot(st.you,v)]).sort((a,b)=>b[1]-a[1]);
    read.innerHTML='You = '+vs(st.you)+' &nbsp; predicted ratings r̂ = You · movie: '+yr.map(([n,r])=>n+' '+fmt(r,1)).join(', ')+
      '<br>Top recommendation: <b>'+yr[0][0]+'</b> &nbsp; <span class="muted">The 5×8 table has rank 2: every row is a combination of just two rows, because there are only two taste factors.</span>';
  }});
  P.handles.push({get:()=>P.inv(L.ox+st.you[0]*L.sc,L.oy-st.you[1]*L.sc),set:(x,y)=>{const[px,py]=[P.X(x),P.Y(y)];st.you=[clamp((px-L.ox)/L.sc,0,2.7),clamp((L.oy-py)/L.sc,0,2.7)];},color:'v',snap:false});
};

/* ============================== CH12: LoRA parameter budget ============================== */
FIG.la2Lora=function(fig){
  const st={e:12,r:4,seed:5};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,c=p.ctx,d=2**st.e,r=st.r,narrow=p.W<560,S=Math.min(p.H-60,narrow?p.W*0.42:p.W*0.36),x0=14,y0=34;
    const box=(x,y,w,h,cc,a,lab,sub)=>{c.save();c.globalAlpha=a;c.fillStyle=cc;c.fillRect(x,y,w,h);c.globalAlpha=1;c.strokeStyle=cc;c.lineWidth=1.5;c.strokeRect(x+.5,y+.5,w,h);c.restore();if(lab)p.text(x+w/2,y-12,lab,cc,{size:12,weight:'700'});if(sub)p.text(x+w/2,y+h+12,sub,col.muted,{size:10});};
    const sw=Math.max(3,S*r/d),s2=S*0.62;
    box(x0,y0,S,S,col.muted,.18,'W₀ (frozen)',d+'×'+d);
    p.text(x0+S+12,y0+S/2,'+',col.ink,{size:20,weight:'700'});
    const bx=x0+S+26;box(bx,y0+(S-s2)/2,sw,s2,col.i,.55,'B',d+'×'+r);
    const ax=bx+sw+10;box(ax,y0+(S-s2)/2,s2,sw,col.j,.55,'A',r+'×'+d);
    // illustrative rank-r ΔW on 24×24
    const n=24,rr=Math.min(r,n),R=LA2.rng(st.seed),Bm=[],Am=[];for(let i=0;i<n;i++){Bm.push([]);for(let k=0;k<rr;k++)Bm[i].push(LA2.gauss(R));}
    for(let k=0;k<rr;k++){Am.push([]);for(let j=0;j<n;j++)Am[k].push(LA2.gauss(R));}
    const D=[];let mx=1e-9;for(let i=0;i<n;i++){D.push([]);for(let j=0;j<n;j++){let s=0;for(let k=0;k<rr;k++)s+=Bm[i][k]*Am[k][j];D[i].push(s);mx=Math.max(mx,Math.abs(s));}}
    const hs=Math.min(narrow?p.W-ax-s2-30:p.W-ax-s2-50,p.H-60),hx=p.W-hs-14,cs=hs/n;
    if(hs>60){for(let i=0;i<n;i++)for(let j=0;j<n;j++){const t=D[i][j]/mx;c.fillStyle=t>=0?col.k:col.j;c.globalAlpha=Math.abs(t)*0.9;c.fillRect(hx+j*cs,y0+i*cs,cs+.5,cs+.5);}
      c.globalAlpha=1;c.strokeStyle=col.line;c.strokeRect(hx-.5,y0-.5,hs+1,hs+1);p.text(hx+hs/2,y0-12,'ΔW = BA (24×24 example, rank '+rr+')',col.ink2,{size:11});}
    const full=d*d,lora=r*2*d;
    read.innerHTML='layer '+d+'×'+d+': full fine-tuning trains <b>'+full.toLocaleString('en-US')+'</b> numbers; LoRA (r = '+r+') trains r(d + k) = <b>'+lora.toLocaleString('en-US')+'</b> = <b>'+fmt(100*lora/full,3)+'%</b>'+
      '<br><span class="muted">With Adam (2 extra numbers per trainable weight), optimiser memory drops from '+(3*full).toLocaleString('en-US')+' to '+(3*lora).toLocaleString('en-US')+'. After training, merge W = W₀ + (α/r)·BA for free inference.</span>';
  }});
  const g=group(ctrl);
  slider(g,'d = 2^',8,13,1,st.e,v=>{st.e=Math.round(v);P.render();});
  slider(g,'rank r',1,64,1,st.r,v=>{st.r=Math.round(v);P.render();});
  button(g,'New random B, A',()=>{st.seed++;P.render();},'primary');
};
