const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const DIR = __dirname;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage(); p.on('pageerror', e => console.log('ERR', e.message));
  // Serve this folder's files to the page without running a web server
  await p.route('http://test.local/**', r => {
    const f = path.join(DIR, new URL(r.request().url()).pathname);
    const type = f.endsWith('.js') ? 'text/javascript' : f.endsWith('.json') ? 'application/json' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream';
    r.fulfill({ body: fs.readFileSync(f), contentType: type });
  });
  await p.goto('http://test.local/index.html');
  for (const backend of process.argv.slice(2)) {
    const r = await p.evaluate(async be => { const ab = await (await fetch('abandoned.mp3')).arrayBuffer(); try { return await window.transcribe(ab, be); } catch (e) { return { error: String(e) }; } }, backend);
    if (r.error) { console.log(backend, 'error', r.error); continue; }
    console.log(`${r.backend}: track ${r.seconds.toFixed(0)}s, decode ${r.decodeMs}ms, model ${(r.modelMs/1000).toFixed(1)}s, ${r.notes.length} notes`);
    fs.writeFileSync(path.join(DIR, `../notes_browser_${r.backend}.json`), JSON.stringify(r.notes));
  }
  await b.close();
})();
