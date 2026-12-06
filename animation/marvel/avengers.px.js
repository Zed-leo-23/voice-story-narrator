// 마블 예습 4편 "어벤져스" — 인물(48x48 몸 틀, 헐크는 큰 틀)과 인물 없는 배경(192x108). 동작은 cutengine.py 가 컷마다 시간에 따라 그린다.
// 아이용: 맞으면 데굴데굴·별, 피·상처 없음.
include("captain.px.js", { palette: true })

// ---------------------------------------------------------------- 인물 (mk(): 이름_s _w1 _w2 _u _t)
// 아이언맨: 빨강·금색 갑옷, 가슴의 아크 원자로, 금색 얼굴판
const IRON = { suit: "m", arm: "m", glove: "y", legs: "m", boots: "y", belt: "Y",
  chest: (c, x0) => { c.circ(x0 + 14, 27, 2, "c"); c.px(x0 + 14, 27, "C"); c.rect(x0 + 9, 31, 10, 2, "Y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "m"); c.rect(hx - 4, hy - 4, 9, 10, "y"); c.rect(hx - 3, hy, 2, 1, "c"); c.rect(hx + 2, hy, 2, 1, "c"); c.hline(hx - 2, hy + 4, 5, "Y") } }
mk("irn", IRON)
sprite("irn_fly", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...IRON, front: "punch", back: "back", stride: 0 }); c.rect(14, 44, 6, 3, "c"); c.rect(22, 44, 6, 3, "c") })   // 발 밑 불꽃
sprite("irn_blast", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...IRON, front: "punch", back: "down" }))
// 토니 (정장, 염소수염)
mk("ton", { suit: "D", arm: "D", glove: "s", legs: "d", boots: "k", belt: "k",
  chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 6, "R"); c.circ(x0 + 14, 30, 1, "c") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "H"); eyes(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 3, "H") } })
// 브루스 배너 (안경, 보라 셔츠)
mk("brc", { suit: "u", arm: "u", glove: "s", legs: "e", boots: "k", belt: "k",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 5, hy - 1, 4, 3, "e"); c.rect(hx + 1, hy - 1, 4, 3, "e"); c.px(hx - 3, hy, "k"); c.px(hx + 3, hy, "k"); c.hline(hx - 1, hy + 4, 3, "S") } })
// 토르 (금발, 빨간 망토, 은빛 갑옷, 망치)
const hammer = (c, x, y) => { c.rect(x - 1, y - 1, 2, 7, "j"); c.rect(x - 4, y - 5, 9, 5, "W"); c.hline(x - 4, y - 5, 9, "w") }
const THOR = { suit: "e", arm: "s", glove: "e", legs: "B", boots: "e", belt: "d", deco: hammer, hold: true, front: "fwd",
  chest: (c, x0) => { for (let k = 0; k < 3; k++) c.circ(x0 + 11 + k * 3, 27, 1, "W") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "y"); c.rect(hx - 8, hy - 4, 3, 11, "y"); c.rect(hx + 6, hy - 4, 3, 11, "y"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 5, "Y") } }
