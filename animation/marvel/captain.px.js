// 마블 예습 3편 "캡틴 아메리카: 퍼스트 어벤져" 쇼츠용. 카메라는 고정 — 액션은 캐릭터가 프레임마다 직접 움직인다.
// 아이용: 맞으면 데굴데굴·별 뿅, 방패로 막으면 팅. 피·상처 없음, 총은 겨누지 않고 장난감 광선만 방패로 막는다.
include("xmen.px.js", { palette: true })

// ---------------------------------------------------------------- 공통 몸 (48x48, 오른쪽을 본다)
// o: { suit, chest, arm, glove, legs, boots, belt, face(c,hx,hy), deco(c), front, back, stride, thin }
const SH = { down: [1, 8], fwd: [9, 1], up: [3, -10], back: [-6, 5], punch: [12, 0], wind: [-9, -3], block: [7, -1] }
function fig(c, o) {
  const x0 = 10, th = o.thin ? 2 : 0
  const st = o.stride || 0
  const back = SH[o.back || "down"], front = SH[o.front || "down"]
  // 뒤팔 (몸 뒤)
  c.line(x0 + 8 + th, 25, x0 + 8 + th + back[0], 25 + back[1], o.arm, 3); c.rect(x0 + 7 + th + back[0], 24 + back[1], 3, 3, o.glove)
  // 다리
  c.line(x0 + 11, 36, x0 + 11 - 4 * st, 43, o.legs, 4); c.line(x0 + 16, 36, x0 + 16 + 4 * st, 43, o.legs, 4)
  c.rect(x0 + 8 - 4 * st, 42, 6, 3, o.boots); c.rect(x0 + 14 + 4 * st, 42, 6, 3, o.boots)
  // 몸통
  c.rect(x0 + 8 + th, 23, 12 - 2 * th, 14, o.suit)
  if (o.chest) o.chest(c, x0)
  c.hline(x0 + 8 + th, 34, 12 - 2 * th, o.belt)
  // 머리
  c.ellipse(x0 + 14, 15, 7, 7, "s"); c.hline(x0 + 9, 21, 10, "S")
  o.face(c, x0 + 14, 15)
  // 앞팔
  c.line(x0 + 19 - th, 25, x0 + 19 - th + front[0], 25 + front[1], o.arm, 3); c.rect(x0 + 18 - th + front[0], 24 + front[1], 3, 3, o.glove)
  if (o.deco) o.deco(c, x0 + 19 - th + front[0], 25 + front[1])
}
const eyes = (c, hx, hy, look = 1) => { c.rect(hx - 3 + look, hy, 1, 2, "k"); c.rect(hx + 3 + look, hy, 1, 2, "k") }

// 작은 방패 (빨강·하양·빨강·파랑 + 하얀 별), 돌아가는 방패
sprite("shield_s", { w: 15, h: 15, outline: "k" }, circ(7, 7, 7, "r"), circ(7, 7, 5, "w"), circ(7, 7, 3, "r"), circ(7, 7, 2, "b"), px(7, 6, "w"), hline(6, 7, 3, "w"), px(6, 8, "w"), px(8, 8, "w"))
sprite("shield_spin", { w: 15, h: 7, outline: "k" }, ellipse(7, 3, 7, 3, "r"), ellipse(7, 3, 5, 2, "w"), ellipse(7, 3, 3, 1, "r"), hline(6, 3, 3, "b"))
sprite("lid", { w: 13, h: 13, outline: "k" }, circ(6, 6, 6, "e"), circ(6, 6, 4, "W"), circ(6, 6, 1, "e"))   // 쓰레기통 뚜껑 방패

// ---------------------------------------------------------------- 캡틴 아메리카
const CAP = { suit: "b", arm: "b", glove: "r", legs: "B", boots: "r", belt: "r",
  chest: (c, x0) => { c.px(x0 + 13, 26, "w"); c.hline(x0 + 12, 27, 3, "w"); c.px(x0 + 12, 28, "w"); c.px(x0 + 14, 28, "w")
    for (let k = 0; k < 2; k++) c.hline(x0 + 9, 31 + k * 2, 10, k ? "w" : "r") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 2, 7, 5, "b"); c.rect(hx - 5, hy - 1, 10, 3, "b")
    c.rect(hx - 1, hy - 6, 3, 1, "w"); c.px(hx - 1, hy - 5, "w"); c.px(hx + 1, hy - 5, "w")          // 이마의 A
    c.px(hx - 6, hy - 3, "w"); c.px(hx - 7, hy - 4, "w"); c.px(hx + 6, hy - 3, "w"); c.px(hx + 7, hy - 4, "w")   // 날개
    c.rect(hx - 3, hy, 1, 2, "k"); c.rect(hx + 3, hy, 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "S") } }
const capPose = (extra) => (c) => fig(c, { ...CAP, ...extra })
const withShield = (dx, dy, name = "shield_s") => (c, hx, hy) => c.stamp(name, hx + dx, hy + dy)
sprite("cap_stand", { w: 48, h: 48, outline: "k" }, capPose({ front: "block", deco: withShield(-2, -8) }))
sprite("cap_hero", { w: 48, h: 48, outline: "k" }, capPose({ front: "up", back: "down", deco: withShield(-6, -10) }))
sprite("cap_run1", { w: 48, h: 48, outline: "k" }, capPose({ stride: 1, front: "block", back: "back", deco: withShield(-1, -8) }))
sprite("cap_run2", { w: 48, h: 48, outline: "k" }, capPose({ stride: -1, front: "block", back: "fwd", deco: withShield(-1, -8) }))
sprite("cap_block", { w: 48, h: 48, outline: "k" }, capPose({ stride: 1, front: "block", back: "back", deco: withShield(1, -9) }))
sprite("cap_wind", { w: 48, h: 48, outline: "k" }, capPose({ stride: -1, front: "wind", back: "fwd", deco: withShield(-8, -9) }))
sprite("cap_throw", { w: 48, h: 48, outline: "k" }, capPose({ stride: 1, front: "punch", back: "back" }))
sprite("cap_catch", { w: 48, h: 48, outline: "k" }, capPose({ front: "up", back: "back", deco: withShield(-6, -12) }))
sprite("cap_flex", { w: 48, h: 48, outline: "k" }, capPose({ front: "up", back: "up" }))
sprite("cap_sleep", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...CAP, face: (c, hx, hy) => { CAP.face(c, hx, hy); c.rect(hx - 3, hy + 1, 2, 1, "k"); c.rect(hx + 2, hy + 1, 2, 1, "k") } }))

// 작은 스티브 (실험 전): 가늘고 작다, 쓰레기통 뚜껑 방패
const STEVE = { thin: true, suit: "x", arm: "x", glove: "s", legs: "X", boots: "J", belt: "J",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "y"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
sprite("steve_stand", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...STEVE, front: "block", deco: withShield(0, -6, "lid") }))
sprite("steve_fist", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...STEVE, front: "up", back: "down" }))
sprite("steve_down", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...STEVE, stride: 1, front: "fwd", back: "back",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "y"); c.line(hx - 4, hy, hx - 2, hy + 2, "k"); c.line(hx - 4, hy + 2, hx - 2, hy, "k"); c.line(hx + 2, hy, hx + 4, hy + 2, "k"); c.line(hx + 2, hy + 2, hx + 4, hy, "k") } }))

// 버키 (갈색 머리, 파란 재킷), 펙기 카터 (갈색 머리, 카키 군복, 빨간 입술)
const BUCKY = { suit: "n", arm: "n", glove: "s", legs: "J", boots: "k", belt: "J", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
sprite("bucky_tied", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...BUCKY, front: "down", back: "down" }); c.hline(16, 28, 18, "X"); c.hline(16, 31, 18, "X") })
sprite("bucky_cheer", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...BUCKY, front: "up", back: "up", face: (c, hx, hy) => { BUCKY.face(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 2, "R") } }))
const PEGGY = { suit: "x", arm: "x", glove: "s", legs: "X", boots: "J", belt: "J", face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "h"); c.rect(hx - 8, hy - 4, 3, 9, "h"); c.rect(hx + 6, hy - 4, 3, 9, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "r") } }
sprite("peggy_wave", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...PEGGY, front: "up" }))
sprite("peggy_stand", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...PEGGY }))

