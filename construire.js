// Fabrique le site complet dans public/ : node construire.js
const fs=require('fs'),path=require('path'),{js,seg}=require('./outils/chaines.js');
const L=['fr','en','de','nl'],C=JSON.parse(fs.readFileSync('langues/site.json')),I=JSON.parse(fs.readFileSync('langues/infos.json')),D={fr:new Map(),en:new Map(),de:new Map(),nl:new Map()},vus=new Set();
for(const l of fs.readFileSync('langues/textes.txt','utf8').split('\n')){if(!l.trim())continue;const p=l.split(/(?<!\\)\|/).map(x=>x.replace(/\\\|/g,'|').replace(/\\n/g,'\n').trimEnd());L.forEach((c,i)=>D[c].set(p[0].trim(),p[i]))}
const B=path.resolve('public');fs.rmSync(B,{recursive:true,force:true});fs.mkdirSync(B+'/commun',{recursive:true});for(const f of fs.readdirSync('commun'))fs.copyFileSync('commun/'+f,B+'/commun/'+f);
const v=require('crypto').createHash('sha1');for(const d of['src','commun','langues'])for(const f of fs.readdirSync(d).sort())v.update(fs.readFileSync(d+'/'+f));const V=v.digest('hex').slice(0,8);
const url=(c,p)=>C.adresse+'/'+c+'/'+(p==='index'?'':C.pages[p][c]+'.html');
const reste={};const manque=(c,x,f)=>{if(c!=='fr')(reste[x]=reste[x]||new Set).add(f)};
const FR=/[éèêàçùîôœ]|\b(le|la|les|un|une|des|du|de|et|ou|votre|vos|pour|sur|avec|dans|plaque|pièce|choisir)\b/i;
function un(x,c,f){ // un segment de texte, espaces conservés
 const t=x.trim();if(!t)return x;if(D[c].has(t)){vus.add(t);return x.replace(t,()=>D[c].get(t))}if(FR.test(t)&&/\s|[éèêàçùîôœ]/.test(t)&&!/[{}=;]/.test(t))manque(c,t,f);return x}
function texte(s,c,f){if(!/[<>]/.test(s))return un(s,c,f);if(D[c].has(s.trim()))return un(s,c,f);
 s=s.replace(/(placeholder|aria-label|title|alt)="([^"]*)"/g,(m,a,x)=>`${a}="${un(x,c,f).replace(/"/g,'&quot;')}"`);
 return s.split(/(<[^>]*>|^[^<]*?>|<[^>]*$)/).map((x,i)=>i%2?x:un(x,c,f)).join('')}
const pages=(s,c)=>s.replace(/^([a-z-]+)\.html(#\w+)?$/,(m,p,h='')=>C.pages[p]?C.pages[p][c]+'.html'+h:m);
function script(s,c,f){let o='',i=0;for(const n of js(s).sort((a,b)=>a.s-b.s)){
  if(n.s<i)continue;if(n.k==='p'){const r=pages(n.v,c);if(r!==n.v){o+=s.slice(i,n.s)+JSON.stringify(r);i=n.e}continue}
  if(/\$\($/.test(s.slice(0,n.s)))continue;let r=n.v;const low=/^[a-zéèà]+$/.test(n.v.trim());
  const cle=(f==='atelier.js'&&(n.v==='Contreplaqué'||n.v==='MDF'))||(f==='matieres.js'&&/[{]n:$/.test(s.slice(0,n.s))&&!/TYPES=\{[^\n]*$/.test(s.slice(0,n.s).split('\n').pop()));
  if(cle)continue;
  if(low&&n.k==='l'&&!['pièces','pièce','plaques','plaque','boules','boule','diode','fibre'].includes(n.v))continue;
  r=pages(texte(r,c,f),c).replace(/href="([a-z-]+\.html(?:#\w+)?)"/g,(m,h)=>`href="${pages(h,c)}"`);if(f==='lasers.js'&&c!=='fr')r=r.replace(/\bfibre\b/,D[c].get('fibre'));
  if(r===n.v)continue;o+=s.slice(i,n.s)+(n.k==='l'?JSON.stringify(r).replace(/<\//g,'<\\/'):r.replace(/\\/g,'\\\\').replace(/`/g,'\\`').replace(/\$\{/g,'\\${'));i=n.e}
 return o+s.slice(i)}
