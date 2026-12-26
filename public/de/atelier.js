// Base commune de l'Atelier laser : géométrie, texte, réglages, mise en plaque, fichier LightBurn.
// Toutes les mesures sont en millimètres, y vers le haut.
window.A=(()=>{
const CL=ClipperLib,K=1000,ART=window.DESSINS,F={};
for(const k in POLICES){const b=Uint8Array.from(atob(POLICES[k]),c=>c.charCodeAt(0));F[k]=opentype.parse(b.buffer);}
// ---- réglages partagés
const EP=[.3,.5,1,1.5,2,2.5,3,4,5,6,8,10],MT=window.MATIERES,TY=window.TYPES,LAS=window.LASERS,PU=window.PUISSANCES;let R=null;
// Laser choisi ; la puissance la plus proche donne les réglages de départ
const laser=()=>{const l=R&&R.las;if(l==='perso'){const p=R.perso;return{id:l,marque:'',nom:(p.n||"Mein Laser")+' '+p.w+' W'+(p.t==='d'?'':' '+TY[p.t].n),w:p.w,t:p.t,x:p.x,y:p.y}}const e=LAS.find(e=>e[0]===l)||LAS.find(e=>e[0]==='f2-22');return{id:e[0],marque:e[1],nom:e[1]+' '+e[2],w:e[3],t:e[4],x:e[5],y:e[6],non:e[7]==='non'}};
const prox=(l,w)=>l.reduce((a,b)=>Math.abs(Math.log(b[0]/w))<Math.abs(Math.log(a[0]/w))?b:a),defs=()=>MT[laser().t],def=ty=>defs().find(d=>d.n===ty),galvo=()=>!!TY[laser().t].ga;
// La matière se découpe-t-elle avec ce laser ?
const coupe=(m=mat())=>{const d=def(m.ty);return d?!!d.c||!d.g:!galvo()};
const teinte=()=>(def(mat().ty)||{}).co||['#dcb27a','#56300f'];
const force=()=>{const l=laser(),d=e=>Math.abs(Math.log(e.w/l.w));return PU[l.t].reduce((a,b)=>d(b)<d(a)?b:a)};
// Estimation de départ : plus le bois est épais, plus la découpe est lente et répétée. À confirmer par la grille de test.
const nomEp=t=>{const x=String(+(+t).toFixed(2));return(document.documentElement.lang==='en'?x:x.replace('.',','))+' mm'},tn=ty=>(window.NOMS||{})[ty]||ty,nm=m=>tn(m.ty)+' '+nomEp(m.t);
const neuf=(ty,t)=>{const d=def(ty)||(galvo()?defs()[0]:null);
 if(d&&d.g){const w=laser().w,k=laser().t==='c'&&w<50?1.35:1,[,gp,gv]=prox(d.g,w),c=d.c&&prox(d.c,w),ga=galvo(),pw=Math.min(100,Math.round(gp*k)),gs=Math.round(gv*60),r={ty,n:ty+' '+nomEp(t),t,slot:t,gs,gp:pw,ls:Math.round(gs/2),lp:Math.max(5,Math.round(pw*(ga?1:.7))),is:gs,ip:pw,cs:3000,cp:1,cn:1,iv:d.iv||.1,okG:false,okC:false};if(d.fq)r.fq=d.fq;
  if(c){const co=laser().t==='c';Object.assign(r,{cs:Math.max(60,Math.round(c[2]*60/(k>1?1.5:1)*Math.min(1.35,(d.t/t)**.6)/10)*10),cp:Math.min(100,Math.round(c[1]*(k>1?1.2:1))),cn:Math.max(1,Math.ceil(t*c[3]/(d.t*(co?2.13:1.07))-1e-6))})}return r}
 const f=force(),k=ty==='Contreplaqué'?1:0,g=k?f.p:f.m,v=f.c[k*2],n=f.c[k*2+1],co=laser().t==='c';return{ty,n:ty+' '+nomEp(t),t,slot:t,gs:f.s,gp:g,ls:f.l[0],lp:Math.max(5,f.l[1]-(k&&!co?Math.round(f.l[1]/6):0)),is:f.s,ip:Math.min(100,g+(co?0:5)),cs:Math.max(80,Math.round(v*Math.min(1.35,(3/t)**.6)/10)*10),cp:f.cp[k],cn:Math.max(1,Math.ceil(t*n/(co?6.4:3.2)-1e-6)),okG:false,okC:false}};
const get=k=>{try{return JSON.parse(localStorage.getItem(k))}catch{return null}},set=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
R=get('atelier-v1');if(!R||!Array.isArray(R.mats)||!R.mats.length)R={cur:0,mats:null,las:R&&R.las};if(R.las!=='perso'&&!LAS.some(e=>e[0]===R.las))R.las='f2-22';if(!R.perso)R.perso={n:"Mein Laser",w:20,t:'d',x:400,y:400};if(!R.par)R.par={};const base2=()=>defs().slice(0,2).map(d=>neuf(d.n,d.t));if(!R.mats)R.mats=base2();
for(const m of R.mats)if(!m.ty)m.ty=m.n.replace(/\s*[\d.,]+\s*mm\s*$/i,'').trim()||m.n;if(!R.mats[R.cur])R.cur=0;if(!Array.isArray(R.pl)||R.pl.length!==2)R.pl=[400,400];if(!R.plm)R.plm='400x400';
const mat=()=>R.mats[R.cur]||R.mats[0],saveR=()=>set('atelier-v1',R);
const num=(v,a,b,d)=>{v=parseFloat(String(v).replace(',','.'));return isFinite(v)?Math.min(b,Math.max(a,v)):d};
// Change de laser : chaque machine garde ses bois et ses réglages
function prendre(id){const m=mat(),t=[m.ty,m.t];R.par[R.las]={mats:R.mats,cur:R.cur,pl:R.pl,plm:R.plm};R.las=id;const p=R.par[id];if(p){R.mats=p.mats;R.cur=p.cur;if(p.pl){R.pl=p.pl;R.plm=p.plm}}else{R.mats=base2();R.cur=0}if(def(t[0])||R.mats.some(m=>m.ty===t[0]))choisir(...t);ajuster()}
function ajuster(){const l=laser();if(R.plm==='max'||R.pl[0]>l.x||R.pl[1]>l.y){R.plm='max';R.pl=[l.x,l.y]}saveR()}
// Le laser décrit à la main : ses réglages non essayés suivent la puissance
function refaire(){const la=defs().map(d=>d.n),tous=Object.values(MT).flat().map(d=>d.n);R.mats=R.mats.filter(m=>la.includes(m.ty)||!tous.includes(m.ty));if(!R.mats.length)R.mats=base2();if(!R.mats[R.cur])R.cur=0;R.mats=R.mats.map(m=>{const n=neuf(m.ty,m.t);if(m.okG)for(const k of['gs','gp','ls','lp','is','ip','okG'])n[k]=m[k];if(m.okC)for(const k of['cs','cp','cn','okC'])n[k]=m[k];n.n=m.n;n.slot=m.slot;return n});ajuster()}
// Choisit le bois ; le crée avec des réglages estimés s'il n'existe pas encore
function choisir(ty,t){t=num(t,.1,20,3);let i=R.mats.findIndex(m=>m.ty===ty&&Math.abs(m.t-t)<.011);if(i<0){const src=R.mats.find(m=>m.ty===ty),m=neuf(ty,t);if(src)Object.assign(m,{gs:src.gs,gp:src.gp,ls:src.ls,lp:src.lp,is:src.is,ip:src.ip,okG:src.okG,...(src.iv?{iv:src.iv}:{}),...(src.fq?{fq:src.fq}:{})});R.mats.push(m);i=R.mats.length-1}R.cur=i;saveR()}
// Champs communs : matière, épaisseur, plaque
const PLT=[[600,400],[600,300],[500,300],[400,400],[400,300],[300,300],[300,200],[297,210],[200,200],[210,150]];
const plq=()=>{const l=laser();return[['max',`Ganze Fläche, ${l.x} × ${l.y} mm`],...PLT.filter(([a,b])=>a<=l.x&&b<=l.y).map(([a,b])=>[a+'x'+b,(a===297?'A4, ':a===210?"Reststück ":'')+`${a} × ${b} mm`]),['x',"Eigenes Maß"]]};
function bois(boite,cb){const L=(t,e,n='')=>{const l=document.createElement('label');l.append(t,e);if(n)l.insertAdjacentHTML('beforeend',`<p class="note">${n}</p>`);boite.append(l);return l},sel=(id)=>{const e=document.createElement('select');e.id=id;return e},nb=(id,a,b)=>{const e=document.createElement('input');e.type='number';e.step='any';e.id=id;e.min=a;e.max=b;return e};
 const M=sel('b-mat'),E=sel('b-ep'),X=nb('b-epx',.1,20),P=sel('b-pl'),W=nb('b-w',40,400),H=nb('b-h',40,415);const nM=L("Material",M,' ').querySelector('p');L("Dicke",E);const lx=L("Gemessene Dicke (mm)",X);const lp=L("Plattengröße",P);const lw=L("Plattenbreite (mm)",W),lh=L("Plattenhöhe (mm)",H);let perso=false;
 const maj=()=>{const m=mat(),ty=[...new Set([...defs().map(d=>d.n),...R.mats.map(m=>m.ty)])];M.innerHTML=ty.map(t=>`<option value="${esc(t)}">${esc(tn(t))}</option>`).join('');M.value=m.ty;const nt=[(def(m.ty)||{}).note,coupe()?'':"Lässt sich mit diesem Laser gravieren, aber nicht schneiden."].filter(Boolean).join(' ');nM.textContent=nt;nM.hidden=!nt;const std=EP.some(e=>Math.abs(e-m.t)<.011)&&!perso;E.innerHTML=EP.map(e=>`<option value="${e}">${nomEp(e)}</option>`).join('')+"<option value=\"x\">Anderes Maß<\/option>";E.value=std?String(EP.find(e=>Math.abs(e-m.t)<.011)):'x';X.value=m.t;lx.hidden=std;P.innerHTML=plq().map(([v,t])=>`<option value="${v}">${t}</option>`).join('');P.value=R.plm;W.max=laser().x;H.max=laser().y;W.value=R.pl[0];H.value=R.pl[1];lw.hidden=lh.hidden=R.plm!=='x'};
 M.onchange=()=>{const d=def(M.value),o=def(mat().ty),v=R.mats.findLast(m=>m.ty===M.value);choisir(M.value,d&&o&&d.bois&&o.bois?mat().t:v?v.t:d?d.t:mat().t);perso=false;maj();cb(true)};E.onchange=()=>{perso=E.value==='x';if(!perso)choisir(mat().ty,E.value);maj();if(perso)X.focus();cb(true)};X.onchange=()=>{choisir(mat().ty,X.value);maj();cb(true)};
 P.onchange=()=>{R.plm=P.value;if(P.value==='max')R.pl=[laser().x,laser().y];else if(P.value!=='x')R.pl=P.value.split('x').map(Number);saveR();maj();cb(false)};for(const[e,i]of[[W,0],[H,1]])e.oninput=()=>{R.pl[i]=num(e.value,40,i?laser().y:laser().x,200);saveR();cb(false)};maj();return maj}
const util=()=>[R.pl[0]-10,R.pl[1]-10]; // 5 mm de marge autour
// ---- géométrie
const toC=r=>r.map(([x,y])=>({X:Math.round(x*K),Y:Math.round(y*K)})),fromC=p=>p.map(q=>[q.X/K,q.Y/K]);
const clean=o=>CL.Clipper.CleanPolygons(o,5).filter(p=>p.length>2&&Math.abs(CL.Clipper.Area(p))>.01*K*K).map(fromC);
function bool(a,b,op,fill=1){const c=new CL.Clipper(),o=new CL.Paths();c.AddPaths(a.map(toC),0,true);if(b&&b.length)c.AddPaths(b.map(toC),1,true);c.Execute(op,o,fill,fill);return clean(o)}
const area=r=>r.reduce((s,p,i)=>{const q=r[(i+1)%r.length];return s+p[0]*q[1]-q[0]*p[1]},0)/2,ccw=r=>area(r)<0?[...r].reverse():r;
const union=(...a)=>bool(a.flat(),null,1),diff=(a,b)=>bool(a,b,2),inter=(a,b)=>bool(a,b,0),eo=a=>bool(a,null,1,0);
function offset(rs,d,round=true){const o=new CL.ClipperOffset(2,.02*K),s=new CL.Paths();o.AddPaths(rs.map(toC),round?1:2,4);o.Execute(s,d*K);return clean(s)}
function trait(pts,w){const o=new CL.ClipperOffset(2,.02*K),s=new CL.Paths();o.AddPath(toC(pts),1,1);o.Execute(s,w/2*K);return clean(s)}
const circ=(x,y,r,n=0)=>{n=n||Math.max(24,Math.min(180,Math.round(r*6)));return Array.from({length:n},(_,i)=>[x+r*Math.cos(i*2*Math.PI/n),y+r*Math.sin(i*2*Math.PI/n)])};
const ell=(x,y,a,b,n=120)=>circ(0,0,1,n).map(p=>[x+p[0]*a,y+p[1]*b]);
const rect=(x,y,w,h)=>[[x-w/2,y-h/2],[x+w/2,y-h/2],[x+w/2,y+h/2],[x-w/2,y+h/2]],box2=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]];
function rr(x,y,w,h,r){r=Math.min(r,w/2,h/2);if(r<=.05)return rect(x,y,w,h);const o=[],n=Math.max(5,Math.round(r*1.5));for(const[sx,sy,a]of[[1,1,0],[-1,1,1],[-1,-1,2],[1,-1,3]])for(let i=0;i<=n;i++){const t=(a+i/n)*Math.PI/2;o.push([x+sx*(w/2-r)+r*Math.cos(t),y+sy*(h/2-r)+r*Math.sin(t)])}return o}
const star=(x,y,r,k=.45,n=5)=>Array.from({length:2*n},(_,i)=>{const a=Math.PI/2+i*Math.PI/n,q=i%2?r*k:r;return[x+q*Math.cos(a),y+q*Math.sin(a)]});
const heart=(x,y,w,h)=>{const p=Array.from({length:90},(_,i)=>{const t=i/90*2*Math.PI;return[16*Math.sin(t)**3,13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t)]});return p.map(q=>[x+q[0]/32*w,y+(q[1]+2.55)/28.9*h]).reverse()};
const FORMES=[['rect',"Abgerundetes Rechteck"],['rond',"Rund oder oval"],['coeur',"Herz"],['etoile',"Stern"],['hexagone',"Sechseck"],['nuage',"Wolke"],['arche',"Bogen"],['cartouche',"Schild mit Kerben"],['os',"Knochen"],['maison',"Haus"],['ecusson',"Wappen"],['roue',"Zahnrad"],['goutte',"Tropfen"]];
// largeur, hauteur et centre utiles pour le texte ; dernier : dessin au-dessus du texte
const ZONE={rect:[.86,.8,0,0],rond:[.74,.62,0,1],coeur:[.58,.42,.02,1],etoile:[.5,.4,-.04,1],hexagone:[.74,.68,0,1],nuage:[.64,.5,-.12,0],arche:[.8,.7,-.07,1],cartouche:[.76,.76,0,0],os:[.66,.5,0,0],maison:[.78,.5,-.16,0],ecusson:[.62,.6,.09,1],roue:[.62,.56,0,1],goutte:[.62,.46,-.14,1]},RATIO={rect:.45,rond:1,coeur:.92,etoile:.96,hexagone:.9,nuage:.62,arche:1.15,cartouche:.52,os:.5,maison:.72,ecusson:1.12,roue:1,goutte:1.25};
function forme(k,w,h){let f;const P=(p,r)=>offset(offset([ccw(p)],-r),r);
 if(k==='rond')return[ell(0,0,w/2,h/2,160)];if(k==='rect')return[rr(0,0,w,h,Math.min(w,h)*.2)];if(k==='coeur')return[heart(0,0,w,h)];
 if(k==='etoile')f=P(star(0,0,50,.56),3);else if(k==='hexagone')f=P(circ(0,0,50,6),3);
 else if(k==='nuage')f=union([circ(-28,-4,18)],[circ(-10,12,22)],[circ(16,8,20)],[circ(34,-6,15)],[rr(3,-12,86,20,10)]);
 else if(k==='arche'){const o=[[50,-60]];for(let i=0;i<=60;i++){const a=i/60*Math.PI;o.push([50*Math.cos(a),14+46*Math.sin(a)])}o.push([-50,-60]);f=P(o,3)}
 else if(k==='cartouche'){const c=Math.min(w,h)*.14;return diff([rect(0,0,w,h)],[[1,1],[-1,1],[-1,-1],[1,-1]].map(([a,b])=>circ(a*w/2,b*h/2,c)))}
 else if(k==='os')f=offset(offset(union([rect(0,0,68,31)],[circ(-34,9,16)],[circ(-34,-9,16)],[circ(34,9,16)],[circ(34,-9,16)]),1.5),-1.5);
 else if(k==='maison')f=P([[-50,-36],[50,-36],[50,10],[0,40],[-50,10]],2.5);
 else if(k==='ecusson'){const o=[[-46,50],[-24,51],[0,56],[24,51],[46,50]],x=t=>46*(1-t**2.7);for(let i=1;i<=24;i++)o.push([x(i/24),50-106*i/24]);for(let i=23;i>0;i--)o.push([-x(i/24),50-106*i/24]);f=P(o,2)}
 else if(k==='roue'){const n=14,o=[];for(let i=0;i<n;i++)for(const[d,r]of[[-.3,43],[-.2,50],[.2,50],[.3,43]]){const a=(i+d)/n*2*Math.PI+Math.PI/2;o.push([r*Math.cos(a),r*Math.sin(a)])}f=P(o,.9)}
 else if(k==='goutte'){const o=[[0,75]];for(let i=0;i<=60;i++){const a=.42+(i/60)*(2*Math.PI-.84);o.push([50*Math.sin(a),-0+50*Math.cos(a)])}f=P(o,3)}
 else return[rr(0,0,w,h,h*.2)];
 f=f.filter(r=>area(r)>0).sort((a,b)=>area(b)-area(a)).slice(0,1);const b=bb(f),sx=w/(b[2]-b[0]),sy=h/(b[3]-b[1]);return f.map(r=>r.map(p=>[(p[0]-(b[0]+b[2])/2)*sx,(p[1]-(b[1]+b[3])/2)*sy]))}
