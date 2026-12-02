// 마블 예습 2편 "엑스맨 2" 장면 그림. 1편 파일의 캐릭터·도우미를 그대로 쓴다.
include("xmen.px.js", { palette: true })

// ---------------------------------------------------------------- 새 캐릭터
// 나이트크롤러: 파란 피부, 노란 눈, 뾰족 꼬리, 순간이동 연기 (펑!)
anim("nightcrawler", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 8, by = bob(fi)
  if (fi >= 3 && fi <= 5) {                                                  // 펑! 보라 연기로 사라졌다 나타남
    const r = [0, 0, 0, 8, 12, 8][fi]
    c.ellipse(x0 + 14, 28, r + 4, r, "U"); c.ellipse(x0 + 12, 24, r, r - 2, "u"); c.ellipse(x0 + 18, 32, r - 2, r - 3, "v")
    if (fi === 4) return
  }
  c.line(x0 + 19, 40, x0 + 30, 36 + by, "B", 2); c.poly([x0 + 30, 33 + by, x0 + 34, 36 + by, x0 + 30, 39 + by], "B")  // 꼬리
  body(c, x0, by, { suit: "d", suit2: "R", arm: "d", glove: "B", legs: "d", boots: "B", belt: "R" })
  c.ellipse(x0 + 14, 15 + by, 7, 7, "B"); c.ellipse(x0 + 14, 9 + by, 7, 3, "U")
  c.px(x0 + 7, 11 + by, "B"); c.px(x0 + 21, 11 + by, "B"); c.px(x0 + 6, 10 + by, "B"); c.px(x0 + 22, 10 + by, "B")   // 뾰족 귀
  c.rect(x0 + 10, 15 + by, 3, 2, "y"); c.rect(x0 + 16, 15 + by, 3, 2, "y"); c.hline(x0 + 12, 19 + by, 4, "w")
})
// 스트라이커 대령: 군복, 회색 머리, 안경
anim("stryker", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, by = bob(fi)
  body(c, x0, by, { suit: "T", suit2: "t", arm: "T", glove: "s", legs: "T", boots: "k", belt: "J" })
  c.rect(x0 + 11, 25 + by, 6, 2, "y")                                        // 훈장
  head(c, x0, by, false); c.ellipse(x0 + 14, 9 + by, 7, 3, "W")
  c.rect(x0 + 9, 14 + by, 4, 3, "c"); c.rect(x0 + 15, 14 + by, 4, 3, "c"); c.hline(x0 + 13, 15 + by, 2, "k")   // 안경
  c.hline(x0 + 11, 19 + by, 6, "S"); c.px(x0 + 17, 18 + by, "S")              // 씨익
})
// 군인 (헬멧)
anim("soldier", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, by = bob(fi)
  body(c, x0, by, { suit: "T", suit2: null, arm: "T", glove: "k", legs: "T", boots: "k", belt: "k" })
  head(c, x0, by); c.ellipse(x0 + 14, 10 + by, 8, 5, "T"); c.hline(x0 + 6, 12 + by, 17, "k")
})
// 아이스맨: 하얀 얼음 몸, 손에서 얼음
anim("iceman", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 4, by = bob(fi)
  body(c, x0, by, { suit: "I", suit2: "i", arm: "I", glove: "i", legs: "I", boots: "c", belt: "c" })
  c.ellipse(x0 + 14, 15 + by, 7, 7, "i"); c.ellipse(x0 + 14, 9 + by, 7, 3, "I")
  c.rect(x0 + 11, 15 + by, 1, 2, "B"); c.rect(x0 + 17, 15 + by, 1, 2, "B"); c.hline(x0 + 12, 19 + by, 4, "I")
  for (let k = 0; k < [0, 1, 2, 3, 3, 3, 2, 1][fi]; k++) c.rect(x0 + 24 + k * 5, 31 - k, 4, 3, k % 2 ? "c" : "i")   // 얼음 조각
})
// 파이로: 주황 옷, 손에서 불꽃
anim("pyro", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 4, by = bob(fi)
  body(c, x0, by, { suit: "F", suit2: "o", arm: "F", glove: "k", legs: "K", boots: "k", belt: "k" })
  head(c, x0, by); c.ellipse(x0 + 14, 9 + by, 7, 3, "f")
  const fl = [2, 4, 6, 5, 7, 4, 3, 2][fi]
  c.ellipse(x0 + 27 + fl / 2, 31 + by, fl / 2 + 2, 3, "F"); c.ellipse(x0 + 26 + fl / 2, 31 + by, fl / 2, 2, "f")
})
// 쇠 발톱 부하 (검은 옷, 긴 발톱)
anim("deathstrike", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 14, by = bob(fi)
  body(c, x0, by, { suit: "d", suit2: "D", arm: "d", glove: "d", legs: "d", boots: "k", belt: "R" })
  head(c, x0, by); c.ellipse(x0 + 14, 9 + by, 8, 4, "k"); c.rect(x0 + 6, 9 + by, 3, 14, "k"); c.rect(x0 + 20, 9 + by, 3, 14, "k")
  c.hline(x0 + 12, 19 + by, 4, "R")
  const len = [6, 6, 8, 10, 10, 8, 6, 6][fi]
  for (let k = 0; k < 5; k++) c.hline(x0 + 5 - len, 30 + by + k, len, k % 2 ? "W" : "w")   // 왼손 긴 발톱
})

