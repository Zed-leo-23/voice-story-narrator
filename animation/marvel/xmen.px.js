// 마블 예습 1편 "엑스맨"의 엑스맨 팀 6명: 귀여운 2등신 픽셀 캐릭터 + 능력 애니메이션 (집에서 보는 팬아트용).
// 빌드: node <claude-pxl>/bin/pxl.js build animation/marvel/xmen.px.js
pal({
  k: "#1b1630", K: "#3a3350",                 // 외곽선, 진한 그림자
  s: "#f2c79a", S: "#d39a72",                 // 피부
  y: "#f4c430", Y: "#c8901c",                 // 울버린 노랑
  b: "#2f5fb8", B: "#1d3c7a", n: "#5c86d8",   // 파랑
  r: "#e23a3a", R: "#9e1f2a", p: "#ff8f8f",   // 빨강
  w: "#f4f0ff", W: "#c9c3dc",                 // 흰색, 은색
  g: "#3fae5a", G: "#22743c",                 // 초록
  h: "#5a3a22", H: "#3a2414",                 // 갈색 머리
  o: "#ff7b2e", O: "#ffd27a",                 // 주황 (진 그레이 머리, 불꽃)
  v: "#8c5ad8", V: "#c9a6ff",                 // 보라 (텔레파시)
  c: "#9fe7ff", C: "#ffffff",                 // 번개
  d: "#2b2b38", D: "#4a4a5e",                 // 검정 옷
  e: "#7a7a8a",                               // 휠체어
})

const W = 48, H = 48, FR = 8

// 공통 몸: x0 왼쪽, by 몸 흔들림. o = 색 { suit, suit2, arm, glove, legs, boots, belt }
function body(c, x0, by, o) {
  c.rect(x0 + 9, 36, 4, 8, o.legs); c.rect(x0 + 15, 36, 4, 8, o.legs)       // 다리
  c.rect(x0 + 8, 42, 5, 3, o.boots); c.rect(x0 + 15, 42, 5, 3, o.boots)     // 신발
  c.rect(x0 + 8, 23 + by, 12, 14 - by, o.suit)                              // 몸통
  if (o.suit2) c.rect(x0 + 11, 23 + by, 6, 10, o.suit2)                     // 가슴 무늬
  c.hline(x0 + 8, 34, 12, o.belt)                                           // 벨트
  c.rect(x0 + 5, 24 + by, 3, 9, o.arm); c.rect(x0 + 20, 24 + by, 3, 9, o.arm) // 팔
  c.rect(x0 + 5, 33 + by, 3, 2, o.glove); c.rect(x0 + 20, 33 + by, 3, 2, o.glove) // 손
}
// 머리 (피부 동그라미 + 눈)
function head(c, x0, by, eyes = true) {
  c.ellipse(x0 + 14, 15 + by, 7, 7, "s"); c.hline(x0 + 9, 21 + by, 10, "S")
  if (eyes) { c.rect(x0 + 11, 15 + by, 1, 2, "k"); c.rect(x0 + 17, 15 + by, 1, 2, "k") }
}
const bob = (fi) => (fi % 4 < 2 ? 0 : 1)

// 1. 울버린: 노랑·파랑 옷, 뾰족 머리, 손등에서 쇠 발톱 세 개 "철커덕!"
anim("wolverine", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 4, by = bob(fi)
  body(c, x0, by, { suit: "y", suit2: null, arm: "y", glove: "B", legs: "B", boots: "B", belt: "R" })
  c.rect(x0 + 8, 23 + by, 3, 11, "B"); c.rect(x0 + 17, 23 + by, 3, 11, "B")      // 옆 파란 무늬
  head(c, x0, by)
  c.rect(x0 + 7, 6 + by, 15, 6, "B")                                             // 마스크
  c.poly([x0 + 6, 12 + by, x0 + 3, 2 + by, x0 + 10, 8 + by], "B")                 // 뾰족 귀
  c.poly([x0 + 22, 12 + by, x0 + 25, 2 + by, x0 + 18, 8 + by], "B")
  c.rect(x0 + 10, 14 + by, 3, 2, "w"); c.rect(x0 + 16, 14 + by, 3, 2, "w")      // 하얀 눈
  c.hline(x0 + 12, 19 + by, 4, "S")                                              // 찡그린 입
  const len = [0, 0, 3, 6, 6, 6, 3, 0][fi]                                       // 발톱 길이
  for (let i = 0; i < 3; i++) { if (len) { c.hline(x0 + 23, 31 + by + i * 2, len, "W"); c.px(x0 + 23 + len, 31 + by + i * 2, "C") } }
  if (fi === 3) { c.px(x0 + 31, 24 + by, "C"); c.px(x0 + 33, 27 + by, "C") }    // 반짝
})

