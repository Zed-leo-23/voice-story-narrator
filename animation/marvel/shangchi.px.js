// 마블 예습 8편 "샹치와 텐 링즈의 전설" — 새 인물(48x48 몸 틀, 큰 용·어둠의 괴물은 큰 틀)과 배경(192x108).
// 빌드: node animation/marvel/px_build_08.js animation/marvel/shangchi.px.js  (앞 편 인물·배경도 함께 만든다)
// 아이용: 맞으면 별·데굴데굴, 피·상처 없음. 어둠의 괴물은 얼굴 없는 그림자(눈만 희미하게), 무섭지 않게 동글동글.
// 인물 옷·소품 규칙 (모든 컷에서 같게):
//   숀(shn)    : 빨간 주차요원 재킷, 검은 바지, 짧은 검은 머리, 가슴에 엄마의 초록 옥 목걸이
//   샹치(shc)  : 진홍·금빛 무술복(타로 마을부터), 같은 머리·같은 옥 목걸이 / shr = 텐 링즈를 낀 샹치(마지막)
//   어린 샹치(shk): 검은 훈련복, 빨간 띠, 옥 목걸이
//   웬우(wen)  : 짙은 회색 도포, 금빛 허리띠, 뒤로 넘긴 검은 머리, 두 팔목에 파란 텐 링즈 / wen0 = 같은 옷, 팔찌 없음(가족 시절)
//   옛날 웬우(wna): 같은 얼굴·머리, 금빛 갑옷 + 텐 링즈 (천 년 전)
//   케이티(kat): 청록 재킷, 청바지, 어깨까지 오는 검은 머리 / kat_bow = 활
//   샤링(xia)  : 검은 옷 + 빨간 장식, 한쪽으로 넘긴 긴 머리, 줄 달린 창(빨간 줄)
//   잉리(yin)  : 하늘색 도포, 쪽진 검은 머리 + 금비녀
//   이모(ynn)  : 은백색 도포 + 파란 깃, 회색 쪽머리
//   트레버(trv): 황갈색 셔츠, 회색 부스스한 머리, 수염 자국
//   웡(wng)    : 갈색 도포 + 주황 띠, 대머리
//   칼날 팔(raz): 검은 옷, 묶은 머리, 오른팔이 은빛 칼날 / 부하(tns): 회색 옷, 빨간 완장, 검은 복면
include("endgame.px.js", { palette: true })

;(() => {   // 8편 도우미 이름이 앞 편(bow·mic …)과 겹치지 않게 이 안에서만 쓴다
pal({ E: "#1fb58f", L: "#123a5a", N: "#0b2240", P: "#ff6fae", Z: "#2a2140" })   // 옥(초록), 깊은 물, 더 깊은 물, 분홍 꽃, 그림자 보라

// ---------------------------------------------------------------- 공통 조각
const jade = (c, x0) => { c.line(x0 + 11, 23, x0 + 14, 27, "k"); c.line(x0 + 17, 23, x0 + 14, 27, "k"); c.rect(x0 + 13, 27, 3, 3, "E"); c.px(x0 + 13, 27, "q") }
const hairShort = (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 7, hy - 6, 3, 4, "k"); c.rect(hx + 1, hy - 4, 5, 2, "k") }   // 짧은 검은 머리 + 앞머리
const ringsOn = (glow) => (c, x, y) => { for (let k = 0; k < 3; k++) c.hline(x - 3, y - 3 + k * 2, 5, k % 2 ? (glow ? "C" : "c") : "b") }   // 팔목의 파란 팔찌 3줄
function kickLeg(c, col, boot) { c.line(26, 35, 38, 30, col, 4); c.rect(37, 28, 5, 4, boot) }   // 앞으로 뻗은 발차기 다리

// ---------------------------------------------------------------- 숀 / 샹치
const SHAUN = { suit: "r", arm: "r", glove: "s", legs: "d", boots: "k", belt: "k",
  chest: (c, x0) => { c.rect(x0 + 13, 23, 2, 4, "w"); jade(c, x0); c.rect(x0 + 9, 30, 2, 1, "y") },
  face: (c, hx, hy) => { hairShort(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("shn", SHAUN)
const shnPose = (name, extra, after) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...SHAUN, ...extra }); if (after) after(c) })
shnPose("shn_punch", { stride: 1, front: "punch", back: "back" }); shnPose("shn_block", { front: "block", back: "fwd" })
shnPose("shn_kick", { stride: -1, front: "up", back: "back" }, (c) => kickLeg(c, "d", "k"))
shnPose("shn_spin", { front: "up", back: "up" })
shnPose("shn_sad", { face: (c, hx, hy) => { hairShort(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 5, 3, "S") } })
shnPose("shn_wow", { front: "up", back: "up", face: (c, hx, hy) => { hairShort(c, hx, hy); eyes(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 2, "R") } })   // 노래방: 신나게
const mic = (c, x, y) => { c.rect(x, y - 5, 2, 6, "e"); c.rect(x - 1, y - 8, 4, 3, "D") }
shnPose("shn_mic", { front: "fwd", deco: mic })

