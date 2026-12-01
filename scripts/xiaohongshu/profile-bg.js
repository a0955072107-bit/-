// 產生小紅書主頁背景圖（1440×1080）到 sales/xiaohongshu/images/profile-bg.jpg
// 用法：node scripts/xiaohongshu/profile-bg.js   （右邊三支手機是 templates/zh-CN 的示範模板截圖）
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), os = require('os');
const root = path.resolve(__dirname, '../..');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'xhs-bg-'));
(async () => {
  const b = await chromium.launch(); const imgs = [];
  for (const t of ['bakery', 'beauty', 'studio']) {
    const c = await b.newContext({ viewport: { width: 390, height: 858 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    const p = await c.newPage(); await p.goto('file://' + path.join(root, 'templates/zh-CN', t, 'index.html'), { waitUntil: 'networkidle' });
    await p.waitForTimeout(1800); const f = path.join(tmp, t + '.jpg');
    await p.screenshot({ path: f, type: 'jpeg', quality: 90 }); imgs.push('file://' + f); await c.close();
  }
  const c = await b.newContext({ viewport: { width: 1440, height: 1080 } }); const p = await c.newPage();
  await p.goto('file://' + path.join(__dirname, 'profile-bg.html') + '?i=' + encodeURIComponent(JSON.stringify(imgs)), { waitUntil: 'networkidle' });
  await p.waitForSelector('body[data-ready]'); await p.waitForTimeout(500);
  await p.screenshot({ path: path.join(root, 'sales/xiaohongshu/images/profile-bg.jpg'), type: 'jpeg', quality: 90 });
  await b.close(); fs.rmSync(tmp, { recursive: true, force: true }); console.log('✓ profile-bg');
})();