// 히드라 병사 (검은 옷, 고글 헬멧), 장난감 광선총 — 아래로 들고 있다가 옆으로 쏜다(사람을 겨누지 않음)
const SOLD = { suit: "d", arm: "d", glove: "k", legs: "D", boots: "k", belt: "e",
  chest: (c, x0) => { c.rect(x0 + 12, 26, 4, 3, "R") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 3, 8, 5, "D"); c.rect(hx - 5, hy - 1, 11, 3, "c"); c.hline(hx - 1, hy + 4, 3, "S") } }
const blaster = (c, x, y) => { c.rect(x - 2, y - 1, 7, 3, "e"); c.rect(x + 4, y - 1, 2, 2, "c") }
sprite("soldier_stand", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SOLD, front: "down", deco: blaster }))
sprite("soldier_shoot", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SOLD, front: "fwd", deco: blaster }))
sprite("soldier_salute", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SOLD, front: "up" }))
sprite("soldier_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SOLD, stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { SOLD.face(c, hx, hy); c.rect(hx - 5, hy - 1, 11, 3, "W"); c.px(hx - 3, hy, "k"); c.px(hx + 3, hy, "k") } }))

// 레드 스컬 (빨간 얼굴, 검은 눈두덩, 초록·검정 군복) — 만화 악당처럼
const SKULL = { suit: "T", arm: "T", glove: "k", legs: "d", boots: "k", belt: "k",
  chest: (c, x0) => { c.rect(x0 + 12, 25, 4, 4, "k"); c.px(x0 + 13, 26, "r") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.ellipse(hx, hy - 6, 7, 2, "T"); c.rect(hx - 4, hy - 1, 3, 3, "k"); c.rect(hx + 2, hy - 1, 3, 3, "k")
    c.px(hx - 3, hy, "y"); c.px(hx + 3, hy, "y"); c.px(hx, hy + 2, "R"); c.hline(hx - 3, hy + 4, 7, "R") } }
const cube = (c, x, y) => { c.rect(x - 1, y - 7, 8, 8, "c"); c.rect(x, y - 6, 6, 6, "n"); c.rect(x + 1, y - 5, 2, 2, "C") }
sprite("skull_hold", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SKULL, front: "fwd", deco: cube }))
sprite("skull_laugh", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SKULL, front: "up", back: "up", deco: cube }))
sprite("skull_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SKULL, stride: 1, front: "back", back: "fwd" }))

// 실험 기계 (캡슐), 얼음 덩어리, 나무개구리
sprite("frog", { w: 20, h: 14, outline: "k" }, ellipse(10, 9, 8, 5, "g"), circ(5, 4, 3, "g"), circ(15, 4, 3, "g"), px(5, 4, "k"), px(15, 4, "k"), hline(7, 9, 6, "G"), rect(1, 11, 4, 2, "G"), rect(15, 11, 4, 2, "G"))
sprite("frog_ice", { base: "frog", swap: { g: "i", G: "I" } })
sprite("frog_jump", { w: 20, h: 16, outline: "k" }, ellipse(10, 7, 8, 5, "g"), circ(5, 3, 3, "g"), circ(15, 3, 3, "g"), px(5, 3, "k"), px(15, 3, "k"), line(4, 10, 0, 15, "G", 2), line(16, 10, 20, 15, "G", 2))

// ---------------------------------------------------------------- 장면 (120x96, 12fps, 루프)
const SW = 120, SHH = 96
const SC = (name, frames, bg, fn) => scene(name, { w: SW, h: SHH, bg, frames, fps: 12 }, fn)
const ground = (c, y = 88, col = "K", top = "e") => { c.rect(0, y, SW, SHH - y, col); c.hline(0, y, SW, top) }
const sky = (c) => { for (let k = 0; k < 18; k++) c.px((k * 37 + 5) % SW, (k * 23 + 3) % 50, k % 3 ? "K" : "W") }
const stars = (c, x, y, fi) => { for (let k = 0; k < 3; k++) { const a = fi * 0.7 + k * 2.1; c.px(Math.round(x + Math.cos(a) * 7), Math.round(y + Math.sin(a) * 2), k % 2 ? "f" : "y") } }
const pow = (c, x, y, r, col = "f") => { for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.line(x, y, Math.round(x + Math.cos(a) * r), Math.round(y + Math.sin(a) * r), k % 2 ? col : "w") } }
const twinkle = (c, x, y, col = "w") => { c.px(x, y, col); c.px(x - 1, y, col); c.px(x + 1, y, col); c.px(x, y - 1, col); c.px(x, y + 1, col) }

// 1) 오프닝: 캡틴이 방패를 번쩍 (방패 반짝)
SC("c01_intro", 24, "z", (c, fi) => { sky(c); ground(c)
  for (let k = 0; k < 5; k++) c.hline(0, 60 + k * 5, SW, k % 2 ? "M" : "z")      // 뒤에 은은한 줄무늬
  c.stamp(fi < 12 ? "cap_stand" : "cap_hero", 36, 40 + (fi % 12 < 6 ? 0 : 1))
  if (fi >= 13 && fi <= 17) twinkle(c, 52, 30 - (fi - 13), fi % 2 ? "w" : "f")
  for (let k = 0; k < 4; k++) if ((fi + k * 3) % 12 < 2) twinkle(c, 12 + k * 30, 14 + (k % 2) * 10, "f")
})
// 2) 작고 약한 스티브 (브루클린 골목)
const bricks = (c) => { c.rect(0, 0, SW, 88, "M"); for (let y = 0; y < 88; y += 6) for (let x = (y / 6) % 2 * 6; x < SW; x += 12) c.rect(x, y, 11, 5, "m")
  c.rect(14, 16, 18, 22, "z"); c.rect(86, 16, 18, 22, "z"); c.rect(16, 18, 14, 18, "n"); c.rect(88, 18, 14, 18, "n") }
SC("c02_steve", 24, "z", (c, fi) => { bricks(c); ground(c, 88, "e", "W")
  c.stamp("steve_stand", 36, 40 - (fi % 12 < 6 ? 0 : 1)) })
