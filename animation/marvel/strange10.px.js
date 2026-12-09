// 마블 예습 10편 "닥터 스트레인지: 대혼돈의 멀티버스" — 새 인물(48x48 몸 틀, captain.px.js 의 fig/mk)과 배경(192x108).
// 아이용: 피·상처·무기 없음. 맞으면 별·어지러운 눈, 쓰러지는 히어로는 '어질어질 별'로만. 완다가 사라지는 장면은 조용하게(돌가루·별빛).
// 옷·소품 고정표 (60컷 대조 기준):
//   스트레인지(dst)=남색 옷·빨간 망토·하얀 귀밑머리 / 외과 의사 스트레인지(doc)=흰 가운·하늘색 바지 / 세 번째 눈(dst3)=이마에 세로 눈
//   또 다른 스트레인지 몸(dds)=회청색 얼굴·보라 눈빛·짙은 망토 (무섭지 않게 웃는 입) / 웡(wng, 8편)=갈색 옷
//   완다(wnd)=진빨강 옷·적갈색 긴 머리·빨간 왕관 / 다정한 엄마 완다(wnh)=분홍 스웨터·왕관 없음
//   아메리카 차베즈(ame)=청재킷·흰 티 노란 별·검은 곱슬 포니테일 / 크리스틴(chr)=빨간 원피스, 신부(chw)=흰 드레스, 다른 우주 크리스틴(chs)=흰 실험복
//   프로페서 엑스(prx)=노란 둥근 의자·남색 양복·대머리 / 캡틴 카터(ccr)=파랑 옷·흰 별·빨강 줄·방패 / 미스터 판타스틱(mrf)=하늘색 옷·가슴 4
//   클레아(cle)=보라 옷·검은 긴 머리 / 두 아들(kd1·kd2)=작은 아이(초록 후드·파랑 후드) / 문어 괴물(grg)=초록 큰 몸·외눈
include("endgame.px.js", { palette: true })

