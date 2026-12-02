
/* ============================== CH5: 3D transformations ============================== */
FIG.three=function(fig){
  const st={M:[1,0,-1,0,1,0,2,0,1],t:1};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>M3.lerp(M3.I,st.M,st.t);
  const S=new Scene3D(fig,{range:3.3,draw:s=>{
    const col=s.col,A=cur(),f=p=>M3.ap(A,p);
    s.floor(null,col.grid,1,3);s.axes(3);
    s.floor(f,col.tgrid,.75,2);
    const e1=f([1,0,0]),e2=f([0,1,0]),e3=f([0,0,1]);
    s.box([0,0,0],e1,e2,e3,col.v,col.v,.13);
    s.arrow([0,0,0],e1,col.i,3.5,'î');s.arrow([0,0,0],e2,col.j,3.5,'ĵ');s.arrow([0,0,0],e3,col.k,3.5,'k̂');
    const D=M3.det(A);
    read.innerHTML=(st.t<0.999?'<span class="muted">'+Math.round(st.t*100)+'% of the way.</span><br>':'')+
      'î → <span class="ci">'+vs(e1)+'</span>, ĵ → <span class="cj">'+vs(e2)+'</span>, k̂ → <span class="ck">'+vs(e3)+'</span>'+
      '<br>det = <b>'+fmt(D)+'</b>: the cube\'s volume is multiplied by '+fmt(Math.abs(D))+(D<-1e-9?' and space is flipped to left-handed':Math.abs(D)<1e-9?' (space is flattened)':'');
  }});
  const mi=matInput(group(ctrl,'M ='),3,3,st.M,v=>{cancel&&cancel();st.M=v;st.t=1;sl.set(1);S.render();},['ci','cj','ck']);
  const play=()=>{cancel&&cancel();cancel=tween(1800,t=>{st.t=t;sl.set(t);S.render();});};
  const g=group(ctrl);button(g,'▶ Play',play,'primary');
  const sl=slider(g,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;S.render();});
  check(g,' spin',false,v=>S.setSpin(v));
  const pre=group(ctrl,'Presets:');
  [['Rotate 90° about z',[0,-1,0,1,0,0,0,0,1]],['Rotate 90° about x',[1,0,0,0,0,-1,0,1,0]],['Shear',[1,0,1,0,1,0,0,0,1]],['Stretch',[2,0,0,0,1.5,0,0,0,0.5]],['Flatten to floor',[1,0,0,0,1,0,0,0,0]],['Mirror',[1,0,0,0,1,0,0,0,-1]],['Example',[1,0,-1,0,1,0,2,0,1]]]
    .forEach(([n,M])=>button(pre,n,()=>{st.M=M.slice();mi.set(st.M);st.t=0;play();}));
};

