// 마블 예습 11편 "블랙 팬서: 와칸다 포에버" — 새 인물(48x48 몸 틀, 6~9편과 같은 fig·mk)과 배경(192x108).
// 빌드: node animation/marvel/px_build_08.js animation/marvel/wakanda.px.js  (앞 편 인물·배경도 함께 만든다)
// 아이용: 맞으면 별·데굴데굴, 피·상처 없음. 슬픈 장면은 하얀 꽃·눈물·반짝이로만.
// 소품(창·약초·비브라늄·갑옷 조각 …)은 인물에 붙이지 않고 long_11.py 에서 따로 그린다.
// 인물 옷 규칙 (모든 컷에서 같게):
//   티찰라(tch)  : 검은 정장 + 은빛 목걸이, 짧은 머리·짧은 수염 / tch_sleep = 눈 감음(병)       블랙 팬서 가면 = 앞 편 pan
//   슈리(shu)    : 남색 실험실 옷 + 금빛 줄, 머리 위 짧은 땋은 머리 4가닥 / shuw = 같은 머리, 하얀 장례 옷
//   슈리 팬서(shp): 검은 팬서 옷 + 금빛 줄무늬, 귀 달린 가면 (가면 위에 금빛 이마 줄 — 티찰라 pan 과 구별)
//   라몬다(ram)  : 하얀·금빛 드레스, 둥근 하얀 왕관, 회색 머리
//   오코예(oko)  : 빨간 갑옷 + 금빛 목걸이, 민머리에 검은 문양
//   리리(rir)    : 주황 후드, 청바지, 동그란 곱슬머리 / irh = 아이언하트 갑옷(빨강·은빛, 가슴에 하트 빛)
//   네이머(nam)  : 갈색 피부, 검은 단발, 초록 반바지, 초록 옥 목걸이, 발목에 작은 하얀 날개
//   탈로칸 전사(tlk): 파란 피부, 숨 쉬는 은빛 마스크, 초록 옷 + 금빛 띠
//   나키아(nak)  : 초록 옷, 긴 땋은 머리 / 엠바쿠(mbk): 갈색 털 망토, 수염 / 킬몽거(kil): 검은 옷 + 금 목걸이
//   꼬마 티찰라(tsn): 하얀 셔츠, 짧은 머리 / 와칸다 사람(wkw): 하얀 옷
include("shangchi.px.js", { palette: true })

;(() => {
const DK = "#8a5a3a", DKS = "#6a4028", NM = "#b57e54", TB = "#3f86c8", TBS = "#2a5e94"
// 짙은 피부 얼굴 바탕 (fig 의 밝은 얼굴 위에 덮는다)
const skin = (c, hx, hy, col = DK) => { c.ellipse(hx, hy, 7, 7, col) }
const kickLeg = (c, col, boot) => { c.line(26, 35, 38, 30, col, 4); c.rect(37, 28, 5, 4, boot) }

// ---------------------------------------------------------------- 티찰라
const tchFace = (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 5, 7, 3, "k"); eyes(c, hx, hy); c.hline(hx - 3, hy + 5, 7, "k"); c.hline(hx - 1, hy + 3, 3, DKS) }
const TCH = { suit: "d", arm: "d", glove: DK, legs: "d", boots: "k", belt: "W",
  chest: (c, x0) => { for (let k = 0; k < 5; k++) c.px(x0 + 10 + k * 2, 24 + (k === 2 ? 1 : 0), "W"); c.vline(x0 + 14, 26, 8, "u") }, face: tchFace }
mk("tch", TCH)
sprite("tch_sleep", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TCH, face: (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 5, 7, 3, "k"); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 3, hy + 5, 7, "k") } }))

