// 마블 예습 1편 "엑스맨" 30초 쇼츠 v2 — 8·9·11편과 같은 풀바디 몸 틀(48x48, fig·mk)로 새로 그린 엑스맨 인물과 배경(192x108).
// 빌드: node animation/marvel/px_build_08.js animation/marvel/xmen01_short.px.js  (앞 편 인물·배경도 함께 만든다)
// 아이용: 맞으면 별·데굴데굴, 피·상처 없음. 쇠 발톱은 발톱 자세(wlv_claw·wlv_slash)에서만 보인다.
// 소품(기차·기계·장갑·침대 …)은 인물에 붙이지 않고 short_01_v2.py 에서 따로 그린다.
// 인물 옷 규칙 (모든 컷에서 같게):
//   로그(rog)   : 초록 옷 + 노란 가슴띠·노란 신발, 갈색 긴 머리 + 앞머리 하얀 줄, 맨손 / rgl = 같은 옷 + 노란 장갑 / rgl_sit = 바닥에 앉음 / rgl_bedsit_* = 침대에 걸터앉음
//   울버린(wlv) : 노랑·파랑 옷, 뾰족 귀 가면 (11편 끝의 wlv 와 같음) / wlv_bare = 장갑 벗은 맨손 / wlv_down = 가로로 누움(머리 오른쪽)
//   매그니토(mag): 빨간 투구(보라 줄) + 빨간 옷 + 보라 망토·장갑·신발
//   소년(boy)   : 파란 스웨터, 갈색 짧은 머리
include("wakanda.px.js", { palette: true })

;(() => {
// ---------------------------------------------------------------- 로그
const rogHair = (c, hx, hy) => { c.rect(hx - 8, hy - 5, 3, 13, "h"); c.rect(hx + 6, hy - 5, 3, 10, "h"); c.ellipse(hx, hy - 5, 8, 4, "h")
  c.rect(hx - 8, hy - 4, 2, 9, "w"); c.rect(hx + 6, hy - 4, 2, 7, "w"); c.hline(hx - 6, hy - 5, 3, "w"); c.hline(hx + 4, hy - 5, 2, "w") }   // 얼굴 양옆 하얀 머리 줄
const rogFace = (c, hx, hy) => { rogHair(c, hx, hy); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "r") }
const rogSad = (c, hx, hy) => { rogHair(c, hx, hy); c.line(hx - 4, hy - 2, hx - 2, hy - 3, "k"); c.line(hx + 5, hy - 2, hx + 3, hy - 3, "k"); eyes(c, hx, hy)
  c.hline(hx - 1, hy + 5, 3, "S"); c.px(hx - 3, hy + 3, "c") }                                 // 눈물 한 방울
const rogSleep = (c, hx, hy) => { rogHair(c, hx, hy); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "S") }
const rogWow = (c, hx, hy) => { rogHair(c, hx, hy); c.rect(hx - 3, hy - 1, 2, 3, "k"); c.rect(hx + 3, hy - 1, 2, 3, "k"); c.rect(hx, hy + 3, 2, 2, "R") }
const rogSmile = (c, hx, hy) => { rogHair(c, hx, hy); eyes(c, hx, hy); c.px(hx - 2, hy + 3, "r"); c.hline(hx - 1, hy + 4, 3, "r"); c.px(hx + 2, hy + 3, "r") }
const ROG = { suit: "g", arm: "g", glove: "s", legs: "G", boots: "y", belt: "y", chest: (c, x0) => { c.rect(x0 + 10, 23, 8, 4, "y") }, face: rogFace }
const RGL = { ...ROG, glove: "y" }
mk("rog", ROG); mk("rgl", RGL)
const pose = (name, base, extra) => sprite(name, { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...base, ...extra }))
pose("rog_sad", ROG, { face: rogSad }); pose("rog_reach", ROG, { stride: 1, front: "punch", back: "back", face: rogSad })
pose("rog_wow", ROG, { front: "up", back: "up", face: rogWow })
pose("rgl_sad", RGL, { face: rogSad }); pose("rgl_sleep", RGL, { face: rogSleep }); pose("rgl_awake", RGL, { face: rogWow })
pose("rgl_tied", RGL, { front: "up", back: "up", face: rogSleep }); pose("rgl_wow", RGL, { front: "up", back: "up", face: rogWow })
pose("rgl_smile", RGL, { front: "fwd", face: rogSmile })
// 침대 가장자리에 걸터앉은 로그 (오른쪽을 봄 — 쓸 때 "!" 로 뒤집어 왼쪽의 울버린을 내려다봄): 몸통·머리는 서 있는 자세 그대로,
// 엉덩이 아랫줄(외곽선 포함 37줄)이 매트리스 위에 닿고, 허벅지는 앞으로, 정강이는 침대 밖으로 늘어뜨림
const rogWorry = (c, hx, hy) => { rogHair(c, hx, hy); c.line(hx - 4, hy - 3, hx - 2, hy - 2, "k"); c.line(hx + 5, hy - 3, hx + 3, hy - 2, "k")
  c.rect(hx - 2, hy + 1, 1, 2, "k"); c.rect(hx + 4, hy + 1, 1, 2, "k"); c.hline(hx, hy + 5, 3, "S"); c.px(hx - 1, hy + 4, "S"); c.px(hx + 3, hy + 4, "S") }   // 처진 눈썹 + 아래를 보는 눈 + 걱정 입