/* ============================== CH6: determinant ============================== */
FIG.det=function(fig){
  const st={M:[2,1,-0.5,1],t:1};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>M2.lerp(M2.I,st.M,st.t);
  const circ=[];for(let k=0;k<64;k++){const a=k/64*Math.PI*2;circ.push([-2.3+0.8*Math.cos(a),1.6+0.8*Math.sin(a)]);}
  const P=new Plane(fig,{range:4.2,draw:p=>{
    const col=p.col,A=cur(),D=M2.det(A),e1=M2.ap(A,[1,0]),e2=M2.ap(A,[0,1]),sq=[[0,0],e1,V.add(e1,e2),e2];
    p.bg();p.tgrid(A,col.tgrid,.85);
    p.poly(circ.map(q=>M2.ap(A,q)),col.s,col.s,1.5,.25);
    p.poly(sq,D>=0?col.fill:col.fillneg,D>=0?col.v:col.w,2,1);
    p.arrow([0,0],e1,col.i,4,'î');p.arrow([0,0],e2,col.j,4,'ĵ');
    const c=V.sc(V.add(e1,e2),.5);if(Math.abs(D)>0.12)p.label(c,'area '+fmt(Math.abs(D)),D>=0?col.v:col.w,{size:14,weight:'700'});
    read.innerHTML='det '+m2h(A)+' = ('+fmt(A[0])+')('+fmt(A[3])+') − ('+fmt(A[1])+')('+fmt(A[2])+') = <span class="big">'+fmt(D)+'</span>'+
      '<br>Unit square: area 1 → '+fmt(Math.abs(D))+'. &nbsp;Circle: area π·0.8² ≈ '+fmt(Math.PI*0.64)+' → '+fmt(Math.PI*0.64*Math.abs(D))+' (same factor).'+
      '<br>'+(Math.abs(D)<1e-9?'<span class="warn">det = 0: everything is squashed onto a line (or point)</span>':D<0?'<span class="bad">det &lt; 0: orientation is flipped (ĵ is now clockwise from î)</span>':'<span class="good">det &gt; 0: orientation preserved</span>');
  }});
  const mi=matInput(group(ctrl,'M ='),2,2,st.M,v=>{cancel&&cancel();st.M=v;st.t=1;sl.set(1);P.render();},['ci','cj']);
  const play=()=>{cancel&&cancel();cancel=tween(1700,t=>{st.t=t;sl.set(t);P.render();});};
  const g=group(ctrl);button(g,'▶ Play',play,'primary');
  const sl=slider(g,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;P.render();});
  const pre=group(ctrl,'Presets:');
  [['det 3',[1.5,0,0,2]],['Shear (det 1)',[1,1,0,1]],['Rotate (det 1)',[0,-1,1,0]],['Shrink (det ¼)',[0.5,0,0,0.5]],['Flip (det −1)',[0,1,1,0]],['Squash (det 0)',[2,1,1,0.5]]]
    .forEach(([n,M])=>button(pre,n,()=>{st.M=M.slice();mi.set(st.M);st.t=0;play();}));
};

/* ============================== CH7: inverse, column space, null space ============================== */
FIG.inverse=function(fig){
  const st={M:[1,2,0.5,1],t:1,b:[2,1]};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>M2.lerp(M2.I,st.M,st.t);
  function info(M){const D=M2.det(M),c1=[M[0],M[2]],c2=[M[1],M[3]];
    if(V.norm(M)<1e-9)return{rank:0};if(Math.abs(D)>1e-9)return{rank:2,inv:M2.inv(M)};
    const r1=[M[0],M[1]],r2=[M[2],M[3]],r=V.norm(r1)>=V.norm(r2)?r1:r2,n=[r[1],-r[0]],c=V.norm(c1)>=V.norm(c2)?c1:c2,j=V.norm(c1)>=V.norm(c2)?0:1;
    return{rank:1,null:V.sc(n,1/V.norm(n)),col:c,j};}
  const P=new Plane(fig,{range:4.5,hint:'drag the gold target v',draw:p=>{
    const col=p.col,A=cur(),I=info(st.M);p.bg();p.tgrid(A,col.tgrid,.8);
    if(I.rank===1){p.line(I.col,col.s,5,null,.45);p.label(V.sc(I.col,2.6/V.norm(I.col)),'column space',col.s,{size:12});
      const nd=I.null;p.line(M2.ap(A,nd),col.w,1.5,[6,5],.8);for(let k=-8;k<=8;k++){if(k)p.dot(M2.ap(A,V.sc(nd,k*0.5)),col.w,3.5,.85);}
      if(st.t<0.3)p.label(V.sc(nd,3.2),'null space',col.w,{size:12});}
    p.arrow([0,0],M2.ap(A,[1,0]),col.i,3.5,'î');p.arrow([0,0],M2.ap(A,[0,1]),col.j,3.5,'ĵ');
    let msg='';const b=st.b;
    if(I.rank===2){const x=M2.ap(I.inv,b);p.arrow([0,0],x,col.v,2,'x',{dash:[5,4],alpha:.6});
      msg='det = '+fmt(M2.det(st.M))+' ≠ 0, rank 2. &nbsp;A⁻¹ = '+m2h(I.inv)+'<br>Solve A<b>x</b> = <b>v</b>: <b>x</b> = A⁻¹'+vs(b)+' = <b class="cv">'+vs(x)+'</b>, exactly one solution (dashed gold).';}
    else if(I.rank===1){const cr=I.col[0]*b[1]-I.col[1]*b[0],on=Math.abs(cr)<1e-6*Math.max(1,V.norm(I.col)*V.norm(b))||V.norm(b)<1e-9;
      msg='det = 0, <b>rank 1</b>: the plane is squashed onto the line through '+vs(I.col)+'. No inverse. Null space: the line through '+vs(I.null)+'.<br>';
      if(on){const s=V.dot(b,I.col)/V.dot(I.col,I.col),xp=I.j===0?[s,0]:[0,s];msg+='<span class="good">v is on the column space</span>: infinitely many solutions, <b>x</b> = '+vs(xp)+' + t·'+vs(I.null)+'.';}
      else msg+='<span class="bad">v is off the column space</span>: <b>no solution</b>. Drag v onto the teal line.';}
    else msg='The zero matrix: everything lands on the origin. Rank 0; the null space is the whole plane.';
    p.arrow([0,0],b,col.v,3,'v');
    read.innerHTML=msg;
  }});
  P.handles.push({get:()=>st.b,set:(x,y)=>{st.b=[x,y]},color:'v'});
  const mi=matInput(group(ctrl,'A ='),2,2,st.M,v=>{cancel&&cancel();st.M=v;st.t=1;sl.set(1);P.render();},['ci','cj']);
  const play=(from,to)=>{cancel&&cancel();cancel=tween(1700,t=>{st.t=lerp(from,to,t);sl.set(st.t);P.render();});};
  const g=group(ctrl);button(g,'▶ Play',()=>play(0,1),'primary');
  button(g,'Undo with A⁻¹',()=>{if(info(st.M).rank===2)play(st.t,0);else read.innerHTML='<span class="bad">Can\'t undo:</span> a squashed plane can\'t be unsquashed. Many points landed on the same spot, so there\'s no way to know where each came from.';});
  const sl=slider(g,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;P.render();});
  const pre=group(ctrl,'Presets:');
  [['Invertible',[2,1,1,1]],['Squash to line',[1,2,0.5,1]],['Another squash',[1,-1,-1,1]],['Zero matrix',[0,0,0,0]]]
    .forEach(([n,M])=>button(pre,n,()=>{st.M=M.slice();mi.set(st.M);play(0,1);}));
};