const SHANG = { suit: "R", arm: "R", glove: "s", legs: "d", boots: "k", belt: "y",
  chest: (c, x0) => { c.line(x0 + 9, 23, x0 + 14, 30, "y"); c.line(x0 + 19, 23, x0 + 14, 30, "y"); jade(c, x0); c.px(x0 + 10, 32, "y"); c.px(x0 + 17, 32, "y") },
  face: (c, hx, hy) => { hairShort(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("shc", SHANG)
const shcPose = (name, extra, after) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...SHANG, ...extra }); if (after) after(c) })
shcPose("shc_flow", { stride: 1, front: "fwd", back: "back" }); shcPose("shc_flow2", { stride: -1, front: "block", back: "wind" })
shcPose("shc_block", { front: "block", back: "fwd" }); shcPose("shc_punch", { stride: 1, front: "punch", back: "back" })
shcPose("shc_kick", { stride: -1, front: "up", back: "back" }, (c) => kickLeg(c, "d", "k"))
shcPose("shc_sad", { face: (c, hx, hy) => { hairShort(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 5, 3, "S") } })
// 텐 링즈를 낀 샹치 (마지막 싸움부터)
const SHANGR = { ...SHANG, deco: ringsOn(false) }
mk("shr", SHANGR)
sprite("shr_glow", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHANG, front: "up", back: "up", deco: ringsOn(true) }))
sprite("shr_punch", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHANG, stride: 1, front: "punch", back: "back", deco: ringsOn(true) }))
sprite("shr_flow", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHANG, stride: 1, front: "fwd", back: "back", deco: ringsOn(true) }))
// 어린 샹치 (훈련복)
const KID = { thin: true, suit: "d", arm: "d", glove: "s", legs: "d", boots: "k", belt: "r", chest: jade,
  face: (c, hx, hy) => { hairShort(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 2, "S") } }
mk("shk", KID)
sprite("shk_hit", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...KID, stride: 1, front: "punch", back: "back" }))
sprite("shk_tired", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...KID, front: "down", back: "down",
  face: (c, hx, hy) => { hairShort(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "S"); c.px(hx + 7, hy - 2, "c") } }))
sprite("shk_bag", { w: 48, h: 48, outline: "k" }, (c) => { c.rect(4, 24, 9, 11, "j"); c.hline(4, 24, 9, "X"); fig(c, { ...KID, front: "back", back: "back", stride: 1 }) })   // 몰래 떠남 (가방)

// ---------------------------------------------------------------- 웬우 (아빠)
const wenFace = (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 7, hy - 5, 2, 6, "k"); c.line(hx - 4, hy - 2, hx - 2, hy - 1, "k"); c.line(hx + 4, hy - 2, hx + 2, hy - 1, "k")
  eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") }
const WEN0 = { suit: "K", arm: "K", glove: "s", legs: "d", boots: "k", belt: "Y", chest: (c, x0) => { c.line(x0 + 10, 23, x0 + 14, 28, "D"); c.line(x0 + 18, 23, x0 + 14, 28, "D") }, face: wenFace }
const WEN = { ...WEN0, glove: "b", deco: ringsOn(false), hold: true, front: "down" }
mk("wen0", WEN0)
mk("wen", WEN)
const wenPose = (name, extra) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WEN, ...extra }))
wenPose("wen_glow", { front: "up", back: "up", deco: ringsOn(true) }); wenPose("wen_punch", { stride: 1, front: "punch", back: "back", deco: ringsOn(true) })
wenPose("wen_fwd", { stride: 1, front: "fwd", deco: ringsOn(true) }); wenPose("wen_block", { front: "block", back: "fwd" })
wenPose("wen_sad", { face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 7, hy - 5, 2, 6, "k"); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 5, 3, "S") } })
wenPose("wen_soft", { front: "fwd", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 7, hy - 5, 2, 6, "k"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "S"); c.line(hx, hy + 4, hx + 2, hy + 3, "S") } })
sprite("wen0_love", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WEN0, front: "fwd", face: (c, hx, hy) => { wenFace(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "k"); c.px(hx - 2, hy + 3, "k"); c.px(hx + 2, hy + 3, "k") } }))
sprite("wen0_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WEN0, stride: 1, front: "back", back: "fwd" }))
// 옛날 웬우: 금빛 갑옷 + 텐 링즈
const WENA = { suit: "Y", arm: "D", glove: "b", legs: "D", boots: "k", belt: "R", deco: ringsOn(true), hold: true, front: "down",
  chest: (c, x0) => { for (let k = 0; k < 3; k++) c.hline(x0 + 9, 25 + k * 3, 10, "y") }, face: wenFace }
mk("wna", WENA)
sprite("wna_u", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WENA, front: "up", back: "up" }))
sprite("wna_punch", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WENA, stride: 1, front: "punch", back: "back" }))