// 2. 사이클롭스: 파란 옷, 빨간 고글, 눈에서 빨간 빛줄기
anim("cyclops", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 2, by = bob(fi)
  body(c, x0, by, { suit: "b", suit2: "B", arm: "b", glove: "y", legs: "b", boots: "y", belt: "y" })
  head(c, x0, by, false)
  c.rect(x0 + 8, 7 + by, 13, 5, "h")                                             // 갈색 머리
  c.rect(x0 + 8, 13 + by, 13, 4, "B"); c.rect(x0 + 9, 14 + by, 11, 2, "r")       // 고글
  c.hline(x0 + 12, 19 + by, 4, "S")
  if (fi >= 2 && fi <= 5) {                                                      // 빛줄기
    const end = [0, 0, 32, 44, 47, 47, 0, 0][fi]
    c.rect(x0 + 21, 14 + by, end - x0 - 21, 2, "r"); c.hline(x0 + 21, 14 + by, end - x0 - 21, "p")
  }
})

// 3. 스톰: 검은 옷과 망토, 하얀 긴 머리, 하늘에서 번개 콰광
anim("storm", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 12, by = bob(fi)
  c.poly([x0 + 6, 23, x0 + 22, 23, x0 + 26, 44, x0 + 2, 44], "D")               // 망토
  body(c, x0, by, { suit: "d", suit2: null, arm: "d", glove: "d", legs: "d", boots: "W", belt: "W" })
  head(c, x0, by)
  c.ellipse(x0 + 14, 9 + by, 9, 4, "w"); c.rect(x0 + 5, 9 + by, 3, 16, "w"); c.rect(x0 + 20, 9 + by, 3, 16, "w") // 하얀 머리
  c.rect(x0 + 11, 15 + by, 1, 2, "k"); c.rect(x0 + 17, 15 + by, 1, 2, "k"); c.hline(x0 + 13, 19 + by, 3, "R")
  c.rect(x0 + 5, 18, 3, 6, "d"); c.rect(x0 + 20, 18, 3, 6, "d")                 // 팔 번쩍
  if (fi >= 2 && fi <= 4) {                                                      // 번개
    const zig = [3, 0, 2, 6, 0, 9, 3, 12, 1, 16]
    for (let i = 0; i + 2 < zig.length; i += 2) c.line(zig[i] + 2, zig[i + 1], zig[i + 2] + 2, zig[i + 3], fi === 3 ? "C" : "c", 2)
    for (let i = 0; i + 2 < zig.length; i += 2) c.line(zig[i] + 40, zig[i + 1], zig[i + 2] + 40, zig[i + 3], "c")
  }
  if (fi === 3) { c.px(x0 + 6, 17, "C"); c.px(x0 + 22, 17, "C") }
})

// 4. 진 그레이: 초록 옷, 주황 머리, 마음의 힘으로 돌을 둥실
anim("jean", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 2, by = bob(fi)
  body(c, x0, by, { suit: "g", suit2: "G", arm: "g", glove: "y", legs: "g", boots: "y", belt: "y" })
  head(c, x0, by)
  c.ellipse(x0 + 14, 9 + by, 9, 4, "o"); c.rect(x0 + 5, 9 + by, 3, 16, "o"); c.rect(x0 + 20, 9 + by, 3, 12, "o") // 머리
  c.rect(x0 + 11, 15 + by, 1, 2, "k"); c.rect(x0 + 17, 15 + by, 1, 2, "k"); c.hline(x0 + 13, 19 + by, 3, "R")
  c.rect(x0 + 21, 26 + by, 6, 3, "g")                                            // 앞으로 뻗은 손
  const lift = Math.round(Math.sin((fi / FR) * Math.PI * 2) * 3)
  const rx = 38, ry = 28 + lift
  c.ellipse(rx, ry, 7, 6, fi % 2 ? "V" : "v", true)                             // 텔레파시 빛
  c.ellipse(rx, ry, 4, 3, "e"); c.hline(rx - 3, ry - 2, 4, "W")                 // 돌
  c.px(x0 + 29, 27 + by, "V"); c.px(x0 + 31, 26 + by, "v")
})

