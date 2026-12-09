// 마블 예습 12편 "데드풀과 울버린" — 새 인물(48x48 몸 틀 = captain.px.js 의 fig 와 같은 비율)과 배경(192x108).
// 아이용: 칼·발톱은 허공에서만 (사람에게 닿지 않음), 맞으면 별·넉백·튕겨 나는 실루엣. 피·상처·잘림 없음. '금방 낫는 몸'은 반짝이로만.
// 옷·소품 고정표 (60컷 대조 기준):
//   데드풀=온몸 빨강·검은 눈 둘레·흰 눈·검은 장갑/부츠/벨트·등에 칼 자루 두 개 / 웨이드(평상복)=빨간 모자·파란 셔츠
//   울버린=노랑 몸·파랑 옆선·파랑 장갑/부츠·빨강 벨트·노란 가면 + 검은 귀 뿔·갈색 구레나룻 (발톱은 _claw 자세에서만, 은색 세 줄)
//   패러독스=베이지 양복·빨간 넥타이·가르마 / 시간 관리국 요원=짙은 양복·모자 / 요원 아줌마=갈색 재킷·짧은 검은 머리
//   도그풀=빨간 옷 입은 강아지·검은 눈 둘레·분홍 혀 / 카산드라 노바=민머리·검은 긴 코트·보라 마음의 힘
//   카드 히어로=갈색 긴 코트·분홍 카드 / 쌍칼 누나=빨강 옷·빨간 머리띠·긴 검은 머리 / 흡혈귀 사냥꾼=검은 코트·선글라스·등에 칼
//   친구들: 바네사=긴 검은 머리·빨간 윗옷 / 피터=안경·콧수염·하늘색 셔츠 / 앨 할머니=흰 머리·선글라스·보라 카디건
include("endgame.px.js", { palette: true })
pal({ E: "#d8c098", L: "#c8783a", l: "#efd9a6", N: "#d2a862", P: "#2a1838", Z: "#e0a040" })

// ---------------------------------------------------------------- 12편 몸 틀: fig 와 같은 비율 + 앉기(sit)·등 소품(pre)
const SH12 = { down: [1, 8], fwd: [9, 1], up: [3, -10], back: [-6, 5], punch: [12, 0], wind: [-9, -3], block: [7, -1], knee: [8, 4] }
function fig12(c, o) {
  const x0 = 10, th = o.thin ? 2 : 0, st = o.stride || 0, dy = o.sit ? 6 : 0
  const back = SH12[o.back || "down"], front = SH12[o.front || "down"]
  if (o.pre) o.pre(c, x0, dy)
  c.line(x0 + 8 + th, 25 + dy, x0 + 8 + th + back[0], 25 + dy + back[1], o.arm, 3); c.rect(x0 + 7 + th + back[0], 24 + dy + back[1], 3, 3, o.glove)
  if (o.sit) {           // 털썩 주저앉기: 다리를 앞으로 쭉
    c.line(x0 + 11, 40, x0 + 24, 42, o.legs, 4); c.line(x0 + 15, 40, x0 + 28, 43, o.legs, 4); c.rect(x0 + 25, 40, 3, 5, o.boots); c.rect(x0 + 29, 41, 3, 5, o.boots)
  } else {
    c.line(x0 + 11, 36, x0 + 11 - 4 * st, 43, o.legs, 4); c.line(x0 + 16, 36, x0 + 16 + 4 * st, 43, o.legs, 4)
    c.rect(x0 + 8 - 4 * st, 42, 6, 3, o.boots); c.rect(x0 + 14 + 4 * st, 42, 6, 3, o.boots)
  }
  c.rect(x0 + 8 + th, 23 + dy, 12 - 2 * th, 14 - (o.sit ? 3 : 0), o.suit)
  if (o.chest) o.chest(c, x0, dy)
  c.hline(x0 + 8 + th, 34 + dy - (o.sit ? 3 : 0), 12 - 2 * th, o.belt)
  c.ellipse(x0 + 14, 15 + dy, 7, 7, "s"); c.hline(x0 + 9, 21 + dy, 10, "S")
  o.face(c, x0 + 14, 15 + dy)
  c.line(x0 + 19 - th, 25 + dy, x0 + 19 - th + front[0], 25 + dy + front[1], o.arm, 3); c.rect(x0 + 18 - th + front[0], 24 + dy + front[1], 3, 3, o.glove)
  if (o.deco) o.deco(c, x0 + 19 - th + front[0], 25 + dy + front[1])
}
function mk12(name, def) {
  const S = (n, o) => sprite(n, { w: 48, h: 48, outline: "k" }, (c) => fig12(c, { ...def, ...o }))
  S(name + "_s", {}); S(name + "_t", { front: "fwd" }); S(name + "_u", { front: "up" })
  S(name + "_w1", { stride: 1, back: "fwd", front: "back" }); S(name + "_w2", { stride: -1, back: "back", front: "fwd" })
}
const pose12 = (n, def, o) => sprite(n, { w: 48, h: 48, outline: "k" }, (c) => fig12(c, { ...def, ...o }))
const smile = (c, hx, hy, col = "k") => { c.line(hx - 2, hy + 3, hx, hy + 4, col); c.line(hx, hy + 4, hx + 2, hy + 3, col) }
const frown = (c, hx, hy, col = "k") => { c.line(hx - 2, hy + 5, hx, hy + 4, col); c.line(hx, hy + 4, hx + 2, hy + 5, col) }