function thorPose(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { c.poly([16, 24, 30, 24, 34, 46, 12, 46], "r"); fig(c, { ...THOR, ...extra }) }) }
thorPose("thr_s", {}); thorPose("thr_w1", { stride: 1, back: "fwd" }); thorPose("thr_w2", { stride: -1, back: "back" })
thorPose("thr_u", { front: "up" }); thorPose("thr_t", { front: "fwd" }); thorPose("thr_smash", { front: "up", back: "up" })
// 로키 (초록·금색, 뿔 달린 투구, 끝이 파란 창)
const scepter = (c, x, y) => { c.rect(x, y - 10, 1, 16, "Y"); c.rect(x - 1, y - 13, 3, 4, "c"); c.px(x, y - 12, "C") }
const LOKI = { suit: "G", arm: "G", glove: "k", legs: "k", boots: "Y", belt: "Y", deco: scepter, hold: true, front: "fwd",
  chest: (c, x0) => { c.rect(x0 + 11, 24, 6, 6, "Y"); c.rect(x0 + 12, 25, 4, 4, "G") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 7, 4, "k"); c.rect(hx - 7, hy - 4, 2, 9, "k"); c.rect(hx + 6, hy - 4, 2, 9, "k")
    c.rect(hx - 5, hy - 9, 10, 3, "Y"); c.line(hx - 4, hy - 9, hx - 7, hy - 14, "Y"); c.line(hx + 4, hy - 9, hx + 7, hy - 14, "Y"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S"); c.px(hx + 2, hy + 3, "S") } }
mk("lok", LOKI)
sprite("lok_down", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...LOKI, stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { LOKI.face(c, hx, hy); c.line(hx - 4, hy, hx - 2, hy + 2, "k"); c.line(hx + 2, hy, hx + 4, hy + 2, "k") } }))
// 블랙 위도우 (빨간 머리, 검은 옷), 호크아이 (보라 조끼, 활)
mk("wid", { suit: "d", arm: "d", glove: "k", legs: "d", boots: "k", belt: "Y",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "r"); c.rect(hx - 8, hy - 4, 3, 9, "r"); c.rect(hx + 6, hy - 4, 3, 9, "r"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } })
const bow = (c, x, y) => { c.line(x + 2, y - 9, x + 5, y, "J"); c.line(x + 5, y, x + 2, y + 9, "J"); c.line(x + 2, y - 9, x + 2, y + 9, "w") }
mk("hwk", { suit: "U", arm: "s", glove: "k", legs: "d", boots: "k", belt: "k", deco: bow, hold: true, front: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 7, 2, "H"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
// 콜슨 요원 (정장, 넥타이), 셀빅 박사 (회색 머리, 갈색 조끼)
mk("col", { suit: "k", arm: "k", glove: "s", legs: "k", boots: "k", belt: "k", chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 8, "w"); c.rect(x0 + 13, 25, 2, 5, "d") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "H"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 5, "S") } })
mk("slv", { suit: "j", arm: "w", glove: "s", legs: "e", boots: "k", belt: "k",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "W"); eyes(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 2, "W") } })
// 치타우리 병사 (회색 갑옷 외계인)
mk("chi", { suit: "e", arm: "e", glove: "K", legs: "K", boots: "k", belt: "D",
  chest: (c, x0) => { c.rect(x0 + 10, 25, 8, 2, "D"); c.rect(x0 + 10, 29, 8, 2, "D") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "W"); c.rect(hx - 5, hy - 2, 11, 5, "e"); c.rect(hx - 3, hy - 1, 2, 2, "y"); c.rect(hx + 2, hy - 1, 2, 2, "y"); c.hline(hx - 3, hy + 4, 7, "K") } })