// 3) 넘어져도 다시 일어나! (넘어짐 → 별 뿅 → 벌떡)
SC("c03_getup", 24, "z", (c, fi) => { bricks(c); ground(c, 88, "e", "W")
  if (fi < 6) c.stamp("steve_stand", 36, 40)
  else if (fi < 15) { c.stamp("steve_down", 30, 54, { rot: 90 }); stars(c, 44, 64, fi) }
  else if (fi < 18) c.stamp("steve_down", 34, 44)
  else c.stamp("steve_fist", 36, 40 - (fi === 18 ? 3 : 0))
  if (fi === 6 || fi === 7) pow(c, 40, 84, 5, "W")
})
// 4a) 슈퍼 솔저 실험: 캡슐이 파랗게 → 문이 열리고 캡틴 등장
SC("c04_serum", 36, "#101a2a", (c, fi) => { ground(c, 88, "e", "W")
  const glow = fi < 18 ? (fi % 4 < 2 ? "n" : "c") : fi < 21 ? "C" : "c"
  c.rect(30, 14, 60, 74, "e"); c.rect(33, 17, 54, 68, glow)
  if (fi < 21) { c.rect(56, 40, 8, 30, "K"); c.circ(60, 34, 5, "K"); c.rect(33, 17, 54, 2, "W") }      // 안의 작은 실루엣
  else { c.rect(33, 17, 10, 68, "W"); c.rect(77, 17, 10, 68, "W"); c.stamp("cap_flex", 36, 40 - (fi < 24 ? 3 : 0)) }
  if (fi >= 21) for (let k = 0; k < 4; k++) if ((fi + k * 2) % 6 < 2) twinkle(c, 30 + k * 20, 20 + (k % 2) * 30, "f")
  c.rect(24, 8, 72, 6, "D"); c.rect(24, 86, 72, 3, "D")
})
// 4b) 버키 구출: 달려와서 방패로 쿵 → 병사 데굴데굴 → 버키 만세
SC("c05_rescue", 36, "#1a2018", (c, fi) => { ground(c, 88, "T", "t"); c.rect(0, 0, SW, 12, "T")
  // 버키 (오른쪽, 묶였다가 풀려 만세)
  c.stamp(fi < 24 ? "bucky_tied" : "bucky_cheer", 78, 40 - (fi >= 24 && fi % 4 < 2 ? 3 : 0), { flip: "x" })
  // 병사: 버티다가 방패에 맞고 데굴데굴 → 어질어질
  if (fi < 10) c.stamp("soldier_stand", 46, 40, { flip: "x" })
  else if (fi < 18) { const k = fi - 10; c.stamp("soldier_dizzy", 46 + k * 2, 44 + (k % 2) * 2, { rot: [90, 180, 270, 0][k % 4] }) }
  else { c.stamp("soldier_dizzy", 58, 40, { flip: "x" }); stars(c, 72, 44, fi) }
  // 캡틴: 왼쪽에서 달려옴 → 방패 쿵 → 엄지척
  if (fi < 9) c.stamp(fi % 2 ? "cap_run1" : "cap_run2", -8 + fi * 4, 40 - (fi % 2))
  else if (fi < 14) c.stamp("cap_block", 26, 40)
  else c.stamp(fi < 24 ? "cap_stand" : "cap_hero", 22, 40)
  if (fi === 10 || fi === 11) pow(c, 60, 62, fi === 10 ? 7 : 9)
})
// 5) 레드 스컬과 파란 상자 (빛이 웅웅)
SC("c06_skull", 24, "#1a1020", (c, fi) => { ground(c, 88, "K", "R"); c.rect(0, 0, SW, 10, "M")
  const r = 10 + (fi % 6)
  c.ellipse(72, 44, r + 6, r, fi % 2 ? "n" : "B", true)
  c.stamp("soldier_salute", 2, 42); c.stamp("soldier_salute", 86, 42, { flip: "x" })
  c.stamp("skull_hold", 38, 40 - (fi % 12 < 6 ? 0 : 1))
})
SC("c07_skull_line", 24, "#1a1020", (c, fi) => { ground(c, 88, "K", "R"); c.rect(0, 0, SW, 10, "M")
  const r = 12 + (fi % 4) * 2; c.ellipse(64, 40, r + 8, r, fi % 2 ? "c" : "n", true)
  c.stamp(fi % 12 < 6 ? "skull_laugh" : "skull_hold", 36, 40 - (fi % 6 < 3 ? 2 : 0))
})
// 6a) 마지막 싸움: 광선 뿅 → 방패로 팅 → 방패 던지기 → 병사·레드 스컬 데굴데굴 → 방패가 돌아와 착!
SC("c08_battle", 48, "#16182a", (c, fi) => { sky(c); ground(c)
  c.rect(84, 50, 34, 38, "e"); c.hline(84, 50, 34, "W")                           // 상자 더미 (레드 스컬 받침)
  // 레드 스컬 (상자 위)
  if (fi < 34) c.stamp("skull_hold", 74, 2, { flip: "x" })
  else if (fi < 40) c.stamp("skull_dizzy", 74 + (fi - 34), 6, { rot: [90, 180, 270, 0][(fi - 34) % 4] })
  else { c.stamp("skull_dizzy", 78, 2, { flip: "x" }); stars(c, 92, 6, fi) }
  // 병사 (오른쪽 아래): 옆으로 장난감 광선 → 맞고 데굴
  if (fi < 28) c.stamp(fi >= 4 && fi < 8 ? "soldier_shoot" : "soldier_stand", 56, 40, { flip: "x" })
  else if (fi < 34) { const k = fi - 28; c.stamp("soldier_dizzy", 58 + k, 44, { rot: [90, 180, 270, 0][k % 4] }) }
  else { c.stamp("soldier_dizzy", 60, 40, { flip: "x" }); stars(c, 74, 44, fi) }
  // 장난감 광선 (파란 공 뿅)
  if (fi >= 6 && fi < 14) { const x = 56 - (fi - 6) * 4; c.circ(x, 66, 2, "c"); c.px(x, 66, "C"); c.hline(x + 3, 66, 3, "n") }
  if (fi === 14 || fi === 15) pow(c, 30, 64, fi === 14 ? 5 : 7, "c")                 // 방패에 팅!
  // 캡틴 (왼쪽)
  const cap = fi < 16 ? "cap_block" : fi < 20 ? "cap_wind" : fi < 44 ? "cap_throw" : "cap_catch"
  c.stamp(cap, 2, 40)
  // 날아가는 방패: 병사 → 위로 튕겨 레드 스컬 → 돌아옴
  let sx = null, sy = null
  if (fi >= 20 && fi < 28) { sx = 30 + (fi - 20) * 4; sy = 60 }
  else if (fi >= 28 && fi < 34) { sx = 62 + (fi - 28) * 4; sy = 60 - (fi - 28) * 7 }
  else if (fi >= 34 && fi < 44) { const k = (fi - 34) / 10; sx = Math.round(86 - k * 64); sy = Math.round(18 + k * 22 + Math.sin(k * Math.PI) * -10) }
  if (sx !== null) c.stamp("shield_spin", sx, sy)
  if (fi === 28 || fi === 29) pow(c, 66, 62, fi === 28 ? 6 : 8)
  if (fi === 34 || fi === 35) pow(c, 88, 20, fi === 34 ? 6 : 8)
  if (fi >= 44 && fi < 47) twinkle(c, 14, 26, "f")
})
// 6b) 얼음 바다에서 쿨쿨 (얼음 속 캡틴, 눈, Z)
SC("c09_ice", 24, "#203048", (c, fi) => { c.rect(0, 70, SW, 26, "B"); c.hline(0, 70, SW, "n")
  c.rect(20, 46, 80, 34, "I"); c.rect(22, 48, 76, 30, "i")
  c.stamp("cap_sleep", 34, 28, { rot: 90 })
  c.rect(22, 48, 76, 30, "i"); c.rect(20, 46, 80, 34, "I"); c.rect(22, 48, 76, 30, "i")     // 다시 얼음을 덮고
  c.stamp("cap_sleep", 34, 28, { rot: 90 })
  for (let k = 0; k < 6; k++) c.px(24 + k * 13, 50 + (k * 7) % 24, "w")
  const gx = 22 + (fi * 4) % 76; c.vline(gx, 49, 6, "w"); c.vline(gx + 1, 51, 4, "w")        // 얼음 반짝임이 지나감
  for (let k = 0; k < 3; k++) { const p = (fi + k * 8) % 24; c.text(80 + k * 4, 40 - p, "Z", "w") }
  for (let k = 0; k < 20; k++) c.px((k * 31 + fi) % SW, (k * 17 + fi * 2) % 70, "w")
})
// 7) 과학 한 스푼: 꽁꽁 언 개구리 → 해가 뜨고 녹아 → 폴짝!
SC("c10_frog", 36, "#203048", (c, fi) => {
  const sun = Math.max(0, Math.min(1, (fi - 10) / 8))
  if (fi >= 10) c.rect(0, 0, SW, 70, "#4a7ac0")
  c.circ(96, Math.round(70 - sun * 50), 8, "f")
  c.rect(0, 70, SW, 26, fi < 18 ? "i" : "g"); c.hline(0, 70, SW, fi < 18 ? "w" : "G")
  if (fi < 12) { c.rect(40, 50, 30, 22, "c"); c.stamp("frog_ice", 44, 56); for (let k = 0; k < 12; k++) c.px((k * 29 + fi * 3) % SW, (k * 13 + fi * 3) % 66, "w") }
  else if (fi < 18) { c.rect(40, 50 + (fi - 12) * 3, 30, 22 - (fi - 12) * 3, "c"); c.stamp("frog", 44, 56); c.px(46, 74 + (fi % 3), "c"); c.px(64, 74 + ((fi + 1) % 3), "c") }
  else if (fi < 30) { const k = (fi - 18) / 12; c.stamp("frog_jump", Math.round(44 + k * 30), Math.round(56 - Math.sin(k * Math.PI) * 30)) }
  else { c.stamp("frog", 74, 56); if (fi < 33) pow(c, 84, 70, 5, "y") }
})
// 8) 마무리: 버키·캡틴·펙기, 방패를 위로 던졌다 착!
SC("c11_outro", 24, "z", (c, fi) => { sky(c); ground(c)
  c.stamp("bucky_cheer", -4, 40 - (fi % 6 < 3 ? 2 : 0)); c.stamp("peggy_wave", 76, 40, { flip: "x" })
  const up = fi >= 4 && fi < 20
  c.stamp(up ? "cap_flex" : "cap_catch", 36, 40)
  if (up) { const k = (fi - 4) / 16; c.stamp("shield_spin", 48, Math.round(26 - Math.sin(k * Math.PI) * 24)) }
  if (fi >= 20 && fi < 23) twinkle(c, 50, 30, "f")
})

