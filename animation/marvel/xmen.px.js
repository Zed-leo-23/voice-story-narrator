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