// 5. 로그: 갈색 머리에 하얀 앞머리, 초록·노랑 옷, 장갑 (만지면 힘을 빌려 와!)
anim("rogue", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, by = bob(fi)
  body(c, x0, by, { suit: "g", suit2: "y", arm: "h", glove: "y", legs: "g", boots: "h", belt: "h" })
  c.rect(x0 + 7, 23 + by, 3, 10, "h"); c.rect(x0 + 18, 23 + by, 3, 10, "h")     // 갈색 재킷
  head(c, x0, by)
  c.ellipse(x0 + 14, 9 + by, 9, 4, "h"); c.rect(x0 + 5, 9 + by, 3, 16, "h"); c.rect(x0 + 20, 9 + by, 3, 16, "h")
  c.rect(x0 + 8, 6 + by, 2, 8, "w"); c.rect(x0 + 18, 6 + by, 2, 8, "w")         // 하얀 앞머리 두 가닥
  c.rect(x0 + 11, 15 + by, 1, 2, "k"); c.rect(x0 + 17, 15 + by, 1, 2, "k")
  c.hline(x0 + 12, 19 + by, 4, "R")
  // 장갑 벗고 손바닥 반짝: 힘 빌려 오기
  if (fi >= 3 && fi <= 6) { const r = fi - 2; c.ellipse(x0 + 6, 34 + by, r + 1, r + 1, "O", true); c.rect(x0 + 5, 33 + by, 3, 2, "s") }
})

// 6. 프로페서 엑스: 대머리, 양복, 휠체어, 머리에서 보라색 마음의 고리
anim("professor", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, by = 6
  // 텔레파시 고리 (손가락을 관자놀이에)
  c.rect(x0 + 20, 13, 2, 3, "s")
  const r = (fi % 4) * 4 + 3
  c.ellipse(x0 + 14, 14, r + 6, r, fi < 4 ? "v" : "V", true)
  if (fi % 4 > 0) c.ellipse(x0 + 14, 14, r + 2, Math.max(1, r - 4), "V", true)
  c.circ(x0 + 8, 40, 6, "e"); c.circ(x0 + 8, 40, 4, "K"); c.circ(x0 + 8, 40, 1, "W")   // 바퀴
  c.circ(x0 + 22, 43, 3, "e")
  c.rect(x0 + 18, 22, 4, 16, "e")                                                // 등받이
  c.rect(x0 + 7, 30, 15, 4, "e")                                                 // 의자
  c.rect(x0 + 9, 22, 10, 9, "D"); c.rect(x0 + 13, 22, 2, 6, "w"); c.px(x0 + 13, 23, "R") // 양복, 셔츠, 넥타이
  c.rect(x0 + 6, 30, 9, 4, "D"); c.rect(x0 + 5, 33, 3, 9, "D"); c.rect(x0 + 4, 41, 5, 2, "k") // 앉은 다리
  c.rect(x0 + 7, 26, 3, 6, "D"); c.rect(x0 + 6, 31, 3, 2, "s")
  c.ellipse(x0 + 14, 14, 7, 7, "s"); c.hline(x0 + 9, 20, 10, "S")              // 대머리 머리
  c.px(x0 + 10, 9, "C"); c.px(x0 + 11, 8, "C")                                  // 반짝 머리
  c.rect(x0 + 11, 14, 1, 2, "k"); c.rect(x0 + 16, 14, 1, 2, "k"); c.hline(x0 + 12, 18, 4, "S")
  void by
})

// 팀 사진: 여섯 명이 한 줄로, 위에 X 마크
const TEAM = ["professor", "cyclops", "jean", "wolverine", "storm", "rogue"]
scene("xmen_team", { w: 312, h: 78, bg: "#2a2240" }, (c) => {
  c.rect(0, 66, 312, 12, "K"); c.hline(0, 66, 312, "e")                         // 바닥
  // 엑스맨 마크: 동그라미 안의 X
  c.ellipse(156, 9, 8, 8, "r"); c.ellipse(156, 9, 6, 6, "y")
  c.line(151, 4, 161, 14, "r", 2); c.line(161, 4, 151, 14, "r", 2)
  c.text(124, 6, "X-MEN", "y", { align: "r" }); c.text(188, 6, "X-MEN", "y")
}, ...TEAM.map((n, i) => stamp(n, 2 + i * 51, 18)))

// 아이용 미리보기 GIF는 build가 out/ 에 써 준다 (anim마다 하나, 장면 하나)

// ================================================================ 쇼츠 1편용 추가 그림
pal({ m: "#c0283c", M: "#7a1830", u: "#6a3aa0", U: "#432470", q: "#7fc8a0", Q: "#4c8c74", f: "#ffcf4a", F: "#ff8a2a", z: "#141024" })