// ---------------------------------------------------------------- 닥터 스트레인지 (infinity.px.js 의 STRANGE·strangePose 를 그대로)
const sadEyes = (c, hx, hy) => { c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 2, hy + 1, 2, "k") }
const STR_HAIR = (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "k"); c.rect(hx - 7, hy - 4, 2, 5, "W"); c.rect(hx + 6, hy - 4, 2, 5, "W") }
strangePose("dst_sad", { face: (c, hx, hy) => { STR_HAIR(c, hx, hy); sadEyes(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K") } })
strangePose("dst_hug", { front: "fwd", back: "fwd" })
strangePose("dst_smile", { face: (c, hx, hy) => { STR_HAIR(c, hx, hy); eyes(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K"); c.hline(hx - 1, hy + 4, 3, "w") } })
const third = (c, hx, hy) => { c.ellipse(hx, hy - 3, 1, 2, "f"); c.px(hx, hy - 3, "k") }
strangePose("dst3_s", { face: (c, hx, hy) => { STR_HAIR(c, hx, hy); eyes(c, hx, hy); third(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K") } })
strangePose("dst3_t", { front: "fwd", face: (c, hx, hy) => { STR_HAIR(c, hx, hy); eyes(c, hx, hy); third(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K") } })
strangePose("dst_ache", { front: "up", face: (c, hx, hy) => { STR_HAIR(c, hx, hy); c.line(hx - 4, hy, hx - 2, hy + 1, "k"); c.line(hx + 4, hy, hx + 2, hy + 1, "k"); c.rect(hx - 2, hy + 3, 5, 3, "K") } })
// 외과 의사 시절: 흰 가운, 하늘색 바지
const DOC = { suit: "w", arm: "w", glove: "s", legs: "n", boots: "k", belt: "W", chest: (c, x0) => { c.line(x0 + 11, 24, x0 + 13, 30, "e"); c.line(x0 + 17, 24, x0 + 15, 30, "e"); c.circ(x0 + 14, 31, 1, "e") },
  face: (c, hx, hy) => { STR_HAIR(c, hx, hy); eyes(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K") } }
mk("doc", DOC)
sprite("doc_proud", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...DOC, front: "up", back: "up" }))
const DOC_HURT = { ...DOC, glove: "W", face: (c, hx, hy) => { STR_HAIR(c, hx, hy); sadEyes(c, hx, hy); c.rect(hx - 2, hy + 3, 5, 3, "K") } }
sprite("doc_hurt", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...DOC_HURT, front: "fwd", back: "fwd" }))      // 하얀 붕대 손
sprite("doc_shake", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...DOC_HURT, front: "fwd", back: "fwd" }); c.px(33, 22, "c"); c.px(35, 26, "c"); c.px(31, 28, "c") })
// 다른 우주의 또 다른 스트레인지 몸 (조금 오싹하지만 무섭지 않게): 회청색 얼굴, 보라 눈빛, 짙은 망토
const DDS = { suit: "d", arm: "d", glove: "#8a9a8c", legs: "d", boots: "k", belt: "U", chest: (c, x0) => { c.circ(x0 + 14, 25, 2, "U"); c.px(x0 + 14, 25, "V") },
  face: (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "#a8b8ac"); c.ellipse(hx, hy - 5, 7, 3, "K"); c.rect(hx - 7, hy - 4, 2, 5, "W"); c.rect(hx + 6, hy - 4, 2, 5, "W")
    c.rect(hx - 2, hy, 1, 2, "V"); c.rect(hx + 4, hy, 1, 2, "V"); c.line(hx - 2, hy + 4, hx, hy + 5, "k"); c.line(hx, hy + 5, hx + 2, hy + 4, "k") } }
function ddsPose(name, extra, wings) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
  if (wings) { c.poly([16, 24, 2, 8, 4, 20, 0, 28, 6, 30, 14, 30], "u"); c.poly([30, 24, 46, 8, 44, 20, 47, 28, 42, 30, 32, 30], "u")
    for (let k = 0; k < 3; k++) { c.line(15, 26, 3 + k * 2, 10 + k * 7, "V"); c.line(31, 26, 45 - k * 2, 10 + k * 7, "V") } }
  c.poly([15, 22, 31, 22, 36, 44, 10, 44], "M"); fig(c, { ...DDS, ...extra }) }) }
ddsPose("dds_s", {}); ddsPose("dds_t", { front: "fwd" }); ddsPose("dds_u", { front: "up" }); ddsPose("dds_fly", { front: "fwd", back: "back" }, true)
ddsPose("dds_lie", { front: "down" })

// ---------------------------------------------------------------- 완다 (스칼렛 위치)
const WND_HAIR = (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "#8a2e1e"); c.rect(hx - 8, hy - 4, 3, 12, "#8a2e1e"); c.rect(hx + 6, hy - 4, 3, 12, "#8a2e1e") }
const crown = (c, hx, hy) => { c.hline(hx - 5, hy - 7, 11, "m"); c.poly([hx - 1, hy - 7, hx + 1, hy - 13, hx + 3, hy - 7], "m"); c.poly([hx - 6, hy - 7, hx - 6, hy - 11, hx - 3, hy - 7], "m"); c.poly([hx + 6, hy - 7, hx + 6, hy - 11, hx + 3, hy - 7], "m") }
const WND = { suit: "m", arm: "m", glove: "R", legs: "R", boots: "R", belt: "M", chest: (c, x0) => { c.line(x0 + 10, 24, x0 + 14, 30, "R"); c.line(x0 + 18, 24, x0 + 14, 30, "R") },
  face: (c, hx, hy) => { WND_HAIR(c, hx, hy); crown(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } }
mk("wnd", WND)
const redSwirl = (c, x, y) => { c.circ(x + 2, y, 5, "m"); c.circ(x + 2, y, 3, "r"); c.px(x + 2, y, "p") }
sprite("wnd_magic", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WND, front: "punch", back: "back", deco: redSwirl }))
sprite("wnd_both", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WND, front: "up", back: "up", deco: redSwirl }))
sprite("wnd_sad", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WND, face: (c, hx, hy) => { WND_HAIR(c, hx, hy); crown(c, hx, hy); sadEyes(c, hx, hy); c.px(hx - 3, hy + 3, "c"); c.hline(hx - 1, hy + 5, 3, "R") } }))
sprite("wnd_calm", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WND, front: "fwd", face: (c, hx, hy) => { WND_HAIR(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } }))   // 왕관을 벗고 차분한 얼굴
const WNH = { suit: "a", arm: "a", glove: "s", legs: "B", boots: "k", belt: "A", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 3, "A") },
  face: (c, hx, hy) => { WND_HAIR(c, hx, hy); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "R"); c.line(hx, hy + 4, hx + 2, hy + 3, "R") } }
mk("wnh", WNH)
sprite("wnh_hug", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WNH, front: "fwd", back: "fwd" }))

