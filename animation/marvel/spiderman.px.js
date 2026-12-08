// 마블 예습 9편 "스파이더맨: 노 웨이 홈" — 새 인물(48x48 몸 틀, captain.px.js 의 fig/mk)과 배경(192x108).
// 아이용: 다치는 모습·무기 없음. 맞으면 별, 악당은 '고쳐져서' 웃는 얼굴로. 메이 숙모 장면은 조용하게(쓰러지는 모습 없이 하트·눈물).
// 옷·소품 고정표 (60컷 대조 기준):
//   피터=빨강 몸·파랑 다리·검은 거미 + 갈색 머리 / 첫째 형님=짙은 빨강·남색 + 은빛 거미줄 무늬·은빛 작은 눈 / 둘째 형님=밝은 빨강·하늘색 + 큰 흰 눈
//   문어 박사=초록 코트·둥근 검은 안경·쇠 다리 4개 / 그린 고블린=초록 갑옷·보라 주머니·노란 눈 / 일렉트로=검은 옷·가슴 노란 번개
//   샌드맨=초록·갈색 줄무늬 티 / 리자드=초록 피부·흰 가운·꼬리 / 네드=주황 티·검은 머리 / 엠제이=검은 재킷·검은 곱슬머리
//   메이 숙모=하늘빛 카디건·갈색 긴 머리 / 해피=검은 양복·흰 셔츠 / 노먼=보라 재킷·은발
include("endgame.px.js", { palette: true })

// ---------------------------------------------------------------- 스파이더맨 셋
const humanFace = (hair) => (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, hair); c.rect(hx - 7, hy - 4, 2, 4, hair); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") }
mk("ptr", { ...SPIDER, face: humanFace("h") })                                                         // 가면 벗은 피터 (거미 옷)
sprite("ptr_web", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SPIDER, face: humanFace("h"), front: "punch", back: "back", stride: 1, deco: web }))
mk("ptc", { suit: "n", arm: "n", glove: "s", legs: "B", boots: "w", belt: "n", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 5, "b") }, face: humanFace("h") })   // 평상복 피터 (하늘색 후드)
sprite("ptc_sad", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { suit: "n", arm: "n", glove: "s", legs: "B", boots: "w", belt: "n", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 5, "b") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 7, hy - 4, 2, 4, "h"); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 2, hy + 1, 2, "k"); c.px(hx - 3, hy + 3, "c"); c.hline(hx - 1, hy + 5, 3, "S") } }))
sprite("spd_sad", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SPIDER, face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 7, hy - 4, 2, 4, "h"); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 2, hy + 1, 2, "k"); c.px(hx - 3, hy + 3, "c"); c.hline(hx - 1, hy + 5, 3, "S") } }))
// 첫째 형님: 짙은 빨강, 남색 다리, 은빛 거미줄 무늬, 작은 은빛 눈
const SP2 = { suit: "R", arm: "R", glove: "R", legs: "B", boots: "R", belt: "R", thin: true,
  chest: (c, x0) => { c.line(x0 + 10, 24, x0 + 18, 32, "W"); c.line(x0 + 18, 24, x0 + 10, 32, "W"); c.vline(x0 + 14, 24, 9, "W"); c.rect(x0 + 13, 27, 3, 3, "k") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "R"); c.line(hx, hy - 7, hx, hy + 6, "W"); c.line(hx - 7, hy, hx + 7, hy, "W"); c.rect(hx - 5, hy - 2, 3, 3, "W"); c.rect(hx + 3, hy - 2, 3, 3, "W") } }
mk("sp2", SP2)
sprite("sp2_web", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SP2, front: "punch", back: "back", stride: 1, deco: web }))
// 둘째 형님: 밝은 빨강, 하늘색 옆선·다리, 아주 큰 흰 눈
const SP3 = { suit: "r", arm: "n", glove: "r", legs: "n", boots: "r", belt: "r", thin: true,
  chest: (c, x0) => { c.rect(x0 + 11, 25, 7, 5, "k"); c.line(x0 + 10, 24, x0 + 11, 25, "k"); c.line(x0 + 18, 24, x0 + 17, 25, "k"); c.px(x0 + 14, 31, "k") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.rect(hx - 6, hy - 3, 5, 5, "k"); c.rect(hx + 2, hy - 3, 5, 5, "k"); c.rect(hx - 5, hy - 2, 3, 3, "w"); c.rect(hx + 3, hy - 2, 3, 3, "w") } }