// 매그니토: 빨간 투구와 옷, 보라 망토, 주위를 도는 쇠 조각
anim("magneto", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, fl = [0, -1, -2, -2, -1, 0, 1, 1][fi]                    // 둥실 떠 있기
  c.poly([x0 + 6, 22 + fl, x0 + 22, 22 + fl, x0 + 27, 43 + fl, x0 + 1, 43 + fl], "u")   // 망토
  c.rect(x0 + 9, 36 + fl, 4, 7, "M"); c.rect(x0 + 15, 36 + fl, 4, 7, "M")
  c.rect(x0 + 8, 23 + fl, 12, 14, "m"); c.rect(x0 + 12, 24 + fl, 4, 4, "M")
  c.rect(x0 + 5, 18 + fl, 3, 9, "m"); c.rect(x0 + 20, 18 + fl, 3, 9, "m")  // 두 팔 번쩍
  c.rect(x0 + 5, 16 + fl, 3, 2, "u"); c.rect(x0 + 20, 16 + fl, 3, 2, "u")
  c.ellipse(x0 + 14, 14 + fl, 8, 8, "m"); c.rect(x0 + 6, 14 + fl, 17, 2, "M")  // 투구
  c.rect(x0 + 9, 13 + fl, 10, 8, "s"); c.rect(x0 + 11, 15 + fl, 1, 2, "k"); c.rect(x0 + 17, 15 + fl, 1, 2, "k")
  c.hline(x0 + 11, 13 + fl, 3, "k"); c.hline(x0 + 15, 13 + fl, 3, "k")       // 찡그린 눈썹
  c.hline(x0 + 12, 19 + fl, 4, "R")
  for (let i = 0; i < 3; i++) {                                              // 도는 쇠 조각
    const a = (fi / FR + i / 3) * Math.PI * 2
    const x = Math.round(x0 + 14 + Math.cos(a) * 19), y = Math.round(26 + fl + Math.sin(a) * 8)
    c.rect(x, y, 3, 2, "W"); c.px(x, y, "w")
  }
})

// 백호랑이: 하얀 털에 검은 줄무늬, 꼬리 살랑
anim("white_tiger", { w: 46, h: 28, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const t = [0, 1, 2, 1, 0, -1, -2, -1][fi]
  c.ellipse(22, 16, 13, 6, "w")                                              // 몸
  c.rect(12, 18, 4, 8, "w"); c.rect(17, 19, 3, 7, "W"); c.rect(26, 19, 3, 7, "W"); c.rect(31, 18, 4, 8, "w") // 다리
  c.ellipse(37, 10, 6, 5, "w"); c.px(33, 5, "w"); c.px(41, 5, "w"); c.rect(33, 4, 2, 2, "w"); c.rect(40, 4, 2, 2, "w") // 머리, 귀
  c.px(36, 9, "b"); c.px(40, 9, "b"); c.px(38, 12, "p"); c.hline(37, 13, 3, "W")  // 파란 눈, 코
  for (const x of [14, 19, 24, 29]) { c.vline(x, 11, 4, "k"); c.px(x + 1, 15, "k") }  // 줄무늬
  c.vline(36, 6, 2, "k"); c.vline(39, 6, 2, "k")
  c.line(9, 14, 3, 8 + t, "w", 2); c.px(3, 8 + t, "k"); c.px(4, 8 + t, "k")  // 꼬리
})

// 자유의 여신상 (초록 실루엣, 횃불 불꽃이 일렁)
anim("liberty", { w: 34, h: 96, frames: FR, fps: 6 }, (c, fi) => {
  c.rect(6, 78, 22, 18, "Q"); c.rect(4, 74, 26, 5, "q")                     // 받침
  c.poly([9, 74, 25, 74, 22, 36, 12, 36], "q")                              // 옷자락
  c.rect(13, 30, 8, 8, "q"); c.ellipse(17, 26, 4, 4, "q")                   // 어깨, 얼굴
  for (let i = 0; i < 5; i++) c.line(17, 23, 11 + i * 3, 17, "q")           // 왕관 뾰족
  c.rect(21, 8, 3, 24, "q"); c.rect(20, 4, 5, 4, "Q")                       // 든 팔, 횃불
  c.ellipse(22, 2 + (fi % 2), 2, 2, fi % 2 ? "f" : "F")
  c.rect(10, 42, 5, 8, "Q")                                                  // 책
})

// ---- 쇼츠 장면들 (장면마다 크기가 달라서 영상에서 1080 폭에 맞게 키운다)
const STARS = (c, w, h) => { for (let i = 0; i < 26; i++) c.px((i * 37 + 11) % w, (i * 53 + 7) % Math.round(h * 0.6), i % 3 ? "K" : "W") }
const FLOOR = (c, w, h, y) => { c.rect(0, y, w, h - y, "K"); c.hline(0, y, w, "e") }
const LOGO = (c, x, y) => { c.ellipse(x, y, 8, 8, "r"); c.ellipse(x, y, 6, 6, "y"); c.line(x - 5, y - 5, x + 5, y + 5, "r", 2); c.line(x + 5, y - 5, x - 5, y + 5, "r", 2) }