// ---------------------------------------------------------------- 데드풀 (웨이드 윌슨)
const hilts = (c, x0, dy) => { c.line(x0 + 7, 24 + dy, x0 + 2, 9 + dy, "e", 2); c.line(x0 + 9, 24 + dy, x0 + 6, 8 + dy, "e", 2); c.rect(x0 + 1, 7 + dy, 3, 3, "d"); c.rect(x0 + 5, 6 + dy, 3, 3, "d") }
const dpFace = (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.ellipse(hx - 3, hy, 2, 3, "d"); c.ellipse(hx + 3, hy, 2, 3, "d"); c.rect(hx - 3, hy - 1, 2, 2, "w"); c.rect(hx + 3, hy - 1, 2, 2, "w"); c.vline(hx, hy - 6, 3, "R") }
const DP = { suit: "r", arm: "r", glove: "d", legs: "r", boots: "d", belt: "d", pre: hilts, face: dpFace,
  chest: (c, x0, dy) => { c.rect(x0 + 8, 23 + dy, 2, 11, "R"); c.rect(x0 + 18, 23 + dy, 2, 11, "R"); c.circ(x0 + 14, 34 + dy, 2, "W"); c.px(x0 + 14, 34 + dy, "r") } }
mk12("dp", DP)
const sword = (c, x, y) => { c.line(x + 1, y, x + 14, y - 10, "W", 2); c.line(x + 2, y - 1, x + 13, y - 10, "C"); c.line(x - 1, y - 2, x + 3, y + 2, "e", 2) }   // 허공으로 치켜든 칼
pose12("dp_sword", DP, { front: "punch", back: "back", stride: 1, deco: sword })
pose12("dp_sit", DP, { sit: true, front: "knee", back: "down" })
pose12("dp_sad", DP, { face: (c, hx, hy) => { dpFace(c, hx, hy); c.rect(hx - 4, hy - 2, 3, 1, "d"); c.rect(hx + 2, hy - 2, 3, 1, "d") } })
pose12("dp_hug", DP, { front: "fwd", back: "fwd" })
const partyHat = (c, hx, hy) => { dpFace(c, hx, hy); c.poly([hx - 4, hy - 6, hx + 4, hy - 6, hx + 1, hy - 16], "v"); c.px(hx + 1, hy - 16, "f"); c.hline(hx - 3, hy - 9, 6, "f") }
mk12("dpp", { ...DP, face: partyHat })                                                                 // 생일 고깔모자
mk12("wad", { suit: "b", arm: "b", glove: "s", legs: "d", boots: "k", belt: "d", chest: (c, x0, dy) => { c.rect(x0 + 12, 24 + dy, 4, 3, "w") },   // 중고차 가게 웨이드 (빨간 모자)
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 3, "r"); c.rect(hx + 3, hy - 4, 7, 2, "R"); eyes(c, hx, hy); smile(c, hx, hy) } })
// 다른 우주의 데드풀들
mk12("dpc", { ...DP, face: (c, hx, hy) => { dpFace(c, hx, hy); c.rect(hx - 9, hy - 6, 19, 2, "j"); c.rect(hx - 5, hy - 11, 11, 6, "j"); c.hline(hx - 5, hy - 7, 11, "J") } })   // 카우보이 데드풀
mk12("dpl", { ...DP, thin: true, face: (c, hx, hy) => { c.rect(hx - 11, hy - 4, 5, 12, "y"); c.circ(hx - 9, hy - 5, 3, "y"); dpFace(c, hx, hy) } })                            // 노란 꽁지머리 데드풀
sprite("dpk_s", { w: 48, h: 48, outline: "k" }, (c) => {        // 꼬마 데드풀 (작은 몸)
  c.rect(19, 30, 10, 10, "r"); c.hline(19, 37, 10, "d"); c.rect(19, 40, 4, 5, "r"); c.rect(25, 40, 4, 5, "r"); c.rect(18, 44, 5, 2, "d"); c.rect(25, 44, 5, 2, "d")
  c.line(29, 32, 33, 28, "r", 2); c.line(18, 32, 15, 36, "r", 2); c.ellipse(24, 23, 7, 7, "r"); c.ellipse(21, 23, 2, 3, "d"); c.ellipse(27, 23, 2, 3, "d"); c.rect(21, 22, 2, 2, "w"); c.rect(27, 22, 2, 2, "w") })