// ---------------------------------------------------------------- 아메리카 차베즈
const AME_HAIR = (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "k"); c.rect(hx - 8, hy - 3, 2, 5, "k"); c.circ(hx - 9, hy - 6, 3, "k"); c.circ(hx - 11, hy - 3, 2, "K") }
const AME = { suit: "n", arm: "n", glove: "S", legs: "B", boots: "w", belt: "B", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 10, "w"); c.px(x0 + 13, 27, "f"); c.px(x0 + 14, 26, "f"); c.px(x0 + 15, 27, "f"); c.px(x0 + 14, 28, "f") },
  face: (c, hx, hy) => { AME_HAIR(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("ame", AME)
sprite("ame_scared", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...AME, front: "up", back: "up", face: (c, hx, hy) => { AME_HAIR(c, hx, hy); c.rect(hx - 3, hy - 1, 2, 3, "k"); c.rect(hx + 3, hy - 1, 2, 3, "k"); c.ellipse(hx + 1, hy + 4, 1, 1, "k") } }))
const starHand = (c, x, y) => { for (let k = 0; k < 5; k++) { const a = -Math.PI / 2 + k * 2 * Math.PI / 5; c.line(x + 2, y, x + 2 + Math.cos(a) * 5, y + Math.sin(a) * 5, "f") } c.px(x + 2, y, "C") }
sprite("ame_punch", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...AME, stride: 1, front: "punch", back: "back", deco: starHand }))
sprite("ame_calm", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...AME, face: (c, hx, hy) => { AME_HAIR(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 2, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "S") } }))   // 눈 감고 숨 크게
sprite("ame_smile", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...AME, front: "up", face: (c, hx, hy) => { AME_HAIR(c, hx, hy); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } }))
sprite("ame_kar", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...AME, suit: "x", arm: "x", legs: "X", boots: "J", belt: "o", chest: (c, x0) => { c.line(x0 + 10, 24, x0 + 14, 30, "X"); c.line(x0 + 18, 24, x0 + 14, 30, "X") }, front: "punch", back: "back", deco: (c, x, y) => { c.circ(x + 2, y, 4, "o"); c.circ(x + 2, y, 2, "O") } }))  // 카마르타지 수련복

// ---------------------------------------------------------------- 크리스틴 · 신랑 · 다른 우주 크리스틴
const CHR_HAIR = (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "h"); c.rect(hx - 8, hy - 4, 3, 9, "h"); c.rect(hx + 6, hy - 4, 3, 9, "h") }
const CHR = { suit: "r", arm: "s", glove: "s", legs: "r", boots: "k", belt: "R", face: (c, hx, hy) => { CHR_HAIR(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } }
mk("chr", CHR)
mk("chw", { ...CHR, suit: "w", legs: "w", boots: "W", belt: "W", chest: (c, x0) => { c.rect(x0 + 10, 23, 8, 2, "W") }, face: (c, hx, hy) => { CHR_HAIR(c, hx, hy); c.ellipse(hx + 1, hy - 7, 6, 2, "C"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "R"); c.line(hx, hy + 4, hx + 2, hy + 3, "R") } })
mk("grm", { suit: "d", arm: "d", glove: "s", legs: "d", boots: "k", belt: "d", chest: (c, x0) => { c.rect(x0 + 13, 24, 2, 6, "w"); c.px(x0 + 13, 24, "r") }, face: (c, hx, hy) => { c.ellipse(hx, hy - 6, 6, 2, "h"); eyes(c, hx, hy); c.line(hx - 2, hy + 3, hx, hy + 4, "k"); c.line(hx, hy + 4, hx + 2, hy + 3, "k") } })
mk("chs", { ...CHR, suit: "w", arm: "w", legs: "D", chest: (c, x0) => { c.rect(x0 + 12, 24, 4, 9, "n") }, face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.circ(hx - 7, hy - 6, 3, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } })

// ---------------------------------------------------------------- 일루미나티: 프로페서 엑스 · 캡틴 카터 · 미스터 판타스틱
function profX(name, o) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
  const x0 = 10
  c.ellipse(x0 + 14, 42, 14, 4, "Y"); c.ellipse(x0 + 14, 41, 12, 2, "f")                       // 노란 둥근 의자 (바닥에서 살짝 뜸)
  c.rect(x0 + 2, 20, 4, 20, "Y"); c.rect(x0 + 2, 18, 5, 3, "f")                               // 등받이
  c.rect(x0 + 8, 22, 11, 11, "B"); c.rect(x0 + 12, 22, 3, 7, "w"); c.px(x0 + 13, 23, "R")       // 남색 양복·셔츠·넥타이
  c.rect(x0 + 8, 32, 14, 4, "B"); c.rect(x0 + 19, 35, 3, 4, "B"); c.rect(x0 + 18, 38, 5, 2, "k")   // 앉은 다리
  c.ellipse(x0 + 14, 14, 7, 7, "s"); c.hline(x0 + 9, 20, 10, "S"); c.px(x0 + 11, 9, "C"); c.px(x0 + 12, 8, "C")
  if (o.dizzy) { c.line(x0 + 11, 13, x0 + 13, 15, "k"); c.line(x0 + 13, 13, x0 + 11, 15, "k"); c.line(x0 + 16, 13, x0 + 18, 15, "k"); c.line(x0 + 18, 13, x0 + 16, 15, "k") }
  else { c.rect(x0 + 12, 14, 1, 2, "k"); c.rect(x0 + 17, 14, 1, 2, "k") }
  c.hline(x0 + 13, 18, 4, "S")
  if (o.temple) { c.line(x0 + 19, 25, x0 + 22, 16, "B", 3); c.rect(x0 + 21, 14, 3, 3, "s"); for (let k = 0; k < 14; k++) { const a = k * Math.PI / 7; c.px(x0 + 14 + Math.round(Math.cos(a) * 11), 4 + Math.round(Math.sin(a) * 3), k % 2 ? "V" : "v") } }
  else { c.line(x0 + 19, 25, x0 + 22, 31, "B", 3); c.rect(x0 + 21, 30, 3, 3, "s") } }) }
