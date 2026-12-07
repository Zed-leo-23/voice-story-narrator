// 이벤트 쇼츠 "아이언맨 vs 닥터 둠: 다른 세계의 같은 토니 스타크" — 닥터 둠·마크1·엔드게임 아이언맨·가면 쓴 토니 + 배경.
// 몸 틀은 captain.px.js 의 fig/mk (48x48). 변신은 단계별 정지 그림(ton → dmask → doom).
include("infinity.px.js", { palette: true })

// 닥터 둠: 은빛 금속 가면, 초록 후드와 망토, 회색 갑옷, 초록 튜닉
const DOOM = { suit: "G", arm: "e", glove: "e", legs: "e", boots: "e", belt: "Y",
  chest: (c, x0) => { c.rect(x0 + 8, 23, 12, 4, "e"); c.rect(x0 + 12, 28, 4, 2, "Y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 1, 9, 9, "G"); c.ellipse(hx, hy, 6, 6, "W"); c.rect(hx - 4, hy - 1, 3, 1, "k"); c.rect(hx + 2, hy - 1, 3, 1, "k")
    c.vline(hx, hy - 4, 4, "e"); for (let k = 0; k < 3; k++) c.px(hx - 2 + k * 2, hy + 4, "k"); c.hline(hx - 3, hy + 3, 7, "e") } }
function doomPose(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { c.poly([14, 20, 32, 20, 37, 46, 9, 46], "G"); c.poly([16, 22, 30, 22, 33, 44, 13, 44], "t"); fig(c, { ...DOOM, ...extra }) }) }
doomPose("doom_s", {}); doomPose("doom_t", { front: "fwd" }); doomPose("doom_u", { front: "up" }); doomPose("doom_point", { front: "punch", back: "back" })
const greenFire = (c, x, y) => { c.circ(x + 2, y - 2, 4, "g"); c.circ(x + 2, y - 2, 2, "q") }
doomPose("doom_magic", { front: "up", deco: greenFire })
// 쇠 가면만 쓴 토니 (아직 망토 없음): 토니 정장 + 금속 가면
mk("dmask", { suit: "D", arm: "D", glove: "e", legs: "d", boots: "k", belt: "k", chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 6, "R") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "H"); c.ellipse(hx, hy + 1, 6, 6, "W"); c.rect(hx - 4, hy, 3, 1, "k"); c.rect(hx + 2, hy, 3, 1, "k"); c.hline(hx - 3, hy + 4, 7, "e") } })
// 마크 1: 동굴에서 만든 투박한 회색 갑옷
mk("mk1", { suit: "e", arm: "W", glove: "e", legs: "W", boots: "e", belt: "D", chest: (c, x0) => { c.circ(x0 + 14, 27, 2, "c"); c.rect(x0 + 9, 31, 10, 2, "D") },
  face: (c, hx, hy) => { c.rect(hx - 6, hy - 6, 13, 13, "e"); c.rect(hx - 4, hy - 1, 3, 1, "k"); c.rect(hx + 2, hy - 1, 3, 1, "k"); c.rect(hx - 2, hy + 3, 5, 2, "D") } })
// 엔드게임 아이언맨: 손에 여섯 돌이 박힌 나노 장갑
const nanoGauntlet = (c, x, y) => { c.rect(x - 2, y - 3, 6, 6, "y"); c.px(x - 1, y - 2, "b"); c.px(x + 1, y - 2, "r"); c.px(x + 3, y - 2, "v"); c.px(x - 1, y, "g"); c.px(x + 1, y, "o"); c.px(x + 3, y, "y") }
sprite("irn_end_s", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...IRON, deco: nanoGauntlet }))
sprite("irn_end_u", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...IRON, front: "up", deco: nanoGauntlet }))

// 배경 (192x108; 쇼츠에서는 왼쪽/오른쪽 절반 96 폭으로 잘라 쓴다)
const BGD = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 라트베리아 성: 초록 밤하늘, 뾰족 탑
BGD("bg_latveria", "#10281c", (c) => { for (let k = 0; k < 30; k++) c.px((k * 53) % 192, (k * 29) % 50, "q"); c.circ(150, 20, 9, "#d0f0c0")
  for (let k = 0; k < 5; k++) { const x = 10 + k * 38, h = 40 + (k % 2) * 18; c.rect(x, GY - h, 18, h, "D"); c.poly([x - 2, GY - h, x + 9, GY - h - 16, x + 20, GY - h], "G"); c.rect(x + 7, GY - h + 10, 4, 6, "f") }
  ground3(c, "d", "e") })
// 둠의 왕좌 방: 초록 휘장, 금빛 왕좌
BGD("bg_throne", "#1a2a1a", (c) => { c.rect(0, 0, LW3, GY, "#203820"); for (let x = 0; x < LW3; x += 24) { c.rect(x, 0, 10, GY, "G"); c.vline(x + 10, 0, GY, "t") }
  c.rect(30, 40, 36, 56, "Y"); c.rect(34, 44, 28, 30, "G"); c.rect(126, 40, 36, 56, "Y"); c.rect(130, 44, 28, 30, "G"); ground3(c, "K", "Y") })