// hauteur du contour sur l'axe vertical, pour y poser un anneau
const sommet=f=>{let y=-1e9;for(const r of f)r.forEach((p,i)=>{const q=r[(i+1)%r.length];if((p[0]<=0)!==(q[0]<=0)){const t=-p[0]/((q[0]-p[0])||1);y=Math.max(y,p[1]+t*(q[1]-p[1]))}});return y};
const filet=(f,m,e)=>diff(offset(f,-m),offset(f,-m-e));
const move=(rs,x,y,k=1)=>rs.map(r=>r.map(p=>[p[0]*k+x,p[1]*k+y])),rot=(rs,a)=>{const c=Math.cos(a),s=Math.sin(a);return rs.map(r=>r.map(p=>[p[0]*c-p[1]*s,p[0]*s+p[1]*c]))};
const bb=rs=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const r of rs)for(const[x,y]of r){a=Math.min(a,x);b=Math.min(b,y);c=Math.max(c,x);d=Math.max(d,y)}return[a,b,c,d]};
const cadre=(rs,m,w)=>diff(offset(rs,-m),offset(rs,-m-w)).concat();
function flocon(x,y,r,w){const o=[];for(let i=0;i<6;i++){const a=i*Math.PI/3+Math.PI/6,c=Math.cos(a),s=Math.sin(a),P=(u,v)=>[x+u*c-v*s,y+u*s+v*c];o.push(...trait([P(0,0),P(r,0)],w));for(const t of[.45,.72])for(const z of[1,-1])o.push(...trait([P(r*t,0),P(r*(t+.2),z*r*.22)],w))}return union(o)}
// ---- texte en contours, accents compris
const cache={};
function glyphs(t,f){t=[...String(t)].filter(c=>c===' '||F[f].charToGlyphIndex(c)>0).join('').trim();if(!t)return[];const id=f+'|'+t;if(cache[id])return cache[id];
 const rs=[];let c=[],x=0,y=0;const q=(n,g)=>{for(let i=1;i<=n;i++)c.push(g(i/n))};
 for(const o of F[f].getPath(t,0,0,100).commands){
  if(o.type==='M'){if(c.length>2)rs.push(c);c=[[o.x,o.y]]}else if(o.type==='L')c.push([o.x,o.y]);
  else if(o.type==='Q'){const a=x,b=y;q(7,s=>[(1-s)**2*a+2*s*(1-s)*o.x1+s*s*o.x,(1-s)**2*b+2*s*(1-s)*o.y1+s*s*o.y])}
  else if(o.type==='C'){const a=x,b=y;q(9,s=>[(1-s)**3*a+3*s*(1-s)**2*o.x1+3*s*s*(1-s)*o.x2+s**3*o.x,(1-s)**3*b+3*s*(1-s)**2*o.y1+3*s*s*(1-s)*o.y2+s**3*o.y])}
  else{if(c.length>2)rs.push(c);c=[]}
  if(o.type!=='Z'){x=o.x;y=o.y}}
 if(c.length>2)rs.push(c);return cache[id]=union(rs.map(r=>r.map(p=>[p[0],-p[1]])))}