profX("prx_s", {}); profX("prx_mind", { temple: 1 }); profX("prx_dizzy", { dizzy: 1 })
const CCR = { suit: "b", arm: "b", glove: "r", legs: "B", boots: "r", belt: "r", chest: (c, x0) => { c.px(x0 + 14, 26, "w"); c.hline(x0 + 13, 27, 3, "w"); c.px(x0 + 13, 28, "w"); c.px(x0 + 15, 28, "w"); c.hline(x0 + 9, 31, 10, "r"); c.hline(x0 + 9, 32, 10, "w") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "h"); c.rect(hx - 8, hy - 4, 3, 8, "h"); c.rect(hx + 6, hy - 4, 3, 8, "h"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "r") } }
mk("ccr", { ...CCR, front: "block", hold: true, deco: withShield(-1, -8) })
sprite("ccr_throw", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...CCR, front: "punch", back: "back", stride: 1 }))
sprite("ccr_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...CCR, stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "h"); c.rect(hx - 8, hy - 4, 3, 8, "h"); c.rect(hx + 6, hy - 4, 3, 8, "h"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "k"); c.line(hx - 2, hy - 1, hx - 4, hy + 1, "k"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "k"); c.line(hx + 4, hy - 1, hx + 2, hy + 1, "k"); c.hline(hx - 1, hy + 4, 3, "r") } }))
const MRF = { suit: "n", arm: "n", glove: "d", legs: "n", boots: "d", belt: "d", chest: (c, x0) => { c.circ(x0 + 14, 27, 3, "w"); c.vline(x0 + 15, 25, 5, "n"); c.hline(x0 + 13, 27, 3, "n"); c.px(x0 + 13, 26, "n") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 7, hy - 4, 2, 4, "W"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("mrf", MRF)
sprite("mrf_stretch", { w: 48, h: 48, outline: "k" }, (c) => { fig(c, { ...MRF, front: "up" }); c.line(32, 15, 32, 2, "n", 3); c.line(32, 2, 44, 2, "n", 3); c.line(44, 2, 44, 18, "n", 3); c.rect(43, 18, 3, 3, "d") })   // 고무줄처럼 쭉 늘어난 팔
sprite("mrf_dizzy", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...MRF, stride: 1, front: "back", back: "fwd", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "h"); c.rect(hx - 7, hy - 4, 2, 4, "W"); c.line(hx - 4, hy - 1, hx - 2, hy + 1, "k"); c.line(hx - 2, hy - 1, hx - 4, hy + 1, "k"); c.line(hx + 2, hy - 1, hx + 4, hy + 1, "k"); c.line(hx + 4, hy - 1, hx + 2, hy + 1, "k"); c.hline(hx - 1, hy + 4, 3, "S") } }))

// ---------------------------------------------------------------- 클레아 (보라 옷 누나)
mk("cle", { suit: "u", arm: "u", glove: "V", legs: "U", boots: "k", belt: "f", chest: (c, x0) => { c.line(x0 + 10, 24, x0 + 14, 29, "V"); c.line(x0 + 18, 24, x0 + 14, 29, "V") },
  face: (c, hx, hy) => { c.ellipse(hx, hy - 4, 8, 4, "k"); c.rect(hx - 8, hy - 4, 3, 13, "k"); c.rect(hx + 6, hy - 4, 3, 13, "k"); c.px(hx, hy - 6, "V"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "R") } })