const bedSit = (face) => (c) => { const x0 = 10, o = RGL
  c.line(x0 + 8, 25, x0 + 5, 34, o.arm, 3); c.rect(x0 + 3, 33, 4, 3, o.glove)                                // 뒤팔: 매트리스 짚음
  c.rect(x0 + 8, 23, 12, 13, o.suit); c.rect(x0 + 10, 23, 8, 4, "y"); c.hline(x0 + 8, 33, 12, o.belt)
  c.line(x0 + 12, 34, x0 + 25, 34, o.legs, 4)                                                                // 허벅지 (매트리스 위, 앞으로)
  c.line(x0 + 26, 34, x0 + 27, 43, o.legs, 4); c.rect(x0 + 25, 43, 7, 3, o.boots)                           // 정강이를 침대 밖으로 늘어뜨림 + 노란 신발
  c.ellipse(x0 + 14, 15, 7, 7, "s"); c.hline(x0 + 9, 21, 10, "S"); face(c, x0 + 14, 15)
  c.line(x0 + 19, 25, x0 + 24, 31, o.arm, 3); c.rect(x0 + 23, 30, 3, 3, o.glove) }                          // 앞팔: 무릎 위에 손
sprite("rgl_bedsit_sad", { w: 48, h: 48, outline: "k" }, bedSit(rogWorry))
sprite("rgl_bedsit_smile", { w: 48, h: 48, outline: "k" }, bedSit(rogSmile))
// 앉은 로그 (바닥에 엉덩이를 대고 무릎을 세움, 오른쪽을 봄): 몸통·머리를 6px 내리고, 허벅지는 무릎까지 비스듬히 위로, 정강이는 발까지 아래로
sprite("rgl_sit", { w: 48, h: 48, outline: "k" }, (c) => { const x0 = 10, o = RGL, dy = 7
  c.line(x0 + 8, 25 + dy, x0 + 5, 41, o.arm, 3); c.rect(x0 + 3, 41, 4, 3, o.glove)                               // 뒤팔: 손으로 바닥 짚음
  c.rect(x0 + 7, 38, 12, 6, o.legs)                                                                           // 엉덩이 (바닥에 닿음)
  c.line(x0 + 14, 40, x0 + 27, 31, o.legs, 4); c.line(x0 + 27, 31, x0 + 30, 42, o.legs, 4)                    // 허벅지 → 세운 무릎 → 정강이
  c.rect(x0 + 28, 41, 7, 4, o.boots)                                                                          // 노란 신발 (바닥 y44 = 서 있는 자세와 같은 접지선)
  c.rect(x0 + 8, 23 + dy, 12, 10, o.suit); c.rect(x0 + 10, 23 + dy, 8, 4, "y"); c.hline(x0 + 8, 32 + dy, 12, o.belt)
  c.ellipse(x0 + 14, 15 + dy, 7, 7, "s"); c.hline(x0 + 9, 21 + dy, 10, "S"); rogSmile(c, x0 + 14, 15 + dy)
  c.line(x0 + 19, 25 + dy, x0 + 26, 29, o.arm, 3); c.rect(x0 + 25, 27, 3, 3, o.glove) })                     // 앞팔: 무릎 위에 손

