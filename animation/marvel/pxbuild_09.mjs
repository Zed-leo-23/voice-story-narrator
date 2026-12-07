// 9편용 px.js 빌더 — 원래 쓰던 pxl 도구(<claude-pxl>/bin/pxl.js)가 이 환경에 없어서, 같은 문법을 해석해 PNG 를 굽는다.
// 지원: pal, include, sprite(이름, {w,h,outline,bg} | {base,frame,swap}, ...그리기), anim, scene(건너뜀),
//       c.px rect hline vline line circ ellipse poly stamp text, 맨 위 함수(circ(...), px(...) …) 형태의 그리기 목록.
// outline: "k" 는 불투명 픽셀 둘레에 1px 선을 두르고 캔버스를 사방 1px 씩 키운다(48→50, 66→68). cutengine 이 이 크기를 기준으로 쓴다.
//   node animation/marvel/pxbuild_09.mjs animation/marvel/spiderman.px.js   → animation/marvel/out/sprites/*.png
import fs from "node:fs"; import path from "node:path"; import zlib from "node:zlib"

const entry = path.resolve(process.argv[2] || "animation/marvel/spiderman.px.js")
const OUT = path.join(path.dirname(entry), "out", "sprites"); fs.mkdirSync(OUT, { recursive: true })
const PAL = {}; const SPR = {}; const ANIM = {}; let written = 0