function text(t,f,cx,cy,mw,mh,al=0){const g=glyphs(t,f);if(!g.length)return[];const b=bb(g),k=Math.min(mw/(b[2]-b[0]),mh/(b[3]-b[1])),w=(b[2]-b[0])*k;return move(g,cx-k*b[0]-(al===-1?0:al===1?w:w/2),cy-k*(b[1]+b[3])/2,k)}
const haut=rs=>rs.length?(b=>b[3]-b[1])(bb(rs)):0;
function dessin(n,x,y,h,mw=1e9){if(n==='aucun'||!n)return[];if(n==='coeur'){h=Math.min(h,mw);return[heart(x,y,h,h*.92)]}if(n==='etoile'){h=Math.min(h,mw);return[star(x,y-h*.05,h*.53)]}if(n==='flocon'){h=Math.min(h,mw);return flocon(x,y,h/2,Math.max(.7,h*.05))}
 const a=ART[n];if(!a)return[];const k=Math.min(h/100,mw/a.w);return move(a.e,x,y,k)}
// Dessins rangés par thème. Le premier mot est le repère utilisé dans les adresses (#th=paques)
const THEMES=[['noel',"Weihnachten und Nikolaus",['noelp','merep','clinp','lutinp','lutinep','noel','mere','clin','lutin','lutine','nicolas','neige','epice','renne','ours','pingouin','chat','chien','sapin','flocon']],['paques',"Ostern",['lapin','poussin','oeuf','panier','cloche','mouton']],['halloween','Halloween',['citrouille','fantome','chauve','sorciere','araignee']],['amour',"Liebe und Hochzeit",['coeur','coeurs','alliances','colombe','rose','ourson']],['bebe',"Geburt",['biberon','landau','dodo','canard']],['fete',"Geburtstage und Feste",['gateau','ballons','cadeau','coupes','trophee']],['famille',"Familie und Schule",['bouquet','moustache','diplome','livre']],['animaux',"Tiere",['chaton','chiot','hibou','renard','poisson','patte','papillon']],['nature',"Natur",['fleur','soleil','trefle','champignon','montagne','laurier']],['loisirs',"Hobby und Motoren",['moto','casque','cle','voiture','avion','ballon','note','tasse','etoile']]];
const nomD=k=>({coeur:"Herz",etoile:"Stern",flocon:"Schneeflocke"})[k]||(window.DES||{})[ART[k].l]||ART[k].l;
// Silhouette d'un dessin, d'un seul morceau, pied à y=0 : sert aux personnages découpés
const cSil={};function silhouette(k,h,lmax=1e9){const a=ART[k],q=Math.min(h/100,a?lmax/a.w:lmax/100),e0=a?a.e:dessin(k,0,0,100),z0=a?a.z:[[k==='coeur'?'#c0282a':'#e0b040',e0]];
 if(!cSil[k]){let f;const s=union(eo(e0),...z0.map(z=>eo(z[1])));for(const d of[1.5,3,5,8,12,18]){f=offset(offset(s,d+2),-d).filter(r=>area(r)>0);if(f.length===1)break}cSil[k]=f.sort((a,b)=>area(b)-area(a)).slice(0,1)}
 const f=move(cSil[k],0,0,q),b=bb(f),m=r=>move(r,0,-b[1],q);return{cut:move(f,0,-b[1]),eng:m(k==='coeur'||k==='etoile'?diff(offset(e0,-3),offset(e0,-6)):eo(e0)),z:z0.map(([c,r])=>[c,m(eo(r))]),l:b[2]-b[0],h:b[3]-b[1]}}