// ---------------------------------------------------------------- 엄마 잉리 / 이모
const yinHair = (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 3, "k"); c.rect(hx - 8, hy - 5, 3, 8, "k"); c.circ(hx - 3, hy - 9, 3, "k"); c.hline(hx - 7, hy - 9, 8, "y") }
const YIN = { suit: "n", arm: "c", glove: "s", legs: "n", boots: "w", belt: "w", chest: (c, x0) => { c.line(x0 + 10, 23, x0 + 14, 28, "w"); c.line(x0 + 18, 23, x0 + 14, 28, "w") },
  face: (c, hx, hy) => { yinHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "r") } }
mk("yin", YIN)
sprite("yin_flow", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...YIN, stride: 1, front: "fwd", back: "back" }))
sprite("yin_flow2", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...YIN, stride: -1, front: "block", back: "wind" }))
sprite("yin_love", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...YIN, front: "fwd", face: (c, hx, hy) => { yinHair(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "r") } }))
const YNN = { suit: "W", arm: "W", glove: "s", legs: "W", boots: "w", belt: "b", chest: (c, x0) => { c.line(x0 + 10, 23, x0 + 14, 28, "b"); c.line(x0 + 18, 23, x0 + 14, 28, "b") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 3, "e"); c.circ(hx - 3, hy - 9, 3, "e"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S"); c.px(hx - 5, hy + 2, "S") } }
mk("ynn", YNN)
sprite("ynn_flow", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...YNN, stride: 1, front: "fwd", back: "back" }))

// ---------------------------------------------------------------- 케이티 / 샤링
const katHair = (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "k"); c.rect(hx - 8, hy - 4, 3, 10, "k"); c.rect(hx + 6, hy - 4, 3, 10, "k") }
const KATY = { suit: "Q", arm: "Q", glove: "s", legs: "B", boots: "w", belt: "Q", chest: (c, x0) => { c.rect(x0 + 13, 23, 2, 12, "w") },
  face: (c, hx, hy) => { katHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("kat", KATY)
const katPose = (name, extra, after) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...KATY, ...extra }); if (after) after(c) })
katPose("kat_wow", { front: "up", back: "up", face: (c, hx, hy) => { katHair(c, hx, hy); eyes(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 2, "R") } })
katPose("kat_shock", { front: "fwd", face: (c, hx, hy) => { katHair(c, hx, hy); c.rect(hx - 3, hy - 1, 2, 3, "k"); c.rect(hx + 3, hy - 1, 2, 3, "k"); c.rect(hx, hy + 3, 3, 3, "R") } })
katPose("kat_drive", { front: "fwd", back: "fwd" })
katPose("kat_mic", { front: "fwd", deco: mic })
const bow = (c, x, y) => { c.line(x + 3, y - 9, x + 6, y, "j"); c.line(x + 6, y, x + 3, y + 9, "j"); c.line(x + 3, y - 9, x + 3, y + 9, "w") }
const bowDraw = (c, x, y) => { bow(c, x, y); c.hline(x - 6, y, 12, "X"); c.px(x + 7, y, "W") }
katPose("kat_bow", { front: "fwd", deco: bow, chest: (c, x0) => { c.rect(x0 + 13, 23, 2, 12, "w"); c.rect(x0 + 5, 18, 3, 10, "j"); c.px(x0 + 5, 17, "w"); c.px(x0 + 7, 17, "w") } })
katPose("kat_shoot", { stride: 1, front: "punch", back: "back", deco: bowDraw, chest: (c, x0) => { c.rect(x0 + 13, 23, 2, 12, "w"); c.rect(x0 + 5, 18, 3, 10, "j") } })
katPose("kat_oops", { front: "punch", deco: bow, face: (c, hx, hy) => { katHair(c, hx, hy); eyes(c, hx, hy); c.line(hx - 2, hy + 4, hx + 2, hy + 3, "S") } })

const xiaHair = (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx + 4, hy - 6, 4, 14, "k"); c.rect(hx - 7, hy - 4, 2, 3, "k"); c.px(hx + 5, hy + 7, "R") }
const XIA = { suit: "d", arm: "d", glove: "s", legs: "d", boots: "R", belt: "R", chest: (c, x0) => { c.line(x0 + 10, 23, x0 + 17, 32, "R"); jade(c, x0) },
  face: (c, hx, hy) => { xiaHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("xia", XIA)
const dart = (c, x, y) => { c.line(x, y, x + 8, y - 6, "r"); c.poly([x + 8, y - 9, x + 12, y - 7, x + 9, y - 4], "W") }
sprite("xia_kick", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...XIA, stride: -1, front: "up", back: "back" }); kickLeg(c, "d", "R") })
sprite("xia_dart", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...XIA, stride: 1, front: "punch", back: "back", deco: dart }))
sprite("xia_mad", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...XIA, front: "block", face: (c, hx, hy) => { xiaHair(c, hx, hy); c.line(hx - 4, hy - 2, hx - 2, hy - 1, "k"); c.line(hx + 4, hy - 2, hx + 2, hy - 1, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "k") } }))

