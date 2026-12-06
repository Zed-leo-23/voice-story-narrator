// 마블 예습 5편 "어벤져스: 인피니티 워" — 새 인물(48x48 몸 틀, 타노스·헐크버스터는 66x66 큰 틀)과 배경(192x108).
// 아이용: 맞으면 별·데굴데굴, 사라질 때는 반짝이 가루. 피·상처 없음. 동작은 cutengine.py 가 컷마다 그린다.
include("avengers.px.js", { palette: true })

// ---------------------------------------------------------------- 48x48 인물 (mk(): 이름_s _w1 _w2 _u _t)
// 스파이더맨: 빨강·파랑 옷, 하얀 큰 눈 가면
const SPIDER = { suit: "r", arm: "r", glove: "r", legs: "b", boots: "r", belt: "r", thin: true,
  chest: (c, x0) => { c.px(x0 + 14, 27, "k"); c.line(x0 + 12, 25, x0 + 16, 29, "k"); c.line(x0 + 16, 25, x0 + 12, 29, "k") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.rect(hx - 5, hy - 2, 4, 4, "w"); c.rect(hx + 2, hy - 2, 4, 4, "w"); c.line(hx, hy - 6, hx, hy + 5, "R") } }
mk("spd", SPIDER)
const web = (c, x, y) => { c.line(x + 1, y, x + 14, y - 6, "w"); c.line(x + 1, y, x + 14, y + 2, "w") }
sprite("spd_web", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SPIDER, front: "punch", back: "back", stride: 1, deco: web }))
// 닥터 스트레인지: 파란 옷, 빨간 망토, 하얀 귀밑머리, 초록 목걸이
const STRANGE = { suit: "B", arm: "B", glove: "j", legs: "B", boots: "k", belt: "Y",
  chest: (c, x0) => { c.circ(x0 + 14, 25, 2, "Y"); c.px(x0 + 14, 25, "g") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 7, hy - 4, 2, 5, "W"); c.rect(hx + 6, hy - 4, 2, 5, "W"); eyes(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K") } }
function strangePose(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { c.poly([15, 22, 31, 22, 35, 44, 11, 44], "r"); fig(c, { ...STRANGE, ...extra }) }) }
strangePose("dst_s", {}); strangePose("dst_w1", { stride: 1, back: "fwd", front: "back" }); strangePose("dst_w2", { stride: -1, back: "back", front: "fwd" })
strangePose("dst_u", { front: "up" }); strangePose("dst_t", { front: "fwd" })
const magicRing = (c, x, y) => { c.circ(x + 2, y, 6, "o"); c.circ(x + 2, y, 4, "O") }
strangePose("dst_magic", { front: "punch", back: "back", deco: magicRing })
// 스타로드: 빨간 가죽 재킷, 갈색 머리
mk("stl", { suit: "R", arm: "R", glove: "k", legs: "d", boots: "j", belt: "Y", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "D") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
// 가모라: 초록 피부, 검은 머리 끝이 붉음, 검은 옷
mk("gam", { suit: "d", arm: "g", glove: "d", legs: "d", boots: "k", belt: "Y",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "g"); c.ellipse(hx, hy - 4, 8, 4, "k"); c.rect(hx - 8, hy - 4, 3, 10, "k"); c.rect(hx + 6, hy - 4, 3, 10, "k")
    c.rect(hx - 8, hy + 4, 3, 2, "R"); c.rect(hx + 6, hy + 4, 3, 2, "R"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "G") } })