// ================================================================ 3편 긴 영상 (16:9, 192x108 → 10배 = 1920x1080), 카메라 고정
// 인물 세트: 이름_s(서기) _w1 _w2(걷기) _u(팔 번쩍) _t(말하기 손짓)
function mk(name, def) {
  sprite(name + "_s", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...def }))
  sprite(name + "_w1", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...def, stride: 1, back: "fwd", front: def.hold ? def.front : "back" }))
  sprite(name + "_w2", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...def, stride: -1, back: "back", front: def.hold ? def.front : "fwd" }))
  sprite(name + "_u", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...def, front: "up" }))
  sprite(name + "_t", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...def, front: "fwd" }))
}
mk("stv", { ...STEVE })
mk("cap", { ...CAP, front: "block", hold: true, deco: withShield(-1, -8) })
mk("bky", { ...BUCKY, suit: "T", arm: "T", legs: "t" })                         // 군복 입은 버키
mk("peg", { ...PEGGY })
mk("ers", { suit: "w", arm: "w", glove: "s", legs: "e", boots: "k", belt: "W",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "W"); c.rect(hx - 5, hy - 1, 4, 3, "c"); c.rect(hx + 1, hy - 1, 4, 3, "c"); c.hline(hx - 1, hy, 2, "k"); c.hline(hx - 2, hy + 4, 5, "W") } })   // 에르스킨 박사: 흰 가운, 안경, 흰 수염
mk("how", { suit: "j", arm: "j", glove: "s", legs: "J", boots: "k", belt: "k",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); eyes(c, hx, hy); c.hline(hx - 3, hy + 3, 7, "k") } })   // 하워드 스타크: 콧수염
mk("off", { suit: "T", arm: "T", glove: "s", legs: "t", boots: "k", belt: "J",
  face: (c, hx, hy) => { c.rect(hx - 7, hy - 8, 15, 4, "T"); c.hline(hx - 8, hy - 4, 17, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })  // 군인·장교 (모자)
mk("bly", { suit: "j", arm: "j", glove: "s", legs: "K", boots: "k", belt: "k",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "H"); c.hline(hx - 4, hy - 1, 3, "k"); c.hline(hx + 2, hy - 1, 3, "k"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 5, "k") } })  // 덩치 큰 심술쟁이
mk("spy", { suit: "D", arm: "D", glove: "k", legs: "d", boots: "k", belt: "k",
  face: (c, hx, hy) => { c.rect(hx - 8, hy - 7, 17, 3, "d"); c.rect(hx - 5, hy - 10, 11, 4, "d"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })  // 모자 쓴 첩자
mk("sld", { ...SOLD })
mk("skl", { ...SKULL, deco: cube, front: "fwd", hold: true })
mk("fury", { suit: "d", arm: "d", glove: "k", legs: "d", boots: "k", belt: "k",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "j"); c.rect(hx - 4, hy - 1, 3, 3, "k"); c.line(hx - 6, hy - 4, hx + 6, hy - 3, "k"); c.rect(hx + 3, hy, 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "J") } })  // 닉 퓨리: 안대

const LW3 = 192, LH3 = 108, GY = 96            // 땅 높이: 인물(48)이 화면 가운데~아래를 채운다
const SL = (name, bg, fn, frames = 48) => scene(name, { w: LW3, h: LH3, bg, frames, fps: 12 }, fn)
const pp = (fi, n = 48) => { const k = (fi % n) / n; return k < 0.5 ? k * 2 : 2 - k * 2 }     // 0→1→0
// 걷는 사람: x0~x1 를 오가며, 방향에 맞게 뒤집고 다리를 번갈아
function walker(c, fi, set, x0, x1, y, n = 48, step = 2) {
  const k = (fi % n) / n, back = k >= 0.5, x = Math.round(x0 + (x1 - x0) * pp(fi, n))
  c.stamp(set + (Math.floor(fi / step) % 2 ? "_w1" : "_w2"), x, y, back ? { flip: "x" } : {})
}
const bobY = (fi, p = 6) => (fi % p < p / 2 ? 0 : 1)
const ground3 = (c, col = "K", top = "e") => { c.rect(0, GY, LW3, LH3 - GY, col); c.hline(0, GY, LW3, top) }
const city = (c, fi, night = true) => {          // 1940년대 브루클린: 벽돌 건물과 창문 불빛
  for (let i = 0; i < 7; i++) { const x = i * 28, h = 40 + (i * 13) % 26; c.rect(x, GY - h, 26, h, i % 2 ? "M" : "j")
    for (let wy = GY - h + 5; wy < GY - 8; wy += 9) for (let wx = x + 3; wx < x + 23; wx += 7) c.rect(wx, wy, 4, 5, ((wx + wy + Math.floor(fi / 12)) % 5 === 0) ? "f" : night ? "z" : "n") }
  ground3(c, "e", "W")
}
const lab = (c, fi) => { c.rect(0, 0, LW3, GY, "D"); for (let x = 0; x < LW3; x += 24) c.vline(x, 0, GY, "K")
  c.rect(0, 8, LW3, 4, "e"); for (let k = 0; k < 8; k++) c.rect(6 + k * 23, 22, 6, 4, (fi + k) % 6 < 3 ? "g" : "r"); ground3(c, "K", "W") }
const base = (c, fi) => { c.rect(0, 0, LW3, GY, "K"); for (let x = 8; x < LW3; x += 46) { c.rect(x, 10, 22, 34, "R"); c.circ(x + 11, 24, 6, "k"); c.circ(x + 11, 24, 3, "R") }
  for (let k = 0; k < 4; k++) c.rect(30 + k * 46, 4, 6, 3, (fi + k * 3) % 8 < 4 ? "f" : "Y"); ground3(c, "d", "e") }
const sky3 = (c, fi) => { for (let k = 0; k < 26; k++) c.px((k * 37 + 5) % LW3, (k * 23 + 3) % 60, (k + Math.floor(fi / 6)) % 4 ? "K" : "W") }
const snowfall = (c, fi, col = "w") => { for (let k = 0; k < 40; k++) c.px((k * 37 + fi * (1 + k % 2)) % LW3, (k * 23 + fi * 2) % LH3, col) }
const mountains = (c, fi, speed = 2) => { const o = (fi * speed) % 64
  for (let k = -1; k < 5; k++) { const x = k * 64 - o; c.poly([x, 70, x + 32, 30, x + 64, 70], "I"); c.poly([x + 22, 40, x + 32, 30, x + 42, 40], "w") } }

// 1) 인트로: 캡틴·버키·펙기 (캡틴이 방패를 번쩍 → 반짝)
SL("D01_intro", "z", (c, fi) => { sky3(c, fi); ground3(c)
  for (let k = 0; k < 5; k++) c.hline(0, 62 + k * 6, LW3, k % 2 ? "M" : "z")
  c.stamp("bky_u", 6, 48 + bobY(fi)); c.stamp("peg_u", 138, 48 + bobY(fi + 3), { flip: "x" })
  c.stamp(fi % 24 < 12 ? "cap_stand" : "cap_hero", 72, 48)
  if (fi % 24 >= 13 && fi % 24 <= 17) twinkle(c, 88, 38 - (fi % 24 - 13), "f")
  for (let k = 0; k < 6; k++) if ((fi + k * 5) % 16 < 2) twinkle(c, 14 + k * 32, 12 + (k % 2) * 14, "f") })
