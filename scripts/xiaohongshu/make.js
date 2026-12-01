// 產生小紅書封面（1080×1440，3:4）到 sales/xiaohongshu/images/NN.jpg
// 用法：node scripts/xiaohongshu/make.js [編號 ...]   例：node scripts/xiaohongshu/make.js 15 18
// 規則：米白底 #FFF8F1、深藍字 #1F2A44、重點橘 #E8743B，大字 Noto Sans SC（思源黑體）900，左上小標籤；[ ] 包住的字變橘色
// 有 phones 的那篇會先用 templates/zh-CN/<tpl>/ 截手機版畫面
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), os = require('os');
const root = path.resolve(__dirname, '../..');
const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'data.json'), 'utf8'));
const only = process.argv.slice(2);
const out = path.join(root, 'sales/xiaohongshu/images');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'xhs-'));
(async () => {
  const b = await chromium.launch();
  for (const d of data.filter(x => !only.length || only.includes(x.no))) {
    for (const p of d.phones || []) {
      const c = await b.newContext({ viewport: { width: 390, height: 754 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
      const pg = await c.newPage();
      await pg.goto('file://' + path.join(root, 'templates/zh-CN', p.tpl, 'index.html'), { waitUntil: 'networkidle' });
      await pg.waitForTimeout(1800);
      p.img = 'file://' + path.join(tmp, p.tpl + '.jpg');
      await pg.screenshot({ path: path.join(tmp, p.tpl + '.jpg'), type: 'jpeg', quality: 90 }); await c.close();
    }
    const c = await b.newContext({ viewport: { width: 1080, height: 1440 }, deviceScaleFactor: 1 });
    const pg = await c.newPage();
    await pg.goto('file://' + path.join(__dirname, 'cover.html') + '?d=' + encodeURIComponent(JSON.stringify(d)), { waitUntil: 'networkidle' });
    await pg.waitForSelector('body[data-ready]'); await pg.waitForTimeout(500);
    const over = await pg.evaluate(() => [...document.querySelectorAll('h1,.card,.col,.phones,.note')].filter(e => e.scrollWidth > e.clientWidth + 1 || e.getBoundingClientRect().bottom > 1360).map(e => e.className || e.tagName));
    if (over.length) console.warn('⚠ 可能超出版面', d.no, over);
    await pg.screenshot({ path: path.join(out, d.no + '.jpg'), type: 'jpeg', quality: 90 }); await c.close();
    console.log('✓', d.no);
  }
  await b.close(); fs.rmSync(tmp, { recursive: true, force: true });
})();
