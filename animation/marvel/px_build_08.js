// 8편용 스프라이트 빌더: .px.js (pxl 문법: pal / include / sprite / mk·fig 같은 JS 함수, c.rect·c.line·c.ellipse …)를 읽어
// sprite() 로 만든 그림만 PNG 로 out/sprites/<이름>.png 에 쓴다. anim()·scene() (짧은 GIF 장면)은 긴 영상에 쓰지 않으므로 건너뛴다.
// outline: "k" 는 불투명 픽셀 둘레(상하좌우)에 1px 선을 두르고 판을 사방 1px 키운다 (48x48 → 50x50, 66 → 68).
//     node animation/marvel/px_build_08.js animation/marvel/shangchi.px.js
"use strict"
const fs = require("fs"), path = require("path"), zlib = require("zlib")

const entry = path.resolve(process.argv[2] || path.join(__dirname, "shangchi.px.js"))
const OUT = path.join(__dirname, "out", "sprites"); fs.mkdirSync(OUT, { recursive: true })

// ---------------------------------------------------------------- include 펼치기 (한 파일은 한 번만)
const seen = new Set()
function expand(file) {
  file = path.resolve(file); if (seen.has(file)) return ""; seen.add(file)
  const src = fs.readFileSync(file, "utf8")
  return src.replace(/^\s*include\(\s*"([^"]+)"[^)]*\)\s*$/gm, (_, f) => expand(path.join(path.dirname(file), f)) + "\n")
}

// ---------------------------------------------------------------- 색
const PAL = {}
function pal(o) { Object.assign(PAL, o) }
function rgba(col) {
  if (col == null) return null
  let h = PAL[col] || col
  if (typeof h !== "string" || h[0] !== "#") throw new Error("unknown color " + col)
  h = h.slice(1); if (h.length === 3) h = h.split("").map((x) => x + x).join("")
  return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16), h.length >= 8 ? parseInt(h.slice(6, 8), 16) : 255]
}

// ---------------------------------------------------------------- 작은 글꼴 (3x5)
const FONT = {
  A: "010101111101101", B: "110101110101110", C: "011100100100011", D: "110101101101110", E: "111100110100111", F: "111100110100100",
  G: "011100101101011", H: "101101111101101", I: "111010010010111", J: "001001001101010", K: "101101110101101", L: "100100100100111",
  M: "101111111101101", N: "110101101101101", O: "010101101101010", P: "110101110100100", Q: "010101101110011", R: "110101110101101",
  S: "011100010001110", T: "111010010010010", U: "101101101101111", V: "101101101101010", W: "101101111111101", X: "101101010101101",
  Y: "101101010010010", Z: "111001010100111", 0: "111101101101111", 1: "010110010010111", 2: "110001010100111", 3: "110001010001110",
  4: "101101111001001", 5: "111100110001110", 6: "011100111101111", 7: "111001010010010", 8: "111101111101111", 9: "111101111001110",
  "?": "110001010000010", "!": "010010010000010", ".": "000000000000010", ",": "000000000010100", "-": "000000111000000", "+": "000010111010000",
  "=": "000111000111000", "'": "010010000000000", ":": "000010000010000", "/": "001001010100100", "~": "000011110000000", " ": "000000000000000",
}

