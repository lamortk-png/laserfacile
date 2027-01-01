# Fabrique les pages des pièces à imprimer en 3D (src/<nom>.html) : python3 outils/impression.py. Le moteur est dans src/imprime.js
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T='''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>%s</title><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="../commun/atelier.css"></head><body>
<script src="../commun/opentype.min.js"></script><script src="../commun/clipper.js"></script><script src="../commun/dessins.js"></script><script src="../commun/motifs.js"></script><script src="../commun/polices.js"></script><script src="lasers.js"></script><script src="matieres.js"></script><script src="atelier.js"></script><script src="../commun/solide.js"></script><script src="imprime.js"></script>
<script>
const{box2,union,diff,offset,inter,move,rot,bb,area}=A,{entree,mot,rect,rr,circ}=IMPRIME;
IMPRIME(%s);
</script></body></html>
'''
P={
'essai-3d':("Pièce d'essai pour l'impression 3D",r'''{id:'essai-3d',titre:'Pièce d\'essai pour l\'impression 3D',intro:'Elle mesure le jeu de votre imprimante : entre deux pièces en plastique, et avec votre bois. À faire une seule fois.',bois:true,
champs:[{id:'quoi',l:'Que voulez-vous essayer ?',t:'sel',v:'tout',full:true,o:[['tout','Les deux essais'],['plastique','Plastique dans plastique'],['bois','Votre bois dans une fente']]}],
aide:v=>[...(v.quoi!=='bois'?['Essayez le bouchon carré dans les cinq trous. Gardez le plus petit où il entre à la main sans forcer, et écrivez son chiffre dans « Jeu entre deux pièces ».']:[]),...(v.quoi!=='plastique'?['Glissez une chute de votre bois dans les fentes. Gardez celle qui tient bien sans forcer, et écrivez son chiffre dans « Jeu pour le bois ».']:[]),'Les autres pièces du site reprennent ces deux chiffres.'],jeu:true,bois:true,
faire(v,I){const q=[],n=x=>(document.documentElement.lang==='en'?String(x):String(x).replace('.',',')),a=v.quoi!=='bois',b=v.quoi!=='plastique';
 if(a){const y=b?30:0;q.push({p:rr(46,y+13.5,92,27,3),h:6});[.1,.2,.3,.4,.5].forEach((j,i)=>{const c=rect(11+i*17.5,y+17,10+j,10+j);q.push({p:c,z:-1,h:8,moins:1},{p:offset(c,.4),z:-1,h:1.4,moins:1},{p:mot(n(j),11+i*17.5,y+6,11,5),z:5.4,h:1,moins:1})});
  const Y=y+42;q.push({p:rr(46,Y,18,18,3),h:4});q.push({p:rect(46,Y,10,10),h:17});for(let i=0;i<4;i++)q.push({p:rect(46,Y,10-(i+1)*.5,10-(i+1)*.5),h:17.25+i*.25})}
 if(b){const J=[-.2,0,.1,.2,.3,.4,.6];let c=rr(47,12,94,24,3);J.forEach((j,i)=>{const x=11+i*12,f=I.ep+j;c=diff(c,[box2(x-f/2,11,x+f/2,30),[[x-f/2,23],[x+f/2,23],[x+f/2+.8,24.1],[x-f/2-.8,24.1]]])});q.push({p:c,h:6});J.forEach((j,i)=>q.push({p:mot(n(j),11+i*12,5.5,9.5,4.6),z:5.4,h:1,moins:1}))}
 return{ops:q}}}'''),
'equerre-3d':("Équerre de collage",r'''{id:'equerre-3d',titre:'Équerre de collage',intro:'Elle tient deux panneaux de bois à angle droit pendant que la colle sèche. Le coin est creusé : la colle ne touche pas le plastique.',bois:true,
champs:[{id:'l',l:'Longueur des bras (mm)',t:'num',min:30,max:120,step:1,v:46},{id:'p',l:'Profondeur de la rainure (mm)',t:'num',min:8,max:40,step:1,v:15}],
aide:['Il en faut deux pour un coin, huit pour une boîte entière.','Montez à sec d\'abord, puis collez et glissez une équerre en haut et une en bas du coin.','Retirez-les quand la colle est prise, avant qu\'elle soit tout à fait dure.'],vue:[.6,.75,1],
faire(v,I){const g=I.ep+I.jb,e=5,L=v.l,f=3,H=f+v.p,c=e+g/2;let b=rr(L/2,L/2,L,L,4);const k=e+g+12;if(k<L-4)b=diff(b,offset(offset([box2(k,k,L+30,L+30)],-4),4));const r=union([box2(e,e,L+1,e+g)],[box2(e,e,e+g,L+1)]),R=Math.min(g/2+2.55,c-2.2);
 return{ops:[{p:b,h:H},...entree(r,f,H),{p:circ(c,c,2*R),z:f,h:H,moins:1},{p:circ(c,c,Math.max(3,g+1)),z:-1,h:9,moins:1}]}}}'''),
'mat-led':("Mât pour guirlande LED",r'''{id:'mat-led',titre:'Mât pour guirlande LED',intro:'Il se place dans une maison ou une lanterne. On enroule la guirlande à fil fin dans les crans, et la lumière se répartit bien.',
champs:[{id:'h',l:'Hauteur (mm)',t:'num',min:35,max:200,step:1,v:75},{id:'d',l:'Largeur du pied (mm)',t:'num',min:30,max:120,step:1,v:44}],
aide:['Mesurez la hauteur libre dans le modèle avant de choisir celle du mât.','Commencez par le bas, et passez le fil dans l\'encoche du pied pour qu\'il ne tire pas.','Les quatre trous servent à le visser. Un point de colle suffit aussi.','Uniquement des LED : jamais de vraie bougie, ni d\'ampoule qui chauffe.'],regl:()=>['Une bordure autour du pied (« brim »), car la pièce est haute et fine.'],vue:[-.9,.45,1],
faire(v){const H=v.h,a=[0,90,180,270],ai=a.reduce((s,d)=>union(s,rot([box2(-1.6,-1.6,11,1.6)],d*Math.PI/180)),circ(0,0,8)),q=[{p:circ(0,0,v.d),h:3},{p:ai,h:H}],cr=[[8.6,0],[11.2,-2.6],[11.2,4.2],[8.6,1.2]];
 for(let k=0;;k++){const z0=12+k*9;if(z0+12>H)break;a.forEach((d,i)=>{const z=z0+i*2.25;if(z+4.5<H)q.push({p:[cr],h:6,m:[90,0,0],d:[0,3,z],r:d,moins:1})})}
 for(const d of[45,135,225,315])q.push({p:rot(circ(v.d/2-5.5,0,3.6),d*Math.PI/180),z:-1,h:9,moins:1});q.push({p:[box2(v.d/2-4.5,-1.3,v.d/2+9,1.3)],z:-1,h:5,moins:1});return{ops:q}}}'''),
'support-piles':("Support pour boîtier à piles",r'''{id:'support-piles',titre:'Support pour boîtier à piles',intro:'Le boîtier de votre guirlande se range dedans, vissé ou collé derrière le modèle. Mesurez votre boîtier, le support prend sa taille.',jeu:true,
champs:[{h:'Votre boîtier'},{id:'l',l:'Longueur (mm)',t:'num',min:20,max:180,step:.5,v:75},{id:'p',l:'Largeur (mm)',t:'num',min:12,max:120,step:.5,v:40},{id:'e',l:'Épaisseur (mm)',t:'num',min:6,max:60,step:.5,v:22},{id:'f',l:'Le fil sort',t:'sel',v:'bout',o:[['bout','Par un petit côté'],['cote','Par un grand côté']]},{h:'Le support'},{id:'vis',l:'Pattes avec trous de vis',t:'check',v:true},{id:'o',l:'Encoche pour les doigts',t:'check',v:true}],
aide:['Mesurez le boîtier à l\'endroit le plus large, bouton et vis compris.','Posez l\'interrupteur vers le dessus : il doit rester accessible.','Le boîtier à piles se change sans rien démonter.'],
faire(v,I){const j=I.jp,w=v.l+2*j,d=v.p+2*j,H=2+Math.max(6,v.e*.7),m=2.2,q=[{p:rr(0,0,w+2*m,d+2*m,3),h:H}];if(v.vis)for(const s of[-1,1])q.push({p:rr(s*(w/2+m+4),0,18,16,4),h:3});
 q.push(...entree(rr(0,0,w,d,1),2,H));if(v.vis)for(const s of[-1,1]){const x=s*(w/2+m+7.5);q.push({p:circ(x,0,3.6),z:-1,h:6,moins:1},{p:circ(x,0,7),z:3,h:H,moins:1})}
 const c=v.f==='cote';q.push({p:c?[box2(-w/2+6,d/2-1,-w/2+11,d/2+m+1)]:[box2(w/2-1,-d/2+2,w/2+m+1,-d/2+7)],z:4,h:H,moins:1});if(v.o){const k=Math.min(24,w*.4);q.push({p:[[[-k/2,H*.45+3],[k/2,H*.45+3],[k/2+6,H+2],[-k/2-6,H+2]]],h:d+2*m+20,m:[90,0,0],d:[0,d/2+m+10,0],moins:1})}return{ops:q}}}'''),
'pied-3d':("Pied pour panneau",r'''{id:'pied-3d',titre:'Pied pour panneau',intro:'Un panneau de bois se glisse dans la fente et tient debout : tableau, décor, plaque gravée ou silhouette.',bois:true,
champs:[{id:'l',l:'Largeur du pied (mm)',t:'num',min:20,max:80,step:1,v:26},{id:'h',l:'Hauteur du pied (mm)',t:'num',min:10,max:40,step:1,v:16},{id:'p',l:'Longueur le long du panneau (mm)',t:'num',min:10,max:150,step:1,v:34}],
aide:['Il en faut deux, un de chaque côté du panneau.','Pour un grand panneau, prenez un pied plus large : au moins un cinquième de la hauteur du panneau.'],vue:[-.9,.6,1],
faire(v,I,al){const g=I.ep+I.jb,L=Math.max(v.l,g+12)/2,H=v.h,t=g/2+3.4;if(v.l<g+12)al.push('Pied élargi, pour garder des bords solides.');let c=[[[-L,0],[L,0],[L,3],[t,H],[-t,H],[-L,3]]];c=offset(offset(c,-.9),.9);c=diff(c,[box2(-g/2,4,g/2,H+3),[[-g/2,H-1],[g/2,H-1],[g/2+1,H+.1],[-g/2-1,H+.1]]]);return{ops:[{p:c,h:v.p}]}}}'''),
'porte-cles-3d':("Porte-clés en relief",r'''{id:'porte-cles-3d',titre:'Porte-clés en relief',intro:'Un prénom en relief, avec un fond qui suit les lettres. Facile et rapide : une bonne première pièce.',
champs:[{id:'txt',l:'Prénom ou texte',t:'text',v:'Emma',maxLength:18},{id:'pol',l:'Écriture',t:'sel',v:'ronde',o:A.POL},{id:'h',l:'Hauteur des lettres (mm)',t:'num',min:6,max:40,step:1,v:13},{id:'bo',l:'Bord autour des lettres (mm)',t:'num',min:1.5,max:8,step:.5,v:3.2},{id:'e',l:'Épaisseur du fond (mm)',t:'num',min:1.2,max:6,step:.2,v:2.4},{id:'r',l:'Relief des lettres (mm)',t:'num',min:.4,max:4,step:.2,v:1.4},{id:'an',l:'Anneau',t:'check',v:true}],
fichier:v=>'porte-cles-'+v.txt,
aide:v=>['Pour deux couleurs, mettez une pause à '+String(v.e).replace('.',document.documentElement.lang==='en'?'.':',')+' mm de hauteur dans votre logiciel, et changez le fil à ce moment.','Une écriture fine passe mal en petit : agrandissez-la, ou choisissez « Ronde ».'],vue:[-1.45,1,1],
faire(v,I,al){const s=String(v.txt||'').trim();if(!s)return null;const M=mot2('M',v),k=v.h/M;let t=A.text(s,v.pol,0,0,1e5,100);const b0=bb(t),z=100/(b0[3]-b0[1]||1);t=A.glyphs(s,v.pol);t=move(t,0,0,k);const b=bb(t);t=move(t,-(b[0]+b[2])/2,-k*M/2,1);const q=bb(t);
 let f=offset(t,v.bo);f=offset(offset(f,3),-3).filter(r=>area(r)>0);if(f.length>1){f=union(f,[box2(q[0],-v.h*.18,q[2],v.h*.18)])}const x=q[0]-v.bo-2.6;if(v.an)f=union(f,circ(x,0,11.2),[box2(x,-3,q[0]+1,3)]);f=offset(offset(f,2),-2).filter(r=>area(r)>0);
 const fin=offset(t,-I.bu*.45);if(!fin.length)al.push('Lettres trop fines pour votre buse : agrandissez-les ou changez d\'écriture.');return{ops:[{p:f,h:v.e},...(v.an?[{p:circ(x,0,5.2),z:-1,h:9,moins:1}]:[]),{p:t,z:v.e-.2,h:v.r+.2}],coul:v.e}}}'''),
'emporte-piece':("Emporte-pièce",r'''{id:'emporte-piece',titre:'Emporte-pièce',intro:'Choisissez un dessin : sa forme devient un emporte-pièce pour la pâte à biscuits, la pâte à sel ou l\'argile.',
champs:[{id:'des',l:'Dessin',t:'sel',v:'sapin',o:A.DESSINS},{id:'t',l:'Hauteur du dessin (mm)',t:'num',min:30,max:150,step:1,v:75},{id:'h',l:'Hauteur des parois (mm)',t:'num',min:8,max:25,step:1,v:14}],
fichier:v=>'emporte-piece-'+(v.des==='aucun'?'':A.nomD(v.des)),
aide:['Les rainures d\'une pièce imprimée gardent des restes de pâte. Pour manger les biscuits, posez un film alimentaire sur la pâte avant de couper, et n\'utilisez pas la pièce longtemps.','Lavez-la à la main, à l\'eau tiède : le lave-vaisselle déforme le PLA.','Le bord large est le côté où l\'on appuie.','Sur l\'aperçu, le dessin est à l\'envers : il sera à l\'endroit une fois la pièce retournée sur la pâte.'],vue:[-1.45,.95,1],
faire(v,I,al){if(v.des==='aucun')return null;let c=A.silhouette(v.des,v.t).cut;c=move(c,0,0).map(r=>r.map(p=>[-p[0],p[1]]).reverse());c=offset(offset(offset(c,1.5),-2.5),1).filter(r=>area(r)>0).sort((a,b)=>area(b)-area(a)).slice(0,1);if(!c.length)return null;const e=I.bu*2+.05,p=offset(c,e),l=offset(c,4.5);return{ops:[{p:l,h:2.4},{p,h:v.h},{p:c,z:-1,h:v.h+5,moins:1}]}}}'''),
'cale-focus':("Cale de mise au point",r'''{id:'cale-focus',titre:'Cale de mise au point',intro:'Posez-la sur le bois, descendez la tête du laser jusqu\'à la toucher : la distance est bonne à chaque fois.',
champs:[{id:'h',l:'Distance à régler (mm)',t:'num',min:2,max:100,step:.1,v:20},{id:'l',l:'Largeur (mm)',t:'num',min:14,max:60,step:1,v:24},{id:'tr',l:'Trou pour l\'accrocher',t:'check',v:true}],
fichier:v=>'cale-'+v.h+'-mm',
aide:['La bonne distance est dans la notice de votre laser. Elle se mesure sous la tête, à l\'endroit que la notice indique.','Retirez toujours la cale avant de lancer le laser.','Mesurez la cale imprimée au pied à coulisse : si elle est un peu trop haute ou trop basse, corrigez la distance ici.'],
faire(v){const n=String(v.h).replace('.',document.documentElement.lang==='en'?'.':','),w=v.l,L=w+(v.tr?10:0),q=[{p:rr(0,0,L,w,3),h:v.h},{p:mot(n,v.tr?-5:0,0,w*.78,w*.4),z:v.h-.6,h:2,moins:1}];if(v.tr)q.push({p:circ(L/2-6.5,0,5),z:-1,h:v.h+5,moins:1});return{ops:q}}}'''),
}
for k,(t,o) in P.items():
    o=o.replace("const M=mot2('M',v),k=v.h/M;let t=A.text(s,v.pol,0,0,1e5,100);const b0=bb(t),z=100/(b0[3]-b0[1]||1);t=A.glyphs(s,v.pol);","const M=A.haut(A.glyphs('M',v.pol)),k=v.h/M;let t=A.glyphs(s,v.pol);")
    open(f'{R}/src/{k}.html','w').write(T%(t,o))
print(len(P),'pages')