mk("sp3", SP3)
sprite("sp3_web", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SP3, front: "punch", back: "back", stride: 1, deco: web }))
sprite("sp3_hold", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SP3, front: "punch", back: "fwd", stride: 1 }))       // 피터를 꽉 붙잡아 말림

// ---------------------------------------------------------------- 문어 박사: 초록 코트, 둥근 검은 안경, 등에 쇠 다리 네 개 (끝에 집게)
const OCK = { suit: "G", arm: "G", glove: "k", legs: "j", boots: "k", belt: "J", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "t"); c.vline(x0 + 14, 24, 9, "w") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 7, hy - 4, 2, 6, "h"); c.circ(hx - 3, hy, 2, "d"); c.circ(hx + 3, hy, 2, "d"); c.hline(hx - 1, hy, 2, "e"); c.hline(hx - 1, hy + 4, 3, "S") } }
const OCK_CALM = { ...OCK, face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 7, hy - 4, 2, 6, "h"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } }
function tentacles(c, mode) {         // mode: up(번쩍) | out(옆으로 뻗음) | down(편히 늘어짐)
  const P = { up: [[14, 26, 6, 10, 4, 2], [16, 26, 12, 6, 14, 0], [30, 26, 36, 8, 42, 4], [28, 26, 40, 14, 46, 12]],
              out: [[14, 27, 6, 22, 1, 16], [16, 28, 6, 34, 1, 30], [30, 27, 40, 22, 46, 18], [30, 29, 40, 34, 46, 32]],
              down: [[15, 30, 9, 38, 6, 45], [17, 31, 13, 40, 12, 45], [29, 31, 35, 40, 36, 45], [30, 30, 39, 38, 42, 45]] }[mode]
  for (const [x0, y0, x1, y1, x2, y2] of P) { c.line(x0, y0, x1, y1, "W", 2); c.line(x1, y1, x2, y2, "W", 2); c.circ(x2, y2, 2, "e"); c.px(x2, y2, "r") }
}
function ockPose(name, mode, extra, calm) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { tentacles(c, mode); fig(c, { ...(calm ? OCK_CALM : OCK), ...extra }) }) }
ockPose("ock_s", "out", {}); ockPose("ock_t", "out", { front: "fwd" }); ockPose("ock_u", "up", { front: "up" })
ockPose("ock_w1", "out", { stride: 1, back: "fwd", front: "back" }); ockPose("ock_w2", "out", { stride: -1, back: "back", front: "fwd" })
ockPose("ock_calm", "down", {}, true); ockPose("ock_calm_t", "down", { front: "fwd" }, true); ockPose("ock_help", "up", { front: "up" }, true)

// ---------------------------------------------------------------- 그린 고블린 (+ 착한 노먼 아저씨)
const GOB = { suit: "g", arm: "g", glove: "u", legs: "g", boots: "u", belt: "u", chest: (c, x0) => { c.rect(x0 + 9, 30, 4, 4, "u"); c.rect(x0 + 15, 30, 4, 4, "u"); c.hline(x0 + 9, 24, 10, "G") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "G"); c.poly([hx - 7, hy - 2, hx - 11, hy - 6, hx - 6, hy - 5], "G"); c.poly([hx + 7, hy - 2, hx + 11, hy - 6, hx + 6, hy - 5], "G")
    c.poly([hx - 5, hy - 2, hx - 1, hy, hx - 5, hy + 1], "f"); c.poly([hx + 5, hy - 2, hx + 1, hy, hx + 5, hy + 1], "f"); c.hline(hx - 3, hy + 4, 7, "k") } }
