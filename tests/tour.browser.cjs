// Optional: PLAYWRIGHT_PATH=/path/to/playwright BROWSER_PATH=/path/to/chromium node tests/tour.browser.cjs
// The guided tour: opens on a first visit, waits for each gesture, reads its figures from the page, never comes back alone.
const {chromium}=require(process.env.PLAYWRIGHT_PATH||'playwright');
const {pathToFileURL}=require('node:url'),path=require('node:path'),assert=require('node:assert/strict');
const url=pathToFileURL(path.join(__dirname,'..','src','Observatoire.html')).href;
const box=(p,id)=>p.evaluate(id=>{const r=document.getElementById(id).getBoundingClientRect();return {l:r.left,t:r.top,r:r.right,b:r.bottom}},id);
async function settled(p,name,apart){
 await p.waitForTimeout(300);const size=p.viewportSize(),b=await box(p,'tour'),text=await p.locator('#tour').innerText();
 assert.ok(b.l>=0&&b.t>=0&&b.r<=size.width&&b.b<=size.height,name+': the box leaves the window '+JSON.stringify(b));
 assert.ok(!/[{}]|undefined|NaN|null/.test(text),name+': '+text);
 if(await p.locator('#tourFrame').isVisible()){const f=await box(p,'tourFrame');if(apart)assert.ok(b.l>=f.r||b.r<=f.l||b.t>=f.b||b.b<=f.t,name+': the box covers its target')}
 return text;
}
async function byHand(browser){
 const context=await browser.newContext({viewport:{width:1440,height:900}}),p=await context.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.goto(url);await p.locator('#tour').waitFor();assert.ok(await p.locator('#tourVeil').isVisible());
 assert.ok((await settled(p,'welcome')).includes('8 étapes'));await p.locator('#tourNext').click();
 const gestures=[['overview','#overviewTab','13 séries'],['series','#overviewRows [data-key="insee_or"]','Or · INSEE'],['period','[data-years="10"]','121 observations'],['figures',null,'par an'],['bands','#bb','dernier cours'],['momentum','[data-momentum="macd"]','jauge'],['ratio','#assets [data-asset="ratio"]','Or / Argent'],['more',null,'recherche']];
 for(const [i,[name,target,expected]] of gestures.entries()){
  assert.ok((await settled(p,name,true)).toUpperCase().includes(`ÉTAPE ${i+1} SUR 8`),name);
  if(target){
   assert.equal(await p.locator('#tourNext').isVisible(),false,name+' goes on without its gesture');
   assert.ok(await p.locator('#tourFrame').isVisible(),name+' frames nothing');
   await p.locator(target).click();await p.locator('#tourNext').waitFor();
  }
  assert.ok((await settled(p,name+' done',name!=='bands')).includes(expected),name);
  if(name==='figures')for(const v of await p.locator('#metrics .value').allTextContents().then(a=>a.slice(1)))assert.ok((await p.locator('#tourText').textContent()).includes(v),v);
  if(name==='bands'){await p.evaluate(()=>setLanguage('en'));assert.ok((await settled(p,'English')).includes('usual range'));await p.evaluate(()=>setLanguage('fr'));await settled(p,'French')}
  if(name==='momentum'){await p.locator('#tourBack').click();assert.ok((await settled(p,'back')).includes('zone habituelle'));await p.locator('#tourNext').click();await settled(p,'forth')}
  await p.locator('#tourNext').click();
 }
 assert.equal(await p.locator('#tour').isVisible(),false);assert.equal(await p.evaluate(()=>asset+currentPage),'ratioanalysis');
 await p.reload();await p.waitForTimeout(900);assert.equal(await p.locator('#tour').isVisible(),false,'the tour comes back');
 await p.locator('#helpTab').click();await p.locator('#tourStart').click();assert.ok(await p.locator('#tourVeil').isVisible());
 await p.keyboard.press('Escape');assert.equal(await p.locator('#tour').isVisible(),false);
 assert.deepEqual(errors,[]);await context.close();
}
async function byItself(browser,language,size){
 const context=await browser.newContext({viewport:size}),p=await context.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.addInitScript(l=>localStorage.setItem('observatoire.language',l),language);
 await p.goto(url);await p.locator('#tour').waitFor();
 for(let i=0;i<9;i++){
  await settled(p,language+' '+i);if(await p.locator('#tourDo').isVisible()){await p.locator('#tourDo').click();await settled(p,language+' done '+i)}
  assert.deepEqual(await p.evaluate(()=>[document.documentElement.scrollWidth-innerWidth,$('stage').scrollWidth-$('stage').clientWidth]),[0,0],language+' '+i);
  await p.locator('#tourNext').click();
 }
 assert.equal(await p.locator('#tour').isVisible(),false);assert.deepEqual(errors,[]);await context.close();
}
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.BROWSER_PATH});
 try{
  await Promise.all([byHand(browser),byItself(browser,'ru',{width:390,height:844}),byItself(browser,'en',{width:1024,height:640})]);
  console.log('OK : visite guidée, gestes à la main et automatiques, trois langues, retour, mémoire.');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