// 1) 오프닝: 로고 + 팀 (6명, 3+3)
scene("s01_intro", { w: 180, h: 150, bg: "z" }, (c) => { STARS(c, 180, 150); LOGO(c, 90, 12); FLOOR(c, 180, 150, 140) },
  ...["professor", "cyclops", "jean"].map((n, i) => stamp(n, 15 + i * 52, 32)),
  ...["wolverine", "storm", "rogue"].map((n, i) => stamp(n, 15 + i * 52, 88)))
// 2) 한 명씩 크게 (90x75)
for (const n of ["cyclops", "storm", "jean", "wolverine"]) {
  scene("s02_" + n, { w: 90, h: 75, bg: "z" }, (c) => { STARS(c, 90, 75); FLOOR(c, 90, 75, 68) }, stamp(n, 20, 19))
}
// 3) 프로페서 엑스 vs 매그니토
scene("s03_rivals", { w: 120, h: 75, bg: "z" }, (c) => { STARS(c, 120, 75); FLOOR(c, 120, 75, 68)
  c.text(60, 36, "VS", "y", { align: "c" }) },
  stamp("professor", 2, 19), stamp("magneto", 66, 15))
// 4) 자유의 여신상 대결
scene("s04_battle", { w: 180, h: 150, bg: "z" }, (c) => { STARS(c, 180, 150); c.rect(0, 128, 180, 22, "B"); c.hline(0, 128, 180, "n") },
  stamp("liberty", 72, 34), stamp("magneto", 62, -4),
  stamp("cyclops", -2, 82), stamp("wolverine", 30, 82), stamp("storm", 98, 82), stamp("jean", 136, 82))
// 5) 과학 한 스푼: 백호랑이
scene("s05_science", { w: 90, h: 75, bg: "#20304a" }, (c) => {
  c.rect(0, 52, 90, 23, "G"); c.hline(0, 52, 90, "g")
  c.ellipse(76, 12, 6, 6, "f")
  c.text(4, 4, "DNA", "c")
}, stamp("white_tiger", 20, 28))
// 6) 마무리: 팀 한 줄
scene("s06_outro", { w: 180, h: 150, bg: "z" }, (c) => { STARS(c, 180, 150); LOGO(c, 90, 12); FLOOR(c, 180, 150, 140) },
  ...["professor", "cyclops", "jean"].map((n, i) => stamp(n, 15 + i * 52, 32)),
  ...["wolverine", "storm", "rogue"].map((n, i) => stamp(n, 15 + i * 52, 88)), stamp("magneto", 130, -2, { flip: "x" }))

// ================================================================ 긴 영상 1편용 (가로 192x108 장면 → 10배 = 1920x1080)
pal({ i: "#e8f4ff", I: "#9fb8d8", j: "#6b4a2a", J: "#3f2a18", x: "#b8864a", X: "#8a6030", a: "#ff9ec4", A: "#d86a9a", t: "#3c7a3c", T: "#25502a" })
const LW = 192, LH = 108

// 마을 사람 (회색 옷) / 남자아이
anim("person", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, by = bob(fi)
  body(c, x0, by, { suit: "e", suit2: null, arm: "e", glove: "s", legs: "K", boots: "k", belt: "K" })
  head(c, x0, by); c.ellipse(x0 + 14, 9 + by, 8, 3, "J")
  c.hline(x0 + 12, 19 + by, 4, "S")
})
sprite("person_scared", { base: "person", frame: 0 }, (c) => { c.rect(17, 2, 2, 6, "y"); c.px(17, 9, "y") })   // 놀란 ! 표시
sprite("boy", { base: "person", frame: 0, swap: { e: "n" } })

// 세이버투스: 덩치 크고 털북숭이, 노란 갈기
anim("sabretooth", { w: 56, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 12, by = bob(fi)
  c.rect(x0 + 7, 34, 6, 10, "j"); c.rect(x0 + 17, 34, 6, 10, "j")
  c.rect(x0 + 5, 20 + by, 20, 16, "j"); c.rect(x0 + 9, 21 + by, 12, 12, "x")
  c.rect(x0 + 1, 21 + by, 4, 12, "j"); c.rect(x0 + 25, 21 + by, 4, 12, "j")
  for (let k = 0; k < 3; k++) { c.px(x0 + 1 + k, 33 + by, "W"); c.px(x0 + 26 + k, 33 + by, "W") }   // 손톱
  c.ellipse(x0 + 15, 12 + by, 9, 8, "x"); c.ellipse(x0 + 15, 13 + by, 6, 6, "s")   // 갈기, 얼굴
  c.rect(x0 + 12, 11 + by, 2, 2, "y"); c.rect(x0 + 17, 11 + by, 2, 2, "y")
  c.hline(x0 + 12, 17 + by, 6, "k"); c.px(x0 + 13, 18 + by, "w"); c.px(x0 + 16, 18 + by, "w")   // 송곳니
})