const GOB_GRIN = { ...GOB, face: (c, hx, hy) => { GOB.face(c, hx, hy); c.rect(hx - 3, hy + 3, 7, 2, "k"); for (let k = 0; k < 3; k++) c.px(hx - 2 + k * 2, hy + 3, "w") } }
mk("gob", GOB); sprite("gob_laugh", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...GOB_GRIN, front: "up", back: "up" }))
const glider = (c) => { c.rect(10, 44, 28, 3, "D"); c.poly([10, 44, 4, 41, 10, 47], "e"); c.poly([38, 44, 44, 41, 38, 47], "e"); c.px(24, 47, "f") }
sprite("gob_fly", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...GOB_GRIN, front: "fwd" }); glider(c) })
sprite("gob_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...GOB, stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "G"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "f"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "f"); c.hline(hx - 2, hy + 4, 5, "k") } }))
mk("nor", { suit: "u", arm: "u", glove: "s", legs: "d", boots: "k", belt: "U", chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 7, "w") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "W"); c.rect(hx - 7, hy - 4, 2, 4, "W"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } })

// ---------------------------------------------------------------- 일렉트로 · 샌드맨 · 리자드
const bolt = (c, x0) => { c.line(x0 + 15, 23, x0 + 12, 28, "f", 2); c.line(x0 + 12, 28, x0 + 16, 28, "f", 2); c.line(x0 + 16, 28, x0 + 13, 34, "f", 2) }
const ELC = { suit: "d", arm: "d", glove: "f", legs: "d", boots: "k", belt: "D", chest: bolt,
  face: (c, hx, hy) => { for (let k = 0; k < 5; k++) { const a = -Math.PI / 2 + (k - 2) * 0.55; c.line(hx + Math.cos(a) * 6, hy - 4 + Math.sin(a) * 3, hx + Math.cos(a) * 11, hy - 4 + Math.sin(a) * 7, "f") }
    c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 3, hy, 1, 2, "c"); c.rect(hx + 3, hy, 1, 2, "c"); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("elc", ELC)
const zap = (c, x, y) => { c.line(x + 1, y, x + 6, y - 3, "f"); c.line(x + 6, y - 3, x + 9, y + 1, "f"); c.line(x + 9, y + 1, x + 14, y - 2, "C") }
sprite("elc_zap", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...ELC, front: "punch", back: "back", stride: 1, deco: zap }))
mk("elc_ok", { ...ELC, chest: (c, x0) => { c.rect(x0 + 12, 27, 4, 3, "e") }, face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } })
const SND = { suit: "t", arm: "s", glove: "s", legs: "J", boots: "k", belt: "J", chest: (c, x0) => { for (let k = 0; k < 4; k++) c.hline(x0 + 8, 24 + k * 3, 12, "x") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("snd", SND)
sprite("snd_sand", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { suit: "x", arm: "x", glove: "X", legs: "x", boots: "X", belt: "X", front: "up",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "x"); c.rect(hx - 3, hy, 2, 2, "X"); c.rect(hx + 2, hy, 2, 2, "X"); c.hline(hx - 2, hy + 4, 5, "X") } })
  for (let k = 0; k < 14; k++) c.px(12 + (k * 7) % 26, 40 + (k * 3) % 6, k % 2 ? "x" : "X") })
mk("snd_ok", { ...SND, face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "h"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } })
const tail = (c) => { c.poly([18, 34, 4, 42, 2, 46, 8, 44, 20, 38], "g"); c.px(3, 45, "G") }
const LIZ = { suit: "w", arm: "g", glove: "g", legs: "B", boots: "g", belt: "W", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "g"); c.vline(x0 + 14, 24, 9, "W") },
  face: (c, hx, hy) => { c.ellipse(hx + 1, hy + 1, 8, 6, "g"); c.ellipse(hx + 5, hy + 3, 5, 3, "g"); c.rect(hx - 3, hy - 1, 2, 2, "f"); c.rect(hx + 3, hy - 1, 2, 2, "f"); c.px(hx - 2, hy - 1, "k"); c.px(hx + 4, hy - 1, "k"); c.hline(hx + 1, hy + 5, 7, "G") } }
function lizPose(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { tail(c); fig(c, { ...LIZ, ...extra }) }) }
lizPose("liz_s", {}); lizPose("liz_t", { front: "fwd" }); lizPose("liz_u", { front: "up" }); lizPose("liz_w1", { stride: 1, back: "fwd", front: "back" }); lizPose("liz_w2", { stride: -1, back: "back", front: "fwd" })
mk("con", { suit: "w", arm: "w", glove: "s", legs: "B", boots: "k", belt: "W", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "n") },          // 약을 먹고 돌아온 코너스 박사
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } })

