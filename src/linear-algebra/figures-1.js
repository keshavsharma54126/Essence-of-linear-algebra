
/* ============================== FEATURED: determinant = area ============================== */
FIG.detArea=function(fig){
  const st={a:[3,1],b:[1,2],rect:false,track:false};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4.3,hint:'drag the ringed tips',draw:p=>{
    const col=p.col,[a,c]=st.a,[b,d]=st.b,D=a*d-b*c,sum=[a+b,c+d];
    p.bg();
    const ok=a>=-1e-9&&b>=-1e-9&&c>=-1e-9&&d>=-1e-9&&D>1e-9;
    if(st.rect&&ok){
      p.poly([[0,0],[a+b,0],[a+b,c+d],[0,c+d]],null,col.ink2,1.2,1,[5,4]);
      p.poly([[0,0],[a,0],[a,c]],col.i,null,0,.22);p.poly([[b,d],[a+b,c+d],[b,c+d]],col.i,null,0,.22);
      p.poly([[a,c],[a+b,c],[a+b,c+d]],col.j,null,0,.22);p.poly([[0,0],[0,d],[b,d]],col.j,null,0,.22);
      p.poly([[a,0],[a+b,0],[a+b,c],[a,c]],col.k,null,0,.25);p.poly([[0,d],[b,d],[b,c+d],[0,c+d]],col.k,null,0,.25);
      const ctr=pts=>[pts.reduce((s,q)=>s+q[0],0)/pts.length,pts.reduce((s,q)=>s+q[1],0)/pts.length];
      if(a*c>0.4){p.label(ctr([[0,0],[a,0],[a,c]]),'ac/2',col.i,{size:11});p.label(ctr([[b,d],[a+b,c+d],[b,c+d]]),'ac/2',col.i,{size:11});}
      if(b*d>0.4){p.label(ctr([[a,c],[a+b,c],[a+b,c+d]]),'bd/2',col.j,{size:11});p.label(ctr([[0,0],[0,d],[b,d]]),'bd/2',col.j,{size:11});}
      if(b*c>0.3){p.label([a+b/2,c/2],'bc',col.k,{size:11});p.label([b/2,d+c/2],'bc',col.k,{size:11});}
    }
    if(st.track)p.line(st.a,col.muted,1.2,[4,4],1,st.b);
    p.poly([[0,0],st.a,sum,st.b],D>=0?col.fill:col.fillneg,D>=0?col.v:col.w,1.5,1);
    p.arrow([0,0],st.a,col.i,3.5,'(a, c)');p.arrow([0,0],st.b,col.j,3.5,'(b, d)');
    if(Math.abs(D)>0.15)p.label([sum[0]/2,sum[1]/2],'area '+fmt(Math.abs(D)),D>=0?col.v:col.w,{size:14,weight:'700'});
    // readout
    const ori=Math.abs(D)<1e-9?'<span class="warn">zero: the two vectors lie on one line, so the parallelogram is flat</span>':D>0?'<span class="good">positive: turning from (a, c) to (b, d) is counter-clockwise</span>':'<span class="bad">negative: turning from (a, c) to (b, d) is clockwise (orientation flipped)</span>';
    const L=Math.hypot(a,c);
    let h='a·d − b·c = '+fp(a)+'·'+fp(d)+' − '+fp(b)+'·'+fp(c)+' = <span class="big">'+fmt(D)+'</span> &nbsp;→ area '+fmt(Math.abs(D))+'<br>Sign: '+ori;
    if(L>1e-6)h+='<br>Base × height: |(a, c)| × (distance of (b, d) from that line) = '+fmt(L)+' × '+fmt(Math.abs(D)/L)+' = '+fmt(Math.abs(D));
    if(st.rect)h+=ok?'<br>Rectangle proof: (a+b)(c+d) − ac − bd − 2bc = '+fmt((a+b)*(c+d))+' − '+fmt(a*c)+' − '+fmt(b*d)+' − '+fmt(2*b*c)+' = <b>'+fmt((a+b)*(c+d)-a*c-b*d-2*b*c)+'</b>'
      :'<br><span class="warn">The rectangle picture only fits when all of a, b, c, d ≥ 0 and (a, c) is below (b, d). Drag them there; the shear proof covers every other case.</span>';
    read.innerHTML=h;
  }});
  P.handles.push({get:()=>st.a,set:(x,y)=>{st.a=[x,y]},color:'i',start:()=>{cancel&&cancel();st.track=false}},{get:()=>st.b,set:(x,y)=>{st.b=[x,y]},color:'j',start:()=>{cancel&&cancel();st.track=false}});
  const g=group(ctrl);
  check(g,' Rectangle proof',false,v=>{st.rect=v;P.render()});
  button(g,'Shear it into a rectangle',()=>{const a=st.a,b0=st.b.slice(),aa=V.dot(a,a);if(aa<1e-6)return;const k=V.dot(a,b0)/aa;cancel&&cancel();st.track=true;
    cancel=tween(1600,t=>{st.b=[b0[0]-k*t*a[0],b0[1]-k*t*a[1]];P.render();},()=>{setTimeout(()=>{st.track=false;P.render();},600);});},'primary');
  button(g,'Swap the vectors',()=>{cancel&&cancel();const t=st.a;st.a=st.b;st.b=t;P.render();});
  button(g,'Reset',()=>{cancel&&cancel();st.a=[3,1];st.b=[1,2];st.track=false;P.render();});
};