// 비전: 빨간 얼굴, 초록 몸, 노란 망토 자락, 이마에 노란 돌
const VISION = { suit: "G", arm: "G", glove: "r", legs: "G", boots: "r", belt: "Y", chest: (c, x0) => { c.rect(x0 + 11, 24, 6, 3, "Y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.rect(hx - 1, hy - 5, 3, 3, "y"); c.px(hx, hy - 4, "f"); c.rect(hx - 3, hy, 1, 2, "c"); c.rect(hx + 3, hy, 1, 2, "c"); c.hline(hx - 1, hy + 4, 3, "R") } }
mk("vis", VISION)
sprite("vis_down", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...VISION, stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.rect(hx - 1, hy - 5, 3, 3, "e"); c.hline(hx - 4, hy + 1, 3, "k"); c.hline(hx + 2, hy + 1, 3, "k"); c.hline(hx - 1, hy + 4, 3, "R") } }))
// 블랙 팬서: 검은 옷, 은빛 목걸이, 고양이 귀 가면
const PANTHER = { suit: "d", arm: "d", glove: "d", legs: "d", boots: "d", belt: "W",
  chest: (c, x0) => { for (let k = 0; k < 5; k++) c.px(x0 + 10 + k * 2, 24 + (k === 2 ? 1 : 0), "W"); c.line(x0 + 10, 28, x0 + 14, 33, "V"); c.line(x0 + 18, 28, x0 + 14, 33, "V") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "d"); c.poly([hx - 7, hy - 4, hx - 6, hy - 10, hx - 3, hy - 6], "d"); c.poly([hx + 7, hy - 4, hx + 6, hy - 10, hx + 3, hy - 6], "d")
    c.rect(hx - 4, hy - 1, 3, 2, "W"); c.rect(hx + 2, hy - 1, 3, 2, "W"); c.hline(hx - 2, hy + 4, 5, "D") } }
mk("pan", PANTHER)
// 와칸다 전사: 붉은 옷, 금 목걸이, 창
const spear = (c, x, y) => { c.rect(x, y - 14, 1, 22, "j"); c.poly([x - 1, y - 14, x + 2, y - 14, x + 0.5, y - 19], "W") }
mk("wak", { suit: "R", arm: "j", glove: "j", legs: "R", boots: "J", belt: "Y", deco: spear, hold: true, front: "fwd", chest: (c, x0) => { c.hline(x0 + 9, 24, 10, "Y") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "j"); c.ellipse(hx, hy - 6, 6, 2, "k"); c.rect(hx - 3, hy, 1, 2, "k"); c.rect(hx + 3, hy, 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "J") } })
// 에보니 모(타노스 부하): 회색 피부, 길쭉한 얼굴, 검은 옷
mk("maw", { suit: "d", arm: "d", glove: "W", legs: "d", boots: "k", belt: "e", thin: true,
  face: (c, hx, hy) => { c.ellipse(hx, hy, 6, 8, "W"); c.rect(hx - 3, hy - 1, 2, 2, "k"); c.rect(hx + 2, hy - 1, 2, 2, "k"); c.hline(hx - 2, hy + 4, 5, "e") } })
// 괴물 병사 (아웃라이더): 회색 몸, 하얀 빛나는 눈, 팔이 넷 — 맞으면 어지러운 별
const OUTR = { suit: "K", arm: "D", glove: "e", legs: "K", boots: "d", belt: "d",
  chest: (c, x0) => { c.line(x0 + 8, 27, x0 + 3, 33, "D", 2); c.line(x0 + 20, 27, x0 + 25, 33, "D", 2) },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 6, "D"); c.rect(hx - 4, hy - 1, 3, 2, "w"); c.rect(hx + 2, hy - 1, 3, 2, "w"); c.hline(hx - 3, hy + 4, 7, "k") } }