// 등장용 하늘: 왼쪽 붉은 빛, 오른쪽 초록 빛
BGD("bg_redsky", "#200810", (c) => { for (let k = 0; k < 8; k++) c.rect(0, k * 12, LW3, 12, ["#200810", "#2a0c14", "#341018", "#40141c", "#4c1820", "#5a1c24", "#6a2028", "#7a242c"][k]); for (let k = 0; k < 30; k++) c.px((k * 61) % 192, (k * 23) % 70, "f"); ground3(c, "d", "r") })
BGD("bg_greensky", "#081a10", (c) => { for (let k = 0; k < 8; k++) c.rect(0, k * 12, LW3, 12, ["#081a10", "#0c2214", "#102a18", "#14321c", "#183a20", "#1c4224", "#204a28", "#24522c"][k]); for (let k = 0; k < 30; k++) c.px((k * 61) % 192, (k * 23) % 70, "q"); ground3(c, "d", "g") })

// ---------------------------------------------------------------- v2: 금속 마스크 닥터 둠 + 회전용 측면·뒷모습
// 마스크: 초록 후드 테두리 안에 은빛 금속 면, 사각 눈구멍 2개, 이마 세로 홈, 리벳 점 4개, 아래 호흡구. 몸: 초록 망토 + 회색 갑옷.
const DOOM2 = { suit: "W", arm: "e", glove: "e", legs: "e", boots: "D", belt: "y",
  chest: (c, x0) => { c.rect(x0 + 8, 23, 12, 3, "e"); c.vline(x0 + 14, 26, 8, "e"); c.rect(x0 + 12, 29, 4, 2, "y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 1, 9, 9, "T"); c.ellipse(hx, hy - 1, 8, 8, "G")
    c.rect(hx - 5, hy - 6, 11, 13, "W"); c.vline(hx - 4, hy - 5, 10, "w"); c.hline(hx - 5, hy - 6, 11, "e")
    c.rect(hx - 4, hy - 2, 3, 2, "k"); c.rect(hx + 2, hy - 2, 3, 2, "k")
    c.vline(hx, hy - 6, 4, "e"); c.vline(hx, hy, 2, "e")
    c.px(hx - 5, hy - 5, "K"); c.px(hx + 5, hy - 5, "K"); c.px(hx - 5, hy + 5, "K"); c.px(hx + 5, hy + 5, "K")
    c.rect(hx - 3, hy + 3, 7, 3, "e"); c.px(hx - 2, hy + 4, "k"); c.px(hx, hy + 4, "k"); c.px(hx + 2, hy + 4, "k") } }
function doom2(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { c.poly([13, 20, 33, 20, 38, 46, 8, 46], "G"); c.poly([15, 22, 31, 22, 35, 44, 11, 44], "T"); fig(c, { ...DOOM2, ...extra }) }) }
doom2("doom2_s", {}); doom2("doom2_t", { front: "fwd" }); doom2("doom2_u", { front: "up" }); doom2("doom2_point", { front: "punch", back: "back" })
doom2("doom2_magic", { front: "up", deco: greenFire })
// 둠 뒷모습: 초록 망토가 온몸을 덮고 후드 뒤
sprite("doom2_back", { w: 48, h: 48, outline: "k" }, (c) => { c.rect(19, 36, 4, 8, "e"); c.rect(25, 36, 4, 8, "e"); c.rect(18, 42, 5, 3, "D"); c.rect(25, 42, 5, 3, "D")
  c.poly([12, 20, 36, 20, 39, 44, 9, 44], "G"); c.vline(24, 22, 20, "T"); c.rect(10, 24, 4, 10, "e"); c.rect(34, 24, 4, 10, "e"); c.ellipse(24, 14, 9, 9, "G"); c.ellipse(24, 14, 6, 6, "T") })
// 둠 옆모습: 얇은 몸, 오른쪽을 보는 금속 옆얼굴
sprite("doom2_side", { w: 48, h: 48, outline: "k" }, (c) => { c.poly([18, 20, 30, 20, 32, 44, 15, 44], "G"); c.rect(21, 36, 5, 8, "e"); c.rect(20, 42, 8, 3, "D"); c.rect(20, 23, 8, 14, "W"); c.rect(21, 25, 3, 10, "e")
  c.ellipse(24, 14, 8, 9, "G"); c.rect(25, 9, 5, 12, "W"); c.rect(27, 12, 3, 2, "k"); c.rect(26, 17, 4, 2, "e"); c.px(28, 18, "k") })
// 아이언맨 뒷모습·옆모습
sprite("irn_back", { w: 48, h: 48, outline: "k" }, (c) => { c.rect(19, 36, 4, 8, "m"); c.rect(25, 36, 4, 8, "m"); c.rect(18, 42, 5, 3, "y"); c.rect(25, 42, 5, 3, "y")
  c.rect(18, 23, 12, 14, "m"); c.rect(20, 25, 8, 6, "M"); c.hline(18, 34, 12, "Y"); c.rect(14, 24, 4, 10, "m"); c.rect(30, 24, 4, 10, "m"); c.rect(14, 33, 4, 3, "y"); c.rect(30, 33, 4, 3, "y")
  c.ellipse(24, 15, 7, 7, "m"); c.vline(24, 9, 12, "M") })
sprite("irn_side", { w: 48, h: 48, outline: "k" }, (c) => { c.rect(21, 36, 5, 8, "m"); c.rect(20, 42, 8, 3, "y"); c.rect(20, 23, 8, 14, "m"); c.rect(26, 26, 2, 3, "c"); c.rect(21, 25, 3, 10, "M"); c.rect(21, 33, 3, 3, "y")
  c.ellipse(24, 15, 6, 7, "m"); c.rect(26, 11, 4, 10, "y"); c.rect(28, 14, 2, 1, "c") })