// 2) 브루클린의 작은 스티브 (걸어 다님)
SL("D02_brooklyn", "z", (c, fi) => { city(c, fi); walker(c, fi, "stv", 10, 140, 48) })
// 2b) 심술쟁이 앞에서도 물러서지 않는 스티브 (밀려 넘어졌다가 다시 벌떡)
SL("D02_bully", "z", (c, fi) => { city(c, fi)
  c.stamp(fi % 24 < 8 ? "bly_t" : "bly_s", 104, 48, { flip: "x" })
  const f = fi % 24
  if (f < 8) c.stamp("steve_stand", 52, 48)
  else if (f < 16) { c.stamp("steve_down", 40, 62, { rot: 90 }); stars(c, 54, 72, fi) }
  else c.stamp(f < 19 ? "steve_down" : "steve_fist", 50, 48)
  if (f === 8 || f === 9) pow(c, 56, 92, 5, "W") }, 24)
// 3) 버키와 스티브, 버키는 군인이 되어 떠남
SL("D03_bucky", "z", (c, fi) => { city(c, fi); walker(c, fi, "bky", 20, 120, 48); walker(c, fi + 6, "stv", 0, 100, 48) })
// 3b) 입대 신청 — 또 떨어짐 (도장 쾅, 손가락으로 세기)
SL("D03_rejected", "#3a3a4a", (c, fi) => { c.rect(0, 0, LW3, GY, "e"); c.rect(10, 10, 60, 30, "W"); c.text(16, 18, "ARMY", "R", { scale: 2 }); ground3(c, "j", "x")
  c.rect(96, 66, 70, 30, "j"); c.hline(96, 66, 70, "x"); c.stamp("off_s", 120, 26)
  const f = fi % 24; c.stamp(f < 12 ? "stv_t" : "stv_s", 40, 48)
  if (f >= 12) { c.rect(110, 54, 18, 12, "W"); c.line(112, 56, 126, 64, "r", 2); c.line(126, 56, 112, 64, "r", 2) }      // 빨간 X 도장
  if (f === 12 || f === 13) pow(c, 119, 60, 5, "r") }, 24)
// 4) 에르스킨 박사와 스티브의 대화 (서로 손짓)
SL("D04_erskine", "z", (c, fi) => { lab(c, fi); c.stamp(fi % 16 < 8 ? "ers_t" : "ers_s", 112, 48, { flip: "x" }); c.stamp(fi % 16 >= 8 ? "stv_t" : "stv_s", 44, 48) })
// 5) 훈련장: 가짜 장난감 폭탄 → 다들 도망, 스티브는 몸을 날려 덮음 → 피식 (가짜라 아무 일 없음)
SL("D05_training", "#5a9ad8", (c, fi) => { c.rect(0, 60, LW3, 36, "t"); c.poly([150, 60, 170, 40, 190, 60], "T"); ground3(c, "t", "g")
  c.vline(20, 30, 30, "e"); c.rect(21, 30, 12, 8, "r")
  const f = fi % 48
  const bx = f < 10 ? 150 - f * 8 : 70, by = f < 10 ? 60 + Math.round(Math.sin(f / 10 * Math.PI) * -20) + f * 2 : 84
  if (f < 30) { c.circ(bx, by, 4, "k"); c.px(bx + 2, by - 5, f % 2 ? "f" : "F") }
  if (f < 12) { c.stamp("off_s", 110, 48); c.stamp("off_s", 140, 48, { flip: "x" }); c.stamp("stv_s", 30, 48) }
  else if (f < 30) { c.stamp(f % 2 ? "off_w1" : "off_w2", 110 + (f - 12) * 3, 48); c.stamp(f % 2 ? "off_w2" : "off_w1", 130 - (f - 12) * 7, 48, { flip: "x" })
    c.stamp("steve_down", 52, 62, { rot: 90 }) }
  else { c.stamp("steve_fist", 52, 48); c.ellipse(70, 88, 6 + (f - 30) / 3, 3, "W", true); for (let k = 0; k < 4; k++) c.px(60 + k * 6, 76 - ((f - 30) % 6), "y") } })
// 6) 실험실: 하워드가 레버, 박사·펙기가 지켜보고, 캡슐이 웅웅
SL("D06_lab", "z", (c, fi) => { lab(c, fi)
  const glow = fi % 4 < 2 ? "n" : "c"; c.rect(80, 26, 34, 70, "e"); c.rect(83, 29, 28, 64, glow); c.rect(94, 52, 6, 30, "K"); c.circ(97, 46, 4, "K")
  c.rect(150, 70, 30, 26, "e"); for (let k = 0; k < 3; k++) c.rect(154 + k * 9, 74, 5, 4, (fi + k) % 4 < 2 ? "f" : "g")
  c.stamp(fi % 12 < 6 ? "how_t" : "how_u", 134, 48, { flip: "x" }); c.stamp("ers_s", 34, 48); c.stamp("peg_s", 2, 48 + bobY(fi)) })
// 6b) 문이 열리고 키 크고 튼튼해진 스티브! 다들 깜짝
SL("D06_reveal", "z", (c, fi) => { lab(c, fi)
  c.rect(80, 26, 34, 70, "e"); c.rect(83, 29, 28, 64, "c"); c.rect(83, 29, 6, 64, "W"); c.rect(105, 29, 6, 64, "W")
  c.stamp(fi % 24 < 12 ? "cap_flex" : "cap_hero", 72, 46)
  c.stamp("ers_u", 22, 48 - (fi % 8 < 4 ? 2 : 0)); c.stamp("peg_u", 138, 48 - (fi % 8 >= 4 ? 2 : 0), { flip: "x" })
  for (let k = 0; k < 5; k++) if ((fi + k * 4) % 12 < 2) twinkle(c, 76 + k * 9, 30 + (k % 3) * 12, "f") })
// 7) 약을 훔친 첩자를 쫓는 스티브 (거리를 달림)
SL("D07_chase", "z", (c, fi) => { const o = (fi * 4) % 28
  for (let i = -1; i < 8; i++) { const x = i * 28 - o; c.rect(x, 50, 26, 46, i % 2 ? "M" : "j"); c.rect(x + 4, 56, 6, 8, "z"); c.rect(x + 16, 56, 6, 8, "f") }
  ground3(c, "e", "W"); for (let k = 0; k < 6; k++) c.hline((k * 37 - fi * 6 + 400) % LW3, 102, 10, "W")
  c.stamp(fi % 2 ? "spy_w1" : "spy_w2", 120, 48); c.rect(158, 72, 3, 5, "c")
  c.stamp(fi % 2 ? "cap_run1" : "cap_run2", 40 + (fi % 12 < 6 ? 0 : 3), 48) })
// 7b) 박사는 하늘나라로 — 스티브가 손을 꼭 잡는다 (조용한 장면, 반짝이만)
SL("D07_farewell", "#1a2030", (c, fi) => { sky3(c, fi); ground3(c, "K", "e")
  c.rect(70, 86, 44, 10, "w"); c.stamp("ers_s", 64, 70, { rot: 90 }); c.stamp("stv_t", 40, 48)
  for (let k = 0; k < 4; k++) { const p = (fi + k * 12) % 48; c.px(92 + k * 4, 70 - p, p % 4 < 2 ? "f" : "y") } })
// 8) 공연 무대: 반짝이 옷의 캡틴이 춤추고 관객은 들썩
SL("D08_stage", "#2a1020", (c, fi) => { c.rect(0, 0, 24, GY, "R"); c.rect(168, 0, 24, GY, "R"); c.rect(0, 0, LW3, 8, "M")
  c.rect(24, 74, 144, 6, "X"); for (let k = 0; k < 3; k++) c.poly([50 + k * 46, 0, 40 + k * 46, 74, 64 + k * 46, 74], fi % 12 < 6 ? "#3a2a10" : "#4a3a18")
  c.stamp(["cap_stand", "cap_hero", "cap_flex", "cap_hero"][Math.floor(fi / 6) % 4], 72, 30 + (fi % 6 < 3 ? 0 : -2))
  c.rect(0, 80, LW3, 28, "k"); for (let k = 0; k < 12; k++) c.circ(8 + k * 16, 88 + ((fi + k) % 6 < 3 ? 0 : -2), 6, k % 3 ? "J" : "H") })