// ---------------------------------------------------------------- 네드 · 엠제이 · 메이 숙모 · 해피
const NED = { suit: "o", arm: "o", glove: "s", legs: "B", boots: "k", belt: "B", chest: (c, x0) => { c.rect(x0 + 11, 27, 6, 4, "O") },
  face: (c, hx, hy) => { c.ellipse(hx, hy + 1, 8, 7, "s"); c.ellipse(hx, hy - 6, 7, 2, "k"); eyes(c, hx, hy); c.line(hx - 2, hy + 4, hx, hy + 5, "k"); c.line(hx, hy + 5, hx + 2, hy + 4, "k") } }
mk("ned", NED)
const spark = (c, x, y) => { c.circ(x + 2, y - 1, 5, "o"); c.circ(x + 2, y - 1, 3, "O"); c.px(x + 2, y - 1, "f") }
sprite("ned_magic", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...NED, front: "punch", back: "back", deco: spark }))
const mjHair = (c, hx, hy) => { c.ellipse(hx, hy - 3, 9, 6, "H"); c.rect(hx - 9, hy - 3, 4, 11, "H"); c.rect(hx + 6, hy - 3, 4, 11, "H"); for (let k = 0; k < 5; k++) c.px(hx - 8 + k * 4, hy - 8 + (k % 2), "h") }
const MJ = { suit: "d", arm: "d", glove: "s", legs: "B", boots: "k", belt: "d", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "w") },
  face: (c, hx, hy) => { mjHair(c, hx, hy); c.ellipse(hx, hy + 1, 5, 5, "s"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } }
mk("mj", MJ)
mk("mjc", { ...MJ, suit: "w", arm: "w", chest: (c, x0) => { c.rect(x0 + 9, 26, 10, 10, "j"); c.hline(x0 + 9, 26, 10, "J") } })       // 카페에서 일하는 엠제이 (갈색 앞치마)
const MAY = { suit: "I", arm: "I", glove: "s", legs: "j", boots: "k", belt: "I", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "w") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "h"); c.rect(hx - 8, hy - 4, 3, 11, "h"); c.rect(hx + 6, hy - 4, 3, 11, "h"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "R"); c.line(hx, hy + 4, hx + 2, hy + 3, "R") } }
mk("may", MAY)
sprite("may_hug", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...MAY, front: "fwd", back: "fwd" }))
mk("hap", { suit: "d", arm: "d", glove: "s", legs: "d", boots: "k", belt: "k", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "w"); c.vline(x0 + 14, 24, 7, "k") },
  face: (c, hx, hy) => { c.ellipse(hx, hy + 1, 8, 7, "s"); c.ellipse(hx, hy - 6, 6, 2, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })

// ---------------------------------------------------------------- 배경 (인물 없음, 192x108)
const BG9 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 뉴욕 퀸스: 낮, 벽돌 집과 아파트, 나무
BG9("bg9_queens", "#8ac4ef", (c) => { for (let k = 0; k < 6; k++) { const x = k * 33, h = 30 + (k * 13) % 26; c.rect(x, GY - h, 30, h, k % 2 ? "M" : "j"); c.poly([x - 2, GY - h, x + 15, GY - h - 10, x + 32, GY - h], "R")
    for (let j = 0; j < 2; j++) c.rect(x + 5 + j * 13, GY - h + 8, 7, 7, "c") } for (let k = 0; k < 4; k++) { c.rect(14 + k * 50, GY - 14, 3, 14, "j"); c.circ(15 + k * 50, GY - 18, 6, "t") } ground3(c, "e", "W") })
