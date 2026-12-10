// 마블 예습 2편 "엑스맨 2" 30초 릴리스용 — 1편 쇼츠(short_01_v2)와 같은 48x48 몸 틀(fig) 인물과 192x108 배경.
// 빌드: node animation/marvel/px_build_08.js animation/marvel/xmen02_short.px.js
//        (댐·물결·불사조 같은 큰 소품은 xmen2.px.js 빌드에서 나온다)
// 아이용: 피·상처 없음. 물은 파란 벽과 하얀 거품으로만, 진이 사라지는 장면은 빛과 물방울로만.
// 인물 옷 규칙:
//   진 그레이(jen): 초록 옷 + 노란 장갑·신발·허리띠, 주황 긴 머리 (2편 본편 jean 과 같은 색)
//   스톰(stm)     : 검은 옷 + 검은 망토, 하얀 긴 머리, 흰 목걸이
//   울버린·로그는 1편 파일(xmen01_short.px.js)의 wlv_* / rgl_* 를 그대로 쓴다.
include("xmen01_short.px.js", { palette: true })

;(() => {
// ---------------------------------------------------------------- 진 그레이 (주황 긴 머리)
const jenHair = (c, hx, hy) => {
  c.ellipse(hx, hy - 5, 8, 4, "o")                     // 머리 위
  c.rect(hx - 9, hy - 5, 3, 11, "o"); c.rect(hx + 6, hy - 5, 3, 9, "o")   // 양옆 머리 (어깨를 가리지 않게 짧게)
  c.hline(hx - 6, hy - 6, 5, "O")                      // 앞머리 하이라이트
}
const jenFace = (c, hx, hy) => { jenHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") }
const jenSmile = (c, hx, hy) => { jenHair(c, hx, hy); eyes(c, hx, hy); c.px(hx - 2, hy + 3, "R"); c.hline(hx - 1, hy + 4, 3, "R"); c.px(hx + 2, hy + 3, "R") }
const jenSad = (c, hx, hy) => { jenHair(c, hx, hy); c.line(hx - 4, hy - 2, hx - 2, hy - 3, "k"); c.line(hx + 5, hy - 2, hx + 3, hy - 3, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 5, 3, "S") }
const jenCalm = (c, hx, hy) => { jenHair(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "S") }
const JEN = { suit: "g", arm: "g", glove: "y", legs: "g", boots: "y", belt: "y",
  chest: (c, x0) => { c.rect(x0 + 10, 23, 8, 5, "G"); c.hline(x0 + 11, 24, 6, "y") }, face: jenFace }
const jenPose = (name, extra, after) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...JEN, ...extra }); if (after) after(c) })
mk("jen", JEN)
jenPose("jen_s", {}); jenPose("jen_t", { front: "fwd" }); jenPose("jen_w1", { stride: 1, front: "back", back: "fwd" })
jenPose("jen_w2", { stride: -1, front: "fwd", back: "back" }); jenPose("jen_sad", { face: jenSad }); jenPose("jen_calm", { face: jenCalm })
jenPose("jen_look", { front: "fwd", face: jenSmile })
// 두 손을 뻗어 물을 막는 자세: 양팔을 앞위로, 손끝에 반짝이는 빛
const jenLight = (c, x, y) => { for (let k = 0; k < 3; k++) { c.px(x + 2 + k, y - 4 - k, "V"); c.px(x + 4 + k, y - 1 + k, "v") } }
jenPose("jen_up", { front: "up", back: "up", face: jenCalm }, jenLight)
// 두 팔을 양옆으로 벌려 들어올리는 자세 (친구들 비행기를 띄울 때)
jenPose("jen_lift", { front: "fwd", back: "back", face: jenCalm }, jenLight)
jenPose("jen_reach", { front: "fwd", back: "up", face: jenCalm }, jenLight)
// 두 손을 앞으로 뻗어 물을 미는 자세: 두 팔을 비스듬히 뻗고 손바닥을 편다 (뒤집으면 왼쪽을 향함)
sprite("jen_hold", { w: 48, h: 48, outline: "k" }, (c) => {
  fig(c, { ...JEN, front: "down", back: "down", face: jenCalm })
  c.line(29, 26, 40, 17, "k", 4); c.line(29, 26, 40, 17, "g", 2)          // 위팔 (어깨 → 손)
  c.line(27, 27, 36, 23, "k", 4); c.line(27, 27, 36, 23, "G", 2)          // 아래팔
  c.rect(39, 15, 3, 3, "y"); c.rect(35, 21, 3, 3, "y")                    // 벌린 두 손
  for (let k = 0; k < 4; k++) { c.px(43 + k, 13 - k, k % 2 ? "V" : "v"); c.px(39 - k, 25 + k, k % 2 ? "V" : "v") }
})
// 마음의 힘으로 빛나는 진 (몸 둘레에 보라 테)
sprite("jen_glow", { w: 48, h: 48, outline: "k" }, (c) => {
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.px(24 + Math.cos(a) * 15, 26 + Math.sin(a) * 15, k % 2 ? "V" : "v") }
  fig(c, { ...JEN, front: "fwd", back: "up", face: jenCalm }); jenLight(c, 30, 22)
})

