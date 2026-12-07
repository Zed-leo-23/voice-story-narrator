// 마블 예습 7편 "로키" — 새 인물(48x48 몸 틀)과 배경(192x108). 로키(lok)는 avengers.px.js 것을 그대로 쓰고, 시간 관리국 옷·초록 왕 옷을 더한다.
// 아이용: 맞으면 별, 사라질 때는 반짝이 가루. 피·상처 없음.
include("endgame.px.js", { palette: true })

const hornHead = (c, hx, hy) => { c.ellipse(hx, hy - 4, 7, 4, "k"); c.rect(hx - 7, hy - 4, 2, 9, "k"); c.rect(hx + 6, hy - 4, 2, 9, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") }
// 시간 관리국 죄수복 로키 (갈색 점프슈트, TVA 글씨)
mk("lkt", { suit: "x", arm: "x", glove: "s", legs: "x", boots: "j", belt: "X", chest: (c, x0) => { c.rect(x0 + 11, 25, 6, 3, "X") }, face: hornHead })
// 초록 왕 옷의 로키 (마지막: 시간의 왕좌) — 긴 뿔 왕관 + 초록 망토
const LOKIKING = { suit: "G", arm: "G", glove: "k", legs: "G", boots: "Y", belt: "Y", chest: (c, x0) => { c.rect(x0 + 11, 24, 6, 6, "Y") },
  face: (c, hx, hy) => { hornHead(c, hx, hy); c.rect(hx - 5, hy - 9, 10, 3, "Y"); c.line(hx - 4, hy - 9, hx - 9, hy - 18, "Y"); c.line(hx + 4, hy - 9, hx + 9, hy - 18, "Y") } }
function lokiKing(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { c.poly([14, 22, 32, 22, 36, 46, 10, 46], "t"); fig(c, { ...LOKIKING, ...extra }) }) }
lokiKing("lkg_s", {}); lokiKing("lkg_u", { front: "up", back: "up" }); lokiKing("lkg_t", { front: "fwd" }); lokiKing("lkg_w1", { stride: 1, back: "fwd", front: "back" }); lokiKing("lkg_w2", { stride: -1, back: "back", front: "fwd" })
// 시간의 왕좌에 앉은 로키 (다리를 앞으로)
sprite("lkg_sit", { w: 48, h: 48, outline: "k" }, (c) => { c.rect(12, 18, 24, 26, "Y"); c.rect(14, 20, 20, 22, "J"); c.rect(16, 38, 18, 4, "G"); c.rect(32, 38, 4, 7, "Y")
  c.rect(17, 24, 12, 15, "G"); c.rect(20, 26, 6, 5, "Y"); c.rect(13, 28, 4, 8, "G"); c.rect(29, 28, 4, 8, "G"); c.ellipse(23, 16, 6, 6, "s"); c.ellipse(23, 12, 6, 3, "k")
  c.rect(19, 8, 9, 2, "Y"); c.line(20, 8, 16, 1, "Y"); c.line(27, 8, 31, 1, "Y"); c.rect(21, 16, 1, 2, "k"); c.rect(25, 16, 1, 2, "k") })
// 실비: 금발, 부러진 뿔 왕관 조각, 초록·갈색 망토 옷
mk("syl", { suit: "t", arm: "j", glove: "k", legs: "J", boots: "k", belt: "Y", chest: (c, x0) => { c.rect(x0 + 9, 23, 2, 12, "G") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "y"); c.rect(hx - 8, hy - 4, 3, 11, "y"); c.rect(hx + 6, hy - 4, 3, 11, "y"); c.line(hx + 3, hy - 7, hx + 7, hy - 13, "Y"); c.px(hx + 7, hy - 13, "Y"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
// 모비우스: 회색 머리, 콧수염, 갈색 정장
mk("mob", { suit: "j", arm: "j", glove: "s", legs: "J", boots: "k", belt: "k", chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 8, "r") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "W"); eyes(c, hx, hy); c.hline(hx - 3, hy + 2, 7, "W"); c.hline(hx - 1, hy + 4, 3, "S") } })
// 오비: 수리공 (안경, 갈색 작업복)
mk("obi", { suit: "X", arm: "X", glove: "s", legs: "J", boots: "k", belt: "j", chest: (c, x0) => { c.rect(x0 + 10, 26, 3, 3, "e") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "W"); c.rect(hx - 5, hy - 1, 4, 3, "c"); c.rect(hx + 1, hy - 1, 4, 3, "c"); c.hline(hx - 1, hy, 2, "k"); c.hline(hx - 3, hy + 3, 7, "k") } })
// 머무는 자: 곱슬머리, 보라 망토, 손에 사과
const apple = (c, x, y) => { c.circ(x + 1, y, 3, "r"); c.px(x + 1, y - 4, "g") }
mk("hwr", { suit: "u", arm: "u", glove: "s", legs: "U", boots: "k", belt: "y", deco: apple, hold: true, front: "fwd", chest: (c, x0) => { c.rect(x0 + 12, 23, 4, 10, "V") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "j"); c.ellipse(hx, hy - 6, 8, 3, "k"); c.px(hx - 6, hy - 4, "k"); c.px(hx + 6, hy - 4, "k"); c.rect(hx - 3, hy, 1, 2, "k"); c.rect(hx + 3, hy, 1, 2, "k"); c.hline(hx - 2, hy + 4, 5, "J") } })
// 시간 관리국 요원 (미닛맨): 검은 갑옷, 주황 빛 막대
const stick = (c, x, y) => { c.rect(x, y - 10, 2, 16, "d"); c.rect(x - 1, y - 12, 4, 3, "o") }
mk("mnt", { suit: "d", arm: "d", glove: "k", legs: "d", boots: "k", belt: "o", deco: stick, hold: true, front: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "D"); c.rect(hx - 5, hy - 2, 11, 3, "o"); c.hline(hx - 2, hy + 4, 5, "k") } })
// 꼬마 로키·할아버지 로키 (작은 틀 / 큰 뿔)
function kidLoki(name, o) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
  c.rect(20, 38, 3, 7, "k"); c.rect(25, 38, 3, 7, "k"); c.rect(18, 29, 12, 10, "G"); c.rect(15, 30 + (o.up ? -6 : 0), 3, 6, "G"); c.rect(30, 30, 3, 6, "G")
  c.ellipse(24, 22, 7, 7, "s"); c.ellipse(24, 17, 8, 4, "k"); c.rect(19, 13, 10, 2, "Y"); c.line(20, 13, 17, 8, "Y"); c.line(28, 13, 31, 8, "Y"); c.rect(21, 22, 1, 2, "k"); c.rect(27, 22, 1, 2, "k"); c.hline(23, 26, 3, "S") }) }