/* ============================== FEATURED: linear transformation ============================== */
FIG.transform=function(fig){
  const st={M:[1,-1,2,1],t:1,x:[1,1]};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>M2.lerp(M2.I,st.M,st.t);
  const P=new Plane(fig,{range:5,hint:'drag î, ĵ or the gold tip',draw:p=>{
    const col=p.col,A=cur(),e1=M2.ap(A,[1,0]),e2=M2.ap(A,[0,1]),v=st.x,xi=M2.ap(A,[v[0],0]),img=M2.ap(A,v);
    p.bg();p.tgrid(A,col.tgrid,.9);
    p.poly([[0,0],e1,V.add(e1,e2),e2],col.fill,null,0,1);
    p.arrow([0,0],v,col.v,2,null,{alpha:.3});
    p.arrow([0,0],xi,col.i,2.2,null,{dash:[6,5],alpha:.85});p.arrow(xi,img,col.j,2.2,null,{dash:[6,5],alpha:.85});
    p.arrow([0,0],e1,col.i,4,'î');p.arrow([0,0],e2,col.j,4,'ĵ');p.arrow([0,0],img,col.v,3.5,'v');
    const D=M2.det(A);
    read.innerHTML=(st.t<0.999?'<span class="muted">Showing '+Math.round(st.t*100)+'% of the way from "do nothing" to M.</span><br>':'')+
      'Matrix now: '+m2h(A)+' &nbsp; î lands at <span class="ci">'+vs(e1)+'</span>, ĵ lands at <span class="cj">'+vs(e2)+'</span><br>'+
      'v = '+vs(v)+' → '+fmt(v[0])+'·<span class="ci">'+vs(e1)+'</span> + '+fmt(v[1])+'·<span class="cj">'+vs(e2)+'</span> = <span class="big cv">'+vs(img)+'</span>'+
      '<br><span class="muted">det = '+fmt(D)+(Math.abs(D)<1e-9?' (the plane is squashed onto a line or point)':'')+'</span>';
  }});
  const mi=matInput(group(ctrl,'M ='),2,2,st.M,v=>{cancel&&cancel();st.M=v;st.t=1;sl.set(1);P.render();},['ci','cj']);
  const setI=()=>{cancel&&cancel();if(st.t<1){st.M=cur();st.t=1;sl.set(1);}};
  P.handles.push({get:()=>M2.ap(cur(),[1,0]),set:(x,y)=>{st.M[0]=x;st.M[2]=y;mi.set(st.M);},color:'i',start:setI},
    {get:()=>M2.ap(cur(),[0,1]),set:(x,y)=>{st.M[1]=x;st.M[3]=y;mi.set(st.M);},color:'j',start:setI},
    {get:()=>M2.ap(cur(),st.x),set:(x,y)=>{const iv=M2.inv(cur());if(!iv)return;const q=M2.ap(iv,[x,y]);st.x=[snap(q[0]),snap(q[1])];vi.set(st.x);},color:'v',snap:false});
  const play=()=>{cancel&&cancel();cancel=tween(1700,t=>{st.t=t;sl.set(t);P.render();});};
  const gp=group(ctrl);
  button(gp,'▶ Play',play,'primary');
  const sl=slider(gp,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;P.render();});
  const pre=group(ctrl,'Presets:');
  [['Rotate 90°',[0,-1,1,0]],['Rotate 30°',[0.87,-0.5,0.5,0.87]],['Shear',[1,1,0,1]],['Stretch',[2,0,0,0.5]],['Mirror',[-1,0,0,1]],['Squish to a line',[1,2,0.5,1]],['Identity',[1,0,0,1]]]
    .forEach(([n,M])=>button(pre,n,()=>{st.M=M.slice();mi.set(st.M);st.t=0;play();}));
  const vi=matInput(group(ctrl,'test vector v ='),2,1,st.x,v=>{st.x=v;P.render();});
};