// 9) 혼자 비행기를 타고 친구를 구하러 (구름이 흘러감)
SL("D09_flight", "#1a2a4a", (c, fi) => { sky3(c, fi); const o = fi * 3
  for (let k = 0; k < 6; k++) c.ellipse(((k * 47 - o) % 260 + 260) % 260 - 30, 70 + (k % 3) * 10, 22, 7, "e")
  const y = 36 + Math.round(Math.sin(fi / 48 * Math.PI * 2) * 3)
  c.poly([40, y + 12, 140, y + 8, 150, y + 14, 140, y + 20], "e"); c.poly([80, y + 12, 100, y - 6, 112, y - 6, 104, y + 12], "W"); c.poly([80, y + 16, 100, y + 30, 112, y + 30, 104, y + 16], "W")
  c.rect(118, y + 8, 10, 5, "c"); c.circ(124, y + 10, 2, "b"); c.vline(152, y + 6 + (fi % 2) * 2, 10, "W") })
// 10) 적 기지에서 붙잡힌 친구들을 풀어 주고, 버키를 찾음
SL("D10_rescue", "z", (c, fi) => { base(c, fi)
  const f = fi % 48
  c.stamp(f < 24 ? "bucky_tied" : "bky_u", 140, 48 - (f >= 24 && f % 4 < 2 ? 3 : 0), { flip: "x" })
  c.stamp(f % 12 < 6 ? "off_u" : "off_s", 6, 48); c.stamp(f % 12 >= 6 ? "off_u" : "off_s", 36, 48)
  if (f < 20) c.stamp(f % 2 ? "cap_run1" : "cap_run2", 60 + f * 2, 48); else c.stamp(f < 24 ? "cap_t" : "cap_hero", 100, 48)
  if (f === 22 || f === 23) pow(c, 140, 74, 6, "x") })
// 11) 레드 스컬과 파란 상자 (빛이 웅웅, 병사들 경례)
SL("D11_skull", "z", (c, fi) => { base(c, fi); const r = 12 + (fi % 6)
  c.ellipse(104, 60, r + 8, r, fi % 2 ? "n" : "B", true)
  c.stamp("soldier_salute", 6, 48); c.stamp("soldier_salute", 150, 48, { flip: "x" })
  c.stamp(fi % 24 < 12 ? "skull_hold" : "skull_laugh", 72, 48 - (fi % 12 < 6 ? 0 : 1)) })
// 11b) 테서랙트 — 우주에서 온 파란 상자 (빙글빙글 빛)
SL("D11_cube", "#0a0a20", (c, fi) => { sky3(c, fi)
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4 + fi * 0.13; c.line(96, 50, Math.round(96 + Math.cos(a) * 46), Math.round(50 + Math.sin(a) * 30), k % 2 ? "n" : "B") }
  c.rect(80, 34, 32, 32, "c"); c.rect(84, 38, 24, 24, "n"); c.rect(88, 42, 8, 8, fi % 4 < 2 ? "C" : "c")
  c.stamp("skull_laugh", 140, 52) })
// 12) 하워드가 건넨 비브라늄 방패 — 캡틴이 받아서 휙 던졌다 착
SL("D12_shield", "z", (c, fi) => { lab(c, fi); const f = fi % 48
  c.stamp(f < 12 ? "how_t" : "how_u", 130, 48, { flip: "x" })
  if (f < 12) { c.stamp("cap_t", 50, 48); c.stamp("shield_s", 124, 66) }
  else if (f < 20) c.stamp("cap_catch", 50, 48)
  else if (f < 40) { c.stamp("cap_throw", 50, 48); const k = (f - 20) / 20; c.stamp("shield_spin", Math.round(82 + Math.sin(k * Math.PI) * 50), Math.round(60 - Math.sin(k * Math.PI) * 30)) }
  else c.stamp("cap_catch", 50, 48)
  if (f >= 40 && f < 43) twinkle(c, 62, 36, "f") })
// 12b) 특공대 대활약: 광선 뿅 → 방패 팅 → 방패 던지기 → 병사 데굴 → 방패 착 (버키도 같이)
SL("D12_battle", "z", (c, fi) => { base(c, fi); const f = fi % 48
  c.stamp(f % 12 < 6 ? "bky_t" : "bky_u", 0, 48)
  for (const [x, hit] of [[112, 26], [148, 32]]) {
    if (f < hit) c.stamp(f >= 4 && f < 8 && x === 112 ? "soldier_shoot" : "soldier_stand", x, 48, { flip: "x" })
    else if (f < hit + 6) { const k = f - hit; c.stamp("soldier_dizzy", x + k, 54 + (k % 2) * 2, { rot: [90, 180, 270, 0][k % 4] }) }
    else { c.stamp("soldier_dizzy", x + 4, 48, { flip: "x" }); stars(c, x + 18, 52, fi) }
    if (f === hit || f === hit + 1) pow(c, x + 14, 72, f === hit ? 6 : 8)
  }
  if (f >= 6 && f < 14) { const x = 110 - (f - 6) * 6; c.circ(x, 74, 2, "c"); c.px(x, 74, "C"); c.hline(x + 3, 74, 4, "n") }
  if (f === 14 || f === 15) pow(c, 66, 72, f === 14 ? 5 : 7, "c")
  c.stamp(f < 16 ? "cap_block" : f < 20 ? "cap_wind" : f < 42 ? "cap_throw" : "cap_catch", 40, 48)
  let sx = null, sy = 68
  if (f >= 20 && f < 26) sx = 70 + (f - 20) * 8
  else if (f >= 26 && f < 32) sx = 118 + (f - 26) * 6
  else if (f >= 32 && f < 42) { sx = Math.round(154 - (f - 32) * 9); sy = 68 - Math.round(Math.sin((f - 32) / 10 * Math.PI) * 16) }
  if (sx !== null) c.stamp("shield_spin", sx, sy) })
// 13) 눈 덮인 산의 기차: 기차 위의 캡틴이 손을 뻗는다 (산이 흘러감)
SL("D13_train", "#5a7aa0", (c, fi) => { mountains(c, fi, 3); c.rect(0, 70, LW3, 38, "w"); c.hline(0, 92, LW3, "e"); c.hline(0, 95, LW3, "e")
  for (let k = 0; k < 3; k++) { const x = 8 + k * 62; c.rect(x, 62, 58, 28, "e"); c.hline(x, 62, 58, "W"); for (let w = 0; w < 4; w++) c.rect(x + 4 + w * 14, 68, 9, 7, "z"); c.circ(x + 10, 91, 4, "K"); c.circ(x + 48, 91, 4, "K") }
  c.stamp(fi % 24 < 12 ? "cap_t" : "cap_s", 80, 16 + bobY(fi, 4)); snowfall(c, fi) })
// 14) 마지막 싸움 — 거대한 비행기 안: 레드 스컬과 캡틴 (방패로 막고 밀어내기)
SL("D14_bomber", "#202028", (c, fi) => { c.rect(0, 0, LW3, GY, "K"); for (let x = 0; x < LW3; x += 16) c.vline(x, 0, GY, "e"); for (let k = 0; k < 5; k++) c.circ(20 + k * 38, 22, 6, (fi + k) % 8 < 4 ? "c" : "n")
  ground3(c, "d", "e"); const f = fi % 48
  if (f < 20) c.stamp(f >= 6 && f < 10 ? "skull_laugh" : "skull_hold", 112 - Math.min(f, 10), 48, { flip: "x" })
  else if (f < 28) { const k = f - 20; c.stamp("skull_dizzy", 104 + k * 3, 54, { rot: [90, 180, 270, 0][k % 4] }) }
  else { c.stamp("skull_dizzy", 128, 48, { flip: "x" }); stars(c, 142, 52, fi) }
  c.stamp(f < 16 ? "cap_block" : f < 20 ? "cap_wind" : f < 24 ? "cap_throw" : f < 40 ? "cap_stand" : "cap_hero", 52 + (f >= 16 && f < 24 ? 8 : 0), 48)
  if (f === 12 || f === 13) pow(c, 92, 70, 6, "c")
  if (f === 20 || f === 21) pow(c, 104, 70, f === 20 ? 7 : 9) })
