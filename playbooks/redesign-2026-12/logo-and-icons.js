// Draws the firm's logo and the two icon files from the site's own fonts, colours and header mark, so run it again if any of
// those change. It needs Node with Playwright, and the site served at the address given:
//   node playbooks/redesign-2026-12/logo-and-icons.js http://127.0.0.1:8000 assets
// The pictures shown when a page is shared are cut from the page's own scene and carry no words. They are made with the
// drawings, which are kept in the firm's private repository under audits/2026-12-24/drawings.
const { chromium } = require('playwright'), path = require('path');
const [, , base, out] = process.argv;
const mark = '<span class="sa-logo"><span class="sa-logo__name">SPENCER ALEXANDER</span><span class="sa-logo__sub"><span>LAWYERS</span></span></span>';
const page = (style, body) => `<!doctype html><html lang="en-AU"><head><base href="${base}/"><link rel="stylesheet" href="${base}/styles/styles.css"><link rel="stylesheet" href="${base}/styles/site.css"><style>${style}</style></head><body${body}</body></html>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const draw = async (html, size) => { await p.setViewportSize(size); await p.goto(base + '/404.html'); await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); };
  await draw(page('html{font-size:60px}*{margin:0}body{width:1112px;height:234px;min-height:0;overflow:hidden;background:#FBF9F5;color:#6E1F2E;display:grid;place-items:center}.sa-logo{margin:0}.sa-logo__sub{margin-top:28px;gap:36px;color:#7D5F26}.sa-logo__sub::before,.sa-logo__sub::after{height:2px}', `>${mark}`), { width: 1112, height: 234 });
  await p.screenshot({ path: path.join(out, 'logo.png') });
  for (const [name, px] of [['favicon-96', 96], ['apple-touch-icon', 180]]) {
    await draw(`<!doctype html><style>*{margin:0}img{display:block;width:${px}px;height:${px}px}</style><img alt="" src="${base}/assets/favicon.svg">`, { width: px, height: px });
    await p.screenshot({ path: path.join(out, name + '.png') });
  }
  await b.close();
})();