// ---------------------------------------------------------------- 울버린 (11편 wlv 와 같은 옷)
const wlvMask = (c, hx, hy) => { c.ellipse(hx, hy, 7, 7, "y"); c.poly([hx - 7, hy - 3, hx - 9, hy - 11, hx - 3, hy - 5], "b"); c.poly([hx + 7, hy - 3, hx + 9, hy - 11, hx + 3, hy - 5], "b")
  c.rect(hx - 5, hy - 2, 11, 3, "b"); c.rect(hx - 3, hy + 2, 7, 4, "s") }
const wlvFace = (c, hx, hy) => { wlvMask(c, hx, hy); c.rect(hx - 3, hy - 1, 2, 1, "w"); c.rect(hx + 2, hy - 1, 2, 1, "w") }
const wlvSleep = (c, hx, hy) => { wlvMask(c, hx, hy); c.hline(hx - 3, hy, 2, "k"); c.hline(hx + 2, hy, 2, "k") }
const wlvSoft = (c, hx, hy) => { wlvFace(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") }
const WLV = { suit: "y", arm: "y", glove: "b", legs: "b", boots: "b", belt: "R", chest: (c, x0) => { c.rect(x0 + 8, 23, 3, 8, "b"); c.rect(x0 + 17, 23, 3, 8, "b") }, face: wlvFace }
const clawsUp = (c, hx, hy) => { for (let k = 0; k < 3; k++) c.vline(hx - 2 + k * 2, hy - 9, 7, "w") }
const clawsFwd = (c, hx, hy) => { for (let k = 0; k < 3; k++) c.hline(hx + 2, hy - 2 + k * 2, 8, "w") }
pose("wlv_claw", WLV, { front: "up", back: "down", deco: clawsUp })                               // 철커덕! 발톱
pose("wlv_slash", WLV, { stride: 1, front: "punch", back: "back", deco: clawsFwd })
pose("wlv_bare", WLV, { glove: "s", face: wlvSoft }); pose("wlv_touch", WLV, { glove: "s", front: "fwd", face: wlvSoft })
pose("wlv_sleep", WLV, { glove: "s", face: wlvSleep }); pose("wlv_dizzy", WLV, { glove: "s", stride: 1, front: "up", back: "up", face: wlvSleep })
sprite("wlvb_t", { w: 48, h: 48, outline: "k" }, (c) => fig(c, { ...WLV, glove: "s", front: "fwd", face: wlvSoft }))     // 맨손으로 일어나 말하기
// 누운 울버린 (컷 8·9 전용, 회전 대신 따로 그림): 가로 옆모습, 머리는 오른쪽, 얼굴은 하늘을 봄. 뒤통수·등·다리 뒤가 바닥(맨 아랫줄)에 닿고
// 배와 한쪽 무릎이 살짝 위로. 노란 가면 + 검은 바이저(감은 눈) + 파란 귀, 노란 몸통에 검은 세로줄, 파란 다리·부츠, 맨손 한 짝이 바닥에. 발톱 없음.
// 다른 인물(48 판을 1.2배로 찍음)과 같은 크기로 보이도록 60x30 판에 그린다 (외곽선 포함 62x32).
sprite("wlv_down", { w: 60, h: 30, outline: "k" }, (c) => {
  c.poly([47, 15, 49, 4, 54, 13], "b"); c.poly([53, 17, 59, 9, 57, 20], "b")                                 // 파란 귀 두 개 (머리 꼭대기 = 오른쪽)
  c.line(18, 27, 6, 27, "#2a4a9c", 4); c.rect(2, 22, 6, 7, "#2a4a9c")                                      // 뒤쪽 다리: 바닥에 쭉 (조금 어두운 파랑) + 부츠
  c.rect(17, 17, 23, 12, "y"); c.rect(21, 15, 15, 3, "y")                                                   // 노란 몸통 (배가 살짝 볼록)
  for (const x of [24, 29, 34]) c.rect(x, 16, 2, 7, "#1c1c2c")                                            // 검은 세로줄
  c.rect(16, 17, 3, 12, "R")                                                                                // 빨간 허리띠
  c.line(16, 21, 10, 12, "k", 7); c.line(10, 12, 5, 21, "k", 6)                                             // 앞쪽 다리 테두리 (두 다리가 갈라져 보이게)
  c.line(16, 21, 10, 12, "b", 5); c.line(10, 12, 5, 21, "b", 4); c.rect(1, 17, 6, 5, "b"); c.hline(1, 21, 6, "#2a4a9c")   // 앞쪽 다리: 무릎을 세움 (허벅지 → 무릎 → 정강이) + 부츠
  c.ellipse(48, 21, 8, 8, "y")                                                                              // 노란 가면 머리 (뒤통수가 바닥 y29)
  c.rect(42, 13, 10, 4, "#1c1c2c"); c.hline(43, 15, 3, "w"); c.hline(48, 15, 3, "w")                        // 검은 바이저 + 감은 눈 (하얀 짧은 줄)
  c.rect(38, 17, 5, 5, "s"); c.hline(38, 19, 2, "S")                                                        // 턱·입 (하늘을 보는 얼굴 아래쪽)
  c.line(37, 20, 27, 26, "k", 5); c.line(37, 20, 27, 26, "y", 3)                                            // 팔 (테두리로 몸통과 구별)
  c.rect(20, 24, 7, 6, "k"); c.rect(21, 25, 5, 4, "s")                                                      // 바닥에 놓인 맨손
})

// ---------------------------------------------------------------- 매그니토 (망토는 몸 뒤)
const cape = (c) => { c.poly([18, 22, 30, 22, 35, 45, 13, 45], "v"); c.poly([20, 24, 28, 24, 31, 44, 17, 44], "#6a3fae") }
const magFace = (c, hx, hy) => { c.ellipse(hx, hy - 1, 8, 7, "r"); c.rect(hx - 5, hy - 2, 10, 7, "s"); c.hline(hx - 6, hy - 3, 13, "v"); c.rect(hx - 1, hy - 9, 3, 2, "v")
  c.line(hx - 4, hy - 1, hx - 2, hy, "k"); c.line(hx + 5, hy - 1, hx + 3, hy, "k"); eyes(c, hx, hy); c.hline(hx - 2, hy + 4, 5, "S") }
const MAG = { suit: "r", arm: "r", glove: "v", legs: "R", boots: "v", belt: "v", face: magFace }
const mkCape = (name, def) => {
  const S = (n, extra) => sprite(name + n, { w: 48, h: 48, outline: "k" }, (c) => { cape(c); fig(c, { ...def, ...extra }) })
  S("_s", {}); S("_w1", { stride: 1, back: "fwd", front: "back" }); S("_w2", { stride: -1, back: "back", front: "fwd" }); S("_u", { front: "up" }); S("_t", { front: "fwd" })
  S("_power", { front: "up", back: "up" }) }
mkCape("mag", MAG)

// ---------------------------------------------------------------- 소년 (로그가 처음 손잡은 친구)
const BOY = { suit: "n", arm: "n", glove: "s", legs: "B", boots: "k", belt: "n", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "j"); eyes(c, hx, hy); c.hline(hx - 1, hy + 4, 3, "S") } }
mk("boy", BOY)
pose("boy_hand", BOY, { front: "fwd" })
pose("boy_dizzy", BOY, { stride: 1, front: "up", back: "up", face: (c, hx, hy) => { c.ellipse(hx, hy - 5, 7, 3, "j"); c.hline(hx - 3, hy + 1, 2, "k"); c.hline(hx + 3, hy + 1, 2, "k"); c.hline(hx - 1, hy + 4, 3, "S") } })

