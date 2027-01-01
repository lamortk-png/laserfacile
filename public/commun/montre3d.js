// Montre un montage rangé par assemble.js : les pièces à plat (c, e, l) et leur place m = [O, u, v]
// l'administration n'a pas atelier.js : juste ce qu'il faut pour dessiner
if(!window.A)window.A=(()=>{const area=r=>{let s=0;for(let i=0,j=r.length-1;i<r.length;j=i++)s+=r[j][0]*r[i][1]-r[i][0]*r[j][1];return s/2},ds=(r,[x,y])=>{let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const a=r[i],b=r[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};return{area,eo:l=>l.filter(r=>r.length>2).map((r,i,t)=>t.reduce((n,q,j)=>n+(j!==i&&ds(q,r[0])?1:0),0)%2===(area(r)>0?0:1)?r:r.slice().reverse())}})();
window.MONTRE3D=(()=>{const P=q=>{const o=[];for(let i=0;i<q.length;i+=2)o.push([q[i],q[i+1]]);return o};
const pieces=(d,seul)=>d.p.filter(p=>!(seul&&p.x&&d.n)).map(p=>({cut:p.c.map(P),eng:[...(p.e||[]),...(p.tx||[]).flatMap(q=>q.r)].map(P),line:(p.l||[]).map(P),t:d.t,x:p.x,fn:VUE3D.plan(p.m.slice(0,3),p.m.slice(3,6),p.m.slice(6,9))}));
return{pieces,pose(h,d,o={}){const v=VUE3D(h);if(!v)return null;v.maj(pieces(d,o.seul),[o.bois||'#d9b98a','#4a2f1b'],d.n?[-.55,.3,1]:[0,1.2,1]);return v}}})();