// ---------------------------------------------------------------- 완다의 두 아들 (작은 아이, 48 틀 아래쪽)
function kid(name, shirt, o = {}) { sprite(name, { w: 48, h: 48, outline: "k" }, (c) => {
  const x = 24
  c.line(x - 2, 40, x - 3 - (o.walk ? 2 : 0), 46, "B", 3); c.line(x + 2, 40, x + 3 + (o.walk ? 2 : 0), 46, "B", 3); c.rect(x - 6, 45, 5, 2, "k"); c.rect(x + 2, 45, 5, 2, "k")
  c.rect(x - 5, 31, 10, 10, shirt)
  const arm = o.up ? [[x - 5, 32, x - 9, 25], [x + 5, 32, x + 9, 25]] : o.hide ? [[x - 5, 32, x - 2, 37], [x + 5, 32, x + 2, 37]] : [[x - 5, 32, x - 7, 39], [x + 5, 32, x + 7, 39]]
  for (const [a, b, cc, d] of arm) { c.line(a, b, cc, d, shirt, 2); c.px(cc, d, "s") }
  c.ellipse(x, 25, 6, 6, "s"); c.ellipse(x, 21, 6, 3, "H")
  if (o.scared) { c.rect(x - 3, 24, 2, 2, "k"); c.rect(x + 2, 24, 2, 2, "k"); c.ellipse(x, 28, 1, 1, "k") }
  else { c.rect(x - 2, 24, 1, 2, "k"); c.rect(x + 2, 24, 1, 2, "k"); c.line(x - 1, 28, x, 29, "k"); c.line(x, 29, x + 1, 28, "k") } }) }
kid("kd1_s", "g"); kid("kd1_scared", "g", { scared: 1, up: 1 }); kid("kd1_hide", "g", { scared: 1, hide: 1 })
kid("kd2_s", "b"); kid("kd2_scared", "b", { scared: 1, up: 1 }); kid("kd2_hide", "b", { scared: 1, hide: 1 })

// ---------------------------------------------------------------- 젤리가 된 둘 (젤리 우주)
sprite("blob_dst", { w: 22, h: 20, outline: "k" }, (c) => { c.ellipse(11, 12, 10, 7, "B"); c.ellipse(11, 7, 7, 4, "k"); c.px(5, 8, "W"); c.px(17, 8, "W"); c.rect(8, 10, 1, 2, "w"); c.rect(14, 10, 1, 2, "w"); c.ellipse(11, 18, 9, 2, "r"); c.px(7, 9, "C") })
sprite("blob_ame", { w: 20, h: 18, outline: "k" }, (c) => { c.ellipse(10, 11, 9, 6, "n"); c.ellipse(10, 6, 6, 3, "k"); c.circ(3, 5, 2, "k"); c.rect(7, 9, 1, 2, "w"); c.rect(12, 9, 1, 2, "w"); c.px(10, 13, "f") })

// ---------------------------------------------------------------- 외눈 문어 괴물 (큰 틀 80x72, 웃는 듯한 둥근 눈 — 무섭지 않게)
function garg(name, o = {}) { sprite(name, { w: 80, h: 72, outline: "k" }, (c) => {
  const legs = o.b ? [[22, 46, 8, 70], [30, 50, 22, 71], [40, 52, 40, 71], [50, 50, 58, 71], [58, 46, 72, 70], [28, 40, 2, 52], [52, 40, 78, 52]]
                   : [[22, 46, 12, 71], [30, 50, 26, 71], [40, 52, 40, 71], [50, 50, 54, 71], [58, 46, 68, 71], [28, 40, 4, 44], [52, 40, 76, 44]]
  for (const [x0, y0, x1, y1] of legs) { c.line(x0, y0, (x0 + x1) / 2 + (o.b ? 3 : -3), (y0 + y1) / 2, "G", 4); c.line((x0 + x1) / 2 + (o.b ? 3 : -3), (y0 + y1) / 2, x1, y1, "G", 3) }
  c.ellipse(40, 30, 24, 22, "g"); c.ellipse(40, 36, 18, 12, "t"); for (let k = 0; k < 6; k++) c.px(24 + k * 6, 14 + (k % 2) * 3, "G")
  if (o.dizzy) { for (let r = 3; r <= 9; r += 3) c.circ(40, 26, r, r % 2 ? "w" : "W"); c.line(36, 22, 44, 30, "k"); c.line(44, 22, 36, 30, "k") }
  else { c.ellipse(40, 26, 11, 10, "w"); c.circ(40, 27, 6, "f"); c.circ(40, 27, 3, "k"); c.px(38, 24, "C") } }) }
garg("grg_a"); garg("grg_b", { b: 1 }); garg("grg_dizzy", { dizzy: 1 })