// ---------------------------------------------------------------- 배경 (192x108)
const B01 = (name, bg, fn) => sprite(name, { w: LW3, h: LH3, bg }, fn)
const pine = (c, x, y, s = 1) => { c.rect(x + 4 * s, y + 18 * s, 2 * s, 5 * s, "j"); for (let k = 0; k < 3; k++) c.poly([x - k * s, y + (8 + k * 5) * s, x + 5 * s, y + k * 5 * s, x + (10 + k) * s, y + (8 + k * 5) * s], k % 2 ? "G" : "t") ; c.hline(x, y + 8 * s, 10 * s, "w") }
// 눈 나라 마을 (밤): 눈 덮인 언덕·지붕, 노란 창문
B01("bg_snow01", "#34406e", (c) => { c.rect(0, 0, LW3, 30, "#2a3460"); c.circ(160, 16, 7, "i"); c.circ(163, 14, 6, "#34406e")
  c.ellipse(40, 80, 80, 22, "I"); c.ellipse(160, 82, 70, 18, "i")
  c.rect(20, 52, 34, 24, "j"); c.poly([16, 54, 37, 38, 58, 54], "w"); c.rect(28, 60, 8, 7, "f"); c.rect(42, 60, 6, 16, "X")
  c.rect(130, 58, 26, 18, "j"); c.poly([126, 60, 143, 46, 160, 60], "w"); c.rect(136, 63, 6, 6, "f")
  pine(c, 70, 50); pine(c, 92, 56, 1); pine(c, 176, 52); pine(c, 4, 58)
  c.rect(0, 76, LW3, 20, "i"); ground3(c, "I", "w") })