/* ============================== CH8: nonsquare (3x2) ============================== */
FIG.nonsquare=function(fig){
  const st={M:[1,0,0,1,1,1],t:1};let cancel=null;const E=[1,0,0,1,0,0];
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const cur=()=>st.M.map((x,i)=>lerp(E[i],x,st.t));
  const map=(A,x,y)=>[A[0]*x+A[1]*y,A[2]*x+A[3]*y,A[4]*x+A[5]*y];
  const S=new Scene3D(fig,{range:3.4,draw:s=>{
    const col=s.col,A=cur();s.floor(null,col.grid,1,3);s.axes(3);
    const n=3;for(let k=-n;k<=n;k++){s.line(map(A,k,-n),map(A,k,n),col.tgrid,1,{alpha:.85});s.line(map(A,-n,k),map(A,n,k),col.tgrid,1,{alpha:.85});}
    const c1=map(A,1,0),c2=map(A,0,1);s.poly([[0,0,0],c1,V.add(c1,c2),c2],col.v,.25,col.v);
    s.arrow([0,0,0],c1,col.i,3.5,'î');s.arrow([0,0,0],c2,col.j,3.5,'ĵ');
    const T=st.M,k1=[T[0],T[2],T[4]],k2=[T[1],T[3],T[5]],nrm=V.cross(k1,k2);
    read.innerHTML='Columns: î → <span class="ci">'+vs(k1)+'</span>, ĵ → <span class="cj">'+vs(k2)+'</span> (each a point in 3D).<br>'+
      (V.norm(nrm)>1e-9?'Image = a <b>plane through the origin</b> with normal '+vs(nrm)+', i.e. '+fmt(nrm[0])+'x + '+fmt(nrm[1])+'y + '+fmt(nrm[2])+'z = 0. It never fills space.':
      V.norm(k1)+V.norm(k2)>1e-9?'<span class="warn">The columns line up</span>: the whole plane lands on a <b>line</b> in 3D.':'Everything lands at the origin.');
  }});
  matInput(group(ctrl,'M (3×2) ='),3,2,st.M,v=>{cancel&&cancel();st.M=v;st.t=1;sl.set(1);S.render();},['ci','cj']);
  const play=()=>{cancel&&cancel();cancel=tween(1800,t=>{st.t=t;sl.set(t);S.render();});};
  const g=group(ctrl);button(g,'▶ Play',play,'primary');
  const sl=slider(g,'t',0,1,0.01,1,v=>{cancel&&cancel();st.t=v;S.render();});
  check(g,' spin',false,v=>S.setSpin(v));
};