// ---- 그리기 판 (칸마다 색 이름 또는 "#hex", 투명은 null)
class Cv {
  constructor(w, h, bg = null) { this.w = w; this.h = h; this.g = new Array(w * h).fill(bg) }
  set(x, y, col) { x = Math.round(x); y = Math.round(y); if (x >= 0 && y >= 0 && x < this.w && y < this.h) this.g[y * this.w + x] = col }
  get(x, y) { return x >= 0 && y >= 0 && x < this.w && y < this.h ? this.g[y * this.w + x] : null }
  px(x, y, col) { this.set(x, y, col) }
  rect(x, y, w, h, col) { x = Math.round(x); y = Math.round(y); for (let j = 0; j < Math.round(h); j++) for (let i = 0; i < Math.round(w); i++) this.set(x + i, y + j, col) }
  hline(x, y, n, col) { this.rect(x, y, n, 1, col) }
  vline(x, y, n, col) { this.rect(x, y, 1, n, col) }
  line(x0, y0, x1, y1, col, w = 1) {
    x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1)
    const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1; let e = dx + dy, o = Math.floor((w - 1) / 2)
    for (;;) { if (w > 1) this.rect(x0 - o, y0 - o, w, w, col); else this.set(x0, y0, col)
      if (x0 === x1 && y0 === y1) break; const e2 = 2 * e; if (e2 >= dy) { e += dy; x0 += sx } if (e2 <= dx) { e += dx; y0 += sy } }
  }
  circ(cx, cy, r, col) { const rr = r * r + r * 0.8; for (let y = Math.floor(cy - r - 1); y <= cy + r + 1; y++) for (let x = Math.floor(cx - r - 1); x <= cx + r + 1; x++) if ((x - cx) ** 2 + (y - cy) ** 2 <= rr) this.set(x, y, col) }
  ellipse(cx, cy, rx, ry, col) { const a = rx + 0.5, b = ry + 0.5; for (let y = Math.floor(cy - ry - 1); y <= cy + ry + 1; y++) for (let x = Math.floor(cx - rx - 1); x <= cx + rx + 1; x++) if (((x - cx) / a) ** 2 + ((y - cy) / b) ** 2 <= 1) this.set(x, y, col) }
  poly(p, col) {
    const n = p.length / 2; let y0 = Infinity, y1 = -Infinity
    for (let i = 0; i < n; i++) { y0 = Math.min(y0, p[2 * i + 1]); y1 = Math.max(y1, p[2 * i + 1]) }
    for (let y = Math.floor(y0); y <= Math.ceil(y1); y++) { const yc = y + 0.5, xs = []
      for (let i = 0; i < n; i++) { const ax = p[2 * i], ay = p[2 * i + 1], bx = p[(2 * i + 2) % (2 * n)], by = p[(2 * i + 3) % (2 * n)]
        if ((ay <= yc && by > yc) || (by <= yc && ay > yc)) xs.push(ax + (yc - ay) / (by - ay) * (bx - ax)) }
      xs.sort((a, b) => a - b); for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.ceil(xs[k] - 0.5); x <= Math.floor(xs[k + 1] - 0.5); x++) this.set(x, y, col) }
    for (let i = 0; i < n; i++) this.line(p[2 * i], p[2 * i + 1], p[(2 * i + 2) % (2 * n)], p[(2 * i + 3) % (2 * n)], col)   // 가는 모양도 빠지지 않게 테두리
  }
  stamp(name, x, y, o = {}) {
    let s = SPR[name]; if (!s) throw new Error("stamp: 없는 그림 " + name)
    if (o.flip === "x" || o.flip === true) s = flipX(s); if (o.rot) s = rot(s, o.rot)
    for (let j = 0; j < s.h; j++) for (let i = 0; i < s.w; i++) { const v = s.g[j * s.w + i]; if (v != null) this.set(x + i, y + j, v) }
  }
  text(x, y, str, col, o = {}) {
    const sc = o.scale || 1, wd = str.length * 4 * sc - sc; if (o.align === "c") x -= wd / 2; else if (o.align === "r") x -= wd
    for (const [k, ch] of [...String(str).toUpperCase()].entries()) { const gl = FONT[ch]; if (!gl) continue
      for (let j = 0; j < 5; j++) for (let i = 0; i < 3; i++) if (gl[j] >> (2 - i) & 1) this.rect(x + (k * 4 + i) * sc, y + j * sc, sc, sc, col) }
  }
}
const FONT = {}
// 3x5 글자: 위에서부터 5줄, 줄마다 3bit
Object.assign(FONT, Object.fromEntries(Object.entries({
  A: [2, 5, 7, 5, 5], B: [6, 5, 6, 5, 6], C: [3, 4, 4, 4, 3], D: [6, 5, 5, 5, 6], E: [7, 4, 6, 4, 7], F: [7, 4, 6, 4, 4], G: [3, 4, 5, 5, 3], H: [5, 5, 7, 5, 5],
  I: [7, 2, 2, 2, 7], J: [1, 1, 1, 5, 2], K: [5, 5, 6, 5, 5], L: [4, 4, 4, 4, 7], M: [5, 7, 7, 5, 5], N: [6, 5, 5, 5, 5], O: [2, 5, 5, 5, 2], P: [6, 5, 6, 4, 4],
  Q: [2, 5, 5, 6, 3], R: [6, 5, 6, 5, 5], S: [3, 4, 2, 1, 6], T: [7, 2, 2, 2, 2], U: [5, 5, 5, 5, 7], V: [5, 5, 5, 5, 2], W: [5, 5, 7, 7, 5], X: [5, 5, 2, 5, 5],
  Y: [5, 5, 2, 2, 2], Z: [7, 1, 2, 4, 7], 0: [7, 5, 5, 5, 7], 1: [2, 6, 2, 2, 7], 2: [6, 1, 2, 4, 7], 3: [6, 1, 2, 1, 6], 4: [5, 5, 7, 1, 1], 5: [7, 4, 6, 1, 6],
  6: [3, 4, 6, 5, 2], 7: [7, 1, 2, 2, 2], 8: [2, 5, 2, 5, 2], 9: [2, 5, 3, 1, 6], "!": [2, 2, 2, 0, 2], "?": [6, 1, 2, 0, 2], ".": [0, 0, 0, 0, 2], "-": [0, 0, 7, 0, 0],
  "+": [0, 2, 7, 2, 0], "=": [0, 7, 0, 7, 0], "'": [2, 2, 0, 0, 0], ",": [0, 0, 0, 2, 4], ":": [0, 2, 0, 2, 0], "/": [1, 1, 2, 4, 4] })))

function flipX(s) { const o = new Cv(s.w, s.h); for (let j = 0; j < s.h; j++) for (let i = 0; i < s.w; i++) o.g[j * s.w + i] = s.g[j * s.w + s.w - 1 - i]; return o }
function rot(s, deg) { let c = s; for (let k = 0; k < ((Math.round(deg / 90) % 4) + 4) % 4; k++) { const o = new Cv(c.h, c.w)   // 90 = 반시계 (PIL 과 같은 방향)
  for (let j = 0; j < c.h; j++) for (let i = 0; i < c.w; i++) o.g[(c.w - 1 - i) * o.w + j] = c.g[j * c.w + i]; c = o } return c }
