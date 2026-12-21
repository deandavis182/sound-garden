// Lists every line Sound Garden can say, for tools/make-voice.py.
//   node tools/voice-lines.cjs > /tmp/voice-lines.json
// Opens index.html in headless Chromium (Playwright) and runs soundgardenVoiceLines() in the page.
const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(__dirname, '..', 'index.html'));
  await p.waitForFunction(() => typeof window.soundgardenVoiceLines === 'function');
  const r = await p.evaluate(() => soundgardenVoiceLines());
  process.stdout.write(JSON.stringify(r));
  console.error(`${r.lines.length} lines, ${Object.keys(r.words).length} words`);
  await b.close();
})();