// ---------------------------------------------------------------- 슈리
const shuHair = (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); for (let k = 0; k < 4; k++) c.rect(hx - 5 + k * 3, hy - 10, 2, 5, "k") }
const shuFace = (c, hx, hy) => { skin(c, hx, hy); shuHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, DKS) }
const shuSad = (c, hx, hy) => { skin(c, hx, hy); shuHair(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.line(hx - 1, hy + 5, hx + 1, hy + 4, DKS) }
const shuMad = (c, hx, hy) => { skin(c, hx, hy); shuHair(c, hx, hy); c.line(hx - 4, hy - 2, hx - 2, hy - 1, "k"); c.line(hx + 4, hy - 2, hx + 2, hy - 1, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "k") }
const shuSmile = (c, hx, hy) => { skin(c, hx, hy); shuHair(c, hx, hy); eyes(c, hx, hy); c.px(hx - 2, hy + 3, DKS); c.hline(hx - 1, hy + 4, 3, DKS); c.px(hx + 2, hy + 3, DKS) }
const SHU = { suit: "B", arm: "B", glove: DK, legs: "d", boots: "k", belt: "y", chest: (c, x0) => { c.vline(x0 + 11, 23, 11, "y"); c.vline(x0 + 17, 23, 11, "y") }, face: shuFace }
mk("shu", SHU)
const shuPose = (name, extra) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHU, ...extra }))
shuPose("shu_sad", { face: shuSad }); shuPose("shu_mad", { front: "block", face: shuMad }); shuPose("shu_smile", { front: "fwd", face: shuSmile })
shuPose("shu_work", { front: "punch", back: "fwd" }); shuPose("shu_wow", { front: "up", back: "up", face: shuSmile })
const SHUW = { ...SHU, suit: "w", arm: "w", legs: "w", boots: "W", belt: "W", chest: (c, x0) => { c.hline(x0 + 10, 25, 8, "W") } }
mk("shuw", SHUW)
sprite("shuw_sad", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHUW, face: shuSad }))
sprite("shuw_hug", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHUW, front: "fwd", back: "fwd", face: shuSmile }))
sprite("shuw_sit", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...SHUW, front: "fwd", stride: 1, face: shuSad }))
// 슈리 블랙 팬서 (금빛 줄무늬 + 금빛 이마 줄)
const shpFace = (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "d"); c.poly([hx - 7, hy - 4, hx - 6, hy - 10, hx - 3, hy - 6], "d"); c.poly([hx + 7, hy - 4, hx + 6, hy - 10, hx + 3, hy - 6], "d")
  c.hline(hx - 4, hy - 4, 9, "y"); c.rect(hx - 4, hy - 1, 3, 2, "f"); c.rect(hx + 2, hy - 1, 3, 2, "f"); c.hline(hx - 2, hy + 4, 5, "D") }
const SHP = { suit: "d", arm: "d", glove: "d", legs: "d", boots: "d", belt: "y",
  chest: (c, x0) => { c.line(x0 + 9, 23, x0 + 14, 30, "y"); c.line(x0 + 19, 23, x0 + 14, 30, "y"); c.px(x0 + 14, 31, "f"); c.vline(x0 + 10, 31, 3, "y"); c.vline(x0 + 18, 31, 3, "y") }, face: shpFace }
mk("shp", SHP)
const shpPose = (name, extra, after) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...SHP, ...extra }); if (after) after(c) })
shpPose("shp_punch", { stride: 1, front: "punch", back: "back" }); shpPose("shp_block", { front: "block", back: "fwd" })
shpPose("shp_kick", { stride: -1, front: "up", back: "back" }, (c) => kickLeg(c, "d", "d"))
shpPose("shp_down", { front: "down", back: "down" }); shpPose("shp_hold", { front: "fwd", back: "down" })

// ---------------------------------------------------------------- 라몬다 여왕
const ramFace = (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 7, 9, 5, "w"); c.hline(hx - 8, hy - 4, 17, "y"); c.rect(hx - 8, hy - 4, 2, 6, "W"); c.rect(hx + 7, hy - 4, 2, 6, "W")
  eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, DKS) }
const RAM = { suit: "w", arm: "w", glove: DK, legs: "w", boots: "y", belt: "y", chest: (c, x0) => { c.hline(x0 + 9, 24, 10, "y"); c.hline(x0 + 10, 26, 8, "Y") }, face: ramFace }
mk("ram", RAM)
sprite("ram_soft", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...RAM, front: "fwd", face: (c, hx, hy) => { ramFace(c, hx, hy); c.px(hx - 2, hy + 3, DKS); c.px(hx + 2, hy + 3, DKS) } }))

