// Draws the pictures shown when someone shares a link to the site, one for the firm and one for each practice area,
// the square figure a search result may show beside a practice or service page, which carries no lettering because a
// square crop would cut through it, and the logo and the two icon files that stand beside them. Everything is made from the site's own fonts, colours,
// figures and header mark, so run it again if any of those change. It needs Node with Playwright, and the site served
// at the address given:
//   node playbooks/redesign-2026-12/share-cards.js http://127.0.0.1:8000 assets
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const [, , base, out] = process.argv;
const mark = '<span class="sa-logo"><span class="sa-logo__name">SPENCER ALEXANDER</span><span class="sa-logo__sub"><span>LAWYERS</span></span></span>';
const css = `html{font-size:32px}*{margin:0;box-sizing:border-box}body{position:relative;width:1200px;height:630px;min-height:0;overflow:hidden;background:#1A070C;color:#FBF9F5}
.lines{position:absolute;inset:0;background:url(${base}/assets/emblems/lines.svg) 50% 50%/cover;opacity:.5;-webkit-mask-image:linear-gradient(90deg,transparent 62%,#000)}
.fig{position:absolute;max-width:none;opacity:.95}.sa-logo{position:absolute;left:70px;top:62px}.sa-logo__sub{margin-top:15px}
h1{position:absolute;left:66px;bottom:112px;max-width:none;color:inherit;font:200 104px/1 Spectral;letter-spacing:-.034em}
p{position:absolute;left:70px;bottom:62px;font:500 25px/1.2 'Libre Franklin';color:#DDBE98}
.firm h1{font-size:84px;line-height:1.03;bottom:118px}`;
const page = (style, body) => `<!doctype html><html lang="en-AU"><head><base href="${base}/"><link rel="stylesheet" href="${base}/styles/styles.css"><link rel="stylesheet" href="${base}/styles/site.css"><style>${style}</style></head><body${body}</body></html>`;
const fig = (f, size, right, top) => `<img class="fig" alt="" src="${base}/assets/emblems/${f}.svg" style="width:${size}px;height:${size}px;right:${right}px;top:${top}px">`;
const cards = {
  'og-card': ['firm', fig('commercial', 178, 82, 30) + fig('estates', 184, 79, 223) + fig('family', 178, 82, 422), 'Exceptional<br>Melbourne lawyers,<br>for when it<br>matters most.', 'Commercial law, wills and estates, family law'],
  'cards/commercial-law': ['area', fig('commercial', 700, -250, -36), 'Commercial<br>Law', 'Advice, transactions and disputes'],
  'cards/wills-and-estates': ['area', fig('estates', 820, -340, -96), 'Wills and<br>Estates', 'Wills, probate and contested estates'],
  'cards/family-law': ['area', fig('family', 760, -270, -66), 'Family<br>Law', 'Agreements, property, parenting and court'],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const draw = async (html, size) => { await p.setViewportSize(size); await p.goto(base + '/404.html'); await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); };
  fs.mkdirSync(path.join(out, 'cards'), { recursive: true });
  for (const [name, [kind, art, title, line]] of Object.entries(cards)) {
    await draw(page(css, ` class="${kind}"><div class="lines"></div>${art}${mark}<h1>${title}</h1><p>${line}</p>`), { width: 1200, height: 630 });
    await p.screenshot({ path: path.join(out, name + '.jpg'), type: 'jpeg', quality: 86 });
  }
  // the rings of the tree are the finest lines of the three, so they are laid down twice to read at a thumbnail's size
  for (const [name, art, size, times] of [['commercial-law', 'commercial', 920, 1], ['wills-and-estates', 'estates', 960, 2], ['family-law', 'family', 960, 1]]) {
    await draw(page(css + 'body{height:1200px}.lines{opacity:.34;-webkit-mask-image:radial-gradient(closest-side,transparent 72%,#000)}.fig{opacity:1}', `><div class="lines"></div>${fig(art, size, (1200 - size) / 2, (1200 - size) / 2).repeat(times)}`), { width: 1200, height: 1200 });
    await p.screenshot({ path: path.join(out, 'cards', name + '-figure.jpg'), type: 'jpeg', quality: 82 });
  }
  await draw(page('html{font-size:60px}*{margin:0}body{width:1112px;height:234px;min-height:0;overflow:hidden;background:#FBF9F5;color:#6E1F2E;display:grid;place-items:center}.sa-logo{margin:0}.sa-logo__sub{margin-top:28px;gap:36px;color:#7D5F26}.sa-logo__sub::before,.sa-logo__sub::after{height:2px}', `>${mark}`), { width: 1112, height: 234 });
  await p.screenshot({ path: path.join(out, 'logo.png') });
  for (const [name, px] of [['favicon-96', 96], ['apple-touch-icon', 180]]) {
    await draw(`<!doctype html><style>*{margin:0}img{display:block;width:${px}px;height:${px}px}</style><img alt="" src="${base}/assets/favicon.svg">`, { width: px, height: px });
    await p.screenshot({ path: path.join(out, name + '.png') });
  }
  await b.close();
})();