// 14b) 파란 상자를 덥석 잡은 레드 스컬이 빛 속으로 쏙 (빛은 그 자리에서만)
SL("D14_vanish", "#202028", (c, fi) => { c.rect(0, 0, LW3, GY, "K"); ground3(c, "d", "e"); const f = fi % 48
  const r = Math.min(40, 6 + f)
  c.ellipse(110, 64, r, Math.round(r * 0.7), f % 2 ? "c" : "n"); c.ellipse(110, 64, Math.round(r * 0.6), Math.round(r * 0.4), "C")
  if (f < 24) c.stamp("skull_laugh", 86, 48)
  for (let k = 0; k < 10; k++) { const a = k * 0.63 + f * 0.2; twinkle(c, Math.round(110 + Math.cos(a) * (r + 6)), Math.round(64 + Math.sin(a) * (r * 0.7 + 4)), k % 2 ? "w" : "c") }
  c.stamp("cap_block", 8, 48) })
// 15) 무전기로 펙기에게 마지막 약속 (왼쪽 조종석의 캡틴, 오른쪽 무전실의 펙기)
SL("D15_radio", "#1a2a4a", (c, fi) => { c.rect(0, 0, 96, GY, "z"); c.rect(4, 6, 88, 40, "#203a66"); for (let k = 0; k < 6; k++) c.hline(4, 30 + k * 3, 88, "i")
  c.rect(96, 0, 96, GY, "j"); c.rect(100, 56, 88, 40, "J"); for (let k = 0; k < 4; k++) c.rect(108 + k * 18, 62, 10, 6, (fi + k) % 6 < 3 ? "f" : "g"); c.vline(96, 0, LH3, "k"); ground3(c, "K", "e")
  c.stamp(fi % 12 < 6 ? "cap_t" : "cap_s", 22, 48); c.rect(60, 60, 6, 8, "e")
  c.stamp(fi % 12 >= 6 ? "peg_t" : "peg_s", 128, 48, { flip: "x" })
  for (let k = 0; k < 3; k++) { const p = (fi * 2 + k * 10) % 30; c.ellipse(96, 40, p, Math.round(p / 3), "c", true) } })
// 15b) 비행기를 얼음 바다로 — 사람들을 지키려고
SL("D15_ice", "#3a5a80", (c, fi) => { c.rect(0, 74, LW3, 34, "i"); c.hline(0, 74, LW3, "w"); for (let k = 0; k < 8; k++) c.hline(k * 24 + 4, 80 + (k % 3) * 6, 12, "I")
  const k = (fi % 48) / 48, x = Math.round(10 + k * 120), y = Math.round(20 + k * 44)
  c.poly([x, y + 6, x + 50, y + 2, x + 56, y + 6, x + 50, y + 10], "e"); c.poly([x + 22, y + 6, x + 32, y - 6, x + 38, y - 6, x + 34, y + 6], "W"); c.rect(x + 40, y + 3, 6, 3, "c")
  snowfall(c, fi) })
// 16) 칠십 년 뒤: 얼음 속에서 발견된 별 방패의 청년
SL("D16_found", "#203048", (c, fi) => { c.rect(0, 74, LW3, 34, "B"); c.hline(0, 74, LW3, "n")
  c.rect(52, 50, 90, 40, "I"); c.rect(54, 52, 86, 36, "i"); c.stamp("cap_sleep", 68, 34, { rot: 90 })
  const gx = 54 + (fi * 4) % 86; c.vline(gx, 53, 8, "w"); c.vline(gx + 1, 55, 5, "w")
  for (let k = 0; k < 3; k++) { const p = (fi + k * 16) % 48; c.text(120 + k * 6, 46 - p / 2, "Z", "w") }
  c.stamp("off_t", 4, 26 + bobY(fi)); c.stamp("off_u", 150, 26, { flip: "x" }); snowfall(c, fi) })
// 16b) 눈을 떠 보니 번쩍번쩍 새 뉴욕! (전광판 색이 천천히 바뀜, 차가 지나감)
SL("D16_modern", "z", (c, fi) => { for (let i = 0; i < 8; i++) { const x = i * 24, h = 60 + (i * 17) % 30; c.rect(x, GY - h, 22, h, i % 2 ? "D" : "K")
    c.rect(x + 3, GY - h + 6, 16, 12, ["r", "n", "g", "f", "v", "o"][(i + Math.floor(fi / 12)) % 6]) }
  ground3(c, "e", "W"); const cx = (fi * 5) % 260 - 40; c.rect(cx, 88, 30, 8, "r"); c.rect(cx + 6, 83, 16, 6, "c"); c.circ(cx + 6, 96, 3, "k"); c.circ(cx + 24, 96, 3, "k")
  c.stamp(fi % 24 < 12 ? "cap_s" : "cap_t", 80, 48, fi % 48 < 24 ? {} : { flip: "x" }) })
// 16c) 닉 퓨리 등장 — "할 일이 남아 있다"
SL("D16_fury", "z", (c, fi) => { for (let i = 0; i < 8; i++) { const x = i * 24, h = 60 + (i * 17) % 30; c.rect(x, GY - h, 22, h, i % 2 ? "D" : "K") }
  ground3(c, "e", "W"); walker(c, fi, "fury", 120, 140, 48); c.stamp(fi % 16 < 8 ? "cap_s" : "cap_t", 50, 48) })
// 17) 과학 한 스푼: 얼면 몸속 물이 뾰족한 얼음 결정이 된다 (세포를 콕콕)
SL("D17_cells", "#14243a", (c, fi) => { sky3(c, fi); for (let k = 0; k < 5; k++) { const x = 24 + k * 36, y = 56 + (k % 2) * 8; c.circ(x, y, 14, "g"); c.circ(x, y, 12, "t"); c.circ(x, y, 4, "G")
    const s = (fi + k * 6) % 24 < 12 ? 6 : 9; for (let a = 0; a < 6; a++) { const t = a * Math.PI / 3; c.line(x + 16, y - 16, x + 16 + Math.round(Math.cos(t) * s), y - 16 + Math.round(Math.sin(t) * s), "c") } }
  c.text(96, 8, "ICE", "c", { align: "c", scale: 2 }) })
// 17b) 겨울엔 모자랑 장갑! (눈 오는 날, 버키·펙기가 목도리 하고 눈사람 옆에서)
SL("D17_winter", "#5a7aa0", (c, fi) => { c.rect(0, 80, LW3, 28, "w"); c.circ(96, 84, 10, "w"); c.circ(96, 66, 7, "w"); c.px(94, 64, "k"); c.px(98, 64, "k"); c.rect(96, 67, 4, 1, "o")
  c.stamp("bky_u", 20, 46 + bobY(fi)); c.stamp("peg_u", 130, 46 + bobY(fi + 3), { flip: "x" }); snowfall(c, fi) })
// 17c) 나무개구리: 꽁꽁 → 해가 뜨고 사르르 → 폴짝!
SL("D17_frog", "#203048", (c, fi) => { const f = fi % 48, sun = Math.max(0, Math.min(1, (f - 14) / 8))
  if (f >= 14) c.rect(0, 0, LW3, 76, "#4a7ac0")
  c.circ(160, Math.round(76 - sun * 56), 10, "f"); c.rect(0, 76, LW3, 32, f < 22 ? "i" : "g"); c.hline(0, 76, LW3, f < 22 ? "w" : "G")
  for (const x of [20, 170]) { c.rect(x, 30, 6, 46, "J"); c.ellipse(x + 3, 30, 14, 10, f < 22 ? "I" : "t") }
  if (f < 16) { c.rect(80, 56, 34, 22, "c"); c.stamp("frog_ice", 86, 62); snowfall(c, fi) }
  else if (f < 22) { c.rect(80, 56 + (f - 16) * 3, 34, 22 - (f - 16) * 3, "c"); c.stamp("frog", 86, 62) }
  else if (f < 36) { const k = (f - 22) / 14; c.stamp("frog_jump", Math.round(86 + k * 40), Math.round(62 - Math.sin(k * Math.PI) * 34)) }
  else { c.stamp("frog", 126, 62); if (f < 39) pow(c, 136, 76, 5, "y") } })