// 미스틱: 파란 피부, 빨간 머리, 노란 눈
anim("mystique", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 10, by = bob(fi)
  body(c, x0, by, { suit: "b", suit2: "B", arm: "b", glove: "b", legs: "b", boots: "B", belt: "B" })
  c.ellipse(x0 + 14, 15 + by, 7, 7, "b"); c.ellipse(x0 + 14, 9 + by, 8, 4, "r"); c.rect(x0 + 6, 9 + by, 3, 12, "r")
  c.rect(x0 + 11, 15 + by, 2, 1, "y"); c.rect(x0 + 16, 15 + by, 2, 1, "y"); c.hline(x0 + 12, 19 + by, 4, "B")
  if (fi === 4 || fi === 5) c.ellipse(x0 + 14, 26, 12, 16, "V", true)          // 변신 반짝
})

// 두꺼비 돌연변이: 초록 얼굴, 긴 혀
anim("toad", { w: W, h: H, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const x0 = 6, by = bob(fi)
  body(c, x0, by, { suit: "j", suit2: null, arm: "j", glove: "t", legs: "J", boots: "k", belt: "J" })
  c.ellipse(x0 + 14, 15 + by, 8, 6, "t"); c.rect(x0 + 9, 11 + by, 3, 3, "y"); c.rect(x0 + 17, 11 + by, 3, 3, "y")
  c.hline(x0 + 9, 18 + by, 11, "T")
  const tl = [0, 0, 6, 14, 18, 10, 0, 0][fi]; if (tl) c.rect(x0 + 21, 18 + by, tl, 2, "a")
})

// 트럭
sprite("truck", { w: 64, h: 34, outline: "k" },
  rect(0, 8, 40, 18, "M"), rect(40, 2, 22, 24, "m"), rect(44, 5, 13, 9, "c"), rect(58, 18, 6, 4, "f"),
  circ(12, 27, 6, "K"), circ(12, 27, 2, "W"), circ(50, 27, 6, "K"), circ(50, 27, 2, "W"))
// 기차 (두 칸)
sprite("train", { w: 150, h: 34, outline: "k" }, (c) => {
  for (const x of [0, 76]) { c.rect(x, 2, 72, 26, "n"); c.hline(x, 10, 72, "B"); for (let k = 0; k < 5; k++) c.rect(x + 5 + k * 14, 4, 10, 6, "c")
    c.circ(x + 12, 30, 4, "K"); c.circ(x + 60, 30, 4, "K") }
})
// 엑스맨 비행기 (까만 제트기)
sprite("jet", { w: 80, h: 30, outline: "k" },
  poly([0, 18, 60, 10, 80, 16, 60, 22], "d"), poly([20, 15, 45, 0, 52, 0, 40, 15], "D"), poly([20, 19, 45, 30, 52, 30, 40, 19], "D"),
  rect(58, 13, 10, 3, "c"), rect(0, 15, 6, 6, "F"))
// 학교 건물 (큰 저택)
sprite("mansion", { w: 120, h: 60 },
  rect(0, 20, 120, 40, "X"), poly([0, 20, 60, 0, 120, 20], "M"), rect(50, 38, 20, 22, "J"),
  (c) => { for (let r = 0; r < 2; r++) for (let k = 0; k < 8; k++) if (k < 3 || k > 4) c.rect(6 + k * 14, 25 + r * 16, 8, 9, (k + r) % 3 ? "f" : "O") },
  rect(56, 6, 8, 8, "y"), rect(58, 8, 4, 4, "r"))