// ---------------------------------------------------------------- 스톰 (검은 옷 + 하얀 긴 머리)
const stmHair = (c, hx, hy) => { c.ellipse(hx, hy - 5, 9, 4, "w"); c.rect(hx - 10, hy - 5, 3, 17, "w"); c.rect(hx + 7, hy - 5, 3, 17, "w"); c.hline(hx - 6, hy - 6, 5, "W") }
const stmFace = (c, hx, hy) => { stmHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") }
const STM = { suit: "d", arm: "d", glove: "d", legs: "d", boots: "W", belt: "W",
  chest: (c, x0) => { c.hline(x0 + 10, 24, 8, "W") }, face: stmFace }
const stmPose = (name, extra, after) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
  c.poly([10 + 6, 22, 10 + 22, 22, 10 + 26, 44, 10 + 2, 44], "K")     // 망토 (몸 뒤)
  fig(c, { ...STM, ...extra }); if (after) after(c) })
mk("stm", STM)
stmPose("stm_s", {}); stmPose("stm_t", { front: "fwd" }); stmPose("stm_sad", { face: (c, hx, hy) => { stmHair(c, hx, hy); c.line(hx - 4, hy - 2, hx - 2, hy - 3, "k"); c.line(hx + 5, hy - 2, hx + 3, hy - 3, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 5, 3, "S") } })
stmPose("stm_up", { front: "up", back: "up" })

// ---------------------------------------------------------------- 배경 (192x108)
const LW2 = 192, LH2 = 108
const B02 = (name, bg, fn) => sprite(name, { w: LW2, h: LH2, bg }, fn)
// 댐 아래 호수 (밤): 별·달, 오른쪽에 금 간 댐 벽, 아래는 모래둔덕 (제트기가 서 있는 자리)
B02("bg_lake02", "#101a38", (c) => {
  c.rect(0, 0, LW2, 60, "#16224a")
  for (let k = 0; k < 26; k++) c.px((k * 37 + 11) % LW2, (k * 23) % 56, k % 3 ? "w" : "W")
  c.circ(44, 16, 8, "i"); c.circ(47, 13, 7, "#16224a")
  c.poly([126, 62, 126, 20, 192, 28, 192, 62], "#3a4058")           // 댐 벽 (오른쪽)
  for (let k = 0; k < 5; k++) c.hline(130, 30 + k * 7, 60, "#4a5270")
  c.line(138, 22, 144, 36, "k"); c.line(144, 36, 136, 48, "k"); c.line(136, 48, 146, 60, "k")   // 금
  c.rect(0, 60, LW2, 8, "#243a6a")
  c.rect(0, 68, LW2, 14, "#1b3260")                                  // 멀리 보이는 물
  for (let k = 0; k < 12; k++) c.hline((k * 29) % LW2, 70 + (k % 3) * 4, 12, "#2e4a80")
  c.rect(0, 82, LW2, 26, "#3a3a4a"); c.rect(0, 82, LW2, 3, "#4a4a5c")     // 둔덕 (발 디딜 자리)
  for (let k = 0; k < 20; k++) c.px((k * 47 + 5) % LW2, 88 + (k % 4) * 5, "#46465a")
})
// 같은 둔덕, 왼쪽에서 물이 밀려 들어온 순간 (물벽은 P_wall 이 그린다)
B02("bg_wall02", "#0e1832", (c) => {
  c.rect(0, 0, LW2, 60, "#141f44")
  for (let k = 0; k < 22; k++) c.px((k * 41 + 7) % LW2, (k * 19) % 54, k % 3 ? "w" : "W")
  c.circ(160, 14, 7, "i")
  c.poly([126, 62, 126, 20, 192, 28, 192, 62], "#323850")
  c.line(138, 22, 144, 36, "k"); c.line(144, 36, 136, 48, "k")
  c.rect(0, 60, LW2, 8, "#1d2a52")
  c.rect(0, 82, LW2, 26, "#343444"); c.rect(0, 82, LW2, 3, "#44445a")
  for (let k = 0; k < 20; k++) c.px((k * 47 + 5) % LW2, 88 + (k % 4) * 5, "#404054")
})
// 물속 (진이 사라진 뒤): 위에서 빛줄기, 아래로 갈수록 짙은 파랑
B02("bg_under02", "#08122a", (c) => {
  c.rect(0, 0, LW2, LH2, "#0a1838")
  c.poly([40, 0, 70, 0, 96, 108, 60, 108], "#143064"); c.poly([96, 0, 116, 0, 150, 108, 124, 108], "#143064")
  for (let k = 0; k < 30; k++) { const x = (k * 31 + 9) % LW2, y = 108 - ((k * 17) % 96); c.circ(x, y, 1 + (k % 2), k % 3 ? "n" : "b") }
  for (let k = 0; k < 5; k++) c.hline(0, 84 + k * 5, LW2, k % 2 ? "#0e2046" : "#122a54")
})