// ---------------------------------------------------------------- 울버린 (노랑·파랑 만화책 옷)
const wvMask = (c, hx, hy) => { c.poly([hx - 6, hy - 4, hx - 10, hy - 13, hx - 2, hy - 7], "d"); c.poly([hx + 6, hy - 4, hx + 10, hy - 13, hx + 2, hy - 7], "d")
  c.ellipse(hx, hy - 2, 7, 5, "y"); c.rect(hx - 7, hy - 2, 2, 7, "h"); c.rect(hx + 6, hy - 2, 2, 7, "h"); c.rect(hx - 5, hy - 1, 11, 3, "d") }
const wvFace = (mouth) => (c, hx, hy) => { wvMask(c, hx, hy); c.rect(hx - 4, hy, 2, 1, "w"); c.rect(hx + 3, hy, 2, 1, "w"); mouth(c, hx, hy) }
const WV = { suit: "y", arm: "y", glove: "b", legs: "y", boots: "b", belt: "r",
  chest: (c, x0, dy) => { c.rect(x0 + 8, 23 + dy, 3, 11, "b"); c.rect(x0 + 17, 23 + dy, 3, 11, "b"); c.poly([x0 + 11, 23 + dy, x0 + 14, 28 + dy, x0 + 17, 23 + dy], "B") },
  face: wvFace((c, hx, hy) => c.hline(hx - 2, hy + 4, 5, "k")) }
mk12("wv", WV)
const claws = (c, x, y) => { for (let k = 0; k < 3; k++) c.line(x + 2, y - 1 + k, x + 10, y - 4 + k * 2, "W") }                     // 은색 발톱 세 줄 (허공으로)
pose12("wv_claw", WV, { front: "punch", back: "back", stride: 1, deco: claws })
pose12("wv_clawup", WV, { front: "up", deco: (c, x, y) => { for (let k = 0; k < 3; k++) c.line(x - 1 + k, y - 2, x - 3 + k * 2, y - 10, "W") } })
const WV_SAD = { ...WV, face: wvFace(frown) }
mk12("wvsad", WV_SAD)
pose12("wv_sit", WV_SAD, { sit: true, front: "knee", back: "down" })
pose12("wv_sitok", WV, { sit: true, front: "knee", back: "down", face: wvFace(smile) })
mk12("wvok", { ...WV, face: wvFace(smile) })
pose12("wv_hug", { ...WV, face: wvFace(smile) }, { front: "fwd", back: "fwd" })
pose12("wv_grab", WV, { front: "punch", back: "back" })                         // 데드풀 손을 잡아 끄는 팔
// 다른 우주의 울버린들 (갈색 옷 / 작은 / 털북숭이)
const WVB = { ...WV, suit: "j", arm: "j", glove: "J", legs: "j", boots: "J", belt: "J", chest: (c, x0, dy) => { c.rect(x0 + 8, 23 + dy, 3, 11, "J"); c.rect(x0 + 17, 23 + dy, 3, 11, "J") },
  face: (c, hx, hy) => { wvMask(c, hx, hy); c.ellipse(hx, hy - 2, 7, 5, "x"); c.rect(hx - 5, hy - 1, 11, 3, "d"); c.rect(hx - 4, hy, 2, 1, "w"); c.rect(hx + 3, hy, 2, 1, "w"); c.hline(hx - 2, hy + 4, 5, "k") } }
