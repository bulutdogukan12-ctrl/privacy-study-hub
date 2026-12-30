const {chromium}=require('/Users/dogu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const assert=require('node:assert/strict');const fs=require('node:fs');
(async()=>{const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});try{const page=await browser.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
const go=async hash=>{await page.goto('http://127.0.0.1:5186/#'+hash);await page.locator('.main-content').waitFor();};
const state=()=>page.evaluate(()=>new Promise((resolve,reject)=>{const r=indexedDB.open('cippe-study',1);r.onsuccess=()=>{const q=r.result.transaction('state').objectStore('state').get('progress');q.onsuccess=()=>resolve(q.result);q.onerror=reject;};}));
page.setDefaultTimeout(4500);
await go('practice');await page.getByLabel('Question bank').selectOption('extended');await page.getByText('190 original questions in this selection').waitFor();await page.getByRole('button',{name:'Start practice'}).click();await page.locator('.choices input').first().check();await page.getByRole('button',{name:'Check answer'}).click();await page.locator('.feedback').waitFor();assert.equal(await page.locator('.option-explanation').count(),4);
await go('aigp');await page.locator('.ai-option').first().click();await page.locator('.ai-option.right').waitFor();await page.waitForTimeout(200);await page.reload();await page.locator('.ai-list').waitFor();const p=await state();assert.equal(p.aigp['I.A'],0);assert.equal(p.attempts.length,1);assert.ok(p.session.questionIds.every(x=>x.startsWith('case-')));assert.equal(await page.locator('.ai-list button').count(),13);
for(const width of [390,760,1000,1440]){await page.setViewportSize({width,height:830});assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false)}
assert.deepEqual(errors,[]);console.log('PASS')
}finally{await browser.close()}})()