// ---------------------------------------------------------------- 오코예 (민머리 + 문양)
const okoFace = (c, hx, hy) => { skin(c, hx, hy); c.line(hx - 4, hy - 6, hx, hy - 3, "k"); c.line(hx + 4, hy - 6, hx, hy - 3, "k"); c.vline(hx, hy - 7, 3, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, DKS) }
const OKO = { suit: "r", arm: DK, glove: DK, legs: "R", boots: "y", belt: "y", chest: (c, x0) => { c.hline(x0 + 9, 23, 10, "y"); c.hline(x0 + 9, 25, 10, "y"); c.rect(x0 + 12, 28, 4, 4, "R") }, face: okoFace }
mk("oko", OKO)
sprite("oko_fight", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...OKO, stride: 1, front: "punch", back: "back" }))

// ---------------------------------------------------------------- 리리 / 아이언하트
const ririHair = (c, hx, hy) => { c.ellipse(hx, hy - 6, 9, 5, "k"); c.circ(hx - 7, hy - 2, 3, "k"); c.circ(hx + 7, hy - 2, 3, "k") }
const ririFace = (c, hx, hy) => { skin(c, hx, hy); ririHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, DKS) }
const RIRI = { suit: "o", arm: "o", glove: DK, legs: "B", boots: "w", belt: "o", chest: (c, x0) => { c.vline(x0 + 13, 24, 9, "F"); c.px(x0 + 12, 24, "w"); c.px(x0 + 15, 24, "w") }, face: ririFace }
mk("rir", RIRI)
sprite("rir_wow", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...RIRI, front: "up", back: "up", face: (c, hx, hy) => { skin(c, hx, hy); ririHair(c, hx, hy); eyes(c, hx, hy); c.rect(hx - 1, hy + 3, 3, 2, "R") } }))
sprite("rir_work", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...RIRI, front: "punch", back: "fwd" }))
const IRH = { suit: "r", arm: "r", glove: "W", legs: "R", boots: "W", belt: "y",
  chest: (c, x0) => { c.rect(x0 + 12, 25, 5, 4, "c"); c.px(x0 + 12, 25, "r"); c.px(x0 + 16, 25, "r"); c.px(x0 + 14, 28, "C") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.rect(hx - 5, hy - 2, 11, 3, "W"); c.hline(hx - 4, hy - 1, 9, "c"); c.rect(hx - 4, hy + 3, 9, 2, "W") } }
mk("irh", IRH)
sprite("irh_blast", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...IRH, stride: 1, front: "punch", back: "back" }))

// ---------------------------------------------------------------- 네이머 (발목 날개)
const namHair = (c, hx, hy) => { c.ellipse(hx, hy - 5, 8, 3, "k"); c.rect(hx - 8, hy - 5, 3, 7, "k"); c.rect(hx + 6, hy - 5, 3, 7, "k"); c.hline(hx - 6, hy - 6, 13, "y") }
const namFace = (c, hx, hy) => { skin(c, hx, hy, NM); namHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") }
const namWing = (c) => { for (const x of [16, 26]) { c.poly([x, 42, x - 5, 38, x - 2, 43], "w"); c.px(x - 4, 39, "W") } }
const NAM = { suit: NM, arm: NM, glove: NM, legs: NM, boots: "E", belt: "g",
  chest: (c, x0) => { c.rect(x0 + 8, 32, 12, 5, "g"); c.hline(x0 + 8, 32, 12, "y"); c.line(x0 + 10, 23, x0 + 14, 27, "y"); c.line(x0 + 18, 23, x0 + 14, 27, "y"); c.rect(x0 + 13, 27, 3, 3, "E") }, face: namFace }
const namPose = (name, extra) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...NAM, ...extra }); namWing(c) })
namPose("nam_s", {}); namPose("nam_w1", { stride: 1, back: "fwd", front: "back" }); namPose("nam_w2", { stride: -1, back: "back", front: "fwd" })
namPose("nam_u", { front: "up" }); namPose("nam_t", { front: "fwd" })
namPose("nam_punch", { stride: 1, front: "punch", back: "back" }); namPose("nam_fly", { stride: 1, front: "punch", back: "wind" })
namPose("nam_mad", { front: "block", face: (c, hx, hy) => { skin(c, hx, hy, NM); namHair(c, hx, hy); c.line(hx - 4, hy - 2, hx - 2, hy - 1, "k"); c.line(hx + 4, hy - 2, hx + 2, hy - 1, "k"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 5, "k") } })
namPose("nam_weak", { front: "down", back: "down", face: (c, hx, hy) => { skin(c, hx, hy, NM); namHair(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.line(hx - 1, hy + 5, hx + 1, hy + 4, "S"); c.px(hx + 7, hy - 1, "c") } })
namPose("nam_bow", { front: "down", back: "down", face: (c, hx, hy) => { skin(c, hx, hy, NM); namHair(c, hx, hy); c.hline(hx - 3, hy + 2, 2, "k"); c.hline(hx + 3, hy + 2, 2, "k"); c.hline(hx - 1, hy + 5, 3, "S") } })
namPose("nam_dizzy", { stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { skin(c, hx, hy, NM); namHair(c, hx, hy); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "k"); c.line(hx - 4, hy + 1, hx - 2, hy - 1, "k"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "k"); c.line(hx + 2, hy + 1, hx + 4, hy - 1, "k") } })