// ---------------------------------------------------------------- 트레버 / 웡 / 칼날 팔 / 부하
const trvFace = (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 4, "W"); c.px(hx - 8, hy - 8, "W"); c.px(hx + 7, hy - 9, "W"); c.px(hx, hy - 10, "W"); eyes(c, hx, hy)
  for (let k = 0; k < 4; k++) c.px(hx - 3 + k * 2, hy + 5, "e"); c.hline(hx - 1, hy + 3, 3, "S") }
const TRV = { suit: "x", arm: "x", glove: "s", legs: "j", boots: "k", belt: "j", chest: (c, x0) => { c.rect(x0 + 13, 23, 2, 10, "X") }, face: trvFace }
mk("trv", TRV)
sprite("trv_wave", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TRV, front: "up", face: (c, hx, hy) => { trvFace(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 2, "R") } }))
mk("wng", { suit: "X", arm: "X", glove: "s", legs: "J", boots: "k", belt: "o", chest: (c, x0) => { c.line(x0 + 10, 23, x0 + 14, 30, "j"); c.line(x0 + 18, 23, x0 + 14, 30, "j") },
  face: (c, hx, hy) => { c.hline(hx - 4, hy - 3, 3, "k"); c.hline(hx + 2, hy - 3, 3, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })
const blade = (c, x, y) => { c.poly([x - 1, y - 2, x + 12, y - 3, x + 15, y, x + 12, y + 2, x - 1, y + 2], "W"); c.hline(x, y - 2, 12, "w") }
const RAZ = { suit: "d", arm: "d", glove: "s", legs: "d", boots: "k", belt: "e", deco: blade, hold: true, front: "fwd",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 9, hy - 6, 3, 3, "k"); c.line(hx - 4, hy - 2, hx - 2, hy - 1, "k"); c.line(hx + 4, hy - 2, hx + 2, hy - 1, "k"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 5, "k") } }
mk("raz", RAZ)
sprite("raz_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...RAZ, stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 9, hy - 6, 3, 3, "k"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "k"); c.line(hx - 4, hy + 1, hx - 2, hy - 1, "k"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "k"); c.line(hx + 2, hy + 1, hx + 4, hy - 1, "k") } }))
const TNS = { suit: "D", arm: "D", glove: "k", legs: "d", boots: "k", belt: "R", chest: (c, x0) => { c.rect(x0 + 18, 25, 2, 3, "r") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "d"); c.rect(hx - 5, hy - 1, 11, 3, "s"); c.rect(hx - 3, hy, 1, 1, "k"); c.rect(hx + 3, hy, 1, 1, "k") } }
mk("tns", TNS)
sprite("tns_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TNS, stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "d"); c.rect(hx - 5, hy - 1, 11, 3, "s"); c.px(hx - 3, hy, "k"); c.px(hx + 3, hy, "k"); c.px(hx - 2, hy + 1, "k"); c.px(hx + 4, hy + 1, "k") } }))
sprite("tns_punch", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TNS, stride: 1, front: "punch", back: "back" }))

// ---------------------------------------------------------------- 모리스 (얼굴 없는 복슬복슬 날개 동물)
function morris(name, up) {
  sprite(name, { w: 28, h: 22, outline: "k" }, (c) => {
    for (let k = 0; k < 3; k++) { c.rect(8 + k * 5, 17, 2, 4, "X"); c.rect(10 + k * 5, 17, 2, 3, "X") }
    if (up) { c.poly([6, 9, 2, 0, 11, 6], "W"); c.poly([20, 9, 26, 0, 16, 6], "W") } else { c.poly([5, 10, 0, 6, 9, 8], "W"); c.poly([22, 10, 27, 6, 18, 8], "W") }
    c.ellipse(14, 12, 9, 7, "O"); c.ellipse(14, 10, 7, 4, "f"); for (let k = 0; k < 6; k++) c.px(7 + k * 3, 15 - (k % 2), "y")
    c.px(11, 9, "w"); c.px(16, 8, "w")
  })
}
morris("mor_s", 0); morris("mor_f", 1)

