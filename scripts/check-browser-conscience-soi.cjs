/* Contrôle de la dissertation sur la conscience de soi et de ses deux modes de lecture. */
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const assert = require('node:assert/strict');
const { chromium } = require('playwright');
const root = path.resolve(process.argv[2] || '.');
const mime = { '.html':'text/html; charset=utf-8', '.js':'text/javascript; charset=utf-8', '.css':'text/css', '.svg':'image/svg+xml', '.png':'image/png', '.jpg':'image/jpeg', '.woff2':'font/woff2' };
const server = http.createServer((req,res) => {
  let relative;
  try { relative = decodeURIComponent(new URL(req.url, 'http://localhost').pathname).replace(/^[/]+/, '') || 'index.html'; }
  catch (e) { res.writeHead(400).end(); return; }
  const target = path.resolve(root, relative);
  if (target !== root && !target.startsWith(root + path.sep)) { res.writeHead(403).end(); return; }
  fs.readFile(target, (err, bytes) => {
    if (err) { res.writeHead(404).end(); return; }
    res.writeHead(200, { 'content-type':mime[path.extname(target)] || 'application/octet-stream' }).end(bytes);
  });
});
(async () => {
  await new Promise(resolve => server.listen(0,'127.0.0.1',resolve));
  const browser = await chromium.launch({ headless:true });
  try {
    for (const width of [390,768,1280]) {
      const page = await browser.newPage({ viewport:{ width, height:900 } });
      const errors = [];
      page.on('pageerror',e => errors.push(e.message));
      const url = 'http://127.0.0.1:' + server.address().port + '/philosophie-dissertation-2019-liban-conscience-de-soi.html';
      const response = await page.goto(url,{waitUntil:'load'});
      assert.equal(response.status(),200,'page trouvée');
      assert.match(await page.locator('h1').innerText(),/complète conscience de soi/i,'titre exact');
      const copy=page.locator('#copie-conscience');
      assert.equal(await copy.locator('.c20-block').count(),10,'introduction et neuf sous-parties');
      assert.equal(await copy.locator('.c20-block.c20-subpart').count(),9,'neuf sous-parties matérialisées dans la copie annotée');
      assert.equal(await copy.locator('.bridge.transition').count(),2,'deux transitions');
      assert.equal(await copy.locator('.c20-s').count(),13,'treize paragraphes-phrases dans la copie annotée');
      assert.equal(await copy.locator('.c20-f').count(),14,'fonctions des treize paragraphes et des deux transitions');
      assert.equal(await page.locator('#entrainement .exercise').count(),6,'six exercices présents');
      const overflow=await page.evaluate(()=>document.documentElement.scrollWidth-window.innerWidth);
      assert.ok(overflow<=2,'pas de débordement horizontal à '+width+' px : '+overflow+' px');
      const full=page.locator('.cm-bar button.cm-mode[data-mode="e"][aria-controls="copie-conscience"]');
      const detail=page.locator('.cm-bar button.cm-mode[data-mode="f"][aria-controls="copie-conscience"]');
      await detail.waitFor();
      assert.equal(await full.getAttribute('aria-pressed'),'true','copie entière par défaut');
      const plain=page.locator('#copie-conscience-entiere');
      assert.equal(await plain.locator('p').count(),13,'treize paragraphes dans la copie entière');
      assert.equal(await plain.locator('h3.cm-part-title').count(),3,'les trois titres de partie sont conservés dans la copie entière');
      assert.equal(await plain.locator('p.cm-subpart').count(),9,'les neuf sous-parties sont visiblement matérialisées dans la copie entière');
      assert.match(await plain.locator('h3.cm-part-title').nth(2).innerText(),/^III\./,'le titre de la troisième partie est affiché');
      assert.doesNotMatch(await plain.innerText(),/Poser la scène|Faire voir la première exigence|Isoler le reste/,'aucune annotation dans la copie entière');
      await detail.click();
      assert.equal(await detail.getAttribute('aria-pressed'),'true','mode fonctions activé');
      assert.equal(await copy.locator('.c20-f:visible').count(),14,'les 14 fonctions de la copie annotée deviennent visibles');
      await full.click();
      assert.equal(await full.getAttribute('aria-pressed'),'true','retour à la copie entière');
      assert.equal(await copy.isVisible(),false,'les annotations sont masquées');
      assert.equal(await plain.isVisible(),true,'la copie entière reste visible');
      assert.deepEqual(errors,[],'aucune erreur JavaScript');
      await page.close();
      console.log('OK conscience de soi, fonctions des phrases et six exercices, '+width+' px.');
    }
  } finally { await browser.close(); }
})().catch(e => {console.error(e);process.exitCode=1;}).finally(() => server.close());