mk12("wvb", WVB)
sprite("wvmini_s", { w: 48, h: 48, outline: "k" }, (c) => {    // 키 작은 울버린
  c.rect(19, 30, 10, 10, "y"); c.rect(19, 30, 2, 8, "b"); c.rect(27, 30, 2, 8, "b"); c.hline(19, 37, 10, "r"); c.rect(19, 40, 4, 5, "y"); c.rect(25, 40, 4, 5, "y"); c.rect(18, 44, 5, 2, "b"); c.rect(25, 44, 5, 2, "b")
  c.line(29, 32, 32, 36, "y", 2); c.line(18, 32, 15, 36, "y", 2); c.ellipse(24, 24, 6, 6, "s"); wvMask(c, 24, 25); c.rect(21, 25, 2, 1, "w"); c.rect(26, 25, 2, 1, "w"); c.hline(23, 28, 3, "k") })
pose12("wvhairy_s", WV, { suit: "h", arm: "h", legs: "h", face: (c, hx, hy) => { c.ellipse(hx, hy, 9, 8, "h"); for (let k = 0; k < 8; k++) c.px(hx - 7 + k * 2, hy - 7 + (k % 2), "H"); c.rect(hx - 4, hy - 1, 2, 2, "w"); c.rect(hx + 3, hy - 1, 2, 2, "w"); c.hline(hx - 2, hy + 4, 5, "k") },
  chest: (c, x0, dy) => { for (let k = 0; k < 10; k++) c.px(x0 + 9 + (k * 3) % 10, 24 + dy + (k * 5) % 10, "H") } })

