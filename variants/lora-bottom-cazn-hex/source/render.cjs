// Re-render the variant's pictures into ../images (or OUT=dir).
// From the repository root:  python3 -m http.server 8771   then, in another shell:
//   node variants/lora-bottom-cazn-hex/source/render.cjs               all four pictures, at 2x
//   ONLY=out,coin DSF=1 node variants/lora-bottom-cazn-hex/source/render.cjs
// Needs Playwright with Chromium (npm i playwright && npx playwright install chromium).
const {chromium}=require('playwright'),path=require('path');
const BASE='http://localhost:8771/variants/lora-bottom-cazn-hex/source/scene.html?view=';
const OUT=process.env.OUT||path.join(__dirname,'..','images'),DSF=+(process.env.DSF||2);
const PAGES=[['out','01-outside'],['coin','02-coin'],['open','03-cap-off'],['parts','04-parts']];
const only=(process.env.ONLY||'').split(',').filter(Boolean);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const [view,name] of PAGES){
  if(only.length&&!only.includes(view))continue;
  const p=await b.newPage({viewport:{width:1400,height:860},deviceScaleFactor:DSF});
  p.on('pageerror',e=>console.log('pageerror:',e.message));
  await p.goto(BASE+view);await p.waitForFunction('window.READY===true',null,{timeout:180000});
  await p.screenshot({path:path.join(OUT,name+'.png')});await p.close();console.log(name)}
 await b.close()})();