// ---------------------------------------------------------------- 판
class Canvas {
  constructor(w, h, bg) { this.w = w; this.h = h; this.d = new Uint8ClampedArray(w * h * 4); if (bg) this.rect(0, 0, w, h, bg) }
  set(x, y, c) { x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x >= this.w || y >= this.h || !c) return; const i = (y * this.w + x) * 4
    if (c[3] === 255) { this.d[i] = c[0]; this.d[i + 1] = c[1]; this.d[i + 2] = c[2]; this.d[i + 3] = 255; return }
    const a = c[3] / 255, b = this.d[i + 3] / 255, o = a + b * (1 - a); if (o <= 0) return
    for (let k = 0; k < 3; k++) this.d[i + k] = (c[k] * a + this.d[i + k] * b * (1 - a)) / o; this.d[i + 3] = o * 255 }
  px(x, y, col) { this.set(x, y, rgba(col)) }
  rect(x, y, w, h, col) { const c = rgba(col); x = Math.round(x); y = Math.round(y); w = Math.round(w); h = Math.round(h)
    for (let j = y; j < y + h; j++) for (let i = x; i < x + w; i++) this.set(i, j, c) }
  hline(x, y, n, col) { this.rect(x, y, n, 1, col) }
  vline(x, y, n, col) { this.rect(x, y, 1, n, col) }
  ellipse(cx, cy, rx, ry, col, hollow) { const c = rgba(col), RX = rx + 0.5, RY = ry + 0.5
    const inside = (i, j) => (i * i) / (RX * RX) + (j * j) / (RY * RY) <= 1
    for (let j = -Math.ceil(ry) - 1; j <= Math.ceil(ry) + 1; j++) for (let i = -Math.ceil(rx) - 1; i <= Math.ceil(rx) + 1; i++) {
      if (!inside(i, j)) continue
      if (hollow && inside(i - 1, j) && inside(i + 1, j) && inside(i, j - 1) && inside(i, j + 1)) continue
      this.set(cx + i, cy + j, c) } }
  circ(cx, cy, r, col, hollow) { this.ellipse(cx, cy, r, r, col, hollow) }
  line(x0, y0, x1, y1, col, w = 1) { const c = rgba(col); x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1)
    const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)), o = -Math.floor((w - 1) / 2)
    for (let s = 0; s <= n; s++) { const x = Math.round(x0 + (x1 - x0) * (n ? s / n : 0)), y = Math.round(y0 + (y1 - y0) * (n ? s / n : 0))
      for (let a = 0; a < w; a++) for (let b = 0; b < w; b++) this.set(x + o + a, y + o + b, c) } }
  poly(p, col) { const c = rgba(col), xs = [], ys = []; for (let k = 0; k < p.length; k += 2) { xs.push(p[k]); ys.push(p[k + 1]) }
    const y0 = Math.floor(Math.min(...ys)), y1 = Math.ceil(Math.max(...ys)), x0 = Math.floor(Math.min(...xs)), x1 = Math.ceil(Math.max(...xs)), n = xs.length
    for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
      const px = x + 0.5, py = y + 0.5; let ins = false
      for (let i = 0, j = n - 1; i < n; j = i++) if ((ys[i] > py) !== (ys[j] > py) && px < ((xs[j] - xs[i]) * (py - ys[i])) / (ys[j] - ys[i]) + xs[i]) ins = !ins
      if (!ins) { // 가장자리 픽셀도 칠한다 (뾰족한 삼각형이 사라지지 않게)
        for (let i = 0, j = n - 1; i < n; j = i++) { const ax = xs[j], ay = ys[j], bx = xs[i], by = ys[i], L = Math.hypot(bx - ax, by - ay) || 1
          const t = Math.max(0, Math.min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / (L * L))); if (Math.hypot(ax + t * (bx - ax) - x, ay + t * (by - ay) - y) < 0.5) { ins = true; break } } }
      if (ins) this.set(x, y, c) } }
  text(x, y, s, col, o = {}) { const sc = o.scale || 1; let cx = x
    for (const ch of String(s).toUpperCase()) { const g = FONT[ch] || FONT["?"]
      for (let j = 0; j < 5; j++) for (let i = 0; i < 3; i++) if (g[j * 3 + i] === "1") this.rect(cx + i * sc, y + j * sc, sc, sc, col)
      cx += 4 * sc } }
  stamp(name, x, y, o = {}) { const s = SPR[name]; if (!s) throw new Error("stamp: no sprite " + name)
    let im = s.out, w = s.ow, h = s.oh; const off = s.outline ? 1 : 0
    const flip = o.flip === "x" || o.flip === true, rot = ((o.rot || 0) % 360 + 360) % 360
    const get = (i, j) => { const k = (j * w + i) * 4; return [im[k], im[k + 1], im[k + 2], im[k + 3]] }
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      let si = flip ? w - 1 - i : i, sj = j, di = i, dj = j
      if (rot === 90) { di = h - 1 - j; dj = i } else if (rot === 180) { di = w - 1 - i; dj = h - 1 - j } else if (rot === 270) { di = j; dj = w - 1 - i }
      const c = get(si, sj); if (c[3]) this.set(x - off + di, y - off + dj, c) } }
}

// ---------------------------------------------------------------- 그리기 조각 (sprite(name, opts, circ(...), px(...)) 식)
const op = (m) => (...a) => (c) => c[m](...a)
const px = op("px"), rect = op("rect"), hline = op("hline"), vline = op("vline"), ellipse = op("ellipse"), circ = op("circ"), line = op("line"), poly = op("poly"), text = op("text"), stamp = op("stamp")

