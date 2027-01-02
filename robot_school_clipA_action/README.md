# 교감은 잠들지 않는다 · Part 1 Reboot · Clip A v2 (action + 3-split)

`scene.html` (Three.js r160, 1080x1920, 30 fps, 738 frames) + `timeline.json` (byte copy of the brief's file) + `sfx_cues.json`.
Render: put `lib/three.module.min.js` and `fonts/` next to `scene.html`, open `scene.html?h=1920`, wait for `__ready`, call `__setTime(t)` / `frameAt(t)`.

## Shots (all times are read from `timeline.json`)
| shot | s | picture |
|---|---|---|
| S01 | 0.00 | 43호실 through the broken door, LEDs stutter to red 0.30; claws and shields pop out 1.45 / 1.60 / 1.74 / 1.92 / 2.04; combat stance 2.10 |
| S02 | 2.80 | side view: arm sweeps 3.20, duck 3.42, right straight breaks the second arm 3.85, shield slams 4.45, roundhouse kick 4.95 |
| S03 | 5.40 | low front tracking: sprint 5.65, beam 6.30, slide 6.48, shoulder bash 6.95, hand on the console 7.50 |
| S04 | 7.90 | back view: claw drops 8.20, clamps 8.62, stretches 8.95, `armL` rips off 9.25, `LEFT ARM DETACHED` 9.32, stumble 9.62 |
| S05 | 10.40 | port close-up: LED 10.55, chip rises 11.20, plug 12.05, white-out 12.10, over-exposed hold to the cut |
| S06 | 12.60 | office, 지안 close-up under the red screen; screen glitches 13.35 and 13.95 |
| S07 | 14.80 | over 지안's shoulder: red 오라클 convulses 15.00, red-violet-blue wave 15.70-16.20, line 16.55-18.75 |
| S08 | 19.25 | 지안 close-up, blue; `shocked` 19.35, thought puffs 19.70, eyes flick 20.30 |
| S09 | 21.60 | three panels 마루 / 지안 / 오라클, tags 21.78, red flicks 22.30 / 22.98 / 23.58 / 24.14, drift to the last frame |

## Reused from `robot_school_reboot_clipA/scene.html`
- Verbatim: base helpers, `holoMat`, `makeCharacter` and the three characters, `drawEX setEx blinkAt`, `tornSleeve`, `reachArm reachWorld`, `springTrack` and the camera set (`expo camShot camSeq bellAmt kickAt shoutAt addShake shoot`), `createNightCorridor createVaultLeaf createChip createProjector createJets createDust createSparks createMotes sliceBands`, `buildCaptions` and the caption CSS.
- Changed: `createRoom43Lab` (wider aisle, each rack bank hideable, console with the port), `createNightOffice` (wall screen and plinth in the middle, window left, bookcase right), `holoShader` (colour-wave uniforms), `setCam` (frames a panel as well as the full picture), `mood` (new grades `labAction officeRed officeBlue split`).

## Added
`poseTrack applyPose reachLeg runPose` (spring per pose channel, leg IK), `createArm createShield createTentacle createTornArm`, `createLines createRings` (streaks, beam, arcs, shock rings), `screenMat` (wall screen), `createPuff`, `renderSplit panelRects slowCam`, `.w.b{color:#57D7FF}`.

## Deviations and why
- S02 uses two arms: the first is dodged, a second one lunges into the punch. One arm could not swing past and be hit head-on 0.43 s later.
- S03 starts as a low front shot, then swings beside the console after the bash, so the face and the hand on the edge are visible. The beam is at chest height; he passes under it.
- S05 draws only the right arm and the chip; the rest of the rig is hidden because it would block the port.
- S09: 오라클's figure is hidden in the 지안 panel only. In the wide crop she appeared as a headless body behind her.
- S09 cameras use a slow near-linear push (`slowCam`) instead of `camShot`; the 0.35 %/frame drift cropped the heads after 3 s. Gutters start at 76 px and settle to exactly 12 px.
- The lab monitors switch between blue and red in S09 together with the Oracle flicks.
- Kicks are scaled per beat: 1.0 on `tear`, 0.55-0.85 on the other hits, 0.30 on `shield`. Small extra kicks sit on the fourth pop in S01, `reach`, `grab` and the flip. `shout` lands 2 frames after `flip`.
- 오라클 stands on a plinth in front of the wall screen, so the same wave crosses both her and the screen.
- Sentence `end` in `timeline.json` is 19.02 / 20.98. Mouth and words follow the word times (18.75 / 20.76) as briefed.
- Non-box geometry is limited to the previous scene's flat helpers (plane, circle, ring, shape, projector cylinders). Unused clip 6 builders (school hallway, old wall screen) are still in the file.

## Checked (headless Chromium, SwiftShader)
`node --check`; forbidden-pattern greps; every beat read exists in `timeline.json`; all 738 frames render without errors; 30 test times give identical pixels in forward and reverse order at 1080x1920; gutters measured at rows 632-643 and 1276-1287; talking mouth only on frames from 16.567 to 18.733, never on 지안; 지안's head top at 33-34 % in S06 / S08; `?h=` 640, 1280, 1920.
Speed at 1080x1920 in the sandbox was about 0.3 s/frame on average.

## Not verified
No real GPU was available, so colours and speed on the render machine are untested. Nothing was checked against the narration audio, and `sfx_cues.json` was not auditioned.