mk("out", OUTR)
sprite("out_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...OUTR, stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 6, "D"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "w"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "w") } }))
// 토니 아저씨가 쓰러졌을 때 (데굴데굴 뒤 어지러움)
sprite("irn_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...IRON, stride: 1, front: "back", back: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "m"); c.rect(hx - 4, hy - 4, 9, 10, "y"); c.line(hx - 3, hy - 1, hx - 1, hy + 1, "k"); c.line(hx + 1, hy - 1, hx + 3, hy + 1, "k") } }))
// 토르의 새 도끼 스톰브레이커 (은빛 날 + 나무 자루)
const axe = (c, x, y) => { c.rect(x, y - 12, 2, 20, "j"); c.poly([x + 2, y - 12, x + 9, y - 14, x + 9, y - 4, x + 2, y - 6], "W"); c.vline(x + 9, y - 14, 10, "w") }
function thorAxe(name, extra) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { c.poly([16, 24, 30, 24, 34, 46, 12, 46], "r"); fig(c, { ...THOR, deco: axe, ...extra }) }) }
thorAxe("thx_s", {}); thorAxe("thx_u", { front: "up" }); thorAxe("thx_t", { front: "fwd" }); thorAxe("thx_swing", { front: "punch", back: "back", stride: 1 })
// 캡틴 (이번엔 수염 난 떠돌이 캡틴, 방패 없이 손목 보호대)
const NOMAD = { ...CAP, suit: "B", arm: "B", glove: "e", deco: undefined, hold: false,
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); eyes(c, hx, hy); c.rect(hx - 4, hy + 2, 9, 4, "h"); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("nom", NOMAD)

// ---------------------------------------------------------------- 로켓 (작은 너구리) — 48 틀의 아래쪽에 작게
function rocket(name, o) {
  sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
    const st = o.stride || 0, up = o.up ? -7 : 0
    c.rect(20 - st, 40, 3, 5, "e"); c.rect(25 + st, 40, 3, 5, "e")                  // 다리
    c.rect(18, 30, 12, 11, "o"); c.hline(18, 36, 12, "j")                                // 주황 옷
    c.poly([29, 36, 37, 30, 38, 33, 30, 39], "j"); c.hline(31, 33, 5, "k")               // 줄무늬 꼬리
    c.rect(15, 31 + up, 3, 6, "e"); c.rect(30, 31, 3, 6, "e")                            // 팔
    c.ellipse(24, 24, 7, 6, "e"); c.poly([17, 21, 18, 14, 21, 19], "e"); c.poly([31, 21, 30, 14, 27, 19], "e")   // 머리, 귀
    c.rect(18, 22, 12, 3, "d"); c.px(21, 23, "w"); c.px(27, 23, "w")                    // 눈 가면
    c.rect(23, 26, 3, 2, "k")                                                            // 코
  })
}
rocket("rkt_s", {}); rocket("rkt_w1", { stride: 1 }); rocket("rkt_w2", { stride: -1 }); rocket("rkt_u", { up: 1 }); rocket("rkt_t", {})
// 그루트 (나무 친구): 갈색 나무 몸, 가는 팔다리, 머리에 새싹
function groot(name, o) {
  sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
    const st = o.stride || 0
    c.line(21, 34, 20 - 3 * st, 45, "j", 3); c.line(27, 34, 28 + 3 * st, 45, "j", 3)
    c.rect(18, 18, 12, 18, "x"); c.vline(21, 19, 16, "j"); c.vline(26, 20, 15, "j")
    if (o.arms) { c.line(18, 22, 4, 14, "j", 3); c.line(30, 22, 44, 14, "j", 3); c.line(8, 16, 3, 8, "t", 2); c.line(40, 16, 45, 8, "t", 2); c.px(4, 8, "g"); c.px(44, 8, "g") }
    else if (o.up) { c.line(18, 22, 13, 8, "j", 3); c.line(30, 22, 35, 8, "j", 3) }
    else { c.line(18, 22, 14, 34, "j", 3); c.line(30, 22, 34, 34, "j", 3) }
    c.ellipse(24, 11, 7, 7, "x"); c.hline(19, 7, 10, "j"); c.rect(20, 10, 2, 2, "k"); c.rect(26, 10, 2, 2, "k"); c.hline(22, 15, 4, "j")
    c.line(22, 4, 20, 0, "g"); c.line(26, 4, 29, 1, "g"); c.px(20, 0, "G"); c.px(29, 1, "G")
  })
}
groot("grt_s", {}); groot("grt_w1", { stride: 1 }); groot("grt_w2", { stride: -1 }); groot("grt_u", { up: 1 }); groot("grt_t", {}); groot("grt_arms", { arms: 1 })