// ---------------------------------------------------------------- sprite
const SPR = {}; let count = 0
function finish(name, c, outline, write = true) {
  let out = c.d, ow = c.w, oh = c.h
  if (outline) { const oc = rgba(outline); ow = c.w + 2; oh = c.h + 2; out = new Uint8ClampedArray(ow * oh * 4)
    const A = (i, j) => i >= 0 && j >= 0 && i < c.w && j < c.h && c.d[(j * c.w + i) * 4 + 3] > 0
    for (let j = 0; j < oh; j++) for (let i = 0; i < ow; i++) { const k = (j * ow + i) * 4, si = i - 1, sj = j - 1
      if (A(si, sj)) { const s = (sj * c.w + si) * 4; out[k] = c.d[s]; out[k + 1] = c.d[s + 1]; out[k + 2] = c.d[s + 2]; out[k + 3] = c.d[s + 3] }
      else if (A(si - 1, sj) || A(si + 1, sj) || A(si, sj - 1) || A(si, sj + 1)) { out[k] = oc[0]; out[k + 1] = oc[1]; out[k + 2] = oc[2]; out[k + 3] = 255 } } }
  SPR[name] = { canvas: c, out, ow, oh, outline }
  if (write) { fs.writeFileSync(path.join(OUT, name + ".png"), png(ow, oh, out)); count++ }
}
function sprite(name, o, ...fns) {
  if (o.base) { const b = SPR[o.base]; if (!b) throw new Error("base " + o.base)
    const c = new Canvas(b.canvas.w, b.canvas.h); c.d.set(b.canvas.d)
    const sw = Object.entries(o.swap || {}).map(([a, z]) => [rgba(a), rgba(z)])
    for (let k = 0; k < c.d.length; k += 4) for (const [a, z] of sw) if (c.d[k + 3] && c.d[k] === a[0] && c.d[k + 1] === a[1] && c.d[k + 2] === a[2]) { c.d[k] = z[0]; c.d[k + 1] = z[1]; c.d[k + 2] = z[2]; break }
    for (const f of fns) f(c)
    return finish(name, c, o.outline === undefined ? b.outline : o.outline) }
  const c = new Canvas(o.w, o.h, o.bg); for (const f of fns) f(c); finish(name, c, o.outline)
}
// anim(): 첫 장면(0번 그림)만 만들어 둔다 (다른 sprite 의 base·stamp 용). scene(): 건너뜀
function anim(name, o, fn) { const c = new Canvas(o.w, o.h, o.bg); fn(c, 0); finish(name, c, o.outline, false) }
function scene() {}

// ---------------------------------------------------------------- PNG
const CRC = new Int32Array(256).map((_, n) => { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; return c })
function crc(b) { let c = -1; for (const x of b) c = CRC[(c ^ x) & 255] ^ (c >>> 8); return (c ^ -1) >>> 0 }
function chunk(t, d) { const l = Buffer.alloc(4); l.writeUInt32BE(d.length); const td = Buffer.concat([Buffer.from(t), d]); const c = Buffer.alloc(4); c.writeUInt32BE(crc(td)); return Buffer.concat([l, td, c]) }
function png(w, h, d) {
  const raw = Buffer.alloc((w * 4 + 1) * h); for (let j = 0; j < h; j++) { raw[j * (w * 4 + 1)] = 0; Buffer.from(d.buffer, d.byteOffset + j * w * 4, w * 4).copy(raw, j * (w * 4 + 1) + 1) }
  const ih = Buffer.alloc(13); ih.writeUInt32BE(w, 0); ih.writeUInt32BE(h, 4); ih[8] = 8; ih[9] = 6
  return Buffer.concat([Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]), chunk("IHDR", ih), chunk("IDAT", zlib.deflateSync(raw)), chunk("IEND", Buffer.alloc(0))])
}

// ---------------------------------------------------------------- 실행
const code = expand(entry)
new Function("pal", "sprite", "anim", "scene", "px", "rect", "hline", "vline", "ellipse", "circ", "line", "poly", "text", "stamp", code)(pal, sprite, anim, scene, px, rect, hline, vline, ellipse, circ, line, poly, text, stamp)
console.log(`${count} sprites → ${path.relative(process.cwd(), OUT)}`)
