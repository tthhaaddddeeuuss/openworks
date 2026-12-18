// Re-render the variant's pictures into ../images (or OUT=dir).
// From the repository root:  python3 -m http.server 8771   then, in another shell:
//   node variants/lora-bottom-usbc/source/render.cjs               all pictures, at 2x
//   ONLY=out,wiring DSF=1 node variants/lora-bottom-usbc/source/render.cjs
// Needs Playwright with Chromium (npm i playwright && npx playwright install chromium).
const {chromium}=require('playwright'),path=require('path');
const BASE='http://localhost:8771/variants/lora-bottom-usbc/source/';
const OUT=process.env.OUT||path.join(__dirname,'..','images'),DSF=+(process.env.DSF||2);
const PAGES=[
 ['01-outside','scene.html?view=out',860],
 ['02-inside','scene.html?view=inside',860],
 ['03-section','scene.html?view=side',860],
 ['04-parts','scene.html?view=parts',860],
 ['05-wiring','wiring.html',860],
 ['06-locking-vs-non-locking','compare_nonlocking.html',760],
 ['07-screw-heads','screw_heads.html',800]];
const only=(process.env.ONLY||'').split(',').filter(Boolean);
const key={out:'01-outside',inside:'02-inside',side:'03-section',parts:'04-parts',wiring:'05-wiring',compare:'06-locking-vs-non-locking',heads:'07-screw-heads'};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const [name,url,h] of PAGES){
  if(only.length&&!only.some(k=>(key[k]||k)===name))continue;
  const p=await b.newPage({viewport:{width:1400,height:h},deviceScaleFactor:DSF});
  p.on('pageerror',e=>console.log('pageerror:',e.message));
  await p.goto(BASE+url);await p.waitForFunction('window.READY===true',null,{timeout:180000});
  await p.screenshot({path:path.join(OUT,name+'.png')});await p.close();console.log(name)}
 await b.close()})();