// ---------------------------------------------------------------- 소품
sprite("whitehouse", { w: 110, h: 50 }, rect(0, 18, 110, 32, "w"), rect(35, 6, 40, 44, "w"), poly([30, 8, 55, 0, 80, 8], "W"),
  (c) => { for (let k = 0; k < 6; k++) c.rect(38 + k * 7, 10, 2, 30, "W"); for (let k = 0; k < 4; k++) { c.rect(6 + k * 7, 24, 4, 6, "I"); c.rect(84 + k * 7, 24, 4, 6, "I") } },
  rect(50, 38, 10, 12, "B"))
sprite("church", { w: 70, h: 80 }, rect(10, 30, 50, 50, "e"), poly([5, 32, 35, 10, 65, 32], "K"), rect(30, 0, 10, 14, "e"), poly([28, 2, 35, -6, 42, 2], "K"),
  ellipse(35, 46, 10, 12, "u"), ellipse(35, 46, 6, 8, "f"), vline(35, 34, 24, "k"), hline(25, 46, 20, "k"), rect(29, 64, 12, 16, "J"))
sprite("dam", { w: 192, h: 70 }, poly([0, 0, 192, 0, 170, 70, 22, 70], "e"), (c) => { for (let k = 0; k < 8; k++) c.hline(10 + k * 2, 8 + k * 8, 172 - k * 4, "K") })
sprite("dam_crack", { base: "dam" }, line(90, 0, 96, 20, "k", 2), line(96, 20, 88, 40, "k", 2), line(88, 40, 98, 60, "k", 2))
anim("tank", { w: 40, h: 64, frames: FR, fps: 6 }, (c, fi) => {
  c.rect(4, 4, 32, 56, "c"); c.rect(6, 6, 28, 52, "n"); c.rect(0, 0, 40, 6, "e"); c.rect(0, 58, 40, 6, "e")
  c.rect(16, 18, 8, 30, "B"); c.circ(20, 14, 4, "B")                         // 물속 울버린 그림자
  for (let k = 0; k < 6; k++) c.px(8 + (k * 5) % 24, 54 - ((k * 9 + fi * 6) % 46), "i")
})
anim("cerebro", { w: 192, h: 108, frames: FR, fps: 6 }, (c, fi) => {           // 둥근 파란 방
  c.rect(0, 0, 192, 108, "z")
  for (let r = 0; r < 6; r++) c.ellipse(96, 54, 30 + r * 14 + (fi % 2), 16 + r * 8, r % 2 ? "B" : "n", true)
  c.rect(0, 84, 192, 24, "K"); c.hline(60, 84, 72, "c")
})
anim("wave", { w: 192, h: 60, frames: FR, fps: 6 }, (c, fi) => {
  for (let x = 0; x < 192; x++) { const y = Math.round(18 + Math.sin(x / 10 + fi * 0.8) * 6); c.vline(x, y, 60 - y, "n"); c.px(x, y, "i"); if (x % 7 === fi % 7) c.px(x, y + 1, "w") }
})
anim("phoenix", { w: 70, h: 40, frames: FR, fps: 6 }, (c, fi) => {
  const f = [0, 2, 4, 2, 0, -2, -4, -2][fi]
  c.poly([35, 14, 0, 4 + f, 20, 22, 35, 24, 50, 22, 70, 4 + f], fi % 2 ? "F" : "o")
  c.poly([35, 18, 10, 10 + f, 25, 22, 35, 22, 45, 22, 60, 10 + f], "f")
  c.poly([30, 22, 35, 40, 40, 22], "F"); c.circ(35, 14, 3, "O")
})
anim("cloud", { w: 120, h: 60, frames: FR, fps: 6 }, (c, fi) => {
  c.ellipse(60, 20, 50, 14, "D"); c.ellipse(36, 14, 22, 12, "e"); c.ellipse(80, 12, 26, 12, "e"); c.ellipse(60, 26, 44, 8, "K")
  for (let k = 0; k < 10; k++) c.px(20 + k * 9, 12 + (k * 5 + fi) % 14, (k + fi) % 2 ? "c" : "i")   // 얼음 알갱이
  if (fi >= 4 && fi <= 5) { const z = [60, 30, 54, 40, 64, 50, 52, 60]; for (let k = 0; k + 2 < z.length; k += 2) c.line(z[k], z[k + 1], z[k + 2], z[k + 3], fi === 4 ? "C" : "c", 2) }
})
sprite("shield", { w: 44, h: 44, outline: "k" }, circ(22, 22, 21, "r"), circ(22, 22, 16, "w"), circ(22, 22, 11, "r"), circ(22, 22, 7, "b"),
  poly([22, 16, 24, 21, 28, 21, 25, 24, 26, 28, 22, 26, 18, 28, 19, 24, 16, 21, 20, 21], "w"))