// ---------------------------------------------------------------- 배경 (인물 없음, 192x108)
const BG10 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
// 결혼식장: 하얀 벽, 꽃 아치, 하객 의자, 큰 창
BG10("bg10_wed", "#f6ead8", (c) => { c.rect(0, 0, LW3, GY, "#f8eee0"); for (let k = 0; k < 3; k++) { c.rect(16 + k * 66, 10, 28, 40, "#cfe6f6"); c.vline(30 + k * 66, 10, 40, "W"); c.hline(16 + k * 66, 30, 28, "W") }
  for (let k = 0; k < 14; k++) { const a = Math.PI * k / 13; c.circ(96 - Math.cos(a) * 34, 70 - Math.sin(a) * 40, 3, k % 2 ? "a" : "w") }
  for (let k = 0; k < 6; k++) { c.rect(8 + k * 32, 82, 12, 3, "x"); c.rect(9 + k * 32, 85, 2, 10, "X"); c.rect(17 + k * 32, 85, 2, 10, "X") } ground3(c, "#d8c8b0", "a") })
// 뉴욕 거리: 높은 빌딩, 가게 차양, 넓은 길
BG10("bg10_street", "#9cc8ee", (c) => { for (let k = 0; k < 8; k++) { const x = k * 25, h = 44 + (k * 17) % 34; c.rect(x, GY - h, 23, h, ["e", "x", "D", "W"][k % 4]); for (let j = 0; j < 4; j++) c.rect(x + 3 + (j % 2) * 10, GY - h + 4 + (j >> 1) * 10, 6, 5, "c") }
  for (let k = 0; k < 4; k++) { c.rect(8 + k * 48, GY - 20, 30, 4, ["r", "g", "b", "o"][k]); for (let j = 0; j < 5; j++) c.px(9 + k * 48 + j * 6, GY - 16, "w") } c.rect(0, GY, LW3, 12, "D"); for (let k = 0; k < 8; k++) c.rect(6 + k * 24, GY + 6, 10, 1, "f"); c.hline(0, GY, LW3, "W") })
// 수술실: 초록 벽, 둥근 등, 모니터, 수술대
BG10("bg10_hosp", "#bfe0d0", (c) => { c.rect(0, 0, LW3, GY, "#cfe8dc"); c.ellipse(96, 8, 30, 6, "W"); c.ellipse(96, 8, 24, 4, "C"); c.rect(150, 30, 30, 22, "d"); c.rect(152, 32, 26, 18, "B")
  for (let k = 0; k < 6; k++) c.px(154 + k * 4, 40 + (k % 2 ? -4 : 3), "g"); c.rect(70, 66, 52, 8, "w"); c.rect(76, 74, 4, 22, "e"); c.rect(112, 74, 4, 22, "e"); ground3(c, "#a8c8b8", "W") })
// 밤길 (자동차 사고는 '쿵 별'로만)
BG10("bg10_road", "#141a34", (c) => { for (let k = 0; k < 30; k++) c.px((k * 53) % 192, (k * 29) % 50, k % 3 ? "w" : "f"); c.poly([0, 70, 60, 46, 120, 56, 192, 44, 192, 96, 0, 96], "#1e2a3a")
  c.rect(0, 80, LW3, 16, "D"); for (let k = 0; k < 8; k++) c.rect(4 + k * 26, 87, 12, 2, "f"); c.rect(150, 56, 3, 24, "e"); c.circ(151, 54, 3, "f"); ground3(c, "d", "e") })
// 네팔 산속: 눈 덮인 산, 카마르타지 문
BG10("bg10_nepal", "#a8d0f0", (c) => { c.poly([0, 70, 40, 18, 80, 70], "W"); c.poly([30, 36, 40, 18, 50, 36], "C"); c.poly([60, 70, 112, 10, 164, 70], "e"); c.poly([98, 30, 112, 10, 126, 30], "C"); c.poly([130, 70, 170, 30, 210, 70], "W")
  c.rect(0, 66, LW3, 30, "t"); c.rect(76, 46, 40, 50, "R"); c.poly([70, 48, 96, 34, 122, 48], "J"); c.rect(88, 66, 16, 30, "J"); for (let k = 0; k < 6; k++) c.rect(12 + k * 30, 70, 2, 26, "o"); ground3(c, "x", "X") })