// ---------------------------------------------------------------- 큰 틀: 용 (물의 수호신), 어둠의 괴물
function dragon(name, o) {
  sprite(name, { w: 120, h: 56, outline: "k" }, (c) => {
    const up = o.up ? 1 : 0, pts = []
    for (let i = 0; i <= 40; i++) { const t = i / 40; pts.push([8 + t * 86, 36 + Math.sin(t * Math.PI * 2 + (o.wave || 0)) * 8 - up * t * 10]) }
    for (let i = 0; i < pts.length; i++) { const [x, y] = pts[i], r = 6 + Math.round(Math.sin(i / 40 * Math.PI) * 2); c.circ(x, y, r, "n") }
    for (let i = 0; i < pts.length; i += 3) { const [x, y] = pts[i]; c.hline(Math.round(x) - 2, Math.round(y) + 3, 4, "c"); c.px(Math.round(x), Math.round(y) - 6, "w") }   // 비늘·하얀 갈기
    for (let i = 2; i < pts.length; i += 4) { const [x, y] = pts[i]; c.px(Math.round(x) + 1, Math.round(y) - 1, "C") }
    const [hx, hy] = pts[40]
    c.ellipse(hx + 8, hy - 2, 11, 7, "n"); c.rect(hx + 12, hy - 1, 10, 5, "n"); c.hline(hx + 12, hy + 3, 10, "c")       // 머리와 주둥이
    c.poly([hx + 2, hy - 7, hx - 6, hy - 16, hx + 4, hy - 10], "w"); c.poly([hx + 6, hy - 8, hx + 2, hy - 18, hx + 9, hy - 10], "w")   // 하얀 뿔·갈기
    c.circ(hx + 11, hy - 3, 2, "w"); c.px(hx + 12, hy - 3, "k")                                                       // 착한 눈
    c.line(hx + 21, hy + 1, hx + 30, hy - 4, "w"); c.line(hx + 21, hy + 3, hx + 30, hy + 7, "w")                     // 수염
    c.poly([pts[0][0], pts[0][1], pts[0][0] - 8, pts[0][1] - 8, pts[0][0] - 6, pts[0][1] + 6], "c")                 // 꼬리 지느러미
    for (const i of [12, 28]) { const [x, y] = pts[i]; c.line(x, y + 5, x - 3, y + 11, "n", 2); c.hline(x - 5, y + 11, 4, "w") }   // 작은 발
  })
}
dragon("drg_s", {}); dragon("drg_up", { up: 1 }); dragon("drg_w", { wave: 1.2 })
function dweller(name, o) {
  sprite(name, { w: 92, h: 70, outline: "Z" }, (c) => {
    const s = o.open ? 1 : 0
    c.poly([46, 30, 4 - s * 2, 6 + s * 4, 14, 30, 2, 40, 20, 44], "z"); c.poly([46, 30, 88 + s * 2, 6 + s * 4, 78, 30, 90, 40, 72, 44], "z")   // 날개
    c.poly([4 - s * 2, 6 + s * 4, 14, 30, 2, 40], "U"); c.poly([88 + s * 2, 6 + s * 4, 78, 30, 90, 40], "U")
    c.ellipse(46, 40, 20, 24, "z"); c.ellipse(46, 18, 12, 12, "z"); c.ellipse(46, 44, 12, 14, "Z")
    for (let k = 0; k < 5; k++) c.poly([30 + k * 8, 60, 34 + k * 8, 69, 38 + k * 8, 60], "z")                                             // 아래 그림자 자락
    c.rect(40, 16, 3, 2, o.dim ? "U" : "V"); c.rect(49, 16, 3, 2, o.dim ? "U" : "V")                                                       // 희미한 눈 (얼굴 없음)
  })
}
dweller("dwl_s", {}); dweller("dwl_open", { open: 1 }); dweller("dwl_dim", { dim: 1 })
const soul = (name, up) => sprite(name, { w: 18, h: 12, outline: "Z" }, (c) => { if (up) { c.poly([9, 6, 1, 0, 6, 7], "U"); c.poly([9, 6, 17, 0, 12, 7], "U") } else { c.poly([9, 6, 0, 8, 6, 9], "U"); c.poly([9, 6, 18, 8, 12, 9], "U") } c.ellipse(9, 7, 4, 4, "z"); c.px(8, 6, "V"); c.px(10, 6, "V") })
soul("sel1", 1); soul("sel2", 0)
// 타로 마을 동물: 날개 달린 사자, 아홉 꼬리 여우
sprite("lion", { w: 34, h: 26, outline: "k" }, (c) => { c.poly([12, 10, 4, 0, 18, 8], "w"); c.ellipse(18, 16, 10, 6, "y"); for (const x of [10, 15, 21, 26]) c.rect(x, 19, 3, 6, "y")
  c.circ(28, 10, 7, "O"); c.circ(29, 11, 4, "y"); c.px(30, 10, "k"); c.px(32, 13, "R"); c.line(8, 14, 2, 8, "O", 2) })