sprite("metal_ball", { w: 10, h: 10, outline: "k" }, circ(4, 4, 4, "W"), circ(3, 3, 1, "w"))

// ---------------------------------------------------------------- 긴 영상 장면 (192x108)
const TEAM6 = ["professor", "cyclops", "jean", "wolverine", "storm", "rogue"]
L("M01_intro", "z", (c) => { STARS(c, LW, LH); LOGO(c, 86, 12); c.text(100, 9, "2", "y"); FLOOR(c, LW, LH, 98) }, ...TEAM6.map((n, i) => stamp(n, -4 + i * 32, 46)))
L("M02_whitehouse", "#16203a", (c) => { NIGHT(c, LW, LH); c.rect(0, 92, LW, 16, "G"); c.hline(0, 92, LW, "g") }, stamp("whitehouse", 70, 44), stamp("nightcrawler", 16, 46))
L("M03_school", "#5a9ad8", (c) => { c.ellipse(170, 14, 8, 8, "f"); c.rect(0, 90, LW, 18, "g"); c.hline(0, 90, LW, "G") },
  stamp("mansion", 36, 30), stamp("wolverine", -2, 46), stamp("rogue", 124, 46), stamp("iceman", 150, 46))
L("M04_church", "#2a1a30", (c) => { NIGHT(c, LW, LH); FLOOR(c, LW, LH, 98) }, stamp("church", 62, 18), stamp("storm", -8, 48), stamp("jean", 20, 48), stamp("nightcrawler", 130, 48))
L("M05_stryker", "#1f2a1f", (c) => { FLOOR(c, LW, LH, 98); c.rect(0, 0, LW, 20, "T") }, stamp("soldier", 0, 48), stamp("soldier", 32, 48), stamp("stryker", 72, 46), stamp("soldier", 112, 48), stamp("soldier", 144, 48))
L("M05_tank", "#0f1a2a", (c) => { c.rect(0, 90, LW, 18, "K") }, stamp("tank", 76, 28), stamp("stryker", 120, 44))
L("M06_attack", "#101830", (c) => { NIGHT(c, LW, LH); c.rect(0, 92, LW, 16, "G") }, stamp("mansion", 36, 34), stamp("soldier", -6, 46), stamp("soldier", 20, 46), stamp("wolverine", 120, 46, { flip: "x" }))
L("M06_escape", "#101830", (c) => { NIGHT(c, LW, LH); c.rect(0, 92, LW, 16, "G") }, stamp("wolverine", 0, 46), stamp("rogue", 34, 46), stamp("iceman", 76, 46), stamp("pyro", 120, 46))
L("M07_captured", "#2a2a3a", (c) => { c.rect(0, 96, LW, 12, "K") }, stamp("cell", 120, 18), stamp("magneto", 126, 38), stamp("professor", 40, 46), stamp("soldier", -6, 46))
L("M08_breakout", "#2a2a3a", (c, fi) => { c.rect(0, 96, LW, 12, "K"); for (let k = 0; k < 8; k++) c.rect(110 + (k * 13) % 70, 20 + (k * 17 + fi * 3) % 70, 4, 3, "i") },
  stamp("magneto", 116, 28), stamp("mystique", 30, 48), (c, fi) => { const a = (fi / FR) * Math.PI * 2; c.stamp("metal_ball", 100 + Math.round(Math.cos(a) * 14), 30 + Math.round(Math.sin(a) * 6)) })
L("M09_alliance", "z", (c) => { STARS(c, LW, LH); FLOOR(c, LW, LH, 98) },
  stamp("wolverine", -4, 48), stamp("storm", 24, 48), stamp("jean", 52, 48), stamp("magneto", 104, 42), stamp("mystique", 140, 48))