/* ============================== CH1: vectors ============================== */
FIG.vectors=function(fig){
  const st={v:[1,2],w:[3,-1],c:2,sum:true,scale:true};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:5,hint:'drag the ringed tips',draw:p=>{
    const col=p.col,{v,w,c}=st,s=V.add(v,w),cv=V.sc(v,c);p.bg();
    if(st.scale)p.arrow([0,0],cv,col.v,2.5,'c·v',{dash:[7,5],alpha:.8});
    if(st.sum){p.arrow(v,s,col.w,2.5,null,{alpha:.45});p.arrow(w,s,col.v,2.5,null,{alpha:.25});p.arrow([0,0],s,col.i,3.5,'v + w');}
    p.arrow([0,0],v,col.v,3.5,'v');p.arrow([0,0],w,col.w,3.5,'w');
    read.innerHTML='<span class="cv">v</span> = '+vs(v)+', &nbsp;<span class="cw">w</span> = '+vs(w)+
      '<br><span class="ci">v + w</span> = ('+fmt(v[0])+' + '+fmt(w[0])+', '+fmt(v[1])+' + '+fmt(w[1])+') = <b>'+vs(s)+'</b>'+
      '<br>c·v = '+fmt(c)+'·'+vs(v)+' = <b>'+vs(cv)+'</b>'+(c<0?' <span class="muted">(negative c flips the direction)</span>':'')+
      ' &nbsp; <span class="muted">|v| = '+fmt(V.norm(v))+'</span>';
  }});
  P.handles.push({get:()=>st.v,set:(x,y)=>{st.v=[x,y]},color:'v'},{get:()=>st.w,set:(x,y)=>{st.w=[x,y]},color:'w'});
  const g=group(ctrl);
  slider(g,'c',-3,3,0.1,2,v=>{st.c=v;P.render();});
  check(g,' show v + w',true,v=>{st.sum=v;P.render();});
  check(g,' show c·v',true,v=>{st.scale=v;P.render();});
};