/* ============================== CH9: dot product & duality ============================== */
FIG.dot=function(fig){
  const st={v:[3,1],w:[2,4],sq:0};let cancel=null;
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const P=new Plane(fig,{range:5,hint:'drag v and w',draw:p=>{
    const col=p.col,{v,w}=st,L=V.norm(v),d=V.dot(v,w);p.bg();
    if(L<1e-6){read.innerHTML='Make v nonzero.';p.arrow([0,0],w,col.w,3.5,'w');return;}
    const u=V.sc(v,1/L),pr=V.sc(u,d/L);
    // number line along v
    p.line(u,col.v,1.5,null,.45);
    for(let k=-12;k<=12;k++){const q=V.sc(u,k),nx=-u[1]*5,ny=u[0]*5,[X,Y]=p.P(q);p.ctx.save();p.ctx.strokeStyle=col.v;p.ctx.globalAlpha=.6;p.ctx.beginPath();p.ctx.moveTo(X-nx,Y+ny);p.ctx.lineTo(X+nx,Y-ny);p.ctx.stroke();p.ctx.restore();
      if(k%2===0&&k)p.text(X-u[1]*16,Y-u[0]*16,String(k).replace('-','−'),col.muted,{size:10});}
    if(st.sq>0){for(let i=-4;i<=4;i++)for(let j=-4;j<=4;j++){const q=[i,j],val=V.dot(v,q),tgt=V.sc(u,val),pos=V.add(V.sc(q,1-st.sq),V.sc(tgt,st.sq));
      p.dot(pos,Math.abs(val)<1e-9?col.s:val>0?col.v:col.w,3,.8);}}
    p.line(V.sub(w,pr),col.muted,1.2,[4,4],1,pr);
    p.ctx.save();p.ctx.lineWidth=6;p.ctx.strokeStyle=col.s;p.ctx.globalAlpha=.75;p.ctx.lineCap='round';p.ctx.beginPath();p.seg([0,0],pr);p.ctx.stroke();p.ctx.restore();
    p.arrow([0,0],v,col.v,3.5,'v');p.arrow([0,0],w,col.w,3.5,'w');
    const ang=Math.acos(clamp(d/(L*V.norm(w)||1),-1,1))*180/Math.PI;
    read.innerHTML='v·w = ('+fmt(v[0])+')('+fmt(w[0])+') + ('+fmt(v[1])+')('+fmt(w[1])+') = <span class="big">'+fmt(d)+'</span>'+
      '<br>Picture: |v| × (signed shadow of w on v) = '+fmt(L)+' × '+fmt(d/L)+' = '+fmt(d)+(V.norm(w)>1e-9?' &nbsp; angle ≈ '+fmt(ang,1)+'°':'')+
      '<br>'+(Math.abs(d)<1e-9?'<span class="warn">zero: perpendicular</span>':d>0?'<span class="good">positive: pointing roughly the same way</span>':'<span class="bad">negative: pointing roughly opposite ways</span>')+
      ' &nbsp;<span class="muted">As a 1×2 matrix: ['+fmt(v[0])+' '+fmt(v[1])+'] '+vs(w)+' = '+fmt(d)+'</span>';
  }});
  P.handles.push({get:()=>st.v,set:(x,y)=>{st.v=[x,y]},color:'v'},{get:()=>st.w,set:(x,y)=>{st.w=[x,y]},color:'w'});
  const g=group(ctrl);
  const b=button(g,'Squish onto the number line',()=>{const to=st.sq>0.5?0:1,from=st.sq;cancel&&cancel();cancel=tween(1800,t=>{st.sq=lerp(from,to,t);P.render();});b.textContent=to?'Unsquish':'Squish onto the number line';},'primary');
  button(g,'Make them perpendicular',()=>{const L=V.norm(st.v);if(L<1e-6)return;st.w=[-st.v[1],st.v[0]];P.render();});
  button(g,'Reset',()=>{st.v=[3,1];st.w=[2,4];P.render();});
};