const DESSINS=[['aucun',"Keine"],...THEMES.map(([,l,d])=>[l,d.map(k=>[k,nomD(k)])])],POL=[['ronde',"Rund"],['noel',"Weihnachten"],['plume',"Federschrift"],['elegante',"Elegant"],['main',"Handschrift"],['classique',"Klassisch"],['affiche',"Plakat, Großbuchstaben"],['gothique',"Gotisch"]];
// Dessin, ligne 1 et ligne 2 dans une zone ; rend aussi la hauteur des lettres
function compose(a,b,des,pol,cx,cy,w,h,pile){const ic=des!=='aucun',e=[];a=String(a||'').trim();b=String(b||'').trim();let g=[];if(!a&&b){a=b;b=''}
 if(!a)return{e:ic?dessin(des,cx,cy,h,w):[],h:99};
 if(pile){const hi=ic?h*.5:0;if(ic)e.push(...dessin(des,cx,cy+h/2-hi/2,hi*.96,w*.86));const H=h-hi,y=cy-hi/2;g=text(a,pol,cx,b?y+H*.14:y-H*.02,w,H*(b?.52:.74));e.push(...g);if(b)e.push(...text(b,pol,cx,y-H*.34,w*.8,H*.26))}
 else{const iw=ic?Math.min(w*.34,h*1.3):0,mw=w-iw-(ic?w*.03:0),x=cx+w/2-mw/2;if(ic)e.push(...dessin(des,cx-w/2+iw/2,cy,h,iw));g=text(a,pol,x,b?cy+h*.18:cy,mw,h*(b?.5:.64));e.push(...g);if(b)e.push(...text(b,pol,x,cy-h*.32,mw,h*.26))}return{e,h:haut(g)}}
// ---- mise en plaque
const turn=p=>{const f=r=>r.map(([x,y])=>[-y,x]);return{...p,cut:p.cut.map(f),open:(p.open||[]).map(f),eng:(p.eng||[]).map(f),line:(p.line||[]).map(f),lay:(p.lay||[]).map(l=>({...l,r:l.r.map(f)})),turned:true}};
function plaques(parts,W,H,gap=3){const out=[],bad=[];let s=null,x=0,y=0,rowH=0;const list=parts.map(p=>{let b=bb(p.cut.length?p.cut:p.box);if(b[2]-b[0]>W+.01||b[3]-b[1]>H+.01){if(!p.img&&b[3]-b[1]<=W&&b[2]-b[0]<=H){p=turn(p);b=bb(p.cut.length?p.cut:p.box)}else{bad.push(p.n);return null}}return{p,b,w:b[2]-b[0],h:b[3]-b[1]}}).filter(Boolean).sort((a,b)=>b.h-a.h);
 // rayonnages : chaque pièce va sur la première rangée où elle tient
 const sh=[];for(const o of list){let r=sh.find(r=>r.x+o.w<=W+.01&&o.h<=r.h+.01);if(!r){let pl=out.find(q=>q.y+o.h<=H+.01);if(!pl){pl={y:0,it:[]};out.push(pl)}r={pl,x:0,y:pl.y,h:o.h};pl.y+=o.h+gap;sh.push(r)}r.pl.it.push({p:o.p,x:r.x-o.b[0],y:r.y-o.b[1]});r.x+=o.w+gap}
 return{out:out.map(q=>q.it),bad}}