// ---------------------------------------------------------------- 탈로칸 전사
const tlkFace = (c, hx, hy) => { skin(c, hx, hy, TB); c.ellipse(hx, hy - 5, 7, 3, "k"); eyes(c, hx, hy); c.rect(hx - 4, hy + 2, 9, 4, "W"); c.hline(hx - 3, hy + 3, 7, "e"); c.hline(hx - 6, hy - 6, 13, "y") }
const TLK = { suit: "g", arm: TB, glove: TB, legs: TBS, boots: "G", belt: "y", chest: (c, x0) => { c.hline(x0 + 9, 24, 10, "y"); c.rect(x0 + 13, 26, 2, 2, "E") }, face: tlkFace }
mk("tlk", TLK)
sprite("tlk_punch", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TLK, stride: 1, front: "punch", back: "back" }))
sprite("tlk_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TLK, stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { skin(c, hx, hy, TB); c.ellipse(hx, hy - 5, 7, 3, "k"); c.px(hx - 3, hy, "k"); c.px(hx + 3, hy, "k"); c.px(hx - 2, hy + 1, "k"); c.px(hx + 4, hy + 1, "k"); c.rect(hx - 4, hy + 2, 9, 4, "W") } }))
sprite("tlk_sing", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...TLK, front: "up", back: "up" }))

// ---------------------------------------------------------------- 나키아 / 엠바쿠 / 킬몽거 / 꼬마 / 와칸다 사람 / 과학자
const nakHair = (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); for (const dx of [-8, -6, 6, 8]) c.vline(hx + dx, hy - 4, 12, "k") }
mk("nak", { suit: "G", arm: "G", glove: DK, legs: "G", boots: "k", belt: "g", chest: (c, x0) => { c.hline(x0 + 9, 24, 10, "g") },
  face: (c, hx, hy) => { skin(c, hx, hy); nakHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, DKS) } })
const mbkFace = (c, hx, hy) => { skin(c, hx, hy, DKS); c.ellipse(hx, hy - 5, 7, 2, "k"); c.line(hx - 4, hy - 2, hx - 2, hy - 1, "k"); c.line(hx + 4, hy - 2, hx + 2, hy - 1, "k"); eyes(c, hx, hy); c.rect(hx - 4, hy + 3, 9, 4, "k") }
const MBK = { suit: "h", arm: DKS, glove: DKS, legs: "H", boots: "k", belt: "x", chest: (c, x0) => { c.poly([x0 + 6, 22, x0 + 22, 22, x0 + 20, 28, x0 + 8, 28], "x"); c.hline(x0 + 8, 28, 12, "X") }, face: mbkFace }
mk("mbk", MBK)
sprite("mbk_shout", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...MBK, front: "up", back: "up", face: (c, hx, hy) => { mbkFace(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "R") } }))
mk("kil", { suit: "d", arm: DK, glove: DK, legs: "K", boots: "k", belt: "y", chest: (c, x0) => { c.line(x0 + 10, 23, x0 + 14, 27, "y"); c.line(x0 + 18, 23, x0 + 14, 27, "y"); c.px(x0 + 14, 28, "y") },
  face: (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 5, 7, 3, "k"); for (let k = 0; k < 5; k++) c.vline(hx - 5 + k * 2, hy - 9, 4, "k"); eyes(c, hx, hy); c.hline(hx - 3, hy + 5, 7, "k"); c.line(hx - 1, hy + 3, hx + 2, hy + 2, DKS) } })