kidLoki("klk_s", {}); kidLoki("klk_u", { up: 1 }); kidLoki("klk_t", {})
mk("olk", { suit: "G", arm: "y", glove: "G", legs: "G", boots: "y", belt: "Y", chest: (c, x0) => { c.rect(x0 + 10, 24, 8, 4, "y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 2, 7, 5, "y"); c.rect(hx - 5, hy - 1, 10, 2, "y"); c.line(hx - 5, hy - 6, hx - 12, hy - 18, "y"); c.line(hx + 5, hy - 6, hx + 12, hy - 18, "y")
    c.line(hx - 6, hy - 5, hx - 13, hy - 17, "Y"); c.line(hx + 6, hy - 5, hx + 13, hy - 17, "Y"); eyes(c, hx, hy + 1); c.rect(hx - 3, hy + 3, 7, 3, "W") } })
// 악어 로키: 초록 악어, 작은 금빛 뿔 왕관
function gator(name, o) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
  c.ellipse(24, 40, 14, 5, "g"); c.poly([10, 40, 2, 37 + (o.wag ? -3 : 3), 2, 42, 10, 43], "g"); c.ellipse(36, 37, 8, 5, "g"); c.rect(38, 38, 8, 4, "g"); c.hline(39, 41, 7, "G")
  c.rect(16, 43, 3, 3, "G"); c.rect(28, 43, 3, 3, "G"); c.px(36, 34, "k"); c.rect(33, 31, 6, 2, "Y"); c.line(34, 31, 32, 27, "Y"); c.line(38, 31, 40, 27, "Y")
  for (let k = 0; k < 4; k++) c.px(14 + k * 4, 35, "G") }) }
gator("gtr_s", {}); gator("gtr_w", { wag: 1 })

// ---------------------------------------------------------------- 배경 (192x108)
const BGL = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 시간 관리국 사무실: 주황·갈색 옛날 사무실, 큰 시계, 줄지은 책상
BGL("bg_tva", "#4a2e18", (c) => { c.rect(0, 0, LW3, GY, "#5a3a20"); for (let x = 0; x < LW3; x += 24) c.vline(x, 0, GY, "J"); c.rect(0, 8, LW3, 3, "o")
  c.circ(96, 30, 16, "O"); c.circ(96, 30, 13, "#fff3d8"); c.line(96, 30, 96, 20, "k"); c.line(96, 30, 104, 30, "k")
  for (let k = 0; k < 4; k++) { const x = 6 + k * 50; c.rect(x, 70, 34, 6, "x"); c.rect(x + 2, 76, 3, 18, "J"); c.rect(x + 29, 76, 3, 18, "J"); c.rect(x + 10, 62, 14, 8, "j") }
  c.text(4, 14, "TVA", "O"); ground3(c, "X", "o") })
