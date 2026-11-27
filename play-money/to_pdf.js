const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const n of ['bills_100_one_page', 'bills_100_large']) {
    await p.goto('file://' + path.resolve(__dirname, n + '.html'));
    await p.pdf({ path: path.resolve(__dirname, n + '.pdf'), preferCSSPageSize: true, printBackground: true });
    console.log('wrote', n + '.pdf');
  }
  await b.close();
})();