// ---------------------------------------------------------------- 시간 관리국: 패러독스 · 요원들 · 착한 요원 아줌마
const PDX = { suit: "E", arm: "E", glove: "s", legs: "E", boots: "J", belt: "E", chest: (c, x0, dy) => { c.poly([x0 + 12, 23 + dy, x0 + 14, 26 + dy, x0 + 16, 23 + dy], "w"); c.vline(x0 + 14, 25 + dy, 7, "R") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "H"); c.rect(hx - 7, hy - 4, 2, 4, "H"); c.hline(hx - 1, hy - 7, 5, "h"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 4, "k"); c.px(hx + 2, hy + 3, "k") } }
mk12("pdx", PDX)
pose12("pdx_point", PDX, { front: "punch" })
pose12("pdx_oops", PDX, { front: "up", back: "up", face: (c, hx, hy) => { PDX.face(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 2, "k") } })
mk12("tva", { suit: "D", arm: "D", glove: "s", legs: "D", boots: "k", belt: "D", chest: (c, x0, dy) => { c.poly([x0 + 12, 23 + dy, x0 + 14, 26 + dy, x0 + 16, 23 + dy], "w"); c.vline(x0 + 14, 25 + dy, 6, "L") },
  face: (c, hx, hy) => { c.rect(hx - 7, hy - 9, 15, 5, "K"); c.hline(hx - 9, hy - 4, 19, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
mk12("b15", { suit: "j", arm: "j", glove: "s", legs: "J", boots: "k", belt: "L", chest: (c, x0, dy) => { c.rect(x0 + 12, 24 + dy, 4, 4, "L") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "d"); c.rect(hx - 8, hy - 4, 3, 7, "d"); c.rect(hx + 6, hy - 4, 3, 7, "d"); eyes(c, hx, hy); smile(c, hx, hy) } })

// ---------------------------------------------------------------- 도그풀 (빨간 데드풀 옷 강아지)
function dogpool(c, o) {
  c.ellipse(22, 37, 10, 5, "r"); c.rect(14, 40, 3, 6, "r"); c.rect(27, 40, 3, 6, "r"); c.rect(14, 45, 3, 1, "d"); c.rect(27, 45, 3, 1, "d")
  c.line(12, 35, 8, o.wag ? 28 : 31, "r", 2); c.hline(15, 37, 14, "d")
  c.ellipse(33, 29, 7, 6, "r"); c.poly([28, 25, 27, 17, 32, 23], "R"); c.poly([36, 24, 39, 17, 39, 25], "R")
  c.ellipse(31, 28, 2, 2, "d"); c.ellipse(36, 28, 2, 2, "d"); c.px(31, 28, "w"); c.px(36, 28, "w"); c.ellipse(38, 32, 3, 2, "s"); c.px(40, 31, "k")
  if (o.tongue) { c.rect(37, 34, 3, 4, "a"); c.px(38, 37, "A") }
  if (o.bark) { c.rect(37, 33, 4, 2, "k") }
}
sprite("dog_s", { w: 48, h: 48, outline: "k" }, (c) => dogpool(c, { tongue: 1 }))
sprite("dog_wag", { w: 48, h: 48, outline: "k" }, (c) => dogpool(c, { tongue: 1, wag: 1 }))
sprite("dog_bark", { w: 48, h: 48, outline: "k" }, (c) => dogpool(c, { bark: 1, wag: 1 }))

// ---------------------------------------------------------------- 카산드라 노바 (민머리, 검은 긴 코트) + 마음의 힘
const casFace = (mouth) => (c, hx, hy) => { c.ellipse(hx, hy - 1, 7, 7, "s"); c.px(hx - 3, hy - 5, "C"); c.px(hx - 2, hy - 6, "C"); c.rect(hx - 3, hy, 2, 1, "v"); c.rect(hx + 3, hy, 2, 1, "v"); mouth(c, hx, hy) }
const CAS = { suit: "d", arm: "d", glove: "W", legs: "d", boots: "k", belt: "D", thin: true, chest: (c, x0, dy) => { c.rect(x0 + 9, 30 + dy, 10, 8, "d"); c.vline(x0 + 14, 23 + dy, 14, "D") },
  face: casFace((c, hx, hy) => { c.hline(hx - 2, hy + 4, 5, "k"); c.px(hx + 3, hy + 3, "k") }) }
mk12("cas", CAS)
const mindWave = (c, x, y) => { c.line(x + 2, y - 3, x + 12, y - 6, "V"); c.line(x + 2, y, x + 13, y, "v"); c.line(x + 2, y + 3, x + 12, y + 6, "V") }
pose12("cas_mind", CAS, { front: "punch", deco: mindWave })
pose12("cas_think", CAS, { front: "up", back: "up", deco: (c, x, y) => { c.circ(x + 1, y - 2, 3, "V"); c.px(x + 1, y - 2, "C") } })
pose12("cas_dizzy", CAS, { stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { c.ellipse(hx, hy - 1, 7, 7, "s"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "k"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "k"); c.hline(hx - 2, hy + 4, 5, "k") } })

// ---------------------------------------------------------------- 공허의 버려진 히어로들
const CRD = { suit: "j", arm: "j", glove: "d", legs: "d", boots: "J", belt: "J", chest: (c, x0, dy) => { c.rect(x0 + 11, 24 + dy, 6, 6, "u"); c.rect(x0 + 8, 31 + dy, 12, 7, "j") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 3, "h"); c.rect(hx - 8, hy - 4, 3, 8, "h"); c.hline(hx - 6, hy - 6, 13, "u"); c.rect(hx - 4, hy, 2, 1, "r"); c.rect(hx + 3, hy, 2, 1, "r"); smile(c, hx, hy) } }
mk12("crd", CRD)
pose12("crd_throw", CRD, { front: "punch", back: "back", stride: 1, deco: (c, x, y) => { c.rect(x + 3, y - 4, 4, 6, "w"); c.rect(x + 4, y - 3, 2, 4, "a"); c.px(x + 8, y - 5, "a"); c.px(x + 9, y - 2, "A") } })
const SAI = { suit: "r", arm: "s", glove: "R", legs: "R", boots: "R", belt: "R", thin: true, chest: (c, x0, dy) => { c.line(x0 + 10, 23 + dy, x0 + 14, 30 + dy, "R"); c.line(x0 + 18, 23 + dy, x0 + 14, 30 + dy, "R") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "d"); c.rect(hx - 9, hy - 4, 4, 14, "d"); c.hline(hx - 7, hy - 5, 14, "R"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } }
mk12("sai", SAI)
const twoSai = (c, x, y) => { c.line(x + 1, y, x + 9, y - 5, "W"); c.line(x + 1, y + 2, x + 9, y + 3, "W"); c.px(x + 3, y - 2, "e"); c.px(x + 3, y + 3, "e") }
pose12("sai_spin", SAI, { front: "punch", back: "up", stride: 1, deco: twoSai })
const BLD = { suit: "d", arm: "d", glove: "k", legs: "d", boots: "k", belt: "D", pre: (c, x0, dy) => { c.line(x0 + 8, 24 + dy, x0 + 3, 8 + dy, "e", 2); c.rect(x0 + 2, 6 + dy, 3, 3, "k") },
  chest: (c, x0, dy) => { c.rect(x0 + 8, 30 + dy, 12, 8, "d"); c.vline(x0 + 14, 23 + dy, 7, "D") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 7, 2, "k"); c.rect(hx - 5, hy - 1, 4, 2, "k"); c.rect(hx + 1, hy - 1, 5, 2, "k"); c.hline(hx - 2, hy + 4, 5, "S") } }
mk12("bld", BLD)

// ---------------------------------------------------------------- 데드풀의 친구들
mk12("vns", { suit: "r", arm: "s", glove: "s", legs: "B", boots: "k", belt: "R", thin: true, chest: (c, x0, dy) => { c.rect(x0 + 12, 23 + dy, 4, 2, "s") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "H"); c.rect(hx - 9, hy - 4, 4, 13, "H"); c.rect(hx + 6, hy - 4, 3, 10, "H"); eyes(c, hx, hy); smile(c, hx, hy, "R") } })
mk12("pet", { suit: "n", arm: "n", glove: "s", legs: "j", boots: "k", belt: "j", chest: (c, x0, dy) => { for (let k = 0; k < 3; k++) c.hline(x0 + 8, 25 + dy + k * 3, 12, "b") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "h"); c.rect(hx - 5, hy - 1, 4, 3, "c"); c.rect(hx + 1, hy - 1, 4, 3, "c"); c.hline(hx - 1, hy, 2, "k"); c.hline(hx - 3, hy + 3, 7, "h") } })
mk12("bal", { suit: "u", arm: "u", glove: "s", legs: "U", boots: "k", belt: "U", chest: (c, x0, dy) => { c.rect(x0 + 12, 24 + dy, 4, 9, "W") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 5, "w"); c.rect(hx - 8, hy - 4, 3, 7, "w"); c.rect(hx - 5, hy - 1, 4, 2, "d"); c.rect(hx + 1, hy - 1, 5, 2, "d"); smile(c, hx, hy) } })