// 고비 사막 (로키가 떨어진 곳)
BGL("bg_desert", "#f0c890", (c) => { c.rect(0, 0, LW3, 40, "#f8d8a8"); c.poly([0, 70, 50, 52, 110, 66, 160, 50, 192, 62, 192, 96, 0, 96], "x"); for (let k = 0; k < 10; k++) c.hline((k * 37) % 170, 74 + (k * 5) % 18, 14, "X"); ground3(c, "x", "O") })
// 불타는 별 라멘티스: 보라 하늘, 커다란 달 조각, 바위
BGL("bg_lamentis", "#2a1840", (c) => { c.rect(0, 0, LW3, 60, "#3a2050"); c.circ(150, 22, 18, "#9a6a8a"); c.circ(144, 18, 4, "#7a4a6a"); c.circ(156, 28, 3, "#7a4a6a")
  for (let k = 0; k < 5; k++) c.poly([k * 42, GY, k * 42 + 12, 60 + (k % 2) * 10, k * 42 + 30, GY], "#3a2a3a"); ground3(c, "#2a1a28", "o") })
// 시간이 끝나는 공터(공허): 보라 폭풍 하늘, 부서진 건물 조각
BGL("bg_void", "#30184a", (c) => { for (let k = 0; k < 6; k++) c.rect(0, k * 10, LW3, 10, ["#30184a", "#3a1e58", "#442266", "#4e2874", "#582e82", "#623490"][k]); for (let k = 0; k < 7; k++) c.poly([k * 30, GY, k * 30 + 6, 64 + (k * 7) % 20, k * 30 + 22, 70, k * 30 + 26, GY], "D")
  c.rect(120, 54, 30, 10, "e"); c.rect(124, 46, 6, 8, "e"); ground3(c, "K", "V") })
// 시간 끝의 성: 짙은 안개 위로 솟은 성
BGL("bg_citadel", "#101828", (c) => { for (let k = 0; k < 40; k++) c.px((k * 53) % 192, (k * 29) % 50, k % 3 ? "e" : "w"); c.rect(70, 20, 52, 76, "D"); c.rect(84, 8, 24, 20, "D"); c.poly([84, 8, 96, 0, 108, 8], "K"); for (let k = 0; k < 4; k++) c.rect(76 + k * 12, 34, 5, 8, "f")
  c.rect(0, 70, LW3, 26, "#3a4058"); for (let k = 0; k < 8; k++) c.ellipse(k * 26, 72, 18, 5, "#4a5068"); ground3(c, "K", "e") })
// 시간 직조기: 거대한 기계 고리, 초록 실이 지나감
BGL("bg_loom", "#0c1410", (c) => { c.rect(0, 0, LW3, GY, "#101a14"); c.rect(66, 6, 60, 76, "D"); c.rect(72, 12, 48, 64, "#0c1410"); for (let k = 0; k < 7; k++) c.vline(78 + k * 6, 0, 82, "g"); c.rect(60, 82, 72, 6, "e"); ground3(c, "K", "e") })
// 시간의 맨 끝 (어두운 우주)
BGL("bg_endtime", "#04080a", (c) => { for (let k = 0; k < 60; k++) c.px((k * 53) % 192, (k * 31) % 108, k % 4 ? "D" : "q"); c.rect(0, GY, LW3, 12, "#0c1410"); c.hline(0, GY, LW3, "g") })
// 놀이공원 (모비우스)
BGL("bg_park", "#8ac8f0", (c) => { c.circ(150, 40, 30, "e"); c.circ(150, 40, 27, "#8ac8f0"); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.line(150, 40, 150 + Math.cos(a) * 28, 40 + Math.sin(a) * 28, "e"); c.rect(150 + Math.cos(a) * 28 - 3, 40 + Math.sin(a) * 28 - 2, 6, 5, "rybgvo"[k % 6]) }
  c.rect(146, 40, 8, 56, "e"); c.poly([20, 70, 40, 40, 60, 70], "r"); c.rect(24, 70, 32, 26, "w"); for (let k = 0; k < 6; k++) c.rect(26 + k * 5, 70, 2, 26, "r"); ground3(c, "t", "g") })