// ---------------------------------------------------------------- 큰 틀 (66x66): 타노스, 헐크버스터
// 타노스: 보라 피부, 주름진 턱, 금빛·파란 갑옷, 오른손(화면 앞쪽)에 금빛 장갑 (돌 개수 n)
function thanos(name, o) {
  sprite(name, { w: 66, h: 66, outline: "k" }, (c) => {
    const lf = o.stride || 0, n = o.stones == null ? 6 : o.stones
    c.rect(20 + lf * 3, 44, 11, 18, "B"); c.rect(35 - lf * 3, 44, 11, 18, "B"); c.rect(19 + lf * 3, 59, 13, 5, "Y"); c.rect(34 - lf * 3, 59, 13, 5, "Y")
    c.rect(17, 28, 32, 18, "b"); c.rect(17, 28, 32, 5, "y"); c.rect(30, 33, 6, 13, "y"); c.hline(17, 44, 32, "Y")
    // 뒤팔 (맨손, 보라)
    c.rect(8, 30, 9, 18, "u"); c.rect(7, 46, 10, 6, "U")
    // 머리: 보라, 턱 주름
    c.ellipse(33, 17, 11, 12, "u"); c.vline(28, 21, 6, "U"); c.vline(31, 22, 6, "U"); c.vline(35, 22, 6, "U"); c.vline(38, 21, 6, "U")
    c.rect(27, 14, 3, 2, "k"); c.rect(37, 14, 3, 2, "k"); c.hline(26, 12, 5, "U"); c.hline(36, 12, 5, "U")
    if (o.talk) { c.rect(30, 21, 7, 3, "k") } else if (o.grin) { c.line(29, 21, 33, 23, "k"); c.line(33, 23, 37, 21, "k") } else c.hline(30, 22, 7, "U")
    // 앞팔 + 금빛 장갑
    let gx = 51, gy = 46
    if (o.up) { c.rect(50, 14, 9, 18, "u"); gx = 50; gy = 8 }
    else if (o.fwd) { c.rect(49, 30, 14, 8, "u"); gx = 56; gy = 28 }
    else c.rect(50, 30, 9, 16, "u")
    c.rect(gx - 1, gy, 11, 10, "y"); c.rect(gx, gy + 1, 9, 2, "Y")
    if (o.snap) { c.rect(gx + 2, gy - 4, 3, 4, "y"); c.rect(gx + 6, gy - 2, 3, 2, "y") }
    const cols = ["b", "y", "r", "v", "g", "o"]
    for (let k = 0; k < 6; k++) c.px(gx + 1 + k + (k > 2 ? 1 : 0), gy + 5 + (k % 2), k < n ? cols[k] : "Y")
  })
}
thanos("thn_s", { stones: 1 }); thanos("thn_t", { stones: 1, talk: 1 }); thanos("thn_g", { stones: 1, grin: 1 })
thanos("thn_w1", { stones: 1, stride: 1 }); thanos("thn_w2", { stones: 1, stride: -1 }); thanos("thn_fwd", { stones: 1, fwd: 1 })
thanos("thn5_s", { stones: 5 }); thanos("thn5_t", { stones: 5, talk: 1 }); thanos("thn5_fwd", { stones: 5, fwd: 1 }); thanos("thn5_w1", { stones: 5, stride: 1 }); thanos("thn5_w2", { stones: 5, stride: -1 })
thanos("thn6_s", { stones: 6 }); thanos("thn6_u", { stones: 6, up: 1 }); thanos("thn6_snap", { stones: 6, up: 1, snap: 1 }); thanos("thn6_g", { stones: 6, grin: 1 })
thanos("thn4_s", { stones: 4 }); thanos("thn4_t", { stones: 4, talk: 1 }); thanos("thn4_fwd", { stones: 4, fwd: 1 })
// 헐크버스터: 헐크 모양의 빨강·금빛 큰 로봇 갑옷 (브루스가 안에 탄다)
function buster(name, o) {
  sprite(name, { w: 66, h: 66, outline: "k" }, (c) => {
    const lf = o.stride || 0, up = o.up || 0
    c.rect(18 + lf * 3, 44, 12, 18, "m"); c.rect(36 - lf * 3, 44, 12, 18, "m"); c.rect(16 + lf * 3, 59, 15, 5, "y"); c.rect(35 - lf * 3, 59, 15, 5, "y")
    c.ellipse(33, 36, 20, 13, "m"); c.rect(16, 28, 34, 17, "m"); c.circ(33, 34, 4, "c"); c.px(33, 34, "C")
    c.rect(4, 26 - up * 14, 11, 22, "m"); c.rect(51, 26 - up * 14, 11, 22, "m"); c.rect(3, 45 - up * 14, 13, 9, "y"); c.rect(50, 45 - up * 14, 13, 9, "y")
    c.ellipse(33, 17, 9, 9, "m"); c.rect(28, 13, 11, 10, "y"); c.rect(29, 15, 3, 1, "c"); c.rect(35, 15, 3, 1, "c")
  })
}
buster("hbk_s", {}); buster("hbk_w1", { stride: 1 }); buster("hbk_w2", { stride: -1 }); buster("hbk_u", { up: 1 })