sprite("chi_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { suit: "e", arm: "e", glove: "K", legs: "K", boots: "k", belt: "D", stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "W"); c.rect(hx - 5, hy - 2, 11, 5, "e"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "k"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "k") } }))
// 헐크 (큰 초록 거인, 보라 바지) — 66x66 틀이라 다른 인물보다 크다
function hulk(name, o) {
  sprite(name, { w: 66, h: 66, outline: "k" }, (c) => {
    const lf = o.stride || 0, up = o.up || 0
    c.rect(18 + lf * 3, 44, 12, 20, "u"); c.rect(36 - lf * 3, 44, 12, 20, "u"); c.rect(16 + lf * 3, 60, 15, 5, "G"); c.rect(35 - lf * 3, 60, 15, 5, "G")
    c.ellipse(33, 36, 21, 14, "g"); c.rect(16, 30, 34, 16, "g"); c.ellipse(33, 32, 12, 6, "G")
    c.rect(4, 26 - up * 14, 11, 22, "g"); c.rect(51, 26 - up * 14, 11, 22, "g"); c.rect(3, 45 - up * 14, 13, 9, "G"); c.rect(50, 45 - up * 14, 13, 9, "G")
    c.ellipse(33, 16, 10, 10, "g"); c.ellipse(33, 9, 10, 4, "k"); c.rect(27, 15, 3, 2, "k"); c.rect(36, 15, 3, 2, "k"); c.hline(26, 13, 5, "k"); c.hline(35, 13, 5, "k")
    if (o.roar) { c.rect(28, 20, 10, 5, "k"); c.rect(29, 21, 8, 2, "w") } else c.hline(29, 22, 8, "G")
  })
}
hulk("hlk_s", {}); hulk("hlk_w1", { stride: 1 }); hulk("hlk_w2", { stride: -1 }); hulk("hlk_u", { up: 1, roar: true }); hulk("hlk_t", { roar: true })
// 닉 퓨리는 captain.px.js 의 fury, 캡틴은 cap_* 를 쓴다
// 제트 슈트 발명가, 외골격 로봇 옷을 입은 작업자
mk("jet", { suit: "D", arm: "e", glove: "e", legs: "d", boots: "k", belt: "k", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "j"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
mk("exo", { suit: "o", arm: "e", glove: "e", legs: "e", boots: "k", belt: "e", chest: (c, x0) => { c.vline(x0 + 9, 23, 14, "W"); c.vline(x0 + 18, 23, 14, "W") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 4, "y"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })

// ---------------------------------------------------------------- 배경 (인물 없음, 192x108)
const BG4 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
BG4("bg_cave", "#2a2018", (c) => { c.poly([0, 0, 192, 0, 192, 30, 150, 20, 100, 34, 50, 18, 0, 28], "J"); ground3(c, "J", "X"); c.rect(120, 70, 50, 26, "e"); c.hline(120, 70, 50, "W"); for (let k = 0; k < 5; k++) c.rect(124 + k * 9, 74, 6, 4, "D"); c.rect(20, 60, 30, 36, "K") })
BG4("bg_starklab", "#101822", (c) => { c.rect(0, 0, LW3, GY, "z"); for (let k = 0; k < 4; k++) { c.rect(10 + k * 46, 12, 36, 24, "B"); c.rect(12 + k * 46, 14, 32, 20, "n") } ground3(c, "D", "c") })
BG4("bg_gamma", "#102010", (c) => { c.rect(0, 0, LW3, GY, "#1c2a1c"); for (let x = 0; x < LW3; x += 24) c.vline(x, 0, GY, "T"); c.rect(70, 10, 52, 30, "T"); c.circ(96, 25, 10, "g"); ground3(c, "K", "g") })
BG4("bg_asgard", "#3a2a60", (c) => { for (let k = 0; k < 7; k++) { const x = 6 + k * 27, h = 40 + (k * 13) % 30; c.rect(x, GY - h - 20, 12, h, "y"); c.poly([x, GY - h - 20, x + 6, GY - h - 32, x + 12, GY - h - 20], "f") }
  for (let k = 0; k < 6; k++) c.hline(0, 78 + k, LW3, "rofgnv"[k]); ground3(c, "u", "V") })
BG4("bg_shield", "#141c28", (c) => { c.rect(0, 0, LW3, GY, "#1c2636"); for (let x = 0; x < LW3; x += 32) c.vline(x, 0, GY, "B"); c.rect(84, 70, 24, 26, "e"); c.hline(84, 70, 24, "W"); c.rect(10, 20, 40, 24, "B"); c.rect(142, 20, 40, 24, "B"); ground3(c, "K", "e") })
BG4("bg_village", "#d08a50", (c) => { c.rect(0, 50, LW3, 46, "x"); for (let k = 0; k < 4; k++) { const x = 8 + k * 48; c.rect(x, 40, 34, 30, "X"); c.poly([x - 4, 40, x + 17, 26, x + 38, 40], "j"); c.rect(x + 13, 52, 8, 18, "J") } ground3(c, "X", "x") })
BG4("bg_germany", "#101424", (c) => { sky3(c, 0); c.rect(0, 40, LW3, 56, "#2a2a3a"); for (let k = 0; k < 6; k++) c.rect(12 + k * 32, 30, 8, 60, "W"); c.rect(0, 26, LW3, 6, "W"); ground3(c, "e", "W") })
BG4("bg_forest", "#0e1a14", (c) => { sky3(c, 0); for (let k = 0; k < 9; k++) { const x = k * 23 - 4; c.poly([x, 96, x + 12, 40 + (k % 3) * 8, x + 24, 96], k % 2 ? "T" : "#1c3a22"); c.rect(x + 11, 86, 3, 10, "J") } ground3(c, "#1c2a18", "T") })
BG4("bg_forestfall", "#0e1a14", (c) => { sky3(c, 0); for (let k = 0; k < 9; k++) { const x = k * 23 - 4; if (k === 3 || k === 4 || k === 5) c.poly([x, 94, x + 30, 88, x + 30, 92], "T"); else c.poly([x, 96, x + 12, 40 + (k % 3) * 8, x + 24, 96], k % 2 ? "T" : "#1c3a22") } ground3(c, "#1c2a18", "T") })
BG4("bg_helideck", "#4a6a9a", (c) => { for (let k = 0; k < 4; k++) c.ellipse(20 + k * 52, 20 + (k % 2) * 8, 22, 6, "w"); c.rect(0, 70, LW3, 26, "D"); c.hline(0, 70, LW3, "W"); for (let k = 0; k < 6; k++) c.hline(8 + k * 32, 82, 18, "f"); ground3(c, "D", "e") })
BG4("bg_bridge", "#141c28", (c) => { c.rect(0, 0, LW3, GY, "#1c2636"); c.rect(0, 8, LW3, 34, "#3a5a8a"); for (let k = 0; k < 5; k++) c.ellipse(20 + k * 40, 24, 14, 4, "w"); c.rect(0, 42, LW3, 4, "e"); for (let k = 0; k < 6; k++) c.rect(6 + k * 32, 66, 24, 10, "B"); ground3(c, "K", "e") })
BG4("bg_cell", "#141c28", (c) => { c.rect(0, 0, LW3, GY, "#1c2636"); c.ellipse(96, 60, 46, 12, "e"); c.rect(52, 18, 88, 46, "#5a7aa0"); c.rect(54, 20, 84, 42, "#7a9ac0"); ground3(c, "K", "e") })
BG4("bg_engine", "#1a1a24", (c) => { c.rect(0, 0, LW3, GY, "K"); c.circ(140, 46, 30, "e"); c.circ(140, 46, 24, "D"); for (let k = 0; k < 6; k++) c.line(140, 46, 140 + Math.round(Math.cos(k) * 22), 46 + Math.round(Math.sin(k) * 22), "e"); ground3(c, "d", "e") })
BG4("bg_nyc", "#4a6a9a", (c) => { for (let i = 0; i < 9; i++) { const x = i * 22, h = 46 + (i * 19) % 36; c.rect(x, GY - h, 20, h, i % 2 ? "D" : "e"); for (let wy = GY - h + 4; wy < GY - 6; wy += 7) c.rect(x + 4, wy, 12, 3, "n") }
  c.rect(84, 6, 24, 90, "W"); c.rect(88, 2, 16, 8, "W"); c.text(86, 14, "STARK", "B"); ground3(c, "e", "W") })
BG4("bg_nycsky", "#2a3a60", (c) => { for (let i = 0; i < 9; i++) { const x = i * 22, h = 30 + (i * 19) % 26; c.rect(x, GY - h, 20, h, "D") } c.rect(84, 30, 24, 66, "W"); ground3(c, "e", "W") })
BG4("bg_towertop", "#2a3a60", (c) => { c.rect(0, 70, LW3, 26, "W"); c.hline(0, 70, LW3, "w"); c.rect(150, 40, 30, 30, "e"); for (let k = 0; k < 3; k++) c.rect(154 + k * 8, 46, 5, 5, "c"); ground3(c, "e", "W") })
BG4("bg_towerin", "#1c2636", (c) => { c.rect(0, 0, LW3, GY, "#2a3448"); c.rect(10, 10, 172, 40, "#3a5a8a"); for (let x = 10; x < 182; x += 43) c.vline(x, 10, 40, "W"); ground3(c, "W", "w") })
BG4("bg_space", "#05050f", (c) => { for (let k = 0; k < 60; k++) c.px((k * 53 + 7) % LW3, (k * 31 + 3) % LH3, k % 4 ? "e" : "w"); c.ellipse(150, 60, 40, 16, "D"); c.ellipse(150, 60, 30, 10, "K") })
BG4("bg_thanos", "#1a0a24", (c) => { for (let k = 0; k < 50; k++) c.px((k * 53 + 7) % LW3, (k * 31 + 3) % LH3, k % 3 ? "u" : "V"); c.poly([40, 108, 70, 60, 120, 56, 150, 108], "K"); c.rect(76, 40, 40, 30, "D") })
BG4("bg_river", "#5a8ac0", (c) => { c.rect(0, 64, LW3, 44, "B"); for (let k = 0; k < 10; k++) c.hline((k * 37) % LW3, 70 + (k * 7) % 30, 14, "n"); c.poly([0, 64, 40, 50, 80, 64], "t"); c.poly([130, 64, 170, 46, 192, 64], "t") })
BG4("bg_factory", "#3a3a48", (c) => { c.rect(0, 0, LW3, GY, "D"); for (let k = 0; k < 4; k++) c.rect(10 + k * 48, 20, 30, 20, "e"); c.rect(120, 70, 60, 26, "X"); for (let k = 0; k < 3; k++) c.rect(124 + k * 18, 74, 14, 10, "x"); ground3(c, "K", "f") })