// ---------------------------------------------------------------- 배경 (인물 없음, 192x108)
const BG12 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 중고차 가게: 파란 하늘, 줄 깃발, 'USED CARS' 간판, 차 두 대
BG12("bg12_lot", "#9ccaf0", (c) => { c.rect(0, 56, LW3, 40, "W"); c.rect(120, 30, 64, 30, "w"); c.rect(120, 30, 64, 4, "r"); c.rect(140, 44, 12, 16, "n"); c.text(152, 38, "USED CARS", "R", { align: "c" })
  for (let k = 0; k < 12; k++) { c.poly([k * 16, 14, k * 16 + 8, 14, k * 16 + 4, 21], "rfbg"[k % 4]) } c.line(0, 14, LW3, 14, "e")
  for (const [x, col] of [[8, "r"], [64, "b"]]) { c.rect(x, 80, 40, 10, col); c.rect(x + 8, 72, 22, 8, col); c.rect(x + 10, 74, 8, 5, "c"); c.rect(x + 20, 74, 8, 5, "c"); c.circ(x + 8, 91, 4, "k"); c.circ(x + 32, 91, 4, "k") }
  c.rect(96, 66, 2, 30, "e"); c.rect(88, 60, 18, 8, "f"); c.text(97, 62, "$", "k", { align: "c" }); ground3(c, "e", "W") })
