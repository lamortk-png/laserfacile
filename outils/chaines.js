// Relève les textes : chaînes des scripts (via acorn) et textes des pages
const fs=require('fs'),ac=require('acorn'),wk=require('acorn-walk');
const seg=s=>s.includes('<')||s.includes('>')?s.split(/<[^>]*>|^[^<]*?>(?=[^<]*)|<[^>]*$/).concat([...s.matchAll(/(?:placeholder|aria-label|title|alt)="([^"]*)"/g)].map(m=>m[1])):[s];
exports.js=(src,cb)=>{const t=ac.parse(src,{ecmaVersion:2024,allowReturnOutsideFunction:true});const o=[];wk.full(t,n=>{if(n.type==='Literal'&&typeof n.value==='string')o.push({s:n.start,e:n.end,v:n.value,k:'l'});if(n.type==='Property'&&!n.computed&&n.key.type==='Literal'&&typeof n.key.value==='string')o.push({s:n.key.start,e:n.key.end,v:n.key.value,k:'p'});if(n.type==='TemplateElement')o.push({s:n.start,e:n.end,v:n.value.cooked,k:'t'})});return o};
exports.seg=seg;
if(require.main===module){const S=new Map(),add=(x,f)=>{x=x.trim();if(/[A-Za-zÀ-ÿ]{2}/.test(x)&&!S.has(x))S.set(x,f)};
for(const f of fs.readdirSync('src')){const s=fs.readFileSync('src/'+f,'utf8');if(f.endsWith('.js'))exports.js(s).forEach(o=>seg(o.v).forEach(x=>add(x,f)));else{let h=s.replace(/<style>[\s\S]*?<\/style>/g,'').replace(/<script>([\s\S]*?)<\/script>/g,(m,c)=>{exports.js(c).forEach(o=>seg(o.v).forEach(x=>add(x,f)));return''});seg(h).forEach(x=>add(x,f));for(const m of h.matchAll(/content="([^"]*)"/g))add(m[1],f)}}
const code=/^[a-z0-9$_.:#%,;=()\-\/ ]*$|^[A-Z]?[a-z]*[A-Z0-9_][\w-]*$|[{}]|=["'0-9]|^\W*(px|mm)\W*$|viewBox|Value=|xmlns/;
let last='';for(const[x,f]of S){if(process.argv[2]?!(code.test(x)&&!/[éèàêç]/.test(x)&&!/^[a-zé]+( [a-zéè']+)+$/.test(x)):code.test(x)&&!/[éèàêç]/.test(x)&&!/^[a-zé]+( [a-zéè']+)+$/.test(x))continue;if(f!==last){console.log('## '+f);last=f}console.log(JSON.stringify(x))}}
