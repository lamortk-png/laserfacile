// Aperçu en 3D : chaque pièce découpée devient un solide placé par sa fonction fn(a,b,c,s) -> [x,y,z].
// a et b : position dans le dessin de la pièce ; c : profondeur sous la face gravée ; s : ouverture, de 0 à 1. z vers le haut, y vers le fond.
window.VUE3D=(()=>{
const croix=(u,v)=>[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],EC=window.earcut&&(earcut.default||earcut);
// pièce plate : origine, deux axes, mouvement facultatif
const plan=(O,u,v,mv)=>{const n=croix(u,v);return(a,b,c,s)=>{const p=[0,1,2].map(i=>O[i]+a*u[i]+b*v[i]-c*n[i]);return mv?mv(p,s):p}};
const hexa=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),mix=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k);
const dans=(r,[x,y])=>{let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const a=r[i],b=r[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
// triangles d'un dessin avec ses trous
function tri(rs){const P=rs.filter(r=>A.area(r)>0).map(r=>({r,a:A.area(r),h:[]})).sort((x,y)=>x.a-y.a),o=[];for(const h of rs)if(A.area(h)<0){const g=P.find(g=>g.a>-A.area(h)&&dans(g.r,h[0]));if(g)g.h.push(h)}
 for(const g of P){const pts=g.r.slice(),ix=[];for(const h of g.h){ix.push(pts.length);pts.push(...h)}for(const i of EC(pts.flat(),ix))o.push(pts[i])}return o}
const VS='attribute vec3 p,n,c;uniform mat4 m;uniform mat3 r;varying vec3 k,q;varying vec3 w,o;void main(){gl_Position=m*vec4(p,1.);q=r*n;k=c;w=p;o=n;}';
const FS='#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\nvarying vec3 k,q;varying vec3 w,o;uniform vec4 L[12];uniform float nu;uniform vec3 oe;uniform sampler2D t;uniform vec3 b;uniform float f;void main(){vec3 c=k;bool lu=k.r>1.5;if(lu)c=k-2.;if(k.b<-.5){c=b;if(k.r>0.&&k.r<1.&&k.g>0.&&k.g<1.)c=b*mix(vec3(.18,.11,.07),vec3(1.),texture2D(t,k.rg).r);}if(f>.5){vec3 n=normalize(q);if(n.z<0.)n=-n;c*=.56+.5*max(0.,dot(n,vec3(-.38,.42,.824)));}if(nu>.5){vec3 b0=c;c*=vec3(.3,.34,.46);if(lu)c=vec3(1.,.8,.46);else if(f>.5){vec3 N=normalize(o),V=oe-w;float s=0.;for(int i=0;i<12;i++){if(L[i].w<=0.)continue;vec3 d=(L[i].xyz-w)/L[i].w;float a=dot(N,d);if(a*dot(N,V)<=0.)continue;float e=dot(d,d);s+=(.4+.6*abs(a)/sqrt(e+.0001))/(1.+3.2*e*e);}c+=b0*vec3(1.35,.93,.46)*min(s,1.5)+vec3(.16,.09,.02)*min(s,1.);}}gl_FragColor=vec4(c,1.);}';
return Object.assign(function(hote){
 const cv=document.createElement('canvas'),gl=cv.getContext('webgl',{alpha:true,antialias:true});if(!gl||!EC)return null;cv.tabIndex=0;hote.prepend(cv);
 const pr=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,FS]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);gl.attachShader(pr,h)}gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){cv.remove();return null}gl.useProgram(pr);
 const U=n=>gl.getUniformLocation(pr,n),AT=['p','n','c'].map(n=>gl.getAttribLocation(pr,n)),um=U('m'),ur=U('r'),ub=U('b'),uf=U('f'),uL=U('L'),un=U('nu'),uo=U('oe'),tx=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([255,255,255,255]));
 const tampon=()=>({p:gl.createBuffer(),n:gl.createBuffer(),c:gl.createBuffer(),k:0}),T=tampon(),Li=tampon();let pcs=[],base=[1,1,1],ouv=0,ec=0,cen=[0,0,0],ray=100,url='',at=0,fx=null,lam=null;let V0=[-.5,.42,1],[lac,tan,zo]=V0,vu=false;
 const met=(b,d,dyn)=>{gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,dyn?gl.DYNAMIC_DRAW:gl.STATIC_DRAW)};
 // forme de chaque pièce, à plat
 function maj(liste,teintes,debout){if(!vu){vu=true;if(debout)V0=Array.isArray(debout)?debout:[-.38,.17,1];[lac,tan,zo]=V0}base=hexa(teintes[0]);const enc=hexa(teintes[1]);pcs=liste.map(o=>{const t=o.t,co=(o.co?hexa(o.co):base).map(x=>o.lu?x+2:x),ch=mix(co,enc,.55),tr=[],tc=[],li=[],lc=[],ax=o.ax||0,br=o.br||[];
   const V=(p,c,k)=>{tr.push(p[0],p[1],c);tc.push(...k)},Lg=(p,c,q,d,k)=>{li.push(p[0],p[1],c,q[0],q[1],d);lc.push(...k,...k)};
   const tranches=rs=>{if(!br.length)return[rs];const e=[-1e4,...br,1e4],r=[];for(let i=0;i<e.length-1;i++){const z=ax?A.box2(-1e4,e[i],1e4,e[i+1]):A.box2(e[i],-1e4,e[i+1],1e4),q=A.inter(rs,[z]);if(q.length)r.push(q)}return r},surPli=(p,q)=>br.some(x=>Math.abs(p[ax]-x)<.004&&Math.abs(q[ax]-x)<.004);
   const im=o.img,uv=p=>[(p[0]-im.x)/im.w+.5,.5-(p[1]-im.y)/im.h,-1],bord=mix(ch,enc,.5);
   for(const rs of tranches(o.cut)){for(const p of tri(rs)){V(p,0,im?uv(p):co)}for(const p of tri(rs))V(p,t,co);
    for(const r of rs)r.forEach((p,i)=>{const q=r[(i+1)%r.length];if(surPli(p,q))return;V(p,0,ch);V(q,0,ch);V(q,t,ch);V(p,0,ch);V(q,t,ch);V(p,t,ch);Lg(p,0,q,0,bord);Lg(p,t,q,t,bord);
     const z=r[(i+r.length-1)%r.length],a=[p[0]-z[0],p[1]-z[1]],b=[q[0]-p[0],q[1]-p[1]];if(Math.abs(a[0]*b[1]-a[1]*b[0])>.45*Math.hypot(...a)*Math.hypot(...b)&&!br.some(x=>Math.abs(p[ax]-x)<.004))Lg(p,0,p,t,bord)})}
   // couleurs peintes, l'une sur l'autre, juste au-dessus du bois
   (o.zones||[]).forEach(([c,r],i)=>{const k=hexa(c);for(const p of tri(r))V(p,-.03-i*.02,k)});const de=-.07-(o.zones||[]).length*.02;
   if(o.eng&&o.eng.length)for(const rs of tranches(A.eo(o.eng)))for(const p of tri(rs))V(p,de,o.zones?[.2,.125,.1]:enc);
   for(const l of o.line||[])for(let i=1;i<l.length;i++)Lg(l[i-1],-.09,l[i],-.09,enc);
   for(const l of o.open||[])for(let i=1;i<l.length;i++)for(const c of[-.09,t+.09])Lg(l[i-1],c,l[i],c,bord);
   if(im&&im.url!==url){url=im.url;const i=new Image();i.onload=()=>{gl.bindTexture(gl.TEXTURE_2D,tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,i);for(const[a,b]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,a,b);dessine()};i.src=im.url}
   return{o,tr,tc,li,lc}});
  met(T.c,new Float32Array(pcs.flatMap(p=>p.tc)));met(Li.c,new Float32Array(pcs.flatMap(p=>p.lc)));pose()}
 // place les pièces selon l'ouverture et l'écartement
 function pose(){const calc=k=>pcs.map(p=>{const d=p[k],o=new Float32Array(d.length);for(let i=0;i<d.length;i+=3){const q=p.o.fn(d[i],d[i+1],d[i+2],ouv);o[i]=q[0];o[i+1]=q[1];o[i+2]=q[2]}return o}),tr=calc('tr'),li=calc('li'),bt=l=>{const b=[1e9,1e9,1e9,-1e9,-1e9,-1e9];for(const d of l)for(let i=0;i<d.length;i++){const k=i%3;if(d[i]<b[k])b[k]=d[i];if(d[i]>b[k+3])b[k+3]=d[i]}return b},mi=b=>[0,1,2].map(i=>(b[i]+b[i+3])/2),c0=mi(bt(tr));
  if(ec)tr.forEach((d,j)=>{const c=mi(bt([d])),x=pcs[j].o.ec||[0,0,0],v=c.map((q,i)=>pcs[j].o.ec?x[i]*ec*40:(q-c0[i])*ec*.9);for(const e of[d,li[j]])for(let i=0;i<e.length;i++)e[i]+=v[i%3]});
  const b=bt(tr);if(fx)[cen,ray]=fx;else{cen=mi(b);ray=Math.max(10,Math.hypot(b[3]-b[0],b[4]-b[1],b[5]-b[2])/2)}
  const plat=(l)=>{const n=l.reduce((s,d)=>s+d.length,0),o=new Float32Array(n);let i=0;for(const d of l){o.set(d,i);i+=d.length}return o},P=plat(tr),N=new Float32Array(P.length);
  for(let i=0;i<P.length;i+=9){const n=croix([P[i+3]-P[i],P[i+4]-P[i+1],P[i+5]-P[i+2]],[P[i+6]-P[i],P[i+7]-P[i+1],P[i+8]-P[i+2]]),l=Math.hypot(...n)||1;for(let j=0;j<9;j++)N[i+j]=n[j%3]/l}
  met(T.p,P,1);met(T.n,N,1);T.k=P.length/3;const Q=plat(li);met(Li.p,Q,1);met(Li.n,new Float32Array(Q.length),1);Li.k=Q.length/3;dessine()}
 function trace(){at=0;const d=Math.min(2,devicePixelRatio||1),w=cv.clientWidth,h=cv.clientHeight;if(!w||!h||!pcs.length)return;if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}gl.viewport(0,0,cv.width,cv.height);if(lam)gl.clearColor(.045,.07,.125,1);else gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.enable(gl.DEPTH_TEST);
  // axes de la caméra : droite, haut, vers l'œil
  const cl=Math.cos(lac),sl=Math.sin(lac),ct=Math.cos(tan),st=Math.sin(tan),R=[cl,sl,0],E=[sl*ct,-cl*ct,st],H=croix(E,R),f=1/Math.tan(.26),as=w/h,D=ray*1.02/Math.sin(.26)/Math.min(1,as)/zo,n=Math.max(1,D-ray*1.6),l=D+ray*1.6,a=(l+n)/(n-l),b=2*l*n/(n-l),o=[R,H,E].map(v=>-(v[0]*cen[0]+v[1]*cen[1]+v[2]*cen[2]));o[2]-=D;
  const M=new Float32Array(16);for(let i=0;i<3;i++){M[i*4]=f/as*R[i];M[i*4+1]=f*H[i];M[i*4+2]=a*E[i];M[i*4+3]=-E[i]}M[12]=f/as*o[0];M[13]=f*o[1];M[14]=a*o[2]+b;M[15]=-o[2];
  gl.uniformMatrix4fv(um,false,M);gl.uniformMatrix3fv(ur,false,new Float32Array([0,1,2].flatMap(i=>[R[i],H[i],E[i]])));gl.uniform3fv(ub,base);{const a=new Float32Array(48);(lam||[]).slice(0,12).forEach((l,i)=>a.set(l,i*4));gl.uniform4fv(uL,a);gl.uniform1f(un,lam?1:0);gl.uniform3fv(uo,cen.map((c,i)=>c+E[i]*D))}
  for(const[B,m,k]of[[T,gl.TRIANGLES,1],[Li,gl.LINES,0]]){if(k){gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1,1)}else gl.disable(gl.POLYGON_OFFSET_FILL);gl.uniform1f(uf,k);['p','n','c'].forEach((q,i)=>{gl.bindBuffer(gl.ARRAY_BUFFER,B[q]);gl.enableVertexAttribArray(AT[i]);gl.vertexAttribPointer(AT[i],3,gl.FLOAT,false,0,0)});gl.drawArrays(m,0,B.k)}}
 const dessine=()=>{at=at||requestAnimationFrame(trace)},borne=()=>{tan=Math.max(-1.5,Math.min(1.5,tan));zo=Math.max(.5,Math.min(6,zo));dessine()};
 // souris, doigt, clavier. La molette zoome une fois l'aperçu cliqué, pour ne pas gêner le défilement de la page
 let pt=null;cv.onpointerdown=e=>{pt=[e.clientX,e.clientY];cv.setPointerCapture(e.pointerId)};cv.onpointermove=e=>{if(!pt)return;lac-=(e.clientX-pt[0])*.01;tan+=(e.clientY-pt[1])*.01;pt=[e.clientX,e.clientY];borne()};cv.onpointerup=cv.onpointercancel=()=>{pt=null};cv.onpointerleave=()=>{if(!pt)cv.blur()};
 cv.addEventListener('wheel',e=>{if(document.activeElement!==cv&&!e.ctrlKey)return;e.preventDefault();zo*=Math.exp(-Math.max(-60,Math.min(60,e.deltaY))*.004);borne()},{passive:false});
 cv.onkeydown=e=>{const k={ArrowLeft:[.12,0],ArrowRight:[-.12,0],ArrowUp:[0,-.12],ArrowDown:[0,.12]}[e.key];if(k){lac+=k[0];tan+=k[1]}else if(e.key==='+')zo*=1.15;else if(e.key==='-')zo/=1.15;else return;e.preventDefault();borne()};
 new ResizeObserver(dessine).observe(cv);
 return{cv,maj,nuit(l){lam=l;dessine()},redessine:pose,rayon:()=>ray,fige(x){fx=x?[cen,ray]:null},photo(){trace();return cv.toDataURL('image/png')},ouvre(s){ouv=s;pose()},ecarte(e){ec=e;pose()},zoom(k){zo*=k;borne()},centre(){[lac,tan,zo]=V0;borne()},vers(l,t){lac=l;tan=t;zo=V0[2];borne()}}},{plan})})();