// 카마르타지 안마당: 돌바닥, 붉은 기둥, 노란 깃발, 둥근 창
BG10("bg10_kamar", "#c89a6a", (c) => { c.rect(0, 0, LW3, GY, "#d8b080"); c.circ(96, 30, 18, "J"); c.circ(96, 30, 15, "#e8d0a0"); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; c.line(96, 30, 96 + Math.cos(a) * 14, 30 + Math.sin(a) * 14, "X") }
  for (let k = 0; k < 4; k++) { const x = 10 + k * 56 - (k > 1 ? 18 : 0) + (k == 3 ? 0 : 0); c.rect(x, 8, 8, 88, "R"); c.rect(x - 2, 6, 12, 4, "M"); c.rect(x + 1, 20, 6, 18, "f"); c.poly([x + 1, 38, x + 4, 42, x + 7, 38], "f") }
  ground3(c, "#a07848", "X"); for (let k = 0; k < 12; k++) c.vline(k * 16, GY + 1, 11, "X") })
// 우주 사이의 길: 알록달록 고리 (그림은 고정, 반짝이는 별만)
BG10("bg10_multi", "#120a28", (c) => { for (let k = 10; k >= 0; k--) c.ellipse(96, 54, 8 + k * 10, 5 + k * 6, ["u", "B", "v", "n", "o", "m", "V", "c", "f", "g", "a"][k]); c.ellipse(96, 54, 6, 4, "C")
  for (let k = 0; k < 50; k++) c.px((k * 53) % 192, (k * 29) % 108, k % 3 ? "C" : "f") })
// 그림(물감) 우주: 큰 물감 얼룩과 붓 자국
BG10("bg10_paint", "#fff4d8", (c) => { const P = ["r", "f", "b", "g", "a", "o", "v", "c"]; for (let k = 0; k < 22; k++) c.ellipse((k * 47) % 200, (k * 31) % 100, 10 + (k * 7) % 14, 6 + (k * 5) % 9, P[k % 8])
  for (let k = 0; k < 10; k++) c.line((k * 37) % 192, 0, (k * 37 + 40) % 192, 108, P[(k + 3) % 8], 3); ground3(c, "#e8c890", "o") })
// 공룡이 사는 우주: 초록 숲, 화산, 공룡 그림자
BG10("bg10_dino", "#ffb870", (c) => { c.poly([120, 70, 150, 20, 180, 70], "J"); c.poly([142, 22, 150, 12, 158, 22], "o"); for (let k = 0; k < 4; k++) c.circ(150 + k * 3, 8 - k * 3, 3, "W")
  c.rect(0, 62, LW3, 34, "t"); for (let k = 0; k < 7; k++) { c.rect(8 + k * 28, 44, 3, 20, "j"); c.poly([2 + k * 28, 46, 9 + k * 28, 30, 16 + k * 28, 46], "g") }
  c.ellipse(60, 70, 18, 8, "G"); c.rect(70, 50, 5, 18, "G"); c.ellipse(76, 50, 6, 4, "G"); c.rect(48, 74, 4, 8, "G"); c.rect(66, 74, 4, 8, "G"); c.line(42, 70, 30, 76, "G", 3); ground3(c, "T", "t") })
// 젤리 우주: 파스텔 동글동글
BG10("bg10_jelly", "#ffd8ec", (c) => { for (let k = 0; k < 16; k++) c.circ((k * 41) % 200, 20 + (k * 23) % 60, 6 + (k * 3) % 8, ["a", "c", "V", "O", "q"][k % 5]); ground3(c, "#f8b8d8", "a") })
// 이상한 뉴욕: 음표 가게, 거꾸로 신호등(초록이 위, 빨강이 아래)
BG10("bg10_music", "#bfe8ff", (c) => { for (let k = 0; k < 7; k++) { const x = k * 28, h = 40 + (k * 13) % 30; c.rect(x, GY - h, 26, h, ["V", "O", "q", "a"][k % 4]); for (let j = 0; j < 2; j++) c.rect(x + 4 + j * 11, GY - h + 6, 7, 6, "w") }
  c.rect(60, GY - 22, 44, 12, "d"); c.text(82, GY - 20, "NOTES", "f", { align: "c" }); c.rect(160, 34, 3, 62, "e"); c.rect(156, 22, 11, 26, "d"); c.circ(161, 27, 3, "g"); c.circ(161, 35, 3, "f"); c.circ(161, 43, 3, "r"); ground3(c, "e", "W") })
// 일루미나티 회의실: 어두운 둥근 방, 높은 의자 자리, 큰 문장
BG10("bg10_illum", "#12182a", (c) => { c.rect(0, 0, LW3, GY, "#1a2238"); for (let k = 0; k < 6; k++) { const x = 12 + k * 32; c.rect(x, 20, 18, 60, "K"); c.rect(x + 2, 22, 14, 4, "f") }
  c.circ(96, 18, 12, "D"); c.circ(96, 18, 9, "K"); c.poly([90, 22, 96, 10, 102, 22], "f"); c.ellipse(96, 92, 70, 6, "D"); ground3(c, "K", "f") })
