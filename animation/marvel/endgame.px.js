// 마블 예습 6편 "어벤져스: 엔드게임" — 새 인물(48x48 몸 틀, 큰 헐크는 66x66)과 배경(192x108).
// 아이용: 슬픈 장면은 조용하게(넘어지거나 떨어지는 모습 없음), 맞으면 별, 사라질 때는 반짝이 가루.
include("doom.px.js", { palette: true })

// 캡틴 마블: 빨강·파랑 옷, 가슴의 금빛 별, 금발
mk("cmv", { suit: "b", arm: "r", glove: "r", legs: "b", boots: "r", belt: "y",
  chest: (c, x0) => { c.px(x0 + 14, 26, "y"); c.hline(x0 + 12, 27, 5, "y"); c.px(x0 + 13, 28, "y"); c.px(x0 + 15, 28, "y"); c.rect(x0 + 9, 23, 2, 10, "r"); c.rect(x0 + 17, 23, 2, 10, "r") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "y"); c.rect(hx - 8, hy - 4, 3, 10, "y"); c.rect(hx + 6, hy - 4, 3, 10, "y"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
sprite("cmv_fly", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { suit: "b", arm: "r", glove: "r", legs: "b", boots: "r", belt: "y", front: "up", back: "up",
  chest: (c, x0) => { c.px(x0 + 14, 26, "y"); c.hline(x0 + 12, 27, 5, "y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "y"); c.rect(hx - 8, hy - 4, 3, 10, "y"); c.rect(hx + 6, hy - 4, 3, 10, "y"); eyes(c, hx, hy) } }); c.rect(17, 44, 12, 3, "f") })
// 앤트맨: 빨강·검정 옷, 은빛 헬멧
mk("ant", { suit: "r", arm: "d", glove: "d", legs: "r", boots: "d", belt: "W", chest: (c, x0) => { c.rect(x0 + 11, 25, 6, 3, "d") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 8, 8, "W"); c.rect(hx - 5, hy - 2, 4, 4, "r"); c.rect(hx + 2, hy - 2, 4, 4, "r"); c.rect(hx - 3, hy + 3, 7, 3, "e"); c.line(hx - 6, hy - 6, hx - 9, hy - 10, "e"); c.line(hx + 6, hy - 6, hx + 9, hy - 10, "e") } })
mk("scot", { suit: "r", arm: "d", glove: "d", legs: "r", boots: "d", belt: "W",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
// 샘 윌슨(팔콘): 회색·빨강 옷, 짧은 머리
mk("sam", { suit: "e", arm: "e", glove: "R", legs: "d", boots: "k", belt: "R", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 8, "R") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "J"); c.ellipse(hx, hy - 6, 6, 2, "k"); c.rect(hx - 3, hy, 1, 2, "k"); c.rect(hx + 3, hy, 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "k") } })
sprite("sam_shield", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { suit: "e", arm: "e", glove: "R", legs: "d", boots: "k", belt: "R", front: "block", deco: withShield(1, -9),
  chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 8, "R") }, face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "J"); c.ellipse(hx, hy - 6, 6, 2, "k"); c.rect(hx - 3, hy, 1, 2, "k"); c.rect(hx + 3, hy, 1, 2, "k"); c.hline(hx - 2, hy + 3, 5, "k") } }))