// ---- fichier LightBurn
const f3=v=>String(+v.toFixed(3)),esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const shp=(r,i,closed=true)=>`<Shape Type="Path" CutIndex="${i}"><XForm>1 0 0 1 0 0</XForm><VertList>${r.map(p=>`V${f3(p[0])} ${f3(p[1])}`).join('')}</VertList><PrimList>${r.map((_,j)=>j<r.length-1?`L${j} ${j+1}`:closed?`L${j} 0`:'').join('')}</PrimList></Shape>`;
const ga2=m=>galvo()?`<frequency Value="${Math.round((m.fq||30)*1000)}"/>`:'',iv2=m=>`<interval Value="${m.iv||.1}"/>`+ga2(m),kh=m=>galvo()?` - ${m.fq||30} kHz`:'';
const cset=(t,i,n,sp,pw,np=1,pr=i,x='')=>`<CutSetting type="${t}"><index Value="${i}"/><name Value="${esc(n)}"/><minPower Value="${pw}"/><maxPower Value="${pw}"/><speed Value="${f3(sp/60)}"/>${np>1?`<numPasses Value="${np}"/>`:''}${x}<priority Value="${pr}"/></CutSetting>`;
// Calques du fichier. Sans découpe possible, le contour reste dans le fichier comme repère, sortie coupée.
function couches(any){const m=mat(),tg=kh(m)+(m.okG?'':" - TESTEN"),tc=kh(m)+(m.okC?'':" - TESTEN");return[any('eng')&&cset('Scan',0,"Gravur"+tg,m.gs,m.gp,1,1,iv2(m)),any('line')&&cset('Cut',1,"Linien"+tg,m.ls,m.lp,1,2,ga2(m)),any('img')&&`<CutSetting_Img type="Image"><index Value="3"/><name Value="${"Foto"}${tg}"/><minPower Value="0"/><maxPower Value="${m.ip}"/><speed Value="${f3(m.is/60)}"/><interval Value="${m.iv||.1}"/>${ga2(m)}<dpi Value="${Math.round(25.4/(m.iv||.1))}"/><ditherMode Value="jarvis"/><priority Value="0"/></CutSetting_Img>`,coupe()?cset('Cut',2,"Schnitt "+nm(m)+tc,m.cs,m.cp,m.cn,3,'<autoBlower Value="1"/>'):cset('Cut',2,"Umriss - nur Hilfslinie, nicht starten",60000,1,1,3,'<doOutput Value="0"/>')].filter(Boolean)}
// Fichier SVG à l'échelle, pour les machines sans LightBurn : noir = gravure, bleu = traits, rouge = découpe ou contour
function svgf(items){const[W,H]=R.pl,g=(d,a)=>d.length?`<path ${a} d="${pth(d)}"/>`:'';return`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}mm" height="${H}mm" viewBox="0 ${-H} ${W} ${H}">${items.map(({p,x,y})=>`<g transform="translate(${f3(x+5)} ${f3(-y-5)})">${p.img?`<image preserveAspectRatio="none" xlink:href="${p.img.url}" x="${f3(p.img.x-p.img.w/2)}" y="${f3(-p.img.y-p.img.h/2)}" width="${f3(p.img.w)}" height="${f3(p.img.h)}"/>`:''}${g(p.eng&&p.eng.length?eo(p.eng):[],'fill="#000" fill-rule="evenodd"')}${(p.lay||[]).map(l=>g(l.r,'fill="#000" fill-rule="evenodd"')).join('')}${p.line&&p.line.length?`<path fill="none" stroke="#00f" stroke-width=".1" d="${pth(p.line,false)}"/>`:''}${p.open&&p.open.length?`<path fill="none" stroke="#f00" stroke-width=".1" d="${pth(p.open,false)}"/>`:''}${g(p.cut,'fill="none" stroke="#f00" stroke-width=".1"')}</g>`).join('')}</svg>`}
function lbrn(items,note='',sets=null){const m=mat(),tg=m.okG?'':" - TESTEN",tc=m.okC?'':" - TESTEN",any=k=>items.some(o=>o.p[k]&&(k==='img'||o.p[k].length));
 const cs=sets||couches(any);
 return `<?xml version="1.0" encoding="UTF-8"?>
<LightBurnProject AppVersion="2.3.00" DeviceName="${esc(laser().id==='f2-22'?'Creality Falcon2':laser().nom)}" FormatVersion="1" MaterialHeight="0" MirrorX="False" MirrorY="False">
<UIPrefs><Optimize_ByLayer Value="0"/><Optimize_ByGroup Value="-1"/><Optimize_ByPriority Value="1"/><Optimize_InnerToOuter Value="1"/><Optimize_ReduceTravel Value="1"/><Optimize_AllowReverse Value="1"/></UIPrefs>
${cs.join('\n')}
${items.map(({p,x,y})=>`<Shape Type="Group"><XForm>1 0 0 1 ${f3(x+5)} ${f3(y+5)}</XForm><Children>
${p.img?`<Shape Type="Bitmap" CutIndex="3" W="${f3(p.img.w)}" H="${f3(p.img.h)}" File="photo.png" Data="${p.img.url.split(',')[1]}"><XForm>1 0 0 1 ${f3(p.img.x)} ${f3(p.img.y)}</XForm></Shape>`:''}
${(p.eng&&p.eng.length?eo(p.eng):[]).map(r=>shp(r,0)).join('\n')}${(p.line||[]).map(r=>shp(r,1,false)).join('\n')}${(p.lay||[]).map(l=>l.r.map(r=>shp(r,l.i)).join('\n')).join('\n')}
${(p.open||[]).map(r=>shp(r,2,false)).join('\n')}${p.cut.map(r=>shp(r,2)).join('\n')}
</Children></Shape>`).join('\n')}
<Notes ShowOnLoad="0" Notes="${esc(note)}"/>
</LightBurnProject>`}
async function save(files){for(let[n,t]of files){for(const[a,b]of window.FICH||[])if(n.startsWith(a)){n=b+n.slice(a.length);break}const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'application/octet-stream'}));a.download=n;document.body.append(a);a.click();a.remove();await new Promise(r=>setTimeout(r,300))}}
// ---- dessin à l'écran
const pth=(rs,z=true)=>rs.map(r=>'M'+r.map(p=>p[0].toFixed(2)+' '+(-p[1]).toFixed(2)).join('L')+(z?'Z':'')).join('');
const draw=(p,c=teinte()[0])=>{const E=teinte()[1];const id='c'+Math.random().toString(36).slice(2,9);return`<path fill="${c}" fill-rule="evenodd" stroke="#7a4a22" stroke-width=".35" d="${pth(p.cut)}"/>`+(p.img?`<clipPath id="${id}"><path clip-rule="evenodd" d="${pth(p.cut)}"/></clipPath><image clip-path="url(#${id})" style="mix-blend-mode:multiply" preserveAspectRatio="none" href="${p.img.url}" x="${p.img.x-p.img.w/2}" y="${-p.img.y-p.img.h/2}" width="${p.img.w}" height="${p.img.h}"/>`:'')+(p.eng&&p.eng.length?`<path fill="${E}" fill-rule="evenodd" d="${pth(p.eng)}"/>`:'')+(p.lay||[]).map(l=>`<path fill="${l.c||E}" fill-rule="evenodd" ${l.a||''} d="${pth(l.r)}"/>`).join('')+(p.line&&p.line.length?`<path fill="none" stroke="${E}" stroke-width=".4" d="${pth(p.line,false)}"/>`:'')+(p.open&&p.open.length?`<path fill="none" stroke="#7a2a12" stroke-width=".45" d="${pth(p.open,false)}"/>`:'')};
const svg=(b,inner,pad=6,l="Vorschau")=>`<svg viewBox="${b[0]-pad} ${-b[3]-pad} ${b[2]-b[0]+2*pad} ${b[3]-b[1]+2*pad}" role="img" aria-label="${l}">${inner}</svg>`;
// ---- page d'un outil
const $=i=>document.getElementById(i);
// Langues et pied de page (window.SITE est écrit par la fabrication du site)
function langues(){const T=window.SITE;if(!T)return null;const s=document.createElement('select');s.className='lg';s.setAttribute('aria-label',T.choix);s.innerHTML=T.l.map(([c,n])=>`<option value="${c}" lang="${c}">${n}</option>`).join('');s.value=document.documentElement.lang;s.onchange=()=>{try{localStorage.setItem('langue',s.value)}catch{}location.href=T.l.find(l=>l[0]===s.value)[2]};return s}
function pied(){const T=window.SITE;if(!T||document.querySelector('footer'))return;const f=document.createElement('footer');f.innerHTML=T.pied;document.body.append(f)}
addEventListener('DOMContentLoaded',()=>{document.querySelectorAll('[data-lg]').forEach(e=>{const s=langues();if(s)e.append(s)});pied()});
function nav(){const n=document.createElement('nav');n.innerHTML=`<div class="in"><a class="mq" href="index.html"><img src="../commun/logo-clair.svg" alt="Laser Facile" width="157" height="50"></a><span id="mat"></span></div>`;const lg=langues();if(lg)n.firstChild.append(lg);document.body.prepend(n);nomBois()}
const nomBois=()=>{document.documentElement.style.setProperty('--pl',(def(mat().ty)||{}).co?'#dfe6ec':'#ecd3a8');$('mat').innerHTML=`<a href="index.html#laser" title="Laser wechseln">${esc(laser().nom)}</a>, ${esc(nm(mat()))}, Platte ${R.pl.join(' × ')}`}
const adresse=()=>{const h=Object.fromEntries(new URLSearchParams(location.hash.slice(1)));if(h.des||h.th)try{history.replaceState(null,'',location.pathname+location.search)}catch{}return h};
// Vignette en couleurs d'un dessin
const vignette=k=>{const a=ART[k];if(!a){const e=dessin(k,0,0,80);return`<svg viewBox="-53 -53 106 106" aria-hidden="true"><path fill="${k==='flocon'?'#4f86b5':k==='coeur'?'#c0282a':'#e0b040'}" fill-rule="evenodd" d="${pth(e)}"/></svg>`}const w=Math.max(a.w,100);return`<svg viewBox="${-w/2-3} -53 ${w+6} 106" aria-hidden="true">${a.z.map(z=>`<path fill="${z[0]}" fill-rule="evenodd" d="${pth(z[1])}"/>`).join('')}<path fill="#33201a" fill-rule="evenodd" d="${pth(a.e)}"/></svg>`};
// Boutons des thèmes ; le choix se fait dans la fenêtre des dessins et sur la page des boules
const puces=(b,act,cb)=>{b.innerHTML=THEMES.map(([k,l])=>`<button type="button" data-t="${k}" aria-pressed="${k===act}">${l}</button>`).join('');b.onclick=e=>{const t=e.target.closest('button');if(!t)return;for(const x of b.children)x.setAttribute('aria-pressed',x===t);cb(t.dataset.t)}};
const themeDe=k=>(THEMES.find(t=>t[2].includes(k))||THEMES[0])[0];
function galerie(act,cb){let d=$('gal-d');if(!d){d=document.createElement('dialog');d.id='gal-d';d.setAttribute('aria-label',"Motiv wählen");d.innerHTML="<div class=\"gt\"><h2>Motiv wählen<\/h2><button type=\"button\" class=\"gx\">Schließen<\/button><\/div><div class=\"puces\"><\/div><div class=\"gd\"><\/div>";document.body.append(d);d.querySelector('.gx').onclick=()=>d.close();d.addEventListener('click',e=>{if(e.target===d)d.close()})}
 const g=d.querySelector('.gd'),voir=t=>{g.innerHTML=THEMES.find(x=>x[0]===t)[2].map(k=>`<button type="button" data-k="${k}" aria-pressed="${k===act}">${vignette(k)}${nomD(k)}</button>`).join('')};g.onclick=e=>{const b=e.target.closest('button');if(b){d.close();cb(b.dataset.k)}};const t=themeDe(act);puces(d.querySelector('.puces'),t,voir);voir(t);d.showModal()}