const esc=s=>s.replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
const NOMS=c=>{const w={};new Function('window',fs.readFileSync('src/matieres.js','utf8'))(w);const o={};for(const k in w.MATIERES)for(const m of w.MATIERES[k])if(c!=='fr'){const t=D[c].get(m.n);if(t){vus.add(m.n);o[m.n]=t}else if(m.n!=='MDF')manque(c,m.n,'matieres.js')}return o};
const DES=c=>{const w={};new Function('window',fs.readFileSync('commun/dessins.js','utf8'))(w);const o={};if(c!=='fr')for(const k in w.DESSINS){const l=w.DESSINS[k].l;if(!l)continue;const t=D[c].get(l);if(t){vus.add(l);o[l]=t}else manque(c,l,'dessins.js')}return o};
function tete(c,p,titre,desc){return`<meta name="description" content="${esc(desc)}">\n<link rel="canonical" href="${url(c,p)}">\n${L.map(x=>`<link rel="alternate" hreflang="${x}" href="${url(x,p)}">`).join('\n')}\n<link rel="alternate" hreflang="x-default" href="${p==='index'?C.adresse+'/':url('en',p)}">\n<link rel="icon" href="../commun/icone.svg" type="image/svg+xml"><link rel="icon" href="../commun/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="../commun/icone-180.png">\n<meta property="og:title" content="${esc(titre)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:image" content="${C.adresse}/commun/partage.png"><meta property="og:url" content="${url(c,p)}"><meta property="og:type" content="website"><meta name="theme-color" content="#1d4a78">\n`}
function site(c,p){const P=I[c];return{choix:P.p,l:L.map(x=>[x,C.noms[x],'../'+x+'/'+C.pages[p][x]+'.html']),pied:`<div><span>© ${new Date().getFullYear()} Laser Facile</span><a href="${C.pages.infos[c]}.html">${esc(P.t)}</a>${C.contact?`<a href="mailto:${C.contact}">${P.c}</a>`:''}</div>`}}
for(const c of L){const d=B+'/'+c;fs.mkdirSync(d);
 for(const f of['atelier.js','matieres.js','lasers.js']){let s=script(fs.readFileSync('src/'+f,'utf8'),c,f);if(f==='matieres.js')s+=`\nwindow.NOMS=${JSON.stringify(NOMS(c))};window.DES=${JSON.stringify(DES(c))};window.FICH=${JSON.stringify(c==='fr'?[]:C.fichiers.map(x=>[x[0],x[L.indexOf(c)]]))};\n`;fs.writeFileSync(d+'/'+f,s)}
 for(const f of fs.readdirSync('src').filter(f=>f.endsWith('.html'))){const p=f.slice(0,-5);let h=fs.readFileSync('src/'+f,'utf8');
  // scripts et textes traités séparément
  h=h.split(/(<script>[\s\S]*?<\/script>|<style>[\s\S]*?<\/style>)/).map(x=>x.startsWith('<script>')?'<script>'+script(x.slice(8,-9),c,f)+'</script>':x.startsWith('<style>')?x:texte(x,c,f)).join('');
  h=h.replace(/href="([a-z-]+\.html(?:#\w+)?)"/g,(m,x)=>`href="${pages(x,c)}"`).replace('lang="fr"',`lang="${c}"`);
  const src=fs.readFileSync('src/'+f,'utf8'),intro=(src.match(/intro:'((?:\\.|[^'])*)'/)||[])[1],t0=src.match(/<title>(.*?)( - Laser Facile)?<\/title>/)[1];
  const nom=p==='index'?I[c].titre:(D[c].get(t0)||t0)+' - Laser Facile',de=p==='index'?I[c].d:intro?D[c].get(intro.replace(/\\'/g,"'"))||intro:I[c].d;
  h=h.replace(/<title>.*?<\/title>/,()=>`<title>${esc(nom)}</title>`).replace('</head>',()=>tete(c,p,nom,de)+`<script>window.SITE=${JSON.stringify(site(c,p)).replace(/<\//g,'<\\/')}</script></head>`);
  h=h.replace(/(src|href)="(\.\.\/commun\/[^"]+\.(?:js|css)|atelier\.js|matieres\.js|lasers\.js)"/g,`$1="$2?v=${V}"`);
  fs.writeFileSync(`${d}/${C.pages[p][c]}.html`,h)}
 const P=I[c];fs.writeFileSync(`${d}/${C.pages.infos[c]}.html`,`<!DOCTYPE html>\n<html lang="${c}"><head><meta charset="utf-8"><title>${esc(P.t)} - Laser Facile</title><meta name="viewport" content="width=device-width,initial-scale=1">\n<link rel="stylesheet" href="../commun/atelier.css?v=${V}">${tete(c,'infos',P.t+' - Laser Facile',P.s[0][1])}<style>main{background:#fff;color:var(--ink);padding:36px 0 48px}main .in{max-width:760px}main h2{margin:28px 0 6px}main p{margin:0}main h1{font-size:38px}</style></head><body>\n<nav><div class="in"><a class="mq" href="index.html"><img src="../commun/logo-clair.svg" alt="Laser Facile" width="157" height="50"></a><span>${L.filter(x=>x!==c).map(x=>`<a lang="${x}" href="../${x}/${C.pages.infos[x]}.html">${C.noms[x]}</a>`).join(' &nbsp; ')}</span></div></nav>\n<main><div class="in"><h1>${esc(P.t)}</h1>${P.s.map(([a,b])=>`<h2>${esc(a)}</h2><p>${esc(b)}</p>`).join('\n')}${C.contact?`<h2>${P.c}</h2><p><a href="mailto:${C.contact}">${C.contact}</a></p>`:''}</div></main></body></html>\n`)}
