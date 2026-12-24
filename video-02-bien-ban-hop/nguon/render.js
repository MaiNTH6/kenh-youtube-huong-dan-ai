const {chromium}=require('playwright'),fs=require('fs'),D=JSON.parse(fs.readFileSync('segs.json'));
(async()=>{const b=await chromium.launch(),mode=process.argv[2],N=Math.round(D.total*25);
const mk=async()=>{const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+__dirname+'/page.html');await p.evaluate(async d=>{init(d);for(const w of [400,600,700])for(const f of ['BV','BVv','PH'])await document.fonts.load(w+' 20px '+f,'ạa');await document.fonts.ready},D);return p};
if(mode=='still'){const p=await mk();for(const a of process.argv.slice(3)){const [id,o]=a.split('+');const s=D.segs.find(x=>x.id==id);await p.evaluate(t=>{r.innerHTML=render(t)},s.s+ +o);await p.screenshot({path:`st/${id}.jpg`,type:'jpeg',quality:80});
const bad=await p.evaluate(()=>[...document.querySelectorAll('#r .abs:not(.cap):not(.steps):not(.brand)')].filter(e=>{const q=e.getBoundingClientRect();return q.bottom>905||q.right>1921||e.scrollWidth>e.clientWidth+1}).map(e=>e.innerText.slice(0,40)));if(bad.length)console.log(a,bad)}}
else{const p0=await mk();const runs=await p0.evaluate(N=>{const o=[];let l;for(let i=0;i<N;i++){const h=render(i/25);if(h!==l){o.push([i,1]);l=h}else o[o.length-1][1]++}return o},N);
console.log('frames',N,'unique',runs.length);fs.rmSync('fr',{recursive:true,force:true});fs.mkdirSync('fr');let k=0;const st=Date.now();
await Promise.all([0,1,2,3].map(async()=>{const p=await mk();while(k<runs.length){const i=runs[k++][0];await p.evaluate(t=>{r.innerHTML=render(t)},i/25);await p.screenshot({path:`fr/${i}.jpg`,type:'jpeg',quality:93})}}));
fs.writeFileSync('fr/list.txt',runs.map(([i,n])=>`file '${i}.jpg'\nduration ${(n/25).toFixed(2)}`).join('\n')+`\nfile '${runs.at(-1)[0]}.jpg'\n`);console.log((Date.now()-st)/1000,'s')}
await b.close()})()