// ---- traces GPX : lues ici, gardées dans l'onglet pour passer d'un outil de balade à l'autre
const gpx=(()=>{
const exemple=()=>{const p=[];for(let i=0;i<=260;i++){const a=i/260*2*Math.PI,r=1+.28*Math.sin(3*a+.6)+.16*Math.sin(7*a)+.05*Math.sin(19*a);p.push([50.2+.16*r*Math.sin(a),5.6+.3*r*Math.cos(a),330+130*Math.sin(2*a+1)+70*Math.sin(5*a)+18*Math.sin(13*a)])}return{nom:"Beispielrunde",pts:p,etapes:[["Start",p[0]],['Café',p[70]],["Aussicht",p[135]],["Essen",p[200]]],ex:true}};
function lire(t){const d=new DOMParser().parseFromString(t,'application/xml');if(d.querySelector('parsererror'))throw 0;const q=(s,r=d)=>[...r.getElementsByTagNameNS('*',s)],pt=e=>{const el=q('ele',e)[0];return[+e.getAttribute('lat'),+e.getAttribute('lon'),el?parseFloat(el.textContent):NaN]},nm=e=>(q('name',e)[0]?.textContent||'').trim();let P=q('trkpt').map(pt);if(P.length<2)P=q('rtept').map(pt);P=P.filter(p=>isFinite(p[0])&&isFinite(p[1]));if(P.length<2)throw 0;let E=q('wpt').map(e=>[nm(e),pt(e)]);if(!E.length)E=q('rtept').map(e=>[nm(e),pt(e)]);E=E.filter(e=>e[0]&&isFinite(e[1][0]));return{nom:nm(q('trk')[0]||q('rte')[0]||d.documentElement)||"Meine Tour",pts:P,etapes:E}}
const dist=(a,b)=>{const r=Math.PI/180,x=(b[1]-a[1])*r*Math.cos((a[0]+b[0])/2*r),y=(b[0]-a[0])*r;return Math.hypot(x,y)*6371};
function simp(P,e){if(P.length<3)return P;const k=new Uint8Array(P.length);k[0]=k[P.length-1]=1;const S=[[0,P.length-1]];while(S.length){const[a,b]=S.pop();let m=0,j=0;const[ax,ay]=P[a],dx=P[b][0]-ax,dy=P[b][1]-ay,l=Math.hypot(dx,dy)||1e-9;for(let i=a+1;i<b;i++){const d=l<1e-6?Math.hypot(P[i][0]-ax,P[i][1]-ay):Math.abs((P[i][0]-ax)*dy-(P[i][1]-ay)*dx)/l;if(d>m){m=d;j=i}}if(m>e){k[j]=1;S.push([a,j],[j,b])}}return P.filter((_,i)=>k[i])}
let G=[];try{G=JSON.parse(sessionStorage.getItem('atelier-gpx')||'[]').map(g=>({...g,pts:g.pts.map(p=>[p[0],p[1],p[2]==null?NaN:p[2]])}))}catch{}
const allege=g=>{const k=Math.max(1,Math.ceil(g.pts.length/4000));return{...g,pts:g.pts.filter((_,i)=>i%k===0||i===g.pts.length-1)}};
const champ=(cb,multi)=>({id:'fic',l:multi?"GPX-Dateien, eine oder mehrere":"GPX-Datei",t:'file',accept:'.gpx',full:true,multiple:!!multi,note:"Sie bleibt auf Ihrem Computer und gilt auch für die anderen Tour-Werkzeuge, solange dieser Tab offen ist.",lire(f,fin,tous){if(!f)return;Promise.all([...tous].map(x=>x.text().then(lire))).then(L=>{G=L.map(allege);try{sessionStorage.setItem('atelier-gpx',JSON.stringify(G))}catch{}cb&&cb(G[0],G);fin()}).catch(()=>{$('warn').textContent="Diese Datei enthält keine lesbare GPX-Strecke."})}});
// distances cumulées, altitudes lissées, dénivelé positif, point le plus haut
function infos(g){const P=g.pts,cum=[0];for(let i=1;i<P.length;i++)cum.push(cum[i-1]+dist(P[i-1],P[i]));const ok=P.every(p=>isFinite(p[2]));let dp=0,alt=null,haut=0;if(ok){let ref=P[0][2];for(const p of P){if(p[2]-ref>8){dp+=p[2]-ref;ref=p[2]}else if(ref-p[2]>8)ref=p[2]}alt=P.map((_,i)=>{let s=0,n=0;for(let j=Math.max(0,i-2);j<=Math.min(P.length-1,i+2);j++){s+=P[j][2];n++}return s/n});P.forEach((p,i)=>{if(p[2]>P[haut][2])haut=i})}return{km:cum[cum.length-1],cum,alt,dp,haut,max:ok?Math.round(P[haut][2]):null}}
// place la trace dans un rectangle, sans la déformer
function place(P,x0,y0,x1,y1){const la=P.reduce((s,p)=>s+p[0],0)/P.length,kx=Math.cos(la*Math.PI/180),Q=P.map(p=>[p[1]*kx,p[0]]),b=bb([Q]),k=Math.min((x1-x0)/((b[2]-b[0])||1e-6),(y1-y0)/((b[3]-b[1])||1e-6));return Q.map(q=>[(x0+x1)/2+(q[0]-(b[0]+b[2])/2)*k,(y0+y1)/2+(q[1]-(b[1]+b[3])/2)*k])}
const chiffres=I=>[Math.round(I.km)+' km',I.alt&&I.dp>20?'+'+Math.round(I.dp/10)*10+' m':''].filter(Boolean).join('  -  ');
return{exemple,lire,dist,simp,champ,infos,place,chiffres,lus:()=>G}})();
function outil(o){document.title=o.titre+' - Laser Facile';const D=Object.fromEntries(o.champs.filter(c=>c.id).map(c=>[c.id,c.v]));D.ex=1;let S={...D,...(get('atelier-'+o.id)||{})};
 // une adresse peut déjà choisir le dessin et le texte : #des=lapin&txt=...
 const ad=adresse();A.themeURL=ad.th;for(const k of['des','txt'])if(ad[k]!=null&&k in D&&(k!=='des'||ad[k]==='aucun'||THEMES.some(t=>t[2].includes(ad[k]))))S[k]=ad[k].slice(0,60);
 const main=document.createElement('div');main.innerHTML=`<div class="in hero"><div><h1>${o.titre}</h1><p>${o.intro}</p><div id="v3" hidden><div class="v3b"><label id="v3o">Öffnen<input type="range" min="0" max="1" step=".01" value=".3"></label><label id="v3e">Teile auseinanderziehen<input type="range" min="0" max="1" step=".01" value="0"></label><button id="v3m" type="button" aria-label="Verkleinern">−</button><button id="v3p" type="button" aria-label="Vergrößern">+</button><button id="v3c" type="button">Zurücksetzen</button></div><p class="v3n">Mit der Maus oder dem Finger drehen. Auf das Teil klicken, dann mit dem Mausrad zoomen.</p></div><div id="vue"></div><button id="v3x" type="button" hidden></button></div><div class="panel"><div class="f" id="form"></div><p id="warn" role="status"></p><p id="info" class="note" role="status"></p><button id="adap" type="button" hidden>An meine Platte anpassen</button><button class="go" id="go" type="button">LightBurn-Datei erstellen</button> <button id="svgb" type="button">SVG-Datei</button> <span id="msg" role="status"></span></div></div><div class="white"><div class="in cols"><section><h2 id="cpt">Platte</h2><div id="plaques"></div></section><section><h2>Gut zu wissen</h2><ol>${typeof o.aide==='function'?'':(o.aide||[]).map(a=>`<li>${a}</li>`).join('')}<li>In LightBurn: Datei &gt; Öffnen, dann Rahmen.</li><li>Solange eine Ebene „TESTEN“ heißt, probieren Sie sie auf einem Reststück.</li><li>Schutzbrille für ${TY[laser().t].lu} tragen, lüften und beim Laser bleiben.</li></ol></section></div></div>`;
 document.body.append(main);nav();
 const form=$('form'),fields=[...o.champs,...(o.seul?[]:[{id:'ex',l:"Anzahl Exemplare",t:'num',min:1,max:50,step:1,v:1}])];
 for(const c of fields){if(c.h){form.insertAdjacentHTML('beforeend',`<h3>${c.h}</h3>`);continue}
  const l=document.createElement('label');if(c.t==='area'||c.full)l.className='full';let e;
  if(c.t==='sel'){e=document.createElement('select');e.innerHTML=(typeof c.o==='function'?c.o():c.o).map(([v,t])=>Array.isArray(t)?`<optgroup label="${v}">${t.map(([v,t])=>`<option value="${v}">${t}</option>`).join('')}</optgroup>`:`<option value="${v}">${t}</option>`).join('')}
  else if(c.t==='area'){e=document.createElement('textarea')}
  else{e=document.createElement('input');e.type=c.t==='num'?'number':c.t==='check'?'checkbox':c.t==='file'?'file':c.t==='range'?'range':'text';for(const k of['min','max','step','accept'])if(c[k]!=null)e[k]=c[k];if(c.multiple)e.multiple=true;if(c.t==='num'&&c.step==null)e.step='any'}
  e.id=c.id;if(c.t==='check'){l.className='ck';const tx=document.createElement('span');tx.textContent=c.l;l.append(e,tx);e.checked=!!S[c.id]}else{l.append(c.l,e);if(c.t!=='file'){e.value=S[c.id];if(c.t==='sel'&&e.selectedIndex<0){S[c.id]=D[c.id];e.value=D[c.id]}}}
  if(c.o===DESSINS){const b=document.createElement('button');b.type='button';b.className='vd';b.textContent="Nach Bildern wählen";b.onclick=ev=>{ev.preventDefault();galerie(e.value,k=>{e.value=k;S[c.id]=k;rendu()})};l.append(b)}
  if(c.note)l.insertAdjacentHTML('beforeend',`<p class="note">${c.note}</p>`);
  e.addEventListener(c.t==='file'?'change':'input',()=>{if(c.t==='file'){c.lire(e.files[0],rendu,e.files);return}S[c.id]=c.t==='check'?e.checked:e.value;rendu()});c.el=l;form.append(l)}
 form.insertAdjacentHTML('beforeend',"<h3>Das Material<\/h3>");bois(form,ch=>{nomBois();rendu();if(ch&&o.surMat)o.surMat()});
 let last=null;
 // aperçu en 3D, si le navigateur le permet ; sinon le dessin habituel
 let v3=null,en3=get('atelier-3d')!==false,att=0;try{v3=window.VUE3D&&VUE3D($('v3'))}catch(e){console.warn(e)}
 if(v3){v3.cv.setAttribute('role','img');v3.cv.setAttribute('aria-label',"3D-Vorschau");v3.ouvre(.3);$('v3o').lastChild.oninput=e=>v3.ouvre(+e.target.value);$('v3e').lastChild.oninput=e=>v3.ecarte(+e.target.value);$('v3p').onclick=()=>v3.zoom(1.25);$('v3m').onclick=()=>v3.zoom(.8);$('v3c').onclick=()=>v3.centre();$('v3x').onclick=()=>{en3=!en3;set('atelier-3d',en3);montre()}}
 function montre(){const{r}=last,t=mat().t,p=r.parts[0],L=r.trois||(p&&p.cut.length?[{...p,fn:VUE3D.plan([0,0,0],[1,0,0],[0,0,1])}]:[]),ok=!!v3&&L.length>0,d=ok&&en3;$('v3').hidden=!d;$('vue').hidden=d;$('v3x').hidden=!ok;$('v3x').textContent=en3?"Zeichnung anzeigen":"In 3D anzeigen";if(!d)return;$('v3o').hidden=!r.ouvrable;$('v3e').hidden=L.length<2;v3.maj(L.map(o=>({t,...o})),teinte(),o.id!=='boites')}
 function vals(){const v={};for(const c of fields)if(c.id)v[c.id]=c.t==='num'||c.t==='range'?num(S[c.id],c.min??-1e9,c.max??1e9,c.v):S[c.id];return v}
 // ---- taille à ne pas dépasser : chaque mesure est essayée sur la plaque choisie, une fois la saisie finie
 const dims=fields.filter(c=>c.t==='num'&&(['x','y','z','l','h','av'].includes(c.id)||(o.dims||[]).includes(c.id))&&c.id!=='ex');
 const tient=v=>{let r;try{r=o.faire(o.leger?{...v,...o.leger}:v,mat())}catch{return false}if(!r.parts.length)return false;const[W,H]=util();return r.parts.every(p=>{const b=bb(p.cut.length?p.cut:p.box),w=b[2]-b[0],h=b[3]-b[1];return w<=W+.01&&h<=H+.01||!p.img&&h<=W+.01&&w<=H+.01})};
 let tour=0,minut=0;const dort=()=>new Promise(r=>setTimeout(r,0));
 function limites(){clearTimeout(minut);const n=++tour;minut=setTimeout(async()=>{for(const c of dims){let e=c.el.querySelector('.lim');if(c.el.hidden||o.seul){if(e)e.remove();continue}const v=vals(),essai=x=>tient({...v,[c.id]:x});let a=c.min,b=c.max,m=null;await dort();if(n!==tour)return;
   if(!essai(b)){await dort();if(n!==tour)return;if(essai(a)||v[c.id]>a&&essai(v[c.id])&&(a=v[c.id])){while(b-a>1){const q=Math.round((a+b)/2);if(q===a||q===b)break;await dort();if(n!==tour)return;essai(q)?a=q:b=q}m=Math.floor(a)}}
   if(m==null){if(e)e.remove();continue}if(!e){e=document.createElement('p');c.el.append(e)}e.className='note lim'+(v[c.id]>m?' trop':'');e.textContent=`Maximum mit Ihrer Platte: ${m} mm`}},350)}
 // réduit toutes les mesures ensemble jusqu'à ce que tout tienne
 $('adap').onclick=()=>{const v=vals(),L=dims.filter(c=>!c.el.hidden),av=k=>Object.fromEntries(L.map(c=>[c.id,Math.max(c.min,Math.floor(v[c.id]*k))]));let a=0,b=1;if(!tient({...v,...av(0)}))return;for(let i=0;i<9;i++){const k=(a+b)/2;tient({...v,...av(k)})?a=k:b=k}const q=av(a);for(const c of L){S[c.id]=q[c.id];$(c.id).value=q[c.id]}rendu()};
 function rendu(){const keep={};for(const k in S)if(S[k]!==D[k])keep[k]=S[k];set('atelier-'+o.id,keep);const v=vals();for(const c of fields)if(c.si)c.el.hidden=!c.si(v);if(typeof o.aide==='function'){const l=main.querySelector('ol');l.querySelectorAll('.va').forEach(e=>e.remove());l.insertAdjacentHTML('afterbegin',o.aide(v).map(a=>`<li class="va">${a}</li>`).join(''))}
  let r;try{r=o.faire(v,mat())}catch(e){console.error(e);$('warn').textContent="Mit diesen Werten lässt sich kein Teil herstellen.";$('go').disabled=true;return}
  if(v.ex>1&&!o.seul)r.parts=Array.from({length:Math.round(v.ex)},()=>r.parts).flat();if(r.parts.length>600){r.parts=r.parts.slice(0,600);(r.alertes=r.alertes||[]).push("Auf 600 Teile begrenzt.")}const[W,H]=util(),P=plaques(r.parts,W,H);last={r,P,v};
  $('vue').innerHTML=r.vue||(r.parts[0]?svg(bb(r.parts[0].cut),draw(r.parts[0])):'');cancelAnimationFrame(att);att=requestAnimationFrame(montre);
  $('plaques').innerHTML=P.out.map(s=>svg([-3,-3,W+3,H+3],s.map(q=>`<g transform="translate(${q.x} ${-q.y})">${draw(q.p)}</g>`).join(''),0,"Anordnung auf der Platte")).join('');
  const n=r.parts.length;const k=P.out.length;$('cpt').textContent=`${n} ${n>1?"Teile":"Teil"} auf ${k} ${k>1?"Platten":"Platte"}`;
  const w=[...(r.alertes||[])];if(coupe()&&mat().t>force().max)w.push(`Dickes Material: Der Laser ${laser().nom} kommt eventuell nicht durch. Testen Sie den Schnitt auf einem Reststück.`);if(P.bad.length)w.push("Zu groß für diese Platte: "+[...new Set(P.bad)].join(', ')+'.');$('warn').textContent=w.join(' ');if(!coupe()&&!o.seul)w.push(o.coupe?`${tn(mat().ty)} lässt sich mit diesem Laser nicht schneiden, das ist hier aber nötig. Wählen Sie ein anderes Material oder einen anderen Laser.`:"Es wird nur graviert: Der Umriss dient als Hilfslinie auf einem fertig zugeschnittenen Teil.");if(laser().non&&!o.seul)w.push("Dieser Laser arbeitet nicht mit LightBurn: Nehmen Sie die SVG-Datei.");$('warn').textContent=w.join(' ');$('info').textContent=r.info||'';$('adap').hidden=!P.bad.length||!!o.seul||!dims.length;limites();$('go').disabled=$('svgb').disabled=!P.out.length||!!P.bad.length||(!coupe()&&!!o.coupe);$('msg').textContent=''}
 $('go').onclick=async()=>{const{r,P}=last;await save(P.out.map((s,i)=>[`${r.nom||o.id}${P.out.length>1?'-plaque-'+(i+1):''}.lbrn2`,lbrn(s,r.note||o.titre,r.sets)]));$('msg').textContent="Datei liegt in Ihren Downloads."};
 $('svgb').onclick=async()=>{const{r,P}=last;await save(P.out.map((s,i)=>[`${r.nom||o.id}${P.out.length>1?'-plaque-'+(i+1):''}.svg`,svgf(s)]));$('msg').textContent="Datei liegt in Ihren Downloads."};
 rendu();return{rendu,vals,S}}
