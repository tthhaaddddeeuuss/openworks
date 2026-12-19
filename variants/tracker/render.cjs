// Run from the repository root with a local static server on port 8416.
// Regenerate the guide images and capture the browser's nominal cable paths.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const fs=require('node:fs/promises');
const root='http://127.0.0.1:8416/assets/mockups/tracker/';
const out='assets/images/tracker/';

(async()=>{
  const browser=await chromium.launch({args:['--enable-unsafe-swiftshader','--use-angle=swiftshader','--enable-webgl']});
  try {
    const page=await browser.newPage({deviceScaleFactor:2,reducedMotion:'reduce'});
    const errors=[];
    page.on('pageerror',err=>errors.push(err.message));
    const save=async(name,quality=92)=>{
      await page.locator('main').screenshot({path:out+name+'.jpg',quality});
    };
    for(const [model,width,height] of [
      ['radio',786,540],['boards',786,455],['plate',786,392],['assembly',750,532]
    ]){
      await page.setViewportSize({width,height});
      await page.goto(root+'?model='+model);
      await page.waitForSelector('#msg',{state:'detached',timeout:15000});
      if(model!=='assembly'){
        await page.addStyleTag({content:'#reset{visibility:hidden}'});
        await save(model,94);
        if(model==='radio'){
          await page.getByText('Top end',{exact:true}).click();
          await save('top',94);
        }
      }
    }
    const snapshot=await page.evaluate(async()=>{
      const {paths,strip}=await import('./routes.js');
      return [0,1].map(f=>Object.fromEntries(
        Object.entries(paths({pull:8*f,lift:7*f,battery:f,gap:f})).map(([key,path])=>{
          path.arcLengthDivisions=1200;
          path.updateArcLengths();
          return [key,{
            length:path.getLength(),p:path.getSpacedPoints(600).map(p=>p.toArray()),
            edges:key==='USB'?[...strip(path,6,.25).attributes.position.array]:[]
          }];
        })
      ));
    });
    await fs.writeFile(process.argv[2]||'routes.json',JSON.stringify(snapshot));
    for(let i=1;i<=8;i++){
      const button=page.locator('#steps button').nth(i);
      await button.click();
      assert.equal(await button.getAttribute('aria-pressed'),'true');
      await save('step-'+i);
      if(i===5){
        for(const filter of await page.locator('#filters button').all()){
          await filter.click();
          assert.equal(await filter.getAttribute('aria-pressed'),'true');
        }
        await save('ribbon');
      }
      await page.uncheck('#explode');
      await page.check('#explode');
      await page.click('#reset');
    }
    assert.deepEqual(errors,[]);
  } finally {
    await browser.close();
  }
})();