mk("tsn", { thin: true, suit: "w", arm: "w", glove: DK, legs: "B", boots: "k", belt: "W", chest: (c, x0) => { c.px(x0 + 14, 25, "W") },
  face: (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 5, 7, 2, "k"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 2, DKS) } })
sprite("tsn_hug", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { thin: true, suit: "w", arm: "w", glove: DK, legs: "B", boots: "k", belt: "W", front: "fwd", back: "fwd",
  face: (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 5, 7, 2, "k"); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, DKS) } }))
mk("wkw", { suit: "w", arm: "w", glove: DK, legs: "w", boots: "W", belt: "y", chest: (c, x0) => { c.hline(x0 + 10, 24, 8, "y") },
  face: (c, hx, hy) => { skin(c, hx, hy); c.ellipse(hx, hy - 6, 7, 2, "w"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, DKS) } })
mk("sci", { suit: "w", arm: "w", glove: "s", legs: "B", boots: "k", belt: "W", chest: (c, x0) => { c.rect(x0 + 16, 25, 2, 3, "b") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 8, 3, "o"); c.hline(hx - 8, hy - 4, 17, "O"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } })   // 주황 안전모 과학자
sprite("sci_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { suit: "w", arm: "w", glove: "s", legs: "B", boots: "k", belt: "W", stride: 1, front: "up", back: "up",
  face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 8, 3, "o"); c.hline(hx - 8, hy - 4, 17, "O"); c.circ(hx - 3, hy + 1, 1, "k"); c.circ(hx + 3, hy + 1, 1, "k"); c.hline(hx - 1, hy + 4, 3, "S") } }))
// 다음 편: 데드풀, 울버린
mk("dpl", { suit: "r", arm: "r", glove: "k", legs: "r", boots: "k", belt: "k", chest: (c, x0) => { c.line(x0 + 9, 23, x0 + 18, 32, "k") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "r"); c.ellipse(hx - 3, hy, 3, 3, "k"); c.ellipse(hx + 3, hy, 3, 3, "k"); c.px(hx - 3, hy, "w"); c.px(hx + 3, hy, "w") } })
mk("wlv", { suit: "y", arm: "y", glove: "b", legs: "b", boots: "b", belt: "R", chest: (c, x0) => { c.rect(x0 + 8, 23, 3, 8, "b"); c.rect(x0 + 17, 23, 3, 8, "b") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "y"); c.poly([hx - 7, hy - 3, hx - 9, hy - 11, hx - 3, hy - 5], "b"); c.poly([hx + 7, hy - 3, hx + 9, hy - 11, hx + 3, hy - 5], "b"); c.rect(hx - 5, hy - 2, 11, 3, "b"); c.rect(hx - 3, hy - 1, 2, 1, "w"); c.rect(hx + 2, hy - 1, 2, 1, "w"); c.rect(hx - 3, hy + 2, 7, 4, "s") } })

// ---------------------------------------------------------------- 작은 그림 (stamp/proj)
sprite("meteor", { w: 22, h: 18, outline: "k" }, (c) => { c.ellipse(13, 10, 8, 7, "e"); c.ellipse(12, 9, 5, 4, "D"); c.px(10, 7, "u"); c.px(15, 12, "V"); c.line(0, 2, 6, 6, "o", 2); c.line(2, 0, 8, 4, "f") })
sprite("spear11", { w: 5, h: 34 }, (c) => { c.rect(2, 8, 1, 26, "W"); c.poly([0, 8, 4, 8, 2, 0], "w"); c.hline(0, 9, 5, "y") })
sprite("herb", { w: 16, h: 18, outline: "k" }, (c) => { c.vline(8, 9, 9, "G"); c.circ(5, 5, 4, "u"); c.circ(11, 5, 4, "u"); c.poly([1, 6, 15, 6, 8, 14], "u"); c.px(5, 4, "V"); c.px(10, 4, "V") })
sprite("bead", { w: 7, h: 7 }, (c) => { c.circ(3, 3, 3, "u"); c.circ(3, 3, 1, "V") })