/* ============================== CH10: cross product ============================== */
FIG.cross=function(fig){
  const st={v:[1.5,0,0.5],w:[0,1.5,0]};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const S=new Scene3D(fig,{range:3,yaw:-2.0,draw:s=>{
    const col=s.col,{v,w}=st,p=V.cross(v,w);s.floor(null,col.grid,1,3);s.axes(3);
    s.poly([[0,0,0],v,V.add(v,w),w],col.v,.3,col.v);
    s.arrow([0,0,0],v,col.v,3.5,'v');s.arrow([0,0,0],w,col.w,3.5,'w');s.arrow([0,0,0],p,col.s,4,'v × w');
    read.innerHTML='v × w = ('+fmt(v[1])+'·'+fmt(w[2])+' − '+fmt(v[2])+'·'+fmt(w[1])+', &nbsp;'+fmt(v[2])+'·'+fmt(w[0])+' − '+fmt(v[0])+'·'+fmt(w[2])+', &nbsp;'+fmt(v[0])+'·'+fmt(w[1])+' − '+fmt(v[1])+'·'+fmt(w[0])+') = <b class="cv">'+vs(p)+'</b>'+
      '<br>|v × w| = <b>'+fmt(V.norm(p))+'</b> = area of the parallelogram. &nbsp;Checks: (v×w)·v = '+fmt(V.dot(p,v))+', (v×w)·w = '+fmt(V.dot(p,w))+' (perpendicular to both).';
  }});
  const vi=matInput(group(ctrl,'v ='),3,1,st.v,x=>{st.v=x;S.render();}),wi=matInput(group(ctrl,'w ='),3,1,st.w,x=>{st.w=x;S.render();});
  const g=group(ctrl);
  button(g,'Swap v and w',()=>{const t=st.v;st.v=st.w;st.w=t;vi.set(st.v);wi.set(st.w);S.render();},'primary');
  button(g,'Make them parallel',()=>{st.w=V.sc(st.v,1.2);wi.set(st.w);S.render();});
  button(g,'Reset',()=>{st.v=[1.5,0,0.5];st.w=[0,1.5,0];vi.set(st.v);wi.set(st.w);S.render();});
  check(g,' spin',false,x=>S.setSpin(x));
};

/* ============================== CH11: cross product via duality ============================== */
FIG.crossDual=function(fig){
  const v=[1.5,0,0],w=[0.5,1.5,0],p=V.cross(v,w);const st={x:[0.5,0.5,1.2]};
  const ctrl=panel(fig,'ctrl'),read=panel(fig,'read');
  const S=new Scene3D(fig,{range:2.8,yaw:-2.3,draw:s=>{
    const col=s.col,x=st.x;s.floor(null,col.grid,1,3);s.axes(2.5);
    const vol=M3.det([x[0],v[0],w[0],x[1],v[1],w[1],x[2],v[2],w[2]]);
    s.box([0,0,0],v,w,x,vol>=0?col.v:col.w,vol>=0?col.v:col.w,.12);
    s.poly([[0,0,0],v,V.add(v,w),w],col.k,.3);
    const pn=V.sc(p,1/V.norm(p)),h=V.dot(x,pn),foot=V.sub(x,V.sc(pn,h));
    s.line(foot,x,col.muted,1.5,{dash:[4,4]});
    s.arrow([0,0,0],v,col.w,3,'v');s.arrow([0,0,0],w,col.k,3,'w');s.arrow([0,0,0],x,col.v,3.5,'x');s.arrow([0,0,0],p,col.s,3.5,'p = v × w');
    read.innerHTML='det[x v w] = signed volume = <span class="big">'+fmt(vol)+'</span> &nbsp;|&nbsp; p·x = '+vs(p)+'·'+vs(x)+' = <span class="big">'+fmt(V.dot(p,x))+'</span>'+
      '<br>Volume = base area × height = '+fmt(V.norm(p))+' × '+fmt(h)+' = '+fmt(V.norm(p)*h)+'. Only the height of x above the base matters.';
  }});
  const g=group(ctrl,'x =');
  ['x','y','z'].forEach((n,i)=>slider(g,n,-2,2,0.1,st.x[i],val=>{st.x[i]=val;S.render();}));
  check(group(ctrl),' spin',false,b=>S.setSpin(b));
};