// 밤의 큰 전광판 거리: 가운데 큰 화면 (글자는 영상에서 소품으로 띄운다)
BG9("bg9_board", "#141830", (c) => { for (let k = 0; k < 8; k++) { const x = k * 25, h = 54 + (k * 19) % 34; c.rect(x, GY - h, 23, h, k % 2 ? "K" : "D"); for (let j = 0; j < 4; j++) c.rect(x + 3 + (j % 2) * 10, GY - h + 5 + j * 9, 6, 3, "rngfvo"[(k + j) % 6]) }
  c.rect(52, 8, 88, 46, "d"); c.rect(55, 11, 82, 40, "B"); c.rect(55, 11, 82, 3, "n"); ground3(c, "D", "e") })
// 학교 앞: 하얀 건물과 계단, 우편함
BG9("bg9_school", "#9ccaf0", (c) => { c.rect(20, 22, 152, 74, "w"); c.rect(20, 22, 152, 4, "W"); c.poly([80, 22, 96, 8, 112, 22], "W"); for (let k = 0; k < 6; k++) c.rect(28 + k * 24, 34, 12, 14, "n"); c.rect(86, 62, 20, 34, "j")
  c.text(96, 14, "HIGH", "B", { align: "c" }); c.rect(150, 74, 12, 16, "b"); c.rect(154, 90, 4, 6, "D"); ground3(c, "e", "W") })
// 닥터 스트레인지의 집 지하 (마법 주문 방): 나무 벽, 둥근 창, 바닥의 마법 무늬 자리
BG9("bg9_spell", "#20141c", (c) => { c.rect(0, 0, LW3, GY, "J"); for (let x = 0; x < LW3; x += 32) c.vline(x, 0, GY, "j"); c.circ(96, 30, 20, "j"); c.circ(96, 30, 17, "#3a5a80")
  c.line(79, 30, 113, 30, "j", 2); c.line(96, 13, 96, 47, "j", 2); for (let k = 0; k < 6; k++) c.px(20 + k * 30, 70, "o"); ground3(c, "X", "x") })
// 고속도로 다리: 하늘, 줄 기둥, 자동차 길
BG9("bg9_bridge", "#9ac8ec", (c) => { c.rect(0, 70, LW3, 26, "#5a88c0"); c.rect(30, 8, 8, 62, "e"); c.rect(154, 8, 8, 62, "e"); c.rect(28, 6, 12, 4, "D"); c.rect(152, 6, 12, 4, "D")
  for (let k = 0; k < 7; k++) { c.line(34, 10, 2 + k * 10, 70, "W"); c.line(158, 10, 190 - k * 10, 70, "W"); c.line(34, 10, 66 + k * 9, 70, "W") } c.rect(0, 70, LW3, 3, "D"); ground3(c, "D", "f") })
// 지하 유리 감옥 (악당들이 기다리는 곳)
BG9("bg9_cells", "#1a1620", (c) => { c.rect(0, 0, LW3, GY, "K"); for (let k = 0; k < 4; k++) { const x = 6 + k * 47; c.rect(x, 18, 40, 78, "D"); c.rect(x + 2, 20, 36, 76, "#2a3a50"); c.vline(x + 20, 20, 76, "e") }
  for (let k = 0; k < 4; k++) c.rect(16 + k * 47, 8, 20, 4, "o"); ground3(c, "d", "e") })
// 해피 아저씨 아파트 (밤): 큰 창밖 도시 불빛, 소파
BG9("bg9_condo", "#202838", (c) => { c.rect(0, 0, LW3, GY, "#3a3a50"); c.rect(20, 10, 152, 50, "#0c1028"); for (let k = 0; k < 30; k++) c.rect(24 + (k * 37) % 144, 30 + (k * 11) % 26, 2, 3, k % 3 ? "f" : "c")
  c.vline(96, 10, 50, "D"); c.rect(20, 10, 152, 2, "D"); c.rect(180, 66, 8, 30, "u"); c.rect(178, 62, 12, 4, "U"); c.rect(4, 80, 6, 16, "j"); c.circ(7, 74, 6, "t"); ground3(c, "j", "x") })
// 네드 할머니 집 거실: 꽃무늬 벽지, 소파, 액자
BG9("bg9_house", "#e8d8b0", (c) => { c.rect(0, 0, LW3, GY, "#f0e0c0"); for (let k = 0; k < 40; k++) c.px((k * 37) % 192, (k * 23) % 80, k % 2 ? "a" : "q"); c.rect(30, 16, 20, 16, "j"); c.rect(32, 18, 16, 12, "c")
  c.rect(182, 64, 10, 32, "M"); c.rect(180, 60, 12, 4, "m"); c.rect(150, 20, 20, 16, "j"); c.rect(152, 22, 16, 12, "a"); ground3(c, "j", "x") })