// 투명 플라스틱 감옥
sprite("cell", { w: 70, h: 80 }, (c) => {
  c.rect(0, 0, 70, 80, "I"); c.rect(3, 3, 64, 74, "i"); c.rect(0, 74, 70, 6, "W")
  for (let k = 0; k < 4; k++) c.line(10 + k * 14, 8, 4 + k * 14, 20, "w")
})
// 체스판
sprite("chess", { w: 20, h: 12 }, (c) => {
  c.rect(0, 8, 20, 4, "j"); for (let k = 0; k < 5; k++) c.rect(k * 4, 6, 4, 2, k % 2 ? "k" : "w")
  c.rect(3, 2, 2, 4, "w"); c.rect(14, 1, 2, 5, "k")
})
// 자유의 여신상 위 기계 (빙글 도는 고리)
anim("machine", { w: 40, h: 30, frames: FR, fps: 6 }, (c, fi) => {
  c.rect(16, 14, 8, 14, "e"); c.rect(12, 26, 16, 4, "K")
  const r = 6 + (fi % 4) * 4
  c.ellipse(20, 12, r, Math.max(2, r / 3), fi % 2 ? "c" : "V", true); c.circ(20, 12, 3, "C")
})
// 우파루파 (분홍 도롱뇽), 아가미 살랑
anim("axolotl", { w: 50, h: 24, frames: FR, fps: 6, outline: "k" }, (c, fi) => {
  const t = [0, 1, 1, 0, 0, -1, -1, 0][fi]
  c.ellipse(22, 14, 14, 5, "a"); c.ellipse(38, 12, 7, 6, "a")
  c.poly([8, 14, 0, 10 + t, 0, 18 + t], "A")
  for (const y of [5, 9, 13]) { c.line(34, y + 2, 30, y - 1 + t, "A"); c.line(42, y + 2, 46, y - 1 - t, "A") }
  c.px(36, 11, "k"); c.px(41, 11, "k"); c.hline(37, 15, 3, "A")
  c.rect(14, 18, 3, 4, "a"); c.rect(28, 18, 3, 4, "a")
})
// 디엔에이 나선 (빙글빙글)
anim("dna", { w: 40, h: 70, frames: FR, fps: 6 }, (c, fi) => {
  for (let y = 0; y < 70; y += 2) {
    const a = y / 9 + (fi / FR) * Math.PI * 2, x1 = Math.round(20 + Math.sin(a) * 12), x2 = Math.round(20 - Math.sin(a) * 12)
    if (y % 6 === 0) c.hline(Math.min(x1, x2), y, Math.abs(x1 - x2), Math.cos(a) > 0 ? "f" : "a")
    c.rect(x1, y, 2, 2, Math.cos(a) > 0 ? "c" : "n"); c.rect(x2, y, 2, 2, Math.cos(a) > 0 ? "n" : "c")
  }
})
// 오토바이 탄 울버린 (떠나는 길)
sprite("bike", { w: 50, h: 26, outline: "k" }, circ(9, 19, 6, "K"), circ(9, 19, 2, "W"), circ(40, 19, 6, "K"), circ(40, 19, 2, "W"),
  poly([9, 18, 22, 10, 36, 10, 40, 18], "d"), rect(34, 6, 3, 6, "W"), rect(18, 8, 12, 3, "R"))

// 배경 도우미
const SNOW = (c, fi, w, h) => { for (let k = 0; k < 60; k++) c.px((k * 37 + fi * (k % 3 + 1)) % w, (k * 23 + fi * 4) % h, k % 4 ? "i" : "I") }
const NIGHT = (c, w, h) => { STARS(c, w, h) }
const SEA = (c, y) => { c.rect(0, y, LW, LH - y, "B"); for (let k = 0; k < 12; k++) c.hline((k * 29) % LW, y + 3 + (k * 7) % (LH - y - 3), 6, "n") }
const SNOWGROUND = (c, y) => { c.rect(0, y, LW, LH - y, "i"); c.hline(0, y, LW, "w") }
const TREES = (c, y) => { for (let k = 0; k < 9; k++) { const x = k * 23 + 4; c.poly([x, y, x + 8, y - 26, x + 16, y], "T"); c.rect(x + 7, y, 2, 4, "J") } }
const L = (name, bg, draw, ...items) => scene(name, { w: LW, h: LH, bg, frames: FR, fps: 6 }, draw, ...items)

L("L01_intro", "z", (c) => { STARS(c, LW, LH); LOGO(c, 96, 12); FLOOR(c, LW, LH, 98) },
  ...["professor", "cyclops", "jean", "wolverine", "storm", "rogue"].map((n, i) => stamp(n, -4 + i * 32, 46)))
L("L02_mutants", "#2a2240", (c) => { STARS(c, LW, LH); FLOOR(c, LW, LH, 98) },
  stamp("person_scared", 0, 48), stamp("person_scared", 30, 48), stamp("person", 58, 48, { flip: "x" }),
  stamp("cyclops", 100, 48), stamp("jean", 146, 48))
L("L03_rogue", "#3a4a6a", (c, fi) => { SNOWGROUND(c, 94); SNOW(c, fi, LW, LH) },
  stamp("rogue", 40, 44), stamp("boy", 100, 44), (c, fi) => { c.ellipse(100, 70, 14, 14, fi % 2 ? "V" : "v", true) })