// 캡틴이 망치를 든 모습, 하얀 머리 할아버지 캡틴
const mjolnir = (c, x, y) => { c.rect(x - 1, y - 1, 2, 7, "j"); c.rect(x - 4, y - 6, 9, 5, "W"); c.hline(x - 4, y - 6, 9, "w") }
sprite("cap_ham", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...CAP, front: "up", deco: mjolnir }))
sprite("cap_ham_t", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...CAP, front: "fwd", deco: mjolnir }))
mk("old", { suit: "j", arm: "j", glove: "s", legs: "J", boots: "k", belt: "k", chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 8, "x") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "w"); eyes(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "W"); c.hline(hx + 2, hy + 1, 2, "W"); c.hline(hx - 1, hy + 4, 3, "S") } })
sprite("old_shield", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { suit: "j", arm: "j", glove: "s", legs: "J", boots: "k", belt: "k", front: "fwd", deco: withShield(2, -6),
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "w"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }))
// 뚱뚱한 토르 (배가 볼록, 헐렁한 옷)
mk("thf", { suit: "e", arm: "s", glove: "s", legs: "j", boots: "k", belt: "j", chest: (c, x0) => { c.ellipse(x0 + 14, 31, 8, 6, "e"); c.ellipse(x0 + 14, 31, 6, 4, "W") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "y"); c.rect(hx - 8, hy - 4, 3, 11, "y"); c.rect(hx + 6, hy - 4, 3, 11, "y"); eyes(c, hx, hy); c.rect(hx - 4, hy + 2, 9, 5, "Y") } })
// 토르의 엄마 프리가 (금빛 드레스), 페퍼 (주황 머리), 모건 (작은 딸)
mk("frg", { suit: "y", arm: "y", glove: "s", legs: "y", boots: "Y", belt: "Y", face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "f"); c.rect(hx - 8, hy - 4, 3, 12, "f"); c.rect(hx + 6, hy - 4, 3, 12, "f"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
mk("pep", { suit: "w", arm: "w", glove: "s", legs: "W", boots: "k", belt: "W", face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "o"); c.rect(hx - 8, hy - 4, 3, 10, "o"); c.rect(hx + 6, hy - 4, 3, 10, "o"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
function morgan(name, o) {
  sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
    c.rect(20, 38, 3, 7, "d"); c.rect(25, 38, 3, 7, "d"); c.rect(18, 29, 12, 10, "v"); c.rect(15, 30 + (o.up ? -6 : 0), 3, 6, "s"); c.rect(30, 30, 3, 6, "s")
    c.ellipse(24, 22, 7, 7, "s"); c.ellipse(24, 17, 8, 4, "h"); c.rect(16, 17, 3, 9, "h"); c.rect(29, 17, 3, 9, "h"); c.rect(21, 22, 1, 2, "k"); c.rect(27, 22, 1, 2, "k"); c.hline(23, 26, 3, "S")
  })
}
morgan("mgn_s", {}); morgan("mgn_u", { up: 1 }); morgan("mgn_t", {})
// 쉬고 있는 토니 (갑옷, 헬멧 벗음, 눈을 감고 편안히) — 벽에 기대어 앉은 모습
sprite("ton_rest", { w: 48, h: 48, outline: "k" }, (c) => {
  c.rect(14, 40, 22, 5, "m"); c.rect(34, 40, 5, 5, "y")                      // 앞으로 뻗은 다리
  c.rect(14, 24, 13, 17, "m"); c.circ(20, 30, 2, "c"); c.rect(10, 28, 4, 10, "m")
  c.ellipse(20, 16, 7, 7, "s"); c.ellipse(20, 11, 7, 3, "H"); c.hline(16, 17, 3, "k"); c.hline(21, 17, 3, "k"); c.rect(18, 20, 4, 3, "H"); c.hline(19, 19, 3, "S")
})
// 안경 쓴 똑똑한 헐크 (셔츠 입은 66x66 큰 틀), 장갑 낀 모습
function profHulk(name, o) {
  sprite(name, { w: 66, h: 66, outline: "k" }, (c) => {
    const up = o.up || 0
    c.rect(18, 44, 12, 20, "e"); c.rect(36, 44, 12, 20, "e"); c.rect(16, 60, 15, 5, "k"); c.rect(35, 60, 15, 5, "k")
    c.ellipse(33, 36, 21, 14, "w"); c.rect(16, 30, 34, 16, "w"); c.hline(16, 44, 34, "k")
    c.rect(4, 26 - up * 14, 11, 22, "g"); c.rect(51, 26, 11, 22, "g"); c.rect(3, 45 - up * 14, 13, 9, "G"); c.rect(50, 45, 13, 9, "G")
    if (o.glove) { c.rect(3, 45 - up * 14 - 2, 13, 11, "e"); for (let k = 0; k < 6; k++) c.px(5 + k * 2, 49 - up * 14, ["b", "y", "r", "v", "g", "o"][k]) }
    c.ellipse(33, 16, 10, 10, "g"); c.ellipse(33, 8, 10, 4, "W"); c.rect(25, 14, 7, 4, "k"); c.rect(34, 14, 7, 4, "k"); c.rect(26, 15, 5, 2, "c"); c.rect(35, 15, 5, 2, "c"); c.hline(32, 15, 2, "k")
    c.hline(29, 22, 8, "G")
  })
}
profHulk("phk_s", {}); profHulk("phk_t", {}); profHulk("phk_glove", { glove: 1 }); profHulk("phk_snap", { glove: 1, up: 1 })
// 타노스: 빈 장갑(돌 없음)
thanos("thn0_s", { stones: 0 }); thanos("thn0_u", { stones: 0, up: 1 }); thanos("thn0_snap", { stones: 0, up: 1, snap: 1 }); thanos("thn0_t", { stones: 0, talk: 1 })
thanos("thn0_w1", { stones: 0, stride: 1 }); thanos("thn0_w2", { stones: 0, stride: -1 }); thanos("thn0_fwd", { stones: 0, fwd: 1 })
// 토니의 나노 장갑 + 손가락 딱 (돌 여섯 개)
sprite("irn_end_t", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...IRON, front: "fwd", deco: nanoGauntlet }))

