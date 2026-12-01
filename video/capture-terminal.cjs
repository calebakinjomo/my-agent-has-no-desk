// Capture shot 2: a real terminal page replaying the agent's actual session
// commands (captured verbatim in real-terminal-output.txt), recorded with
// headless Chromium via playwright-core. 720x1280, 12s.
const fs = require('fs');
const path = require('path');
const { chromium } = require('/home/hatch/workspace/makefun/post-x-the-agent-builds-a-game-from-20261201-0800-scratch/render/node_modules/playwright-core');

const DIR = __dirname;
const lines = fs.readFileSync(path.join(DIR, 'real-terminal-output.txt'), 'utf8')
  .replace(/\n$/, '').split('\n');

const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0;padding:0;background:#0d1117;height:100%;overflow:hidden}
#term{font-family:"DejaVu Sans Mono",monospace;font-size:26px;line-height:1.55;
 color:#c9d1d9;padding:44px 36px;white-space:pre-wrap;word-break:break-all}
.cmd{color:#7ee787}.out{color:#c9d1d9}.dim{color:#8b949e}
#cursor{display:inline-block;width:15px;height:30px;background:#7ee787;
 vertical-align:-4px;animation:blink 0.8s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
#hdr{font-family:"DejaVu Sans Mono",monospace;color:#8b949e;font-size:22px;
 padding:26px 36px 0} #hdr b{color:#e3b341}
</style></head><body>
<div id="hdr"><b>agent@vm</b>:~/makefun — live session</div>
<div id="term"></div><script>
const lines = ${JSON.stringify(lines)};
const term = document.getElementById('term');
const cursor = document.createElement('span'); cursor.id = 'cursor';
let li = 0, ci = 0, cur = null;
function tick(){
  if (li >= lines.length) { term.appendChild(cursor); return; }
  const text = lines[li];
  if (ci === 0) {
    cur = document.createElement('div');
    cur.className = text.startsWith('$') ? 'cmd' : 'out';
    term.appendChild(cur);
  }
  cur.textContent = text.slice(0, ci + 1);
  ci++;
  if (ci >= text.length) { li++; ci = 0; term.appendChild(cursor); setTimeout(tick, text.startsWith('$') ? 180 : 60); }
  else setTimeout(tick, 8);
}
term.appendChild(cursor);
setTimeout(tick, 400);
</script></body></html>`;

(async () => {
  fs.writeFileSync(path.join(DIR, 'terminal.html'), html);
  const browser = await chromium.launch({
    executablePath: '/home/hatch/.cache/ms-playwright/chromium-1148/chrome-linux/chrome',
    args: ['--no-sandbox', '--force-device-scale-factor=1'],
  });
  const ctx = await browser.newContext({
    viewport: { width: 720, height: 1280 },
    recordVideo: { dir: DIR, size: { width: 720, height: 1280 } },
  });
  const page = await ctx.newPage();
  await page.goto('file://' + path.join(DIR, 'terminal.html'));
  await page.waitForTimeout(12500);
  await ctx.close();
  await browser.close();
  const files = fs.readdirSync(DIR).filter(f => f.endsWith('.webm'));
  console.log('recorded:', files);
})();
