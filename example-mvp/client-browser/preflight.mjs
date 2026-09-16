import { chromium } from './.local-tool-app/node_modules/playwright/index.mjs';
import fs from 'node:fs';
const root = new URL('../', import.meta.url).pathname;
const browser = await chromium.launch({
  executablePath: '/usr/bin/google-chrome', headless: false,
  env: {...process.env, WAYLAND_DISPLAY: 'wayland-0'},
  args: ['--ozone-platform=wayland', '--no-first-run', '--disable-sync']
});
try {
  const page = await browser.newPage({viewport:{width:1280,height:800}});
  await page.setContent('<body style="background:#102030;color:white;font:28px sans-serif;padding:60px"><h1>Minecraft RL laboratory</h1><p>Browser control preflight / 瀏覽器控制驗證</p><button>Verify input</button><p id="result">Pending</p><script>document.querySelector("button").onclick=()=>document.querySelector("#result").textContent="Input received";</script>');
  await page.getByRole('button').click();
  const result = await page.locator('#result').textContent();
  await page.screenshot({path:root+'evidence/preflight/browser.png'});
  fs.writeFileSync(root+'evidence/preflight/browser.json',JSON.stringify({
    browser:browser.version(),headless:false,transport:'CDP pipe',result
  },null,2));
  if(result!=='Input received') throw new Error(result);
  console.log(result, browser.version());
} finally { await browser.close(); }