// ---------------------------------------------------------------- 배경 (192x108)
const B11 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
const towers = (c, gy, col = "x", top = "Y") => { for (let k = 0; k < 7; k++) { const x = 8 + k * 27, h = 26 + (k * 17) % 30; c.rect(x, gy - h, 16, h, col); c.rect(x + 2, gy - h - 4, 12, 4, top); for (let j = 0; j < 3; j++) c.hline(x + 3, gy - h + 6 + j * 7, 10, "f") } }
B11("bg_space11", "#0a0a24", (c) => { for (let k = 0; k < 40; k++) c.px((k * 53) % LW3, (k * 29) % 70, k % 3 ? "w" : "V"); c.ellipse(96, 120, 120, 40, "g"); c.ellipse(96, 122, 110, 34, "G"); c.ellipse(96, 100, 30, 6, "x") })
B11("bg_crater11", "#e0a060", (c) => { c.rect(0, 0, LW3, 40, "#f0c080"); c.poly([0, 60, 50, 36, 100, 60], "x"); c.poly([90, 60, 150, 30, 192, 60], "X"); c.rect(0, 60, LW3, 36, "t"); c.ellipse(96, 86, 52, 12, "X"); c.ellipse(96, 86, 44, 9, "J"); ground3(c, "T", "t") })
B11("bg_city11", "#7ac0e8", (c) => { c.rect(0, 64, LW3, 32, "t"); towers(c, 90); c.rect(84, 24, 8, 66, "x"); c.ellipse(88, 24, 16, 5, "Y"); for (let k = 0; k < 3; k++) c.hline(20 + k * 60, 30 + k * 6, 20, "u"); ground3(c, "T", "g") })
B11("bg_village11", "#e8a860", (c) => { c.rect(0, 0, LW3, 30, "#f0c080"); c.rect(0, 50, LW3, 46, "x"); for (let k = 0; k < 4; k++) { const x = 10 + k * 46; c.ellipse(x + 14, 60, 14, 10, "X"); c.poly([x - 2, 56, x + 14, 40, x + 30, 56], "j"); c.rect(x + 10, 60, 7, 10, "J") } ground3(c, "X", "x") })
B11("bg_lab11", "#141830", (c) => { c.rect(0, 0, LW3, GY, "#1c2040"); for (let k = 0; k < 4; k++) { c.rect(8 + k * 46, 10, 36, 24, "u"); c.rect(10 + k * 46, 12, 32, 20, "U"); for (let j = 0; j < 3; j++) c.hline(13 + k * 46, 16 + j * 5, 18 + (k * 5 + j * 7) % 10, "V") }
  c.rect(60, 62, 72, 6, "D"); c.rect(64, 68, 4, 28, "K"); c.rect(124, 68, 4, 28, "K"); ground3(c, "K", "u") })
B11("bg_funeral11", "#bfe0f0", (c) => { c.rect(0, 0, LW3, 30, "#d8eef8"); c.rect(0, 56, LW3, 40, "t"); towers(c, 70, "W", "w"); c.rect(0, 70, LW3, 26, "x"); for (let k = 0; k < 12; k++) c.circ(8 + k * 16, 92, 2, "w"); ground3(c, "X", "x") })
B11("bg_ocean11", "#8ac8f0", (c) => { c.rect(0, 0, LW3, 30, "#a8d8f8"); c.rect(0, 60, LW3, 48, "b"); for (let k = 0; k < 9; k++) c.hline(4 + k * 22, 66 + (k % 3) * 9, 12, "n"); c.rect(0, 60, LW3, 2, "n") })
B11("bg_deep11", "#0b2240", (c) => { for (let y = 0; y < LH3; y += 12) c.rect(0, y, LW3, 6, y < 50 ? "L" : "N"); c.rect(0, 98, LW3, 10, "J"); for (let k = 0; k < 10; k++) c.poly([6 + k * 20, 98, 10 + k * 20, 82 - (k % 3) * 6, 14 + k * 20, 98], "Q") })
B11("bg_throne11", "#3a2a40", (c) => { c.rect(0, 0, LW3, GY, "#4a3450"); for (let x = 10; x < LW3; x += 40) { c.rect(x, 0, 8, GY, "u"); c.hline(x, 12, 8, "y") } c.rect(80, 30, 32, 40, "d"); c.rect(84, 34, 24, 4, "y"); c.poly([80, 30, 96, 18, 112, 30], "d")
  c.rect(0, 70, LW3, 4, "y"); ground3(c, "U", "y") })
