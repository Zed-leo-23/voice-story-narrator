// 스냅샷·전체 프레임 렌더. 사용법:
//   node render.mjs <준비 폴더> <출력 폴더> --snap 1.9,5.7        초 단위 스냅샷 (PNG)
//   node render.mjs <준비 폴더> <출력 폴더> --frames 0-551        프레임 범위 (PNG 연번)
//   node render.mjs <준비 폴더> <출력 폴더> --sheet all|pair      캐릭터 시트
//   node render.mjs <준비 폴더> <출력 폴더> --facts 1             동작별 접촉·시선 수치
//   node render.mjs <준비 폴더> <출력 폴더> --joints 1            프레임 사이 관절 튐 검사
// 공통: --n 12 (프레임당 하위 샘플 수)
import { createRequire } from 'node:module';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const [root, out, ...a] = process.argv.slice(2), opt = (k, d) => { const i = a.indexOf('--' + k); return i < 0 ? d : a[i + 1] ?? true; };
fs.mkdirSync(out, { recursive: true });
const mime = { '.html': 'text/html', '.js': 'text/javascript', '.ttf': 'font/ttf' };
const server = http.createServer((q, r) => { const f = path.join(root, path.normalize(decodeURIComponent(q.url.split('?')[0]))); fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); });
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--use-gl=angle', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
page.on('console', (m) => ['error', 'warning'].includes(m.type()) && !/GPU stall|swiftshader/i.test(m.text()) && console.error('[page]', m.text().slice(0, 1500)));
await page.goto(`http://127.0.0.1:${server.address().port}/scene.html?n=${opt('n', 12)}`);
await page.waitForFunction(() => window.__ready || window.__bootError, null, { timeout: 120000 });
const err = await page.evaluate(() => window.__bootError); if (err) { console.error(err); process.exit(1); }
const save = async (name) => { const d = await page.evaluate(() => window.__grab()); const f = path.join(out, name); fs.writeFileSync(f + '.part', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(f + '.part', f); };
const clock = async (name, fn, arg) => { const t = Date.now(); await page.evaluate(fn, arg); await save(name); console.log(name, ((Date.now() - t) / 1000).toFixed(1) + 's'); };
if (opt('facts')) for (const m of await page.evaluate(() => window.__moves)) console.log(m.n, JSON.stringify(await page.evaluate((n) => window.__facts(n), m.n)));
if (opt('joints')) for (const m of await page.evaluate(() => window.__moves)) {                       // the biggest change of speed between neighbouring frames, per joint
  const P = await page.evaluate((n) => Array.from({ length: 111 }, (_, i) => window.__joints(n, i / 30)), m.n), worst = [];
  for (const k of Object.keys(P[0])) { let b = [0, 0]; for (let i = 1; i < 110; i++) { const a = Math.hypot(...[0, 1, 2].map((c) => P[i + 1][k][c] - 2 * P[i][k][c] + P[i - 1][k][c])); if (a > b[0]) b = [a, i]; } worst.push([k, +b[0].toFixed(3), b[1]]); }
  console.log(m.n, worst.sort((x, y) => y[1] - x[1]).slice(0, 7).map((w) => `${w[0]} ${w[1]} @${w[2]}`).join(' | '));
}
if (opt('snap')) for (const t of String(opt('snap')).split(',')) await clock(`snap_${Number(t).toFixed(2)}.png`, (q) => window.__setTime(q), Number(t));
if (opt('sheet')) await clock(`sheet_${opt('sheet')}.png`, (q) => window.__sheet(q), opt('sheet'));
if (opt('frames')) { const [x, y] = String(opt('frames')).split('-').map(Number); for (let i = x; i <= (y ?? x); i++) { const f = `f_${String(i).padStart(5, '0')}.png`; if (!fs.existsSync(path.join(out, f))) await clock(f, (q) => window.__setFrame(q), i); } }
if (await page.evaluate(() => window.__glLost())) { console.error('WebGL context lost'); process.exitCode = 1; }
await browser.close(); server.close();