/* ============================== CH2: span ============================== */
FIG.span=function(fig){
  const st={v:[2,1],w:[0.5,1.5],a:1,b:1,trail:[],wander:false,tau:0};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:5,hint:'drag v and w',draw:p=>{
    const col=p.col,{v,w,a,b}=st,av=V.sc(v,a),res=V.add(av,V.sc(w,b)),D=v[0]*w[1]-v[1]*w[0];
    let msg;
    if(Math.abs(D)>0.02){p.ctx.save();p.ctx.globalAlpha=.35;p.ctx.fillStyle=col.fill;p.ctx.fillRect(0,0,p.W,p.H);p.ctx.restore();msg='<span class="good">independent</span>: the span is the <b>whole plane</b>';}
    else if(V.norm(v)>1e-9||V.norm(w)>1e-9){p.line(V.norm(v)>1e-9?v:w,col.s,6,null,.35);msg='<span class="warn">dependent</span>: v and w line up, so the span is just a <b>line</b>';}
    else msg='<span class="bad">both zero</span>: the span is just the origin';
    p.bg();
    st.trail.forEach((q,i)=>p.dot(q,col.v,2.2,0.25+0.6*i/st.trail.length));
    p.arrow([0,0],av,col.k,2.5,null,{dash:[6,5],alpha:.8});p.arrow(av,res,col.w,2.5,null,{dash:[6,5],alpha:.8});
    p.arrow([0,0],v,col.k,3.5,'v');p.arrow([0,0],w,col.w,3.5,'w');p.arrow([0,0],res,col.v,3.5,'av + bw');
    read.innerHTML=fmt(a)+'·<span class="ck">'+vs(v)+'</span> + '+fmt(b)+'·<span class="cw">'+vs(w)+'</span> = <b class="cv">'+vs(res)+'</b><br>'+msg+' <span class="muted">(det = '+fmt(D)+')</span>';
  }});
  P.handles.push({get:()=>st.v,set:(x,y)=>{st.v=[x,y];st.trail=[]},color:'k'},{get:()=>st.w,set:(x,y)=>{st.w=[x,y];st.trail=[]},color:'w'});
  const g=group(ctrl);
  const sa=slider(g,'a',-3,3,0.1,1,v=>{st.a=v;P.render();}),sb=slider(g,'b',-3,3,0.1,1,v=>{st.b=v;P.render();});
  const wb=button(g,'Wander',()=>{st.wander=!st.wander;wb.textContent=st.wander?'Stop':'Wander';wb.classList.toggle('on',st.wander);if(st.wander)kick();},'primary');
  button(g,'Clear trail',()=>{st.trail=[];P.render();});
  tickers.push({fig,active:()=>st.wander,step:dt=>{st.tau+=dt/1000;st.a=2.6*Math.sin(st.tau*1.1)*Math.cos(st.tau*0.23);st.b=2.6*Math.sin(st.tau*0.71+1);
    sa.set(st.a.toFixed(1));sb.set(st.b.toFixed(1));st.trail.push(V.add(V.sc(st.v,st.a),V.sc(st.w,st.b)));if(st.trail.length>700)st.trail.shift();P.render();}});
};

/* ============================== CH3: guess the matrix ============================== */
FIG.guess=function(fig){
  const st={T:[1,1,0,1],G:[1,0,0,1],reveal:false,result:''};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const ri=()=>Math.floor(Math.random()*5)-2;
  function fresh(){let T;do{T=[ri(),ri(),ri(),ri()];}while(Math.abs(M2.det(T))<1e-9||(T[0]===1&&T[1]===0&&T[2]===0&&T[3]===1));st.T=T;st.reveal=false;st.result='';P.render();}
  const P=new Plane(fig,{range:4.2,draw:p=>{
    const col=p.col,e1=M2.ap(st.T,[1,0]),e2=M2.ap(st.T,[0,1]);p.bg();p.tgrid(st.T,col.tgrid,.9);
    const same=st.G.every((x,i)=>Math.abs(x-st.T[i])<1e-9);
    if(!same){p.tgrid(st.G,col.v,.35);p.arrow([0,0],M2.ap(st.G,[1,0]),col.v,2,'your î',{alpha:.8,size:11});p.arrow([0,0],M2.ap(st.G,[0,1]),col.v,2,'your ĵ',{alpha:.8,size:11});}
    if(st.reveal){p.arrow([0,0],e1,col.i,4,'î → '+vs(e1));p.arrow([0,0],e2,col.j,4,'ĵ → '+vs(e2));}
    p.dot(e1,col.i,7);p.dot(e2,col.j,7);
    read.innerHTML=(st.result||'Where did the green dot (î) and the red dot (ĵ) land? Those are the columns.')+(st.reveal?'<br>Answer: '+m2h(st.T):'');
  }});
  const gi=group(ctrl,'Your guess:');
  const mi=matInput(gi,2,2,st.G,v=>{st.G=v;P.render();},['ci','cj']);
  const g=group(ctrl);
  button(g,'Check',()=>{const ok=st.G.every((x,i)=>Math.abs(x-st.T[i])<1e-9);
    if(ok)st.result='<span class="good">✓ Correct!</span> The grids line up exactly. Try a new puzzle.';
    else{const c1=Math.abs(st.G[0]-st.T[0])<1e-9&&Math.abs(st.G[2]-st.T[2])<1e-9,c2=Math.abs(st.G[1]-st.T[1])<1e-9&&Math.abs(st.G[3]-st.T[3])<1e-9;
      st.result='<span class="bad">Not yet.</span> '+(c1?'Your first column (î) is right. ':'Check the first column: read the green dot\'s coordinates. ')+(c2?'Your second column (ĵ) is right.':'Check the second column: read the red dot\'s coordinates.');}
    P.render();},'primary');
  button(g,'Reveal',()=>{st.reveal=true;P.render();});
  button(g,'New puzzle',()=>{st.G=[1,0,0,1];mi.set(st.G);fresh();});
  fresh();
};