L("M09_cerebro", "z", () => {}, stamp("cerebro", 0, 0), stamp("professor", 72, 38))
L("M10_dam", "#1a2a4a", (c) => { STARS(c, LW, LH) }, stamp("dam_crack", 0, 38), stamp("jet", 4, 6))
L("M10_fight", "#1a2a3a", (c) => { c.rect(0, 96, LW, 12, "e") }, stamp("cyclops", 20, 46), stamp("jean", 118, 46, { flip: "x" }))
L("M11_lab", "#0f1a2a", (c) => { c.rect(0, 90, LW, 18, "K") }, stamp("tank", 20, 28), stamp("wolverine", 70, 44), stamp("stryker", 130, 44, { flip: "x" }))
L("M11_fight", "#1a1a2a", (c) => { c.rect(0, 96, LW, 12, "K") }, stamp("wolverine", 30, 46), stamp("deathstrike", 100, 46))
L("M12_betray", "z", () => {}, stamp("cerebro", 0, 0, { swap: { n: "r", B: "M" } }), stamp("magneto", 66, 28), stamp("mystique", 120, 42))
L("M13_snow", "z", (c, fi) => { SNOW(c, fi, LW, LH) }, stamp("cerebro", 0, 0), stamp("storm", 30, 40), stamp("nightcrawler", 110, 40), (c, fi) => SNOW(c, fi + 3, LW, LH))
L("M14_flood", "#1a2a4a", (c) => { STARS(c, LW, LH) }, stamp("dam_crack", 0, 10), stamp("wave", 0, 52), stamp("jet", 100, 30))
L("M14_jean", "#1a2a4a", (c, fi) => { STARS(c, LW, LH); c.ellipse(70, 70, 30 + (fi % 3), 26, fi % 2 ? "o" : "F", true) }, stamp("wave", 0, 60), stamp("jean", 50, 44), stamp("jet", 110, 10 - (fi => 0)()))
L("M14_phoenix", "#0f1830", (c) => { STARS(c, LW, LH) }, stamp("wave", 0, 60), stamp("phoenix", 62, 40))
L("M15_end", "#5a9ad8", (c) => { c.rect(0, 90, LW, 18, "g"); c.hline(0, 90, LW, "G") }, stamp("whitehouse", 80, 40), stamp("professor", -4, 46), stamp("cyclops", 30, 46), stamp("storm", 140, 46, { flip: "x" }))
L("M16_cloud", "#2a3448", () => {}, stamp("cloud", 36, 10), (c) => { c.rect(0, 96, LW, 12, "G") })
L("M16_count", "#2a3448", (c, fi) => { c.rect(0, 96, LW, 12, "G"); const n = Math.min(3, Math.floor(fi / 2)); for (let k = 0; k <= n && k < 3; k++) c.text(120 + k * 18, 40, String(k + 1), "y", { scale: 3 }) },
  stamp("cloud", 0, 6), stamp("house_tiny", 150, 80))
sprite("house_tiny", { w: 30, h: 20 }, rect(2, 8, 26, 12, "X"), poly([0, 8, 15, 0, 30, 8], "M"), rect(12, 12, 6, 8, "J"))
L("M17_next", "z", (c) => { STARS(c, LW, LH); FLOOR(c, LW, LH, 98) }, stamp("shield", 74, 30))

// ---------------------------------------------------------------- 쇼츠 장면 (90x75 클로즈업)
for (const n of ["nightcrawler", "stryker", "jean", "magneto"]) scene("t02_" + n, { w: 90, h: 75, bg: "z" }, (c) => { STARS(c, 90, 75); FLOOR(c, 90, 75, 68) }, stamp(n, 20, 19))

// ---------------------------------------------------------------- 쇼츠 액션 v2용 재배치 (기존 캐릭터·소품만, 화면 안에 온전히)
sprite("nc_still", { base: "nightcrawler", frame: 0 })                 // 연기 없이 서 있는 나이트크롤러
L("A04_church", "#2a1a30", (c) => { NIGHT(c, LW, LH); FLOOR(c, LW, LH, 98) },
  stamp("church", 78, 18), stamp("storm", 0, 48), stamp("jean", 30, 48), stamp("nc_still", 140, 48))
L("A16_storm", "#2a3448", (c) => {
  c.rect(0, 92, LW, 16, "G"); c.hline(0, 92, LW, "g")
  for (const x of [104, 124, 168]) { c.poly([x, 92, x + 8, 66, x + 16, 92], "T"); c.rect(x + 7, 92, 2, 3, "J") }
}, stamp("cloud", 64, 2), stamp("storm", 2, 44), stamp("house_tiny", 146, 72))