// ---------------------------------------------------------------- 배경 (인물 없음, 192x108)
const BG5 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 우주를 나는 아스가르드 배 갑판 (창밖 별, 금빛 기둥)
BG5("bg_ship", "#0c0a20", (c) => { for (let k = 0; k < 40; k++) c.px((k * 53) % 192, (k * 29) % 60, k % 3 ? "e" : "w"); for (let k = 0; k < 5; k++) c.rect(8 + k * 42, 10, 6, GY - 10, "Y")
  c.rect(0, 70, LW3, 4, "y"); ground3(c, "D", "y") })
// 닥터 스트레인지의 집: 나무 벽, 커다란 둥근 창(무늬), 계단
BG5("bg_sanctum", "#3a2418", (c) => { c.rect(0, 0, LW3, GY, "J"); for (let x = 0; x < LW3; x += 32) c.vline(x, 0, GY, "j"); c.circ(96, 34, 26, "j"); c.circ(96, 34, 23, "#6a8ab0")
  c.line(73, 34, 119, 34, "j", 2); c.line(96, 11, 96, 57, "j", 2); c.line(80, 18, 112, 50, "j", 2); c.line(112, 18, 80, 50, "j", 2); c.circ(96, 34, 8, "j")
  for (let k = 0; k < 6; k++) c.rect(150 + k * 7, 90 - k * 8, 42 - k * 7, 6, "x"); ground3(c, "X", "x") })
// 무너진 별 타이탄: 주황 하늘, 기울어진 바위 기둥, 떠 있는 돌덩이
BG5("bg_titan", "#d0702a", (c) => { c.rect(0, 0, LW3, 40, "#e08a3a"); c.circ(150, 22, 12, "O"); for (let k = 0; k < 6; k++) { const x = 6 + k * 34; c.poly([x, GY, x + 8, GY - 50 + (k % 3) * 10, x + 22, GY - 44 + (k % 2) * 8, x + 26, GY], "X") }
  for (let k = 0; k < 4; k++) c.ellipse(24 + k * 48, 18 + (k % 2) * 10, 7, 3, "j"); ground3(c, "j", "x") })
// 별 모양 대장간: 어두운 우주, 거대한 고리, 가운데 빛나는 별
BG5("bg_forge", "#080818", (c) => { for (let k = 0; k < 40; k++) c.px((k * 61) % 192, (k * 37) % 96, k % 4 ? "e" : "w"); c.circ(96, 46, 40, "D"); c.circ(96, 46, 34, "#080818"); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.rect(96 + Math.cos(a) * 37 - 2, 46 + Math.sin(a) * 37 - 2, 5, 5, "e") }
  c.circ(96, 46, 8, "f"); c.circ(96, 46, 5, "C"); c.rect(0, GY - 6, LW3, 18, "K"); c.hline(0, GY - 6, LW3, "e") })