sprite("fox9", { w: 36, h: 24, outline: "k" }, (c) => { for (let k = 0; k < 9; k++) c.line(10, 14, 1 + k * 1.2, 2 + (k % 3) * 3, k % 2 ? "W" : "w", 2)
  c.ellipse(18, 15, 8, 5, "w"); for (const x of [12, 16, 21, 24]) c.rect(x, 18, 2, 5, "w"); c.circ(28, 10, 5, "w"); c.poly([25, 6, 26, 0, 29, 5], "w"); c.poly([30, 5, 32, 0, 33, 6], "w"); c.px(30, 9, "k"); c.px(33, 11, "a") })
// 날아가는 팔찌 하나 (proj 용), 옥 구슬
sprite("ring1", { w: 11, h: 11 }, (c) => { c.circ(5, 5, 5, "b", true); c.circ(5, 5, 4, "c", true) })
sprite("ring1g", { w: 13, h: 13 }, (c) => { c.circ(6, 6, 6, "c", true); c.circ(6, 6, 5, "C", true); c.circ(6, 6, 4, "b", true) })
sprite("arrow1", { w: 14, h: 5 }, (c) => { c.hline(0, 2, 12, "X"); c.poly([11, 0, 14, 2, 11, 4], "W"); c.px(0, 1, "r"); c.px(0, 3, "r") })

// ---------------------------------------------------------------- 배경 (192x108)
const B8 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
const roofs = (c, x, y, w, col = "R") => { c.poly([x - 6, y, x + w / 2, y - 12, x + w + 6, y], col); c.hline(x - 6, y, w + 12, "Y"); c.px(x - 6, y - 1, "Y"); c.px(x + w + 5, y - 1, "Y") }
const bamboo = (c, x, h, col = "g") => { c.rect(x, GY - h, 3, h, col); for (let y = GY - h + 8; y < GY; y += 10) c.hline(x, y, 3, "G"); c.poly([x + 3, GY - h + 10, x + 10, GY - h + 6, x + 4, GY - h + 13], "t") }
B8("bg_mountain", "#4a5a7a", (c) => { c.poly([0, 70, 40, 20, 80, 70], "D"); c.poly([60, 70, 110, 12, 160, 70], "K"); c.poly([130, 70, 170, 30, 192, 50, 192, 70], "D")
  c.poly([100, 22, 110, 12, 120, 22], "w"); c.ellipse(110, 80, 26, 18, "z"); c.rect(84, 80, 52, 16, "z"); ground3(c, "D", "e") })
B8("bg_ancient", "#c87a4a", (c) => { c.rect(0, 0, LW3, 40, "#e0a060"); c.circ(160, 22, 12, "O"); c.rect(10, 50, 70, 46, "X"); for (let x = 10; x < 80; x += 10) c.rect(x, 44, 6, 6, "X")
  c.rect(110, 54, 70, 42, "j"); for (let x = 110; x < 180; x += 10) c.rect(x, 48, 6, 6, "j"); c.rect(38, 72, 14, 24, "J"); ground3(c, "X", "x") })
B8("bg_bamboo", "#9ad0a0", (c) => { c.rect(0, 0, LW3, GY, "#7ab888"); for (let k = 0; k < 14; k++) bamboo(c, 4 + k * 14 + (k % 3) * 3, 80 + (k % 4) * 6, k % 2 ? "g" : "t")
  c.rect(78, 40, 36, 56, "#a8e0b0"); ground3(c, "t", "g") })
B8("bg_home", "#f0c890", (c) => { c.rect(0, 0, LW3, GY, "#f6d8a8"); c.rect(20, 30, 60, 50, "x"); roofs(c, 20, 30); c.rect(42, 54, 16, 26, "j"); c.rect(24, 40, 12, 10, "O")
  c.rect(120, 40, 56, 40, "x"); roofs(c, 120, 40); c.rect(132, 52, 12, 10, "O"); for (let k = 0; k < 5; k++) c.circ(90 + k * 6, 26 + (k % 2) * 4, 3, "P"); c.rect(96, 30, 2, 50, "j"); ground3(c, "X", "x") })
B8("bg_dojo", "#5a3a3a", (c) => { c.rect(0, 0, LW3, GY, "#6a4040"); for (let x = 0; x < LW3; x += 32) c.vline(x, 0, GY, "M"); c.rect(70, 8, 52, 20, "M"); c.circ(96, 18, 8, "Y"); c.circ(96, 18, 6, "M")
  c.rect(140, 40, 10, 56, "j"); c.rect(150, 52, 12, 4, "j"); c.rect(150, 70, 12, 4, "j"); c.hline(140, 40, 10, "X"); ground3(c, "J", "X") })
B8("bg_sf", "#8ac0e8", (c) => { c.rect(0, 56, LW3, 20, "n"); c.rect(110, 20, 5, 46, "r"); c.rect(160, 20, 5, 46, "r"); c.line(60, 56, 112, 22, "R"); c.line(112, 22, 162, 22, "R"); c.line(162, 22, 192, 40, "R"); c.rect(60, 50, 132, 3, "r")
  c.rect(0, 30, 50, 66, "W"); for (let y = 36; y < 80; y += 10) for (let x = 4; x < 48; x += 10) c.rect(x, y, 6, 6, "n"); c.rect(0, 76, 50, 4, "R"); c.text(8, 81, "HOTEL", "f"); ground3(c, "e", "W") })