// ---------------------------------------------------------------- 소품 (python 쪽 P_ 함수에서 쓰는 그림)
// 엑스맨 제트기 (옆모습, 오른쪽을 봄): 검은 몸에 달빛 테두리·하늘색 창문, 아래 날개
sprite("xjet", { w: 96, h: 34, outline: "k" }, (c) => {
  c.poly([2, 14, 30, 6, 78, 8, 94, 13, 78, 20, 30, 22], "d")            // 몸통
  c.hline(30, 7, 46, "D"); c.line(78, 9, 92, 13, "D")                    // 달빛 받는 윗면
  c.hline(30, 20, 44, "K")                                              // 아랙 그림자
  c.rect(66, 11, 6, 4, "c"); c.rect(56, 11, 5, 4, "c"); c.rect(47, 11, 5, 4, "c")   // 창문
  c.poly([34, 19, 58, 32, 66, 32, 46, 19], "D")                          // 아래 날개
  c.poly([40, 8, 24, 1, 30, 8], "D")                                    // 꼬리 날개
  c.rect(0, 11, 6, 7, "e"); c.rect(1, 13, 4, 3, "K")                     // 엔진
  c.hline(6, 13, 4, "I")
})
// 제트기 엔진 연기: 위로 퍼지는 회색 덩어리 (모양은 고정, 위치만)
sprite("smoke_puff", { w: 18, h: 18, outline: "k" }, (c) => { c.circ(9, 9, 8, "e"); c.circ(6, 7, 5, "D") })
// 불사조 (물속에서 빛나는 불새): 양 날개를 편 모양 하나만 (크기는 python 쪽에서 키운다)
sprite("phx_s", { w: 60, h: 36 }, (c) => {
  c.poly([30, 12, 2, 4, 12, 18, 30, 20], "o"); c.poly([30, 12, 58, 4, 48, 18, 30, 20], "o")      // 바깥 날개
  c.poly([30, 13, 8, 8, 16, 17, 30, 19], "F"); c.poly([30, 13, 52, 8, 44, 17, 30, 19], "F")      // 안쪽 날개
  c.poly([30, 15, 12, 12, 20, 19, 30, 20], "f"); c.poly([30, 15, 48, 12, 40, 19, 30, 20], "f")   // 밝은 깃
  c.ellipse(30, 15, 6, 5, "F"); c.circ(30, 12, 3, "f")                                         // 몸통
  c.poly([30, 22, 26, 34, 30, 30], "F"); c.poly([30, 22, 34, 34, 30, 30], "o")                 // 꼬리
  c.rect(27, 8, 2, 2, "C"); c.rect(31, 8, 2, 2, "C")                                            // 눈
})
})()