// ---------------------------------------------------------------- 배경 (192x108)
const BGE = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 타노스의 밭 (작은 별): 초록 언덕, 오두막, 허수아비 갑옷
BGE("bg_farm", "#e0a060", (c) => { c.rect(0, 50, LW3, 46, "t"); for (let k = 0; k < 8; k++) c.hline(0, 60 + k * 5, LW3, "g"); c.rect(140, 40, 34, 26, "j"); c.poly([136, 40, 157, 26, 178, 40], "X"); c.rect(152, 50, 8, 16, "J")
  c.rect(30, 52, 2, 20, "J"); c.rect(24, 54, 14, 2, "J"); c.circ(31, 50, 3, "Y"); ground3(c, "t", "g") })
// 어벤져스 본부: 하얀 건물, 큰 A 표시
BGE("bg_compound", "#7ab0e0", (c) => { c.rect(10, 34, 172, 62, "w"); c.rect(10, 34, 172, 4, "W"); for (let k = 0; k < 10; k++) c.rect(16 + k * 17, 46, 11, 10, "n"); c.rect(84, 60, 24, 36, "B")
  c.poly([96, 10, 82, 32, 110, 32], "e"); c.poly([96, 16, 89, 28, 103, 28], "#7ab0e0"); c.hline(88, 24, 16, "e"); c.rect(0, 70, 10, 26, "g"); c.rect(182, 70, 10, 26, "g"); ground3(c, "e", "W") })
// 무너진 본부 전장: 흙먼지, 부서진 벽
BGE("bg_ruins", "#7a5a4a", (c) => { c.rect(0, 0, LW3, 50, "#8a6a58"); for (let k = 0; k < 6; k++) { const x = k * 34; c.poly([x, GY, x + 6, GY - 30 - (k % 3) * 8, x + 20, GY - 22, x + 28, GY], "e") } for (let k = 0; k < 12; k++) c.rect((k * 37) % 186, 80 + (k * 7) % 14, 5, 3, "W"); ground3(c, "X", "x") })
// 시골 호숫가 오두막
BGE("bg_cabin", "#8ac0e8", (c) => { c.rect(0, 62, LW3, 34, "n"); c.hline(0, 62, LW3, "c"); c.poly([0, 62, 30, 34, 60, 62], "T"); c.poly([120, 62, 160, 30, 192, 62], "T")
  c.rect(14, 50, 44, 30, "X"); c.poly([10, 50, 36, 34, 62, 50], "J"); c.rect(32, 62, 8, 18, "J"); c.rect(18, 56, 8, 6, "f"); ground3(c, "t", "g") })
// 위로 모임 방 (둥글게 놓인 의자)
BGE("bg_hall", "#3a3040", (c) => { c.rect(0, 0, LW3, GY, "#4a4050"); for (let x = 0; x < LW3; x += 32) c.vline(x, 0, GY, "D"); c.rect(70, 10, 52, 30, "W"); c.rect(72, 12, 48, 26, "n")
  for (let k = 0; k < 5; k++) { const x = 20 + k * 36; c.rect(x, 80, 12, 3, "j"); c.rect(x, 70, 2, 12, "j") } ground3(c, "X", "x") })
// 양자 영역: 보라·파랑 소용돌이
BGE("bg_quantum", "#100820", (c) => { for (let k = 9; k >= 0; k--) c.circ(96, 54, 6 + k * 9, k % 2 ? "u" : "B"); for (let k = 0; k < 40; k++) c.px((k * 53) % 192, (k * 29) % 108, k % 3 ? "c" : "v") })
// 호숫가 의자 (할아버지 캡틴): 해 질 녘 강, 벤치
BGE("bg_bench", "#f0a868", (c) => { c.rect(0, 0, LW3, 30, "#f8c888"); c.circ(150, 30, 12, "O"); c.rect(0, 50, LW3, 30, "#5a88c0"); for (let k = 0; k < 6; k++) c.hline(10 + k * 30, 58 + (k % 3) * 6, 14, "c")
  c.rect(0, 46, LW3, 4, "T"); c.rect(90, 78, 40, 4, "j"); c.rect(92, 82, 3, 12, "J"); c.rect(125, 82, 3, 12, "J"); c.rect(90, 70, 40, 3, "j"); ground3(c, "t", "g") })
// 1970년 군사 기지 (하워드를 만난 곳)
BGE("bg_camp", "#c8b898", (c) => { c.rect(0, 0, LW3, GY, "#d8c8a8"); for (let x = 0; x < LW3; x += 40) { c.rect(x + 4, 20, 30, 40, "T"); c.rect(x + 8, 26, 22, 10, "c") } c.rect(0, 64, LW3, 6, "t"); ground3(c, "e", "W") })