// 생일 파티 거실: 풍선, 'HAPPY BIRTHDAY' 띠, 케이크 탁자, 소파
BG12("bg12_party", "#f4e4c8", (c) => { c.rect(0, 0, LW3, GY, "#f8e8cc"); for (let k = 0; k < 9; k++) c.poly([10 + k * 20, 8, 20 + k * 20, 8, 15 + k * 20, 15], "rfvbg"[k % 5]); c.text(96, 18, "HAPPY BIRTHDAY", "r", { align: "c" })
  for (const [x, col] of [[12, "r"], [24, "f"], [170, "b"], [180, "v"]]) { c.ellipse(x, 34, 5, 6, col); c.line(x, 40, x + 1, 60, "e") }
  c.rect(130, 74, 30, 4, "j"); c.rect(133, 78, 3, 18, "J"); c.rect(154, 78, 3, 18, "J"); c.rect(138, 66, 14, 8, "w"); c.rect(138, 66, 14, 2, "a"); c.vline(145, 61, 5, "f"); c.px(145, 60, "o")
  c.rect(0, 70, 22, 26, "M"); c.rect(0, 66, 24, 6, "m"); ground3(c, "j", "x") })
// 어벤져스 본부 면접실: 흰 벽, 큰 A 표지, 탁자
BG12("bg12_hq", "#dfe6f0", (c) => { c.rect(0, 0, LW3, GY, "#e8edf4"); c.rect(0, 60, LW3, 2, "W"); c.circ(96, 30, 16, "d"); c.circ(96, 30, 13, "#e8edf4"); c.poly([88, 40, 96, 18, 104, 40], "d"); c.poly([92, 40, 96, 28, 100, 40], "#e8edf4"); c.hline(91, 34, 10, "d")
  for (const x of [14, 156]) c.rect(x, 14, 22, 30, "c"); c.rect(120, 74, 60, 4, "W"); c.rect(124, 78, 3, 18, "e"); c.rect(173, 78, 3, 18, "e"); ground3(c, "W", "w") })
// 시간 관리국 사무실 (주황·갈색 옛날 사무실, 큰 시계, 서류함)
BG12("bg12_tva", "#c8783a", (c) => { c.rect(0, 0, LW3, GY, "#b46a34"); for (let x = 0; x < LW3; x += 24) c.vline(x, 0, GY, "#a25e2c"); c.rect(0, 58, LW3, 3, "J")
  c.circ(96, 22, 13, "O"); c.circ(96, 22, 11, "l"); c.line(96, 22, 96, 14, "k"); c.line(96, 22, 102, 22, "k"); c.text(96, 40, "TVA", "J", { align: "c" })
  for (let k = 0; k < 3; k++) { c.rect(6 + k * 14, 62, 12, 34, "E"); for (let j = 0; j < 3; j++) c.hline(8 + k * 14, 68 + j * 9, 8, "J") } c.rect(150, 74, 36, 4, "J"); c.rect(160, 62, 14, 12, "D"); c.rect(162, 64, 10, 7, "g")
  ground3(c, "J", "L") })
// 여러 우주 (시간 기계 여행): 밤하늘의 비눗방울 우주들
BG12("bg12_multi", "#140c2c", (c) => { for (let k = 0; k < 40; k++) c.px((k * 53) % 192, (k * 29) % 100, k % 4 ? "W" : "f")
  for (const [x, y, r, col] of [[30, 30, 14, "b"], [96, 20, 10, "g"], [160, 36, 16, "v"], [60, 76, 12, "o"], [140, 84, 10, "n"], [180, 80, 7, "r"]]) { c.circ(x, y, r, col); c.circ(x - r / 3, y - r / 3, r / 4, "C") } })
// 술집: 어두운 나무 벽, 계산대, 등, 병 선반 (주스 병처럼 동그란 병)
BG12("bg12_bar", "#2a1a12", (c) => { c.rect(0, 0, LW3, GY, "#3a2418"); for (let x = 0; x < LW3; x += 20) c.vline(x, 0, 60, "#32201a"); c.rect(20, 20, 100, 3, "j"); c.rect(20, 40, 100, 3, "j")
  for (let k = 0; k < 10; k++) { c.rect(24 + k * 10, 12, 5, 8, "gfbro"[k % 5]); c.rect(24 + k * 10, 32, 5, 8, "obgfr"[k % 5]) } for (const x of [140, 170]) { c.vline(x, 0, 12, "e"); c.ellipse(x, 14, 6, 3, "f") }
  c.rect(0, 70, LW3, 26, "J"); c.rect(0, 66, LW3, 4, "x"); ground3(c, "H", "J") })