// 영혼의 돌이 있는 별 보르미르: 보랏빛 하늘, 뾰족한 산 (조용하고 쓸쓸한 곳)
BG5("bg_vormir", "#3a3050", (c) => { c.rect(0, 0, LW3, 50, "#4a4068"); c.poly([40, GY, 96, 8, 152, GY], "K"); c.poly([96, 8, 110, 40, 92, 40], "D"); c.poly([0, GY, 20, 50, 50, GY], "D"); c.poly([142, GY, 172, 46, 192, GY], "D"); ground3(c, "d", "D") })
// 와칸다: 금빛 도시와 초록 언덕, 둥근 탑
BG5("bg_wakanda", "#6ab0e0", (c) => { c.rect(0, 60, LW3, 36, "t"); for (let k = 0; k < 7; k++) { const x = 8 + k * 27, h = 30 + (k * 17) % 34; c.rect(x, GY - h - 10, 16, h, "x"); c.rect(x + 2, GY - h - 14, 12, 4, "Y"); for (let j = 0; j < 4; j++) c.hline(x + 3, GY - h - 4 + j * 7, 10, "f") }
  c.ellipse(96, 30, 14, 8, "x"); c.rect(92, 30, 8, GY - 40, "X"); ground3(c, "t", "g") })
// 와칸다 들판: 넓은 풀밭, 멀리 보호막 띠, 산
BG5("bg_wakfield", "#7ab8e8", (c) => { c.poly([0, 60, 40, 30, 80, 60], "T"); c.poly([110, 60, 150, 26, 192, 60], "T"); c.rect(0, 58, LW3, 3, "c"); c.rect(0, 61, LW3, 35, "g"); for (let k = 0; k < 20; k++) c.px((k * 37) % 192, 64 + (k * 11) % 30, "G"); ground3(c, "t", "g") })
// 가디언즈 우주선 안: 주황빛 조종석, 큰 창 너머 별
BG5("bg_pod", "#2a1a10", (c) => { c.rect(10, 8, 172, 50, "#0a0a20"); for (let k = 0; k < 24; k++) c.px(14 + (k * 47) % 164, 12 + (k * 13) % 42, "w"); c.rect(10, 8, 172, 3, "o"); c.rect(10, 55, 172, 3, "o"); c.vline(96, 8, 50, "o")
  c.rect(30, 70, 40, 10, "e"); c.rect(122, 70, 40, 10, "e"); ground3(c, "X", "o") })
// 우주 한가운데 (떠다니는 조각)
BG5("bg_debris", "#06061a", (c) => { for (let k = 0; k < 60; k++) c.px((k * 53) % 192, (k * 31) % 108, k % 3 ? "e" : "w"); for (let k = 0; k < 6; k++) c.rect(10 + k * 31, 20 + (k * 17) % 60, 6 + k % 3 * 3, 3, "D") })
// 둘로 갈라진 팀 (가운데 금이 간 바닥)
BG5("bg_split", "#2a2a40", (c) => { c.rect(0, 0, LW3, GY, "#30304a"); for (let k = 0; k < 30; k++) c.px((k * 41) % 192, (k * 19) % 80, "e"); ground3(c, "D", "W"); c.line(96, GY, 92, 100, "k", 2); c.line(92, 100, 99, 104, "k", 2); c.line(99, 104, 95, 108, "k", 2) })
// 해 질 녘 도시 거리 (닉 퓨리)
BG5("bg_dusk", "#e0905a", (c) => { c.rect(0, 0, LW3, 30, "#f0b070"); for (let k = 0; k < 9; k++) { const x = k * 22, h = 30 + (k * 23) % 40; c.rect(x, GY - h, 20, h, "K"); for (let j = 0; j < 3; j++) c.rect(x + 4, GY - h + 6 + j * 10, 4, 3, "f") } ground3(c, "D", "e") })