B8("bg_karaoke", "#1a1030", (c) => { c.rect(0, 0, LW3, GY, "#2a1840"); c.rect(60, 10, 72, 44, "k"); c.rect(62, 12, 68, 40, "B"); for (let k = 0; k < 4; k++) c.hline(68, 20 + k * 8, 56, k % 2 ? "c" : "V")
  for (let k = 0; k < 8; k++) c.circ(12 + k * 24, 6, 2, "a"); c.rect(150, 60, 34, 36, "u"); c.rect(8, 60, 34, 36, "u"); ground3(c, "z", "u") })
B8("bg_bus", "#c8d8e8", (c) => { c.rect(0, 0, LW3, GY, "#d8e0e8"); for (let x = 6; x < LW3; x += 46) { c.rect(x, 14, 38, 28, "n"); c.rect(x + 2, 16, 34, 24, "c") }
  c.rect(0, 4, LW3, 3, "e"); for (let x = 20; x < LW3; x += 30) { c.vline(x, 7, 8, "W"); c.circ(x, 17, 3, "W", true) }
  for (let x = 0; x < LW3; x += 48) { c.rect(x + 2, 62, 20, 20, "r"); c.rect(x + 2, 58, 6, 24, "R") } ground3(c, "D", "e") })
B8("bg_hill", "#8ac0e8", (c) => { c.poly([0, 40, 192, 96, 0, 96], "e"); c.line(0, 40, 192, 96, "W"); for (let k = 0; k < 6; k++) { const x = 20 + k * 30; c.rect(x, 40 + k * 9 - 30, 22, 30, k % 2 ? "a" : "O"); c.rect(x + 4, 40 + k * 9 - 24, 5, 6, "n") }
  c.rect(0, 96, LW3, 12, "D") })
B8("bg_macau", "#1a1040", (c) => { for (let i = 0; i < 9; i++) { const x = i * 22, h = 30 + (i * 19) % 40; c.rect(x, 90 - h, 20, h, i % 2 ? "K" : "Z"); for (let y = 94 - h; y < 86; y += 6) c.hline(x + 3, y, 14, (i + y) % 3 ? "f" : "a") }
  c.rect(30, 70, 132, 26, "D"); c.rect(30, 70, 132, 3, "f"); for (let x = 34; x < 160; x += 16) c.vline(x, 58, 12, "r"); c.hline(34, 58, 128, "r"); ground3(c, "K", "f") })
B8("bg_scaffold", "#101030", (c) => { for (let i = 0; i < 12; i++) { const x = i * 16, h = 10 + (i * 7) % 18; c.rect(x, 108 - h, 14, h, "K"); c.px(x + 4, 104 - h + 6, "f") }
  c.rect(130, 0, 62, 108, "D"); for (let y = 6; y < 100; y += 12) c.rect(136, y, 50, 6, "z")
  for (let x = 6; x < 130; x += 28) c.rect(x, 0, 3, 108, "x"); for (const y of [28, 60, 96]) { c.rect(0, y, 130, 3, "x"); c.hline(0, y, 130, "O") } })
B8("bg_tenrings", "#2a1a1a", (c) => { c.rect(0, 0, LW3, GY, "#3a2020"); c.rect(56, 6, 80, 50, "M"); roofs(c, 56, 20, 80, "R"); c.circ(96, 40, 12, "Y"); c.circ(96, 40, 10, "M"); for (let k = 0; k < 10; k++) { const a = k * Math.PI / 5; c.circ(96 + Math.cos(a) * 11, 40 + Math.sin(a) * 11, 1, "b") }
  for (const x of [16, 170]) { c.rect(x, 30, 8, 12, "r"); c.hline(x, 30, 8, "Y"); c.vline(x + 4, 24, 6, "Y") } ground3(c, "M", "R") })
B8("bg_hall8", "#2a1a1a", (c) => { c.rect(0, 0, LW3, GY, "#3a2424"); for (let x = 8; x < LW3; x += 44) { c.rect(x, 0, 10, GY, "M"); c.hline(x, 10, 10, "Y") } c.rect(66, 24, 60, 30, "j"); c.rect(70, 28, 52, 22, "X")
  for (const x of [40, 150]) { c.rect(x, 20, 8, 12, "r"); c.hline(x, 20, 8, "Y") } ground3(c, "J", "X") })
B8("bg_cell", "#2a2a3a", (c) => { c.rect(0, 0, LW3, GY, "#3a3a4a"); for (let y = 8; y < GY; y += 12) for (let x = (y / 12 % 2) * 12; x < LW3; x += 24) c.rect(x, y, 22, 10, "D")
  c.rect(150, 10, 24, 14, "z"); for (let x = 152; x < 174; x += 5) c.vline(x, 10, 14, "e"); ground3(c, "K", "D") })