// 17d) 비밀은 몸속 설탕! (설탕 알갱이가 반짝, 개구리 폴짝폴짝)
SL("D17_sugar", "#4a7ac0", (c, fi) => { c.rect(0, 80, LW3, 28, "g"); c.hline(0, 80, LW3, "G")
  for (let k = 0; k < 6; k++) { const x = 30 + k * 26, y = 30 + ((fi + k * 4) % 12 < 6 ? 0 : 3); c.rect(x, y, 8, 8, "w"); c.rect(x + 1, y + 1, 6, 6, "W"); if ((fi + k * 5) % 16 < 2) twinkle(c, x + 4, y - 2, "y") }
  const f = fi % 24, k = f / 24; c.stamp(f < 12 ? "frog_jump" : "frog", Math.round(80 + Math.sin(k * Math.PI * 2) * 20), f < 12 ? 58 - Math.round(Math.sin(k * Math.PI * 2) * 14) : 66) })
// 18) 다음 시간 예고: 히어로들이 한자리에! (캡틴이 방패를 던져 받고, 실루엣 셋이 등장)
SL("D18_next", "z", (c, fi) => { sky3(c, fi); ground3(c); const f = fi % 48
  for (let k = 0; k < 3; k++) { const x = 106 + k * 28, on = f > 8 + k * 8; c.rect(x, 50, 18, 46, on ? "D" : "K"); c.circ(x + 9, 44, 8, on ? "D" : "K"); if (on) c.text(x + 6, 60, "?", "y", { scale: 2 }) }
  const up = f >= 4 && f < 20; c.stamp(up ? "cap_flex" : "cap_catch", 36, 48)
  if (up) { const k = (f - 4) / 16; c.stamp("shield_spin", 48, Math.round(36 - Math.sin(k * Math.PI) * 30)) }
  if (f >= 20 && f < 23) twinkle(c, 50, 38, "f") })

// ================================================================ V2: 인물 없는 배경 (192x108). 인물·소품 동작은 long_03_v2.py 가 컷마다 시간에 따라 그린다
const BG = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
BG("bg_title", "z", (c) => { sky3(c, 0); ground3(c); for (let k = 0; k < 5; k++) c.hline(0, 62 + k * 6, LW3, k % 2 ? "M" : "z") })
BG("bg_city", "z", (c) => city(c, 0))
BG("bg_cinema", "#2a1020", (c) => { c.rect(20, 6, 152, 56, "W"); c.rect(24, 10, 144, 48, "e"); c.rect(0, 0, 18, GY, "R"); c.rect(174, 0, 18, GY, "R")
  for (let k = 0; k < 10; k++) c.rect(4 + k * 19, 88, 15, 8, "M"); ground3(c, "k", "R") })
BG("bg_office", "#3a3a4a", (c) => { c.rect(0, 0, LW3, GY, "e"); c.rect(10, 10, 60, 30, "W"); c.text(16, 18, "ARMY", "R", { scale: 2 }); ground3(c, "j", "x"); c.rect(112, 66, 70, 30, "j"); c.hline(112, 66, 70, "x") })
BG("bg_field", "#5a9ad8", (c) => { c.rect(0, 60, LW3, 36, "t"); c.poly([150, 60, 170, 40, 190, 60], "T"); c.poly([4, 60, 22, 44, 40, 60], "T"); ground3(c, "t", "g"); c.vline(96, 20, 40, "e"); c.rect(97, 20, 14, 9, "r") })
BG("bg_lab", "z", (c) => { lab(c, 0); c.rect(150, 70, 30, 26, "e") })
BG("bg_street", "z", (c) => { for (let i = 0; i < 8; i++) { const x = i * 28; c.rect(x, 50, 26, 46, i % 2 ? "M" : "j"); c.rect(x + 4, 56, 6, 8, "z"); c.rect(x + 16, 56, 6, 8, "f") } ground3(c, "e", "W") })
BG("bg_night", "#1a2030", (c) => { sky3(c, 0); ground3(c, "K", "e") })
BG("bg_stage", "#2a1020", (c) => { c.rect(0, 0, LW3, 8, "M"); c.rect(24, 74, 144, 6, "X"); for (let k = 0; k < 3; k++) c.poly([50 + k * 46, 0, 40 + k * 46, 74, 64 + k * 46, 74], "#3a2a10"); c.rect(0, 80, LW3, 28, "k") })
BG("bg_tent", "#4a3a20", (c) => { c.rect(0, 0, LW3, GY, "#5a4a2a"); c.poly([0, 10, 96, 0, 192, 10], "X"); c.rect(140, 56, 40, 40, "j"); c.rect(14, 30, 40, 26, "x"); c.line(18, 36, 50, 50, "R"); c.line(20, 48, 48, 34, "B"); ground3(c, "J", "X") })
BG("bg_sky", "#1a2a4a", (c) => sky3(c, 0))
BG("bg_base", "z", (c) => base(c, 0))
BG("bg_cells", "z", (c) => { base(c, 0); c.rect(0, 40, 80, 56, "K"); for (let x = 2; x < 80; x += 8) c.vline(x, 40, 56, "W"); c.hline(0, 40, 80, "W") })
BG("bg_train", "#5a7aa0", (c) => { mountains(c, 0, 0); c.rect(0, 70, LW3, 38, "w"); for (let k = 0; k < 3; k++) { const x = 4 + k * 64; c.rect(x, 62, 60, 30, "e"); c.hline(x, 62, 60, "W"); for (let w = 0; w < 4; w++) c.rect(x + 4 + w * 14, 68, 9, 7, "z"); c.circ(x + 10, 93, 4, "K"); c.circ(x + 50, 93, 4, "K") } })
BG("bg_airfield", "#2a3448", (c) => { sky3(c, 0); c.rect(0, 80, LW3, 28, "e"); for (let k = 0; k < 8; k++) c.hline(k * 26, 92, 14, "f") })
BG("bg_bomber", "#202028", (c) => { c.rect(0, 0, LW3, GY, "K"); for (let x = 0; x < LW3; x += 16) c.vline(x, 0, GY, "e"); for (let k = 0; k < 5; k++) c.circ(20 + k * 38, 22, 6, "n"); ground3(c, "d", "e") })
BG("bg_radio", "#1a2a4a", (c) => { c.rect(0, 0, 96, GY, "z"); c.rect(4, 6, 88, 40, "#203a66"); for (let k = 0; k < 6; k++) c.hline(4, 30 + k * 3, 88, "i"); c.rect(96, 0, 96, GY, "j"); c.rect(100, 56, 88, 40, "J"); c.vline(96, 0, LH3, "k"); ground3(c, "K", "e") })
BG("bg_icesea", "#3a5a80", (c) => { c.rect(0, 74, LW3, 34, "i"); c.hline(0, 74, LW3, "w"); for (let k = 0; k < 8; k++) c.hline(k * 24 + 4, 80 + (k % 3) * 6, 12, "I") })
BG("bg_modern", "z", (c) => { for (let i = 0; i < 8; i++) { const x = i * 24, h = 60 + (i * 17) % 30; c.rect(x, GY - h, 22, h, i % 2 ? "D" : "K") } ground3(c, "e", "W") })
BG("bg_science", "#14243a", (c) => { sky3(c, 0); c.rect(30, 8, 132, 20, "W"); c.rect(32, 10, 128, 16, "G") ; ground3(c, "K", "e") })
BG("bg_micro", "#14243a", (c) => { sky3(c, 0) })
BG("bg_winter", "#5a7aa0", (c) => { c.rect(0, 80, LW3, 28, "w"); c.circ(96, 84, 10, "w"); c.circ(96, 66, 7, "w"); c.px(94, 64, "k"); c.px(98, 64, "k"); c.rect(96, 67, 4, 1, "o") })
BG("bg_frog", "#203048", (c) => { c.rect(0, 76, LW3, 32, "i"); c.hline(0, 76, LW3, "w"); for (const x of [20, 170]) { c.rect(x, 30, 6, 46, "J"); c.ellipse(x + 3, 30, 14, 10, "I") } })
BG("bg_spring", "#4a7ac0", (c) => { c.rect(0, 76, LW3, 32, "g"); c.hline(0, 76, LW3, "G"); for (const x of [20, 170]) { c.rect(x, 30, 6, 46, "J"); c.ellipse(x + 3, 30, 14, 10, "t") } })
BG("bg_next", "z", (c) => { sky3(c, 0); ground3(c) })
