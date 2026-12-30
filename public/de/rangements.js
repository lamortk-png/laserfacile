// Rangements : un seul moteur, une page par modèle. RANGE.outil({...}) décrit deux côtés découpés et les planches qui les relient.
// Repère d'un modèle : x = profondeur (0 derrière, D devant), y = largeur (0 au milieu), z = hauteur
window.RANGE=(()=>{
const{rr,circ,ell,rect,box2,heart,star,text,diff,union,inter,offset,trait,area,bb,move,rot,eo}=A,PL=VUE3D.plan,EX=[1,0,0],EY=[0,1,0],EZ=[0,0,1],pos=r=>area(r)<0?[...r].reverse():r;
const doux=(p,r)=>offset(offset([pos(p)],-r),r).filter(q=>area(q)>0),los=(x,y,r)=>[[x,y-r*1.25],[x+r*.85,y],[x,y+r*1.25],[x-r*.85,y]];
// courbe douce de (x0,z0) à (x1,z1)
const pente=(x0,z0,x1,z1,n=22)=>Array.from({length:n+1},(_,i)=>{const q=i/n;return[x0+(x1-x0)*q,z0+(z1-z0)*(.5-.5*Math.cos(Math.PI*q))]});
const COTES=[['dessin',"Ein graviertes Motiv"],['coeurs',"Ausgeschnittene Herzen"],['losanges',"Ausgeschnittene Rauten"],['ronds',"Ausgeschnittene Kreise"],['etoiles',"Ausgeschnittene Sterne"],['non',"Ganz schlicht"]],MOT={coeurs:(x,y,r)=>heart(x,y,r*1.9,r*1.8),losanges:los,ronds:(x,y,r)=>circ(x,y,r*.88,36),etoiles:(x,y,r)=>star(x,y+r*.05,r*1.12,.5)};
// motif régulier dans la partie libre d'une planche
function ajoure(cut,pris,k,bord=8){const f=MOT[k];if(!f)return[];const z=diff(offset(cut,-bord),pris.length?offset(pris,5):[]);if(!z.length)return[];const b=bb(z),r=Math.max(3.4,Math.min(8,Math.sqrt((b[2]-b[0])*(b[3]-b[1]))/22)),px=r*3,py=r*2.8,nx=Math.floor((b[2]-b[0]-2*r)/px),ny=Math.floor((b[3]-b[1]-2*r)/py),cx=(b[0]+b[2])/2,cy=(b[1]+b[3])/2,o=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx+1;i++){const x=cx+(i-nx/2-(j%2?.5:0))*px,y=cy+(j-ny/2)*py,q=pos(f(x,y,r));if(!diff([q],z).length)o.push(q)}return o}
const comm=(o)=>[{h:"Verzierung"},...(o.txt!=null?[{id:'txt',l:"Gravierter Text",t:'text',v:o.txt}]:[]),...(o.txt!=null||o.pol?[{id:'pol',l:"Schrift",t:'sel',v:o.pol||'ronde',o:A.POL}]:[]),{id:'cote',l:"Die Seiten",t:'sel',v:o.cote||'dessin',o:COTES},{id:'des',l:"Motiv",t:'sel',v:o.des||'coeur',o:A.DESSINS},{id:'peint',l:"In zwei Farben zeigen",t:'check',v:true},...(o.sansc?[]:[{id:'cont',l:"Inhalt anzeigen",t:'check',v:true}])];
function outil(o){A.outil({id:o.id,coupe:true,neuf:true,dims:o.dims,angle:o.angle||[-.6,.34,1],titre:o.titre,intro:o.intro,champs:[...o.champs,...comm(o)],aide:o.aide,
faire(v,m){const t=m.t,s=m.slot,al=[],tr=[],cl=[],vus=[],K={t,s,al,tr,cl,
  // planche entre les deux côtés, de a vers b ; l'épaisseur va à gauche du trajet
  tr(n,a,b,q={}){tr.push({n,a,b,...q});return tr.length-1},
  sol:(n,x0,x1,z,q)=>K.tr(n,[x1,z],[x0,z],q),avant:(n,x,z0,z1,q)=>K.tr(n,[x,z0],[x,z1],q),dos:(n,z0,z1,q)=>K.tr(n,[t,z0],[t,z1],q),
  sep(y,p,q={}){cl.push({n:"Trennwand",y,p,...q})},
  cyl(x,y,z,r,h,co){vus.push({cut:[circ(0,0,r,28)],t:h,co,fn:PL([x,y,z+h],EX,EY)})},bloc(x,y,z,a,b,h,co,rd=1){vus.push({cut:[rr(0,0,a,b,rd)],t:h,co,fn:PL([x,y,z+h],EX,EY)})},vu(cut,ep,co,fn){vus.push({cut,t:ep,co,fn})}};
 const Q=o.plan(v,K),W=Q.W,D=Q.D,C=v.peint?(o.co||['#7d98a3','#ead9b4']):[0,0],P=[],add=(n,cut,eng,fn,co,ec,mv)=>P.push({n,cut,eng:eng&&eng.length?inter(eo(eng),offset(cut,-.7)):[],fn:mv?(a,b,c,d)=>mv(fn(a,b,c,d),d):fn,...(co?{co}:{}),ec:ec||[0,0,0]});
 // séparations : languettes dans le sol, mi-bois avec les planches qu'elles croisent
 const trou=tr.map(()=>[]);for(const c of cl){let cut=c.p;const b=bb(cut);if(c.sol!=null){const f=tr[c.sol],zf=f.a[1],xs=c.xs||[(b[0]+b[2])/2],l=Math.min(20,(b[2]-b[0])*.4);for(const x of xs){cut=union(cut,[box2(x-l/2,zf-t,x+l/2,zf+.05)]);trou[c.sol].push(box2(c.y-s/2,f.a[0]-x-l/2-.06,c.y+s/2,f.a[0]-x+l/2+.06))}}
  for(const i of c.v||[]){const f=tr[i],x=f.a[0],zm=(Math.max(b[1],f.a[1])+Math.min(b[3],f.b[1]))/2;cut=diff(cut,[box2(x-t/2-s/2,b[1]-t-1,x-t/2+s/2,zm+.1)]);trou[i].push(box2(c.y-s/2,zm-f.a[1]-.1,c.y+s/2,f.b[1]-f.a[1]+1))}
  for(const i of c.h||[]){const f=tr[i],z=f.a[1],xm=(f.a[0]+f.b[0])/2;cut=diff(cut,[box2(b[0]-1,z-t/2-s/2,xm+.1,z-t/2+s/2)]);trou[i].push(box2(c.y-s/2,-1,c.y+s/2,f.a[0]-xm+.1))}
  c.cut=cut}
 const T=[];tr.forEach((f,i)=>{const L=Math.hypot(f.b[0]-f.a[0],f.b[1]-f.a[1]);if(L<8){al.push("Ein Brett ist zu schmal: Vergrößern Sie ein Maß.")}const q=A.traverse(f.a,f.b,W,t,s,f.q||{});T.push(...q.enc);let cut=q.cut;if(f.plus)cut=union(cut,f.plus(W,L));if(f.moins)cut=diff(cut,f.moins(W,L));if(trou[i].length)cut=diff(cut,trou[i]);if(f.jour&&MOT[v.cote])cut=diff(cut,ajoure(cut,[...trou[i],...(f.prend?f.prend(W,L):[])],v.cote));add(f.n,cut,f.eng?f.eng(W,L):[],q.fn,f.co===0?0:f.co||C[1],f.ec||[Math.sign(f.a[0]-D/2)*(Math.abs(f.a[1]-f.b[1])>1?.8:0),0,Math.abs(f.a[1]-f.b[1])>1?0:-.4+.3*i])});
 for(const c of cl)add(c.n,c.cut,c.eng||[],PL([0,c.y-t/2,0],EX,EZ),C[1],[0,0,1.1]);
 const pro=Q.pro,b=bb(pro);if(diff(T,offset(pro,-2)).length)al.push("Die Seiten sind zu klein für die Bretter: Vergrößern Sie ein Maß.");
 const pris=[...T,...(Q.pris||[])],tj=ajoure(pro,pris,v.cote,8),jo=diff(pro,[...T,...tj,...(Q.vides||[])]);let ed=[];if(v.cote==='dessin'){const z=Q.zd||[(b[0]+b[2])/2,(b[1]+b[3])*.45,(b[2]-b[0])*.55,(b[3]-b[1])*.4];ed=A.dessin(v.des,z[0],z[1],z[3],z[2])}ed=diff(eo([...ed,...diff(offset(pro,-2.4),offset(pro,-3.1))]),offset(pris,1.3));
 add("Seite",jo,ed,PL([0,-W/2-t,0],EX,EZ),C[0],[0,-1,0]);add("Andere Seite",A.tourne(jo),A.tourne(ed),PL([0,W/2+t,0],[-1,0,0],EZ),C[0],[0,1,0]);
 for(const p of Q.plus||[])add(p.n,p.cut,p.eng,p.fn,p.co===undefined?C[1]:p.co,p.ec,p.mv);
 if(v.cont)for(const q of vus)P.push({vue:1,...q,co:q.co,ec:[0,0,0]});
 // la vue regarde l'avant : quart de tour
 for(const e of P){const f=e.fn;e.fn=(a,b,c,d)=>{const w=f(a,b,c,d);return[w[1],-w[0]+D/2,w[2]]};e.ec=[e.ec[1],-e.ec[0],e.ec[2]]}
 const nt=[...new Set(tr.map(f=>f.n))],ns=[...new Set(cl.map(c=>c.n))],et=[[[...nt,"Seite",...(o.ens?ns:[])],o.ens?"Stecken Sie die Bretter von unten nach oben in eine Seite. Setzen Sie die Trennwände dabei gleich mit ein, ohne Leim.":"Stecken Sie alle Bretter ohne Leim in eine Seite."],[["Andere Seite"],"Setzen Sie die andere Seite darauf. Wenn alles rechtwinklig ist, geben Sie einen Tropfen Leim auf jeden Zapfen."],...(ns.length&&!o.ens?[[ns,"Schieben Sie die Trennwände in ihre Schlitze."]]:[]),...(Q.fin||[])];
 return{...A.monte(P),...(Q.ouvre?{ouvrable:true}:{}),etapes:et,alertes:[...new Set(al)],info:`Außen: ${Math.round(W+2*t)} × ${Math.round(b[2]-b[0])} × ${Math.round(Math.max(b[3],...tr.map(f=>Math.max(f.a[1],f.b[1])),Q.H||0))} mm.`+(Q.info?' '+Q.info:''),nom:o.nom||o.id}}})}
// couvercle posé : une plaque et une languette dessous qui le tient
const couvercle=(K,v,W,D,H,eng)=>{const{t}=K,mv=(p,q)=>[p[0]-q*D*.15,p[1],p[2]+q*H*.8],w=W+2*t+4,d=D+14,O=[D/2,0,H];return[{n:"Deckel",cut:[rr(0,0,w,d,4)],eng:[...eng(w-20,d-20),...diff([rr(0,0,w-6,d-6,3)],[rr(0,0,w-7.4,d-7.4,2.6)])],fn:PL([D/2,0,H+t],EY,[-1,0,0]),mv,ec:[0,0,2]},{n:"Innenrand des Deckels",cut:diff([rr(0,0,W-1.4,D-2*t-1.4,1)],[rr(0,0,W-1.4-36,D-2*t-1.4-36,5)]),eng:[],fn:PL([D/2,0,H],EY,[-1,0,0]),mv,ec:[0,0,1.5]}]};
const finC=[["Innenrand des Deckels","Deckel"],"Kleben Sie den Innenrand genau mittig unter den Deckel. Lassen Sie ihn trocknen, bevor Sie den Deckel aufsetzen."];
// gradins : marches de l'arrière (la plus haute) vers l'avant. M=[{p:profondeur,z:dessus,trous,eng,av,prof}], prof = hauteur du fond sous la marche
const gradins=(K,M,z0,xd=0)=>{const{t}=K;let x=xd;M.forEach((g,i)=>{const x1=x+g.p,nx=M[i+1];g.x=x;g.x1=x1;K.sol("Stufe",x,x1-t,g.z,{moins:()=>g.trous||[],eng:()=>g.eng||[],ec:[0,0,.9-.3*i]});if(g.prof)K.sol("Stufenboden",x,x1-t,g.z-g.prof,{ec:[0,0,-.5]});K.avant("Stufenfront",x1,nx?nx.z-t:z0,g.z,{eng:g.av||null,ec:[.8,0,0]});x=x1});
 const D=x,p=[[-5,0],[D+5,0]];for(let i=M.length-1;i>=0;i--){p.push([M[i].x1+5,(M[i+1]?M[i+1].z:0)+(M[i+1]?6:12)],[M[i].x1+5,M[i].z+6])}p.push([-5,M[0].z+6]);const q=p.filter((a,k)=>!k||Math.hypot(a[0]-p[k-1][0],a[1]-p[k-1][1])>.1);return{D,pro:doux(q,2.5)}};
// rangée de trous dans une marche : repère (y, distance depuis l'avant)
const rangee=(n,pas,y,f)=>Array.from({length:n},(_,i)=>pos(f((i-(n-1)/2)*pas,y,i)));
return{...A,outil,doux,pente,COTES,MOT,ajoure,couvercle,finC,gradins,rangee,PL,EX,EY,EZ,pos,los}})();