// 눈 오는 기차역 (낮): 지붕 기둥·전깃줄·선로 (기차는 소품)
B01("bg_station01", "#a8c4e4", (c) => { c.rect(0, 0, LW3, 26, "#c4d8ee"); c.ellipse(50, 62, 70, 14, "i"); c.ellipse(150, 64, 70, 12, "w")
  c.rect(0, 56, LW3, 3, "D"); for (let x = 6; x < LW3; x += 48) { c.rect(x, 10, 3, 46, "D"); c.rect(x - 6, 8, 15, 3, "K") } c.rect(0, 6, LW3, 3, "r")
  c.rect(120, 16, 30, 10, "w"); c.rect(121, 17, 28, 8, "b"); c.text(122, 18, "STATION", "w")
  c.rect(0, 84, LW3, 4, "e"); for (let x = 0; x < LW3; x += 8) c.rect(x, 88, 4, 2, "j"); c.rect(0, 90, LW3, 2, "e")
  ground3(c, "#9aa0b4", "W") })
// 자유의 여신상 꼭대기 (밤): 왕관 난간·초록 구리 바닥, 멀리 바다와 배
B01("bg_liberty01", "#161c44", (c) => { c.rect(0, 0, LW3, 40, "#10143a"); c.rect(0, 64, LW3, 22, "#1d3c7a"); for (let k = 0; k < 6; k++) c.hline(6 + k * 32, 70 + (k % 2) * 6, 12, "n")
  c.rect(30, 62, 14, 3, "W"); c.rect(140, 64, 12, 3, "W")
  for (const [x, h] of [[8, 46], [36, 58], [156, 58], [184, 46]]) c.poly([x - 6, 86, x, 86 - h, x + 6, 86], "#3f8f78")
  c.rect(0, 80, LW3, 6, "#56b096"); for (let x = 4; x < LW3; x += 12) c.rect(x, 74, 3, 8, "#56b096"); c.hline(0, 74, LW3, "#7fd0b8")
  ground3(c, "#3f8f78", "#7fd0b8") })
// 같은 꼭대기, 날이 밝음 (기계가 멈춘 뒤)
B01("bg_dawn01", "#ffb07a", (c) => { c.rect(0, 0, LW3, 14, "#ff9ab0"); c.rect(0, 14, LW3, 16, "#ffc08a"); c.circ(96, 62, 12, "f"); c.rect(0, 62, LW3, 24, "#5c86d8")
  for (let k = 0; k < 6; k++) c.hline(6 + k * 32, 68 + (k % 2) * 6, 12, "c")
  for (const [x, h] of [[8, 46], [36, 58], [156, 58], [184, 46]]) c.poly([x - 6, 86, x, 86 - h, x + 6, 86], "#3f8f78")
  c.rect(0, 80, LW3, 6, "#56b096"); for (let x = 4; x < LW3; x += 12) c.rect(x, 74, 3, 8, "#56b096"); c.hline(0, 74, LW3, "#7fd0b8")
  ground3(c, "#3f8f78", "#7fd0b8") })
})()