// 밤의 지붕 위 (형님들을 만난 곳)
BG9("bg9_roof", "#141a34", (c) => { for (let k = 0; k < 10; k++) { const x = k * 20, h = 20 + (k * 17) % 30; c.rect(x, 70 - h, 18, h, "K"); for (let j = 0; j < 3; j++) c.rect(x + 4, 74 - h + j * 7, 3, 2, "f") }
  c.circ(160, 16, 8, "w"); c.rect(0, 70, LW3, 26, "D"); c.rect(10, 60, 16, 10, "e"); c.rect(170, 62, 10, 8, "e"); ground3(c, "D", "e") })
// 자유의 여신상 (밤): 방패를 든 여신상, 공사 비계, 바다
BG9("bg9_liberty", "#10183a", (c) => { c.rect(0, 74, LW3, 22, "#1a3a6a"); for (let k = 0; k < 8; k++) c.hline(8 + k * 24, 80 + (k % 3) * 5, 10, "n")
  c.rect(116, 54, 44, 20, "e"); c.rect(124, 20, 22, 36, "q"); c.circ(135, 15, 7, "q"); for (let k = 0; k < 5; k++) c.line(135, 9, 129 + k * 3, 3, "q"); c.rect(144, 4, 4, 16, "q"); c.circ(146, 3, 3, "f")
  c.circ(122, 34, 9, "r"); c.circ(122, 34, 6, "w"); c.circ(122, 34, 3, "b")
  for (let k = 0; k < 4; k++) { c.vline(108 + k * 18, 20, 54, "W"); c.hline(108, 26 + k * 12, 56, "W") } ground3(c, "e", "W") })
// 카페 (겨울): 큰 창밖 눈, 계산대, 커피 기계
BG9("bg9_cafe", "#3a2a20", (c) => { c.rect(0, 0, LW3, GY, "#5a3a28"); c.rect(10, 10, 70, 50, "#9ab8d8"); c.vline(45, 10, 50, "j"); c.hline(10, 35, 70, "j")
  c.rect(100, 66, 92, 30, "j"); c.rect(100, 62, 92, 4, "x"); c.rect(150, 40, 20, 22, "e"); c.rect(154, 44, 12, 8, "D"); c.text(140, 14, "CAFE", "f", { align: "c" }); ground3(c, "X", "x") })
// 거미줄 과학실: 어두운 칠판 + 큰 거미줄
BG9("bg9_webs", "#14243a", (c) => { c.rect(10, 8, 172, 56, "T"); c.rect(12, 10, 168, 52, "G"); const cx = 150, cy = 36
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.line(cx, cy, cx + Math.cos(a) * 24, cy + Math.sin(a) * 24, "W") } for (let r = 6; r <= 22; r += 6) for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, b = a + Math.PI / 4
    c.line(cx + Math.cos(a) * r, cy + Math.sin(a) * r, cx + Math.cos(b) * r, cy + Math.sin(b) * r, "W") } ground3(c, "K", "e") })
// 피터의 작은 방 (마지막 장면): 낡은 벽, 창문 너머 눈 오는 도시, 책상과 재봉틀 자리
BG9("bg9_room", "#4a3a3a", (c) => { c.rect(0, 0, LW3, GY, "#6a5048"); for (let x = 0; x < LW3; x += 16) c.vline(x, 0, GY, "#5e463e"); c.rect(120, 14, 54, 44, "#1a2448"); c.vline(147, 14, 44, "j"); c.hline(120, 36, 54, "j"); c.rect(118, 12, 58, 2, "j")
  for (let k = 0; k < 8; k++) c.rect(124 + (k * 13) % 48, 40 + (k * 7) % 16, 3, 4, "f"); c.rect(20, 70, 60, 4, "j"); c.rect(24, 74, 3, 22, "J"); c.rect(73, 74, 3, 22, "J"); ground3(c, "j", "x") })