B11("bg_dorm11", "#d0c0a0", (c) => { c.rect(0, 0, LW3, GY, "#e0d0b0"); c.rect(14, 16, 40, 30, "n"); c.rect(16, 18, 36, 26, "c"); c.hline(14, 31, 40, "n"); c.vline(34, 16, 30, "n")
  c.rect(130, 20, 50, 6, "j"); for (let k = 0; k < 6; k++) c.rect(132 + k * 8, 12, 5, 8, "rbgoVy"[k]); c.rect(120, 64, 64, 8, "j"); c.rect(124, 72, 4, 24, "J"); c.rect(176, 72, 4, 24, "J"); ground3(c, "X", "j") })
B11("bg_talokan11", "#0e3a5a", (c) => { c.rect(0, 0, LW3, LH3, "#124a6a"); for (let k = 0; k < 6; k++) c.line(10 + k * 34, 0, 26 + k * 34, 50, "L")
  c.poly([60, 80, 96, 30, 132, 80], "Q"); for (let k = 0; k < 5; k++) c.hline(68 + k * 6, 76 - k * 10, 56 - k * 12, "q"); c.rect(90, 66, 12, 14, "N")
  for (const x of [14, 150]) { c.rect(x, 56, 26, 24, "Q"); c.poly([x - 2, 56, x + 13, 46, x + 28, 56], "q") } c.rect(0, 80, LW3, 28, "x"); c.hline(0, 80, LW3, "O"); ground3(c, "X", "O") })
B11("bg_ancestral11", "#3a1a5a", (c) => { c.rect(0, 0, LW3, 50, "#5a2a7a"); for (let k = 0; k < 30; k++) c.px((k * 41) % LW3, (k * 17) % 50, k % 2 ? "V" : "w"); c.rect(0, 60, LW3, 36, "U")
  c.rect(146, 30, 5, 36, "z"); c.ellipse(148, 30, 22, 8, "z"); c.ellipse(148, 28, 18, 5, "u"); ground3(c, "z", "u") })
B11("bg_deck11", "#6aa8d8", (c) => { c.rect(0, 0, LW3, 40, "#8ac0e8"); c.rect(0, 40, LW3, 30, "b"); for (let k = 0; k < 8; k++) c.hline(6 + k * 24, 46 + (k % 3) * 7, 12, "n")
  c.rect(0, 70, LW3, 26, "W"); c.hline(0, 70, LW3, "e"); for (let x = 0; x < LW3; x += 16) c.vline(x, 62, 8, "e"); c.hline(0, 62, LW3, "e"); ground3(c, "e", "W") })
B11("bg_desert11", "#f8d890", (c) => { c.rect(0, 0, LW3, 30, "#fce8b0"); c.circ(160, 18, 10, "f"); c.ellipse(40, 70, 70, 20, "O"); c.ellipse(150, 72, 70, 16, "x"); c.rect(0, 74, LW3, 22, "O"); ground3(c, "x", "O") })
B11("bg_beach11", "#f8b870", (c) => { c.rect(0, 0, LW3, 26, "#f8d098"); c.circ(96, 44, 14, "f"); c.rect(0, 46, LW3, 24, "n"); for (let k = 0; k < 6; k++) c.hline(10 + k * 32, 52 + (k % 2) * 8, 14, "c"); c.rect(0, 70, LW3, 26, "O"); ground3(c, "x", "O") })
B11("bg_science11", "#0b2240", (c) => { c.rect(0, 0, LW3, 22, "#4aa0e0"); c.rect(0, 22, LW3, 22, "b"); c.rect(0, 44, LW3, 22, "B"); c.rect(0, 66, LW3, 22, "N"); c.rect(0, 88, LW3, 20, "#050a18")
  c.rect(4, 4, 3, 100, "w"); for (let k = 0; k < 5; k++) c.hline(4, 4 + k * 22, 7, "w") })
B11("bg_pool11", "#c8e8f8", (c) => { c.rect(0, 0, LW3, 30, "#e0f4ff"); c.rect(0, 40, LW3, 68, "c"); c.rect(0, 40, LW3, 3, "w"); for (let x = 0; x < LW3; x += 12) c.vline(x, 43, 65, "n"); for (let y = 52; y < 108; y += 14) c.hline(0, y, LW3, "n")
  c.rect(160, 20, 4, 30, "W"); c.rect(174, 20, 4, 30, "W"); for (let k = 0; k < 3; k++) c.hline(160, 26 + k * 8, 18, "W") })
})()