// 완다의 마음속: 어두운 빨간 안개, 갈라진 돌바닥
BG10("bg10_mind", "#2a0a14", (c) => { for (let k = 0; k < 7; k++) c.ellipse((k * 41) % 200, 20 + (k * 17) % 50, 30, 10, k % 2 ? "#3a0e1c" : "#4a1424"); for (let k = 0; k < 6; k++) c.line(k * 34, GY, k * 34 + 14, GY - 8, "M"); ground3(c, "#3a1020", "M") })
// 연구소 복도 (도망치는 길)
BG10("bg10_hall", "#d8e0ec", (c) => { c.rect(0, 0, LW3, GY, "#e0e8f2"); for (let k = 0; k < 6; k++) { c.rect(8 + k * 32, 20, 20, 50, "W"); c.rect(10 + k * 32, 22, 16, 46, "#b8c8dc") } c.rect(0, 10, LW3, 4, "n"); ground3(c, "I", "W") })
// 원더고어 산꼭대기: 어두운 산, 돌 왕좌, 붉은 하늘
BG10("bg10_wund", "#3a1424", (c) => { for (let k = 0; k < 5; k++) c.rect(0, k * 12, LW3, 12, ["#3a1424", "#4a1a2a", "#5a2030", "#6a2836", "#7a303c"][k]); c.poly([0, 96, 40, 30, 90, 60, 140, 20, 192, 70, 192, 96], "K")
  c.rect(84, 40, 24, 30, "D"); c.poly([84, 40, 96, 26, 108, 40], "D"); c.rect(88, 54, 16, 16, "K"); for (let k = 0; k < 4; k++) c.rect(30 + k * 40, 70, 8, 26, "e"); ground3(c, "d", "e") })
// 무너진 성소 (또 다른 스트레인지 몸이 있는 우주): 보라 하늘, 부서진 창
BG10("bg10_ruin", "#2a1838", (c) => { c.rect(0, 0, LW3, GY, "#2e1c3e"); c.circ(96, 34, 24, "J"); c.circ(96, 34, 21, "#4a3460"); c.line(80, 18, 112, 50, "J", 2); c.line(112, 18, 86, 46, "J", 2)
  for (let k = 0; k < 20; k++) c.px((k * 53) % 192, (k * 31) % 60, "V"); c.rect(10, 60, 14, 36, "K"); c.rect(170, 52, 14, 44, "K"); ground3(c, "K", "U") })
// 다정한 집 (두 아들이 사는 우주): 따뜻한 거실, 소파, 창밖 나무
BG10("bg10_home", "#ffe8c8", (c) => { c.rect(0, 0, LW3, GY, "#ffecd0"); c.rect(20, 14, 40, 30, "#a8d8f8"); c.vline(40, 14, 30, "W"); c.circ(30, 34, 6, "g"); c.rect(140, 60, 44, 20, "A"); c.rect(138, 54, 48, 8, "a")
  c.rect(84, 18, 20, 16, "x"); c.rect(86, 20, 16, 12, "O"); for (let k = 0; k < 10; k++) c.px(4 + k * 19, 8, "o"); ground3(c, "x", "X") })
// 과학 한 스푼: 방 안의 마주 보는 거울 두 개
BG10("bg10_mirror", "#e8f0f8", (c) => { c.rect(0, 0, LW3, GY, "#eef4fa"); c.rect(10, 16, 26, 70, "x"); c.rect(13, 19, 20, 64, "#c8e4f4"); c.rect(156, 16, 26, 70, "x"); c.rect(159, 19, 20, 64, "#c8e4f4")
  c.line(16, 24, 28, 36, "C"); c.line(162, 24, 174, 36, "C"); ground3(c, "x", "X") })
// 다음 편 예고: 바닷속 왕국
BG10("bg10_sea", "#0a3a6a", (c) => { for (let k = 0; k < 6; k++) c.rect(0, k * 16, LW3, 16, ["#0e4a80", "#0c4274", "#0a3a6a", "#08325e", "#062a52", "#052246"][k]); for (let k = 0; k < 5; k++) { const x = 20 + k * 36; c.rect(x, 50, 18, 46, "q"); c.poly([x - 2, 50, x + 9, 38, x + 20, 50], "Q") }
  for (let k = 0; k < 30; k++) c.px((k * 37) % 192, (k * 23) % 90, "c"); ground3(c, "#1a5a5a", "q") })