/* ============================== CH4: composition ============================== */
FIG.compose=function(fig){
  const st={A:[0,-1,1,0],B:[1,1,0,1],cur:[1,0,0,1],phase:''};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:4,draw:p=>{
    const col=p.col,C=st.cur,e1=M2.ap(C,[1,0]),e2=M2.ap(C,[0,1]);p.bg();p.tgrid(C,col.tgrid,.9);
    p.poly([[0,0],e1,V.add(e1,e2),e2],col.fill,null,0,1);
    p.arrow([0,0],e1,col.i,4,'î');p.arrow([0,0],e2,col.j,4,'ĵ');
    if(st.phase)p.text(p.W-12,18,st.phase,col.ink2,{align:'right',size:13});
    const BA=M2.mul(st.B,st.A),AB=M2.mul(st.A,st.B),a1=[st.A[0],st.A[2]],a2=[st.A[1],st.A[3]];
    const eq=BA.every((x,i)=>Math.abs(x-AB[i])<1e-9);
    read.innerHTML='Product (A first, then B): <b>BA</b> = '+m2h(st.B)+m2h(st.A)+' = '+m2h(BA)+
      '<br>Column 1 = B·(A\'s column 1) = B·'+vs(a1)+' = <span class="ci">'+vs(M2.ap(st.B,a1))+'</span>; &nbsp;Column 2 = B·'+vs(a2)+' = <span class="cj">'+vs(M2.ap(st.B,a2))+'</span>'+
      '<br>Other order: AB = '+m2h(AB)+' &nbsp;'+(eq?'<span class="good">same this time (these two commute)</span>':'<span class="bad">different: order matters</span>');
  }});
  const gA=group(ctrl,'A (first) ='),gB=group(ctrl,'B (second) =');
  const reset=()=>{cancel&&cancel();st.cur=[1,0,0,1];st.phase='';P.render();};
  const ma=matInput(gA,2,2,st.A,v=>{st.A=v;reset();}),mb=matInput(gB,2,2,st.B,v=>{st.B=v;reset();});
  const g=group(ctrl);
  button(g,'▶ Step through: A, then B',()=>{cancel&&cancel();st.phase='applying A…';
    cancel=tween(1300,t=>{st.cur=M2.lerp(M2.I,st.A,t);P.render();},()=>{st.phase='now applying B…';
      setTimeout(()=>{cancel=tween(1300,t=>{st.cur=M2.mul(M2.lerp(M2.I,st.B,t),st.A);P.render();},()=>{st.phase='done: this is BA';P.render();});},350);});},'primary');
  button(g,'Product in one go',()=>{cancel&&cancel();st.phase='applying BA directly…';const BA=M2.mul(st.B,st.A);cancel=tween(1500,t=>{st.cur=M2.lerp(M2.I,BA,t);P.render();},()=>{st.phase='done: same end result';P.render();});});
  button(g,'Swap order',()=>{const t=st.A;st.A=st.B;st.B=t;ma.set(st.A);mb.set(st.B);reset();});
  button(g,'Reset',reset);
};