fs.writeFileSync(B+'/index.html',`<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Laser Facile</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="${esc(I.en.d)}"><link rel="canonical" href="${C.adresse}/">${L.map(x=>`<link rel="alternate" hreflang="${x}" href="${url(x,'index')}">`).join('')}<link rel="alternate" hreflang="x-default" href="${C.adresse}/"><link rel="icon" href="commun/icone.svg" type="image/svg+xml"><meta property="og:image" content="${C.adresse}/commun/partage.png">\n<script>(()=>{const L=${JSON.stringify(L)};let c;try{c=localStorage.getItem('langue')}catch{}if(!L.includes(c))c=(navigator.languages||[navigator.language]).map(x=>String(x).slice(0,2).toLowerCase()).find(x=>L.includes(x))||'en';location.replace(c+'/index.html')})()</script>\n<style>body{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:24px;background:#1d4a78;color:#fff;font:600 20px/1.5 system-ui,sans-serif}a{color:#fff;margin:0 10px}</style></head><body><img src="commun/logo-clair.svg" alt="Laser Facile" width="313" height="100"><p>${L.map(x=>`<a lang="${x}" href="${x}/index.html">${C.noms[x]}</a>`).join('')}</p></body></html>\n`);
fs.writeFileSync(B+'/404.html',`<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>404 - Laser Facile</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:24px;background:#1d4a78;color:#fff;font:600 20px/1.5 system-ui,sans-serif}a{color:#fff;margin:0 10px}</style></head><body><a href="/"><img src="/commun/logo-clair.svg" alt="Laser Facile" width="313" height="100"></a><p>${L.map(x=>`<a lang="${x}" href="/${x}/">${C.noms[x]}</a>`).join('')}</p></body></html>\n`);
fs.writeFileSync(B+'/robots.txt',`User-agent: *\nAllow: /\nSitemap: ${C.adresse}/sitemap.xml\n`);
fs.writeFileSync(B+'/sitemap.xml',`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${Object.keys(C.pages).flatMap(p=>L.map(c=>`<url><loc>${url(c,p)}</loc></url>`)).join('\n')}\n</urlset>\n`);
fs.writeFileSync(B+'/version.txt',V+'\n');
const R=Object.keys(reste);console.log('Version',V,'-',R.length,'textes sans traduction');for(const x of R)console.log('  ?',[...reste[x]].join(','),JSON.stringify(x));
if(process.argv.includes('--tous'))for(const k of D.fr.keys())if(!vus.has(k))console.log('  inutilisé',k.slice(0,80));
process.exitCode=R.length?1:0;