B8("bg_talo", "#a8d8f0", (c) => { c.poly([0, 50, 30, 20, 70, 50], "#7ab0c8"); c.poly([120, 50, 160, 14, 192, 40, 192, 50], "#7ab0c8"); c.rect(0, 50, LW3, 20, "n"); for (let k = 0; k < 6; k++) c.hline(10 + k * 30, 56 + (k % 2) * 6, 14, "c"); c.rect(0, 70, LW3, 26, "g"); c.hline(0, 70, LW3, "q")
  c.rect(20, 56, 40, 30, "x"); roofs(c, 20, 56, 40); c.rect(140, 50, 36, 36, "x"); roofs(c, 140, 50, 36); roofs(c, 146, 38, 24)
  for (let k = 0; k < 7; k++) c.circ(86 + (k % 4) * 8, 34 + Math.floor(k / 4) * 6, 4, "P"); c.rect(96, 42, 3, 28, "j"); ground3(c, "t", "g") })
B8("bg_gate", "#3a3a5a", (c) => { c.rect(0, 0, LW3, GY, "#4a4a6a"); c.poly([20, GY, 60, 6, 132, 6, 172, GY], "D"); c.rect(70, 24, 52, 72, "z"); c.rect(70, 24, 52, 4, "Y")
  for (let k = 0; k < 4; k++) { c.circ(96, 40 + k * 14, 4, "Y", true) } c.vline(96, 28, 68, "K"); ground3(c, "K", "e") })
B8("bg_lake", "#88b8e0", (c) => { c.poly([0, 50, 40, 22, 90, 50], "#6a98b8"); c.poly([100, 50, 150, 16, 192, 50], "#6a98b8"); c.rect(0, 50, LW3, 30, "n"); for (let k = 0; k < 8; k++) c.hline(6 + k * 24, 56 + (k % 3) * 7, 12, "c")
  c.rect(0, 80, LW3, 16, "t"); ground3(c, "t", "g") })
B8("bg_water", "#0b2240", (c) => { for (let y = 0; y < LH3; y += 12) c.rect(0, y, LW3, 6, y < 40 ? "L" : "N"); for (let k = 0; k < 10; k++) c.line(10 + k * 20, 0, 20 + k * 20, 40, "B")
  c.rect(0, 96, LW3, 12, "j"); for (let k = 0; k < 9; k++) c.poly([8 + k * 22, 96, 12 + k * 22, 80 - (k % 3) * 6, 16 + k * 22, 96], "t") })
B8("bg_battle", "#2a2a4a", (c) => { c.rect(0, 0, LW3, 50, "#3a3660"); c.poly([20, GY, 60, 26, 132, 26, 172, GY], "K"); c.rect(70, 40, 52, 56, "z"); c.rect(0, 70, LW3, 10, "B"); c.hline(0, 70, LW3, "n"); ground3(c, "t", "G") })
B8("bg_talo_peace", "#f8d8a8", (c) => { c.rect(0, 0, LW3, 30, "#f8e8c0"); c.circ(40, 26, 10, "O"); c.rect(0, 50, LW3, 20, "n"); for (let k = 0; k < 6; k++) c.hline(10 + k * 30, 56 + (k % 2) * 6, 14, "c"); c.rect(0, 70, LW3, 26, "g"); c.hline(0, 70, LW3, "q")
  c.rect(140, 50, 36, 36, "x"); roofs(c, 140, 50, 36); roofs(c, 146, 38, 24); for (let k = 0; k < 9; k++) c.circ(60 + (k % 5) * 9, 30 + Math.floor(k / 5) * 7, 4, "P"); c.rect(78, 38, 3, 30, "j"); ground3(c, "t", "g") })
B8("bg_sfnight", "#1a2040", (c) => { c.rect(0, 56, LW3, 20, "B"); c.rect(110, 20, 5, 46, "R"); c.rect(160, 20, 5, 46, "R"); c.line(60, 56, 112, 22, "M"); c.line(112, 22, 162, 22, "M"); c.line(162, 22, 192, 40, "M")
  for (let i = 0; i < 5; i++) { const x = i * 20, h = 30 + (i * 11) % 24; c.rect(x, 96 - h, 18, h, "K"); for (let y = 100 - h; y < 92; y += 7) c.rect(x + 4, y, 3, 3, "f") } ground3(c, "D", "e") })
B8("bg_gyro", "#14243a", (c) => { sky3(c, 0); c.rect(30, 8, 132, 20, "W"); c.rect(32, 10, 128, 16, "G"); c.rect(0, 70, LW3, 26, "j"); c.hline(0, 70, LW3, "x"); ground3(c, "J", "x") })
})()