function outline(c, col) { const o = new Cv(c.w + 2, c.h + 2)
  for (let j = 0; j < c.h; j++) for (let i = 0; i < c.w; i++) o.g[(j + 1) * o.w + i + 1] = c.g[j * c.w + i]
  const src = o.g.slice()
  for (let j = 0; j < o.h; j++) for (let i = 0; i < o.w; i++) if (src[j * o.w + i] == null) {
    const n = [[1, 0], [-1, 0], [0, 1], [0, -1]].some(([dx, dy]) => { const x = i + dx, y = j + dy; return x >= 0 && y >= 0 && x < o.w && y < o.h && src[y * o.w + x] != null })
    if (n) o.g[j * o.w + i] = col }
  return o }

// ---- PNG
const CRC = new Int32Array(256).map((_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c })
const crc = (b) => { let c = -1; for (const x of b) c = CRC[(c ^ x) & 255] ^ (c >>> 8); return (c ^ -1) >>> 0 }
const chunk = (t, d) => { const l = Buffer.alloc(4); l.writeUInt32BE(d.length); const td = Buffer.concat([Buffer.from(t), d]); const c = Buffer.alloc(4); c.writeUInt32BE(crc(td)); return Buffer.concat([l, td, c]) }
function rgba(col) {
  if (col == null) return [0, 0, 0, 0]
  let h = col.startsWith("#") ? col : PAL[col]; if (!h) throw new Error("모르는 색: " + col)
  h = h.slice(1); if (h.length === 3) h = h.split("").map((x) => x + x).join("")
  return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16), 255] }
function save(name, c) {
  const raw = Buffer.alloc((c.w * 4 + 1) * c.h)
  for (let j = 0; j < c.h; j++) { raw[j * (c.w * 4 + 1)] = 0; for (let i = 0; i < c.w; i++) { const p = rgba(c.g[j * c.w + i]); for (let k = 0; k < 4; k++) raw[j * (c.w * 4 + 1) + 1 + i * 4 + k] = p[k] } }
  const ih = Buffer.alloc(13); ih.writeUInt32BE(c.w, 0); ih.writeUInt32BE(c.h, 4); ih[8] = 8; ih[9] = 6
  fs.writeFileSync(path.join(OUT, name + ".png"), Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk("IHDR", ih), chunk("IDAT", zlib.deflateSync(raw)), chunk("IEND", Buffer.alloc(0))])); written++ }

// ---- DSL
const run = (c, ops, ...a) => { for (const f of ops) if (typeof f === "function") f(c, ...a) }
function pal(o) { Object.assign(PAL, o) }
function sprite(name, o, ...ops) {
  let c
  if (o.base) { const b = ANIM[o.base] ? ANIM[o.base][o.frame || 0] : SPR[o.base]; c = new Cv(b.w, b.h); c.g = b.g.slice()
    if (o.swap) c.g = c.g.map((v) => (v != null && o.swap[v] !== undefined ? o.swap[v] : v)); run(c, ops)
    SPR[name] = c; save(name, c); return }
  c = new Cv(o.w, o.h, o.bg || null); run(c, ops); if (o.outline) c = outline(c, o.outline); SPR[name] = c; save(name, c)
}
function anim(name, o, fn) { const fr = []
  for (let fi = 0; fi < (o.frames || 1); fi++) { let c = new Cv(o.w, o.h, o.bg || null); fn(c, fi); if (o.outline) c = outline(c, o.outline); fr.push(c) }
  ANIM[name] = fr; SPR[name] = fr[0]; save(name, fr[0]) }
function scene() {}                 // 장면 루프(gif)는 9편에서 쓰지 않는다
const op = (m) => (...a) => (c) => c[m](...a)
const px = op("px"), rect = op("rect"), hline = op("hline"), vline = op("vline"), line = op("line"), circ = op("circ"), ellipse = op("ellipse"), poly = op("poly"), stamp = op("stamp"), text = op("text")

// include: 파일을 한 번씩만, 앞에 이어 붙여 같은 이름 공간에서 실행 (원래 도구와 같이 앞 파일의 const·함수를 뒤에서 쓴다)
const seen = new Set()
function gather(f) { f = path.resolve(f); if (seen.has(f)) return ""; seen.add(f)
  const src = fs.readFileSync(f, "utf8")
  return src.replace(/^\s*include\(\s*"([^"]+)"[^)]*\)\s*$/gm, (_, p) => gather(path.join(path.dirname(f), p))) + "\n" }
const code = gather(entry)
new Function("pal", "sprite", "anim", "scene", "px", "rect", "hline", "vline", "line", "circ", "ellipse", "poly", "stamp", "text", code)(
  pal, sprite, anim, scene, px, rect, hline, vline, line, circ, ellipse, poly, stamp, text)
console.log(JSON.stringify({ sprites: written, out: path.relative(process.cwd(), OUT) }))