L("L04_bar", "#1c2440", (c, fi) => { NIGHT(c, LW, LH); c.rect(110, 34, 70, 60, "X"); c.rect(120, 50, 14, 14, "f"); c.rect(150, 50, 14, 14, "f"); c.poly([106, 34, 145, 18, 184, 34], "M")
  SNOWGROUND(c, 94); SNOW(c, fi, LW, LH) },
  stamp("truck", 4, 64), stamp("wolverine", 64, 44), stamp("rogue", 96, 44))
L("L05_sabretooth", "#16203a", (c, fi) => { NIGHT(c, LW, LH); TREES(c, 92); SNOWGROUND(c, 94); SNOW(c, fi, LW, LH) },
  stamp("sabretooth", 70, 44), stamp("wolverine", 30, 46), stamp("cyclops", 0, 46), stamp("storm", 140, 46, { flip: "x" }))
L("L06_school", "#5a9ad8", (c) => { c.ellipse(170, 14, 8, 8, "f"); c.rect(0, 90, LW, 18, "g"); c.hline(0, 90, LW, "G") },
  stamp("mansion", 36, 30), stamp("professor", 0, 52), stamp("jean", 150, 46), stamp("cyclops", 124, 46))
L("L07_brotherhood", "#2a1630", (c) => { STARS(c, LW, LH); FLOOR(c, LW, LH, 98) },
  stamp("magneto", 70, 40), stamp("mystique", 20, 48), stamp("sabretooth", 112, 46), stamp("toad", 150, 48))
L("L08_plan", "#1a2a4a", (c) => { STARS(c, LW, LH); SEA(c, 86)
  for (const x of [8, 140]) { c.rect(x, 78, 40, 8, "W"); c.rect(x + 10, 70, 18, 8, "w"); c.vline(x + 20, 60, 10, "e") } },
  stamp("liberty", 80, 2), stamp("machine", 77, -6))
L("L09_train", "#203040", (c) => { NIGHT(c, LW, LH); c.rect(0, 96, LW, 12, "K"); c.hline(0, 97, LW, "W") },
  stamp("train", 20, 64), stamp("magneto", 130, 6), stamp("wolverine", 70, 10, { flip: "x" }))
L("L10_jet", "#1a2a4a", (c, fi) => { STARS(c, LW, LH); SEA(c, 92); for (let k = 0; k < 6; k++) c.hline((k * 41 + fi * 12) % LW, 20 + k * 9, 10, "I") },
  stamp("jet", 20, 40), stamp("liberty", 150, 8))
L("L11_top", "#1a2040", (c) => { STARS(c, LW, LH); c.rect(60, 70, 72, 38, "q"); c.hline(60, 70, 72, "Q") },
  stamp("machine", 76, 34), stamp("wolverine", 24, 24), stamp("cyclops", 126, 24, { flip: "x" }), stamp("magneto", 140, -6))
L("L12_heal", "#1a2040", (c, fi) => { STARS(c, LW, LH); FLOOR(c, LW, LH, 96); c.ellipse(96, 84, 26 + (fi % 4), 10, fi % 2 ? "O" : "f", true) },
  stamp("rogue", 70, 52), stamp("wolverine", 104, 48, { flip: "x" }))
L("L13_prison", "#2a2a3a", (c) => { c.rect(0, 96, LW, 12, "K") },
  stamp("cell", 100, 18), stamp("magneto", 106, 38), stamp("professor", 20, 46), stamp("chess", 78, 84))
L("L14_leave", "#3a4a6a", (c, fi) => { SNOWGROUND(c, 88); for (let k = 0; k < 7; k++) c.poly([k * 30, 88, k * 30 + 18, 54, k * 30 + 36, 88], "I"); SNOW(c, fi, LW, LH) },
  stamp("bike", 110, 66), stamp("wolverine", 112, 26), stamp("rogue", 20, 44))
L("L15_dna", "#14243a", (c) => { STARS(c, LW, LH); c.text(96, 6, "DNA", "c", { align: "c" }) }, stamp("dna", 76, 22))
L("L15_tiger", "#20304a", (c) => { c.ellipse(170, 14, 8, 8, "f"); c.rect(0, 80, LW, 28, "G"); c.hline(0, 80, LW, "g") }, stamp("white_tiger", 70, 54))
L("L15_axolotl", "#1d4a6a", (c, fi) => { for (let k = 0; k < 10; k++) c.circ((k * 31) % LW, (k * 17 + 90 - fi * 3 + 108) % 108, 1, "c"); c.rect(0, 96, LW, 12, "x") }, stamp("axolotl", 70, 50))
L("L16_outro", "z", (c) => { STARS(c, LW, LH); LOGO(c, 96, 12); FLOOR(c, LW, LH, 98) },
  ...["professor", "cyclops", "jean", "wolverine", "storm", "rogue"].map((n, i) => stamp(n, -4 + i * 32, 46)))