// 공허: 주황빛 사막 하늘, 거대한 개미 머리 우주선, 부서진 건물, 굴러다니는 물건들
BG12("bg12_void", "#e0a040", (c) => { c.rect(0, 0, LW3, 40, "#e8b060"); c.rect(0, 40, LW3, 20, "#e0a040"); c.circ(30, 20, 8, "O")
  c.ellipse(140, 52, 34, 26, "e"); c.ellipse(140, 52, 30, 22, "D"); c.ellipse(128, 48, 8, 10, "r"); c.ellipse(152, 48, 8, 10, "r"); c.line(126, 28, 116, 10, "e", 2); c.line(154, 28, 164, 10, "e", 2); c.rect(132, 66, 16, 8, "e")
  c.rect(10, 40, 22, 34, "W"); c.poly([10, 40, 20, 34, 32, 44], "#e8b060"); for (let k = 0; k < 4; k++) c.rect(14 + (k % 2) * 9, 46 + (k >> 1) * 10, 5, 6, "d")
  c.rect(0, 74, LW3, 22, "l"); for (let k = 0; k < 6; k++) c.ellipse(10 + k * 34, 80 + (k % 2) * 6, 14, 3, "N"); c.rect(64, 70, 14, 8, "b"); c.circ(66, 78, 2, "k"); c.circ(76, 78, 2, "k"); c.rect(176, 70, 8, 6, "f")
  ground3(c, "N", "l") })
// 공허의 숨은 기지: 바위 사이 천막과 모닥불 자리 (밤)
BG12("bg12_camp", "#3a2440", (c) => { for (let k = 0; k < 30; k++) c.px((k * 41) % 192, (k * 17) % 50, "W"); c.poly([0, 70, 30, 30, 60, 70], "j"); c.poly([140, 70, 170, 26, 192, 50, 192, 70], "J")
  c.poly([70, 74, 96, 46, 122, 74], "x"); c.poly([90, 74, 96, 60, 102, 74], "J"); c.rect(0, 70, LW3, 26, "N"); c.ellipse(150, 88, 8, 2, "J"); ground3(c, "N", "l") })
// 카산드라의 굴 (개미 머리 우주선 안): 보라 어둠, 큰 둥근 창
BG12("bg12_lair", "#1c1028", (c) => { c.rect(0, 0, LW3, GY, "P"); c.ellipse(96, 30, 40, 22, "U"); c.ellipse(96, 30, 36, 18, "#2a1840"); for (let k = 0; k < 12; k++) c.px(64 + k * 6, 22 + (k * 7) % 14, "V")
  for (let k = 0; k < 6; k++) c.vline(8 + k * 36, 0, GY, "U"); c.rect(70, 70, 52, 6, "U"); c.rect(78, 60, 36, 10, "d"); ground3(c, "U", "v") })
// 커다란 기계실: 가운데 큰 기계 자리(소품으로), 시간 관리국 색 벽
BG12("bg12_machine", "#30200e", (c) => { c.rect(0, 0, LW3, GY, "#4a3018"); for (let k = 0; k < 8; k++) c.rect(k * 24 + 2, 8, 20, 8, "J"); c.rect(0, 60, LW3, 3, "L")
  for (let k = 0; k < 2; k++) { c.rect(10 + k * 160, 20, 12, 76, "D"); c.rect(12 + k * 160, 24, 8, 6, "o") } ground3(c, "J", "L") })
// 데드풀 집 (마지막): 따뜻한 거실 + 창밖 별, 가족사진 액자
BG12("bg12_home", "#f0dcb8", (c) => { c.rect(0, 0, LW3, GY, "#f2dfbe"); c.rect(120, 12, 56, 40, "#28305a"); for (let k = 0; k < 10; k++) c.px(124 + (k * 13) % 50, 16 + (k * 7) % 32, "f"); c.vline(148, 12, 40, "j"); c.hline(120, 32, 56, "j")
  c.rect(30, 16, 40, 26, "j"); c.rect(32, 18, 36, 22, "c"); for (let k = 0; k < 4; k++) c.circ(38 + k * 8, 30, 3, "rybd"[k]); c.rect(0, 72, 28, 24, "r"); c.rect(0, 68, 30, 6, "R"); ground3(c, "j", "x") })
