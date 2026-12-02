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
