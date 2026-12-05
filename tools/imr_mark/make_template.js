// Draws the IMR seal and watermark once, as vector PDF + PNG, from the site's own fonts.
// Run locally after changing the design:  node tools/imr_mark/make_template.js
// Output (committed): template.pdf (page 1 = watermark on A4, page 2 = seal in a 100x100 pt box),
// seal.png and watermark.png (for images). The QR code in the middle of the seal is added per file by mark.py.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const HERE = __dirname, FONTS = 'file://' + path.resolve(HERE, '../../site/assets/fonts/');
const INK = '#2E2116', WAVE = '#1E6B4A', CREAM = '#F2EADB';
const boat = `<path d="M10 41 Q32 50 54 41 L51 46 Q32 54 13 46 Z" fill="${INK}"/><path d="M30 40 L24 12 L39 37 Z" fill="${INK}"/><path d="M34 40 L42 18 L47 38 Z" fill="${INK}"/><path d="M7 49 H57" stroke="${INK}" stroke-width="1.6"/><path d="M4 56 Q12 52 20 56 T36 56 T52 56 T68 56" stroke="${WAVE}" stroke-width="2.2" fill="none"/>`;
const css = `@font-face{font-family:CaslonD;src:url(${FONTS}/libre-caslon-display-latin.woff2)}
@font-face{font-family:Figtree;src:url(${FONTS}/figtree-latin.woff2)}
html,body{margin:0;background:transparent} svg{display:block}`;
// Ring text runs round the whole seal; the centre (r < 34) stays white for the QR code.
const seal = (size) => `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 100 100">
 <defs><path id="ring" d="M50 50 m-40.5 0 a40.5 40.5 0 1 1 81 0 a40.5 40.5 0 1 1 -81 0"/></defs>
 <circle cx="50" cy="50" r="49" fill="${CREAM}" stroke="${INK}" stroke-width="1.5"/>
 <circle cx="50" cy="50" r="34.5" fill="#fff" stroke="${INK}" stroke-width=".8"/>
 <g transform="rotate(-62 50 50)"><text style="font:700 7.2px Figtree" fill="${INK}"><textPath href="#ring" textLength="252" lengthAdjust="spacing">INSTITUTE FOR MIGRANT RIGHTS · THEIMR.ORG · SCAN TO CHECK ·</textPath></text></g>
</svg>`;
const watermark = `<div style="width:595pt;height:842pt;display:flex;align-items:center;justify-content:center">
 <div style="transform:rotate(-35deg);text-align:center;color:${INK};opacity:.065">
  <svg viewBox="0 0 64 64" style="width:150pt;margin:0 auto">${boat}</svg>
  <div style="font:400 46pt CaslonD;white-space:nowrap">Institute for Migrant Rights</div>
  <div style="font:600 19pt Figtree;letter-spacing:.32em;margin-top:4pt">THEIMR.ORG</div></div></div>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  const show = async (body, w, h) => {
    const f = path.join(HERE, '.tmp.html');
    fs.writeFileSync(f, `<!doctype html><meta charset=utf-8><style>${css}@page{size:${w} ${h};margin:0}</style><body>${body}</body>`);
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  };
  await show(watermark, '595pt', '842pt');
  await p.pdf({ path: path.join(HERE, '.wm.pdf'), preferCSSPageSize: true, omitBackground: true });
  await show(`<div style="width:100pt;height:100pt">${seal('100pt')}</div>`, '100pt', '100pt');
  await p.pdf({ path: path.join(HERE, '.seal.pdf'), preferCSSPageSize: true, omitBackground: true });
  await p.setViewportSize({ width: 600, height: 600 });
  await show(`<div style="width:600px;height:600px">${seal('600px')}</div>`, '600px', '600px');
  await p.screenshot({ path: path.join(HERE, 'seal.png'), omitBackground: true, clip: { x: 0, y: 0, width: 600, height: 600 } });
  await p.setViewportSize({ width: 1190, height: 1684 });
  await show(`<div style="zoom:1.5">${watermark}</div>`, '1190px', '1684px');
  await p.screenshot({ path: path.join(HERE, 'watermark.png'), omitBackground: true, clip: { x: 0, y: 0, width: 1190, height: 1684 } });
  await b.close();
  fs.unlinkSync(path.join(HERE, '.tmp.html'));
})();