const liste=t=>String(t).split(/\n/).map(s=>s.trim()).filter(Boolean).slice(0,150);
const fichier=s=>String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9]+/g,'-').replace(/^-|-$/g,'').toLowerCase()||'projet';
// ---- photo partagée (photo, puzzle)
function photo(){const st={img:null};let der=null;return{st,cv:()=>der,champs:si=>[{id:'fic',l:"Foto",t:'file',accept:'image/*',full:true,si,note:"Es bleibt auf Ihrem Computer. Bei jedem Öffnen neu auswählen.",lire(f,cb){if(!f)return;const i=new Image();i.onload=()=>{st.img=i;cb()};i.onerror=()=>{document.getElementById('warn').textContent="Dieses Bild kann nicht gelesen werden. Versuchen Sie JPG oder PNG."};i.src=URL.createObjectURL(f)}},{id:'zoom',l:'Zoom',t:'range',min:1,max:4,step:.05,v:1,si},{id:'px',l:"Seitlich verschieben",t:'range',min:-1,max:1,step:.02,v:0,si},{id:'py',l:"Senkrecht verschieben",t:'range',min:-1,max:1,step:.02,v:0,si},{id:'lum',l:"Helligkeit",t:'range',min:-100,max:100,step:2,v:10,si},{id:'con',l:"Kontrast",t:'range',min:-60,max:100,step:2,v:25,si}],
 rend(v,w,h){const s=Math.min(10,1500/Math.max(w,h)),c=document.createElement('canvas');c.width=Math.round(w*s);c.height=Math.round(h*s);const g=c.getContext('2d',{willReadFrequently:true});g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);
  if(st.img){const i=st.img,k=Math.max(c.width/i.width,c.height/i.height)*v.zoom,dw=i.width*k,dh=i.height*k;g.drawImage(i,(c.width-dw)/2+v.px*(dw-c.width)/2,(c.height-dh)/2+v.py*(dh-c.height)/2,dw,dh)}
  else{const gr=g.createLinearGradient(0,0,0,c.height);gr.addColorStop(0,'#8fa3b5');gr.addColorStop(1,'#eef2f5');g.fillStyle=gr;g.fillRect(0,0,c.width,c.height);g.save();g.translate(c.width/2,c.height/2);const k=c.height*.8/100;g.scale(k,k);for(const[col,r]of ART.noel.z){g.fillStyle=col;g.fill(new Path2D(pth(r)),'evenodd')}g.fillStyle='#33201a';g.fill(new Path2D(pth(ART.noel.e)),'evenodd');g.restore()}
  const d=g.getImageData(0,0,c.width,c.height),a=d.data,k=(259*(v.con+255))/(255*(259-v.con));for(let i=0;i<a.length;i+=4){let y=.299*a[i]+.587*a[i+1]+.114*a[i+2];y=k*(y-128)+128+v.lum;a[i]=a[i+1]=a[i+2]=Math.max(0,Math.min(255,y));a[i+3]=255}g.putImageData(d,0,0);der=c;return{url:c.toDataURL('image/png'),w,h,x:0,y:0}}}}
return{langues,ART,R,FORMES,ZONE,RATIO,forme,sommet,filet,compose,bois,util,tn,nm,choisir,neuf,laser,def,defs,galvo,coupe,teinte,couches,svgf,iv2,ga2,kh,TY,force,prendre,refaire,LAS,mat,saveR,get,set,num,union,diff,inter,eo,offset,trait,circ,ell,rect,box2,rr,star,heart,flocon,move,rot,bb,area,cadre,text,glyphs,haut,dessin,DESSINS,THEMES,silhouette,nomD,vignette,puces,themeDe,adresse,gpx,POL,plaques,lbrn,cset,save,pth,draw,svg,outil,nav,liste,fichier,esc,photo,$}})();
