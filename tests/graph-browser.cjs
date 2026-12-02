const {chromium}=require("playwright");
const assert=require("node:assert/strict");
const {pathToFileURL}=require("node:url");
const path=require("node:path");
(async()=>{
 const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_BIN||undefined});
 try{
  const page=await browser.newPage({viewport:{width:1360,height:900}});
  const errors=[];page.on("pageerror",e=>errors.push(String(e)));
  await page.goto(pathToFileURL(path.resolve("docs/index.html")).href);
  await page.waitForFunction(()=>document.querySelector("#metrics").textContent.includes("Vertices10"));
  await page.locator("#next").click();assert.match(await page.locator("#interpretation").textContent(),/1 discovered/);
  await page.selectOption("#family","complete");
  assert.match(await page.locator("#metrics").textContent(),/Edges45/);
  await page.selectOption("#u","0");await page.selectOption("#v","1");await page.locator("#toggle").click();
  assert.match(await page.locator("#metrics").textContent(),/Edges44/);
  await page.selectOption("#mode","dfs");await page.locator("#next").click();
  assert.match(await page.locator("#interpretation").textContent(),/DFS tree depth/);
  await page.locator("#theme").click();assert.equal(await page.locator("html").getAttribute("data-theme"),"light");
  await page.locator("#reset").click();await page.locator("#play").click();
  await page.waitForFunction(()=>+document.querySelector("#step").value>0);
  await page.locator("#play").click();
  const download=page.waitForEvent("download");await page.locator("#export").click();assert.equal((await download).suggestedFilename(),"graph.json");
  await page.screenshot({path:"graph-desktop.png",fullPage:true});
  await page.setViewportSize({width:390,height:844});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await page.screenshot({path:"graph-mobile.png",fullPage:true});assert.deepEqual(errors,[]);
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)});
