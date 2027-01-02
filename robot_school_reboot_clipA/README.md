# 교감은 잠들지 않는다 · Part 1 Reboot · Clip A (crisis cold-open)

`scene.html` (Three.js r160, 1080x1920, 30 fps, 650 frames) + `timeline.json` (byte copy of the brief's file) + `sfx_cues.json`.
Render: put `lib/three.module.min.js` and `fonts/` next to `scene.html`, open `scene.html?h=1920`, wait for `__ready`, call `__setTime(t)` / `frameAt(t)`.

## Shots (all times are read from `timeline.json`)
| shot | s | picture |
|---|---|---|
| S01 | 0.00 | night corridor push-in; 43호실 plate pop + lamp flare 1.90; red light in the door seam 2.80 |
| S02 | 3.00 | 마루 grips, heaves, leaf rips off 3.90 (punch, kick, sparks), crashes 4.28 (kick) |
| S03 | 4.95 | low reverse from inside the lab (fov 70-72), back-lit step-in, 3 foot contacts |
| S04 | 6.25 | chip into the port 6.35 / 6.75; LEDs and LCD stutter cyan to red from 7.05 |
| S05 | 8.01 | racks and monitors turn red one by one, 경고 / HACKING, glitch 8.59, push to 마루's face |
| S06 | 10.10 | dim rainy office, 지안 small by the desk, lightning 10.435 |
| S07 | 12.44 | projector ring, 오라클 materialises 12.555 |
| S08 | 13.68 | 지안 close-up, nervous + sweat from 13.795 |
| S09 | 15.37 | 오라클 close-up, finger up, glasses glint, shout 15.47 |
| S10 | 16.31 | sweep, point; punch + glitch 17.33, glitch 17.89, scanlines redden |
| S11 | 18.87 | two-shot, shout 18.97, cyan to red, lightning 19.69, punch + flash 20.15, hard freeze 20.57 to the end |

## Reused
- Clip 6: `mulberry32 canvasTex lam flat flatA glow put roundRect holoShader/holoMat makeCharacter buildHair createJian createMaru createOracle createOakDoor createCamera createMotes createSparks buildHud buildCaptions updateCaptions`, caption CSS, pose helpers. `createSchoolHallway` and `createWallScreen` are kept in the file but not instantiated.
- Clip 2, renamed and re-graded: old hall to `createNightCorridor`, secret lab to `createRoom43Lab`, principal's office to `createNightOffice`.
- Brief, verbatim: `SPRING smooth5 keyedTarget springTrack expo camShot BELL bellAmt kickAt EX`.

## Added
`camSeq shoot setCam shoutAt addShake` (camera), `drawEX setEx blinkAt` (faces), `reachArm reachWorld` (two-bone IK), `tornSleeve`, `createVaultLeaf`, `createChip`, `createProjector`, `createJets` (sparks/debris), `createDust`, `sliceBands`, `mood` (light grades).

## Deviations and why
- `?h=` sizing and the `setViewOffset` lens shift are not in the attached clip 6 file, so they are implemented here.
- Close-ups (S05 end, S08, S09) lock the head top by lens shift: measured 34-36 % of screen height once the push settles. S10 is a medium shot and sits at 26-30 %.
- `THREE.ShaderChunk` shadow sampling is patched to skip taps on faces turned away from the key light; plain PCFSoft was about 2x slower here.
- `kickAt` is scaled per beat (full on `breach`, 0.35-0.6 elsewhere) and its drop and roll settle together with the dolly, so the horizon does not stay tilted. Two small extras: a 0.30 kick at `holo` and light 1-2 frame jitters on a few beats (e.g. `room43`, `hack`).
- The `shout` zoom is held until the cut instead of returning.
- Caption spans are rebuilt on every call (clip 6 reuses them). Reused spans gave 1-2 level pixel differences depending on which frame was drawn before.
- A sentence's caption leaves at the next hard cut, so it never hangs over the following shot.
- Extra face `worriedSweat` (= worried + sweat) for `cant`. 지안 keeps her clip 6 backpack and watch.
- S11 moves 오라클 and the projector 0.5 m toward the lens so that she reads large beside 지안.
- Oracle's light passes through violet between cyan and red, because a direct blend turned grey.
- Blob shadows are at 0.15 opacity. Non-box geometry is limited to the base's flat helpers (plane, circle, ring, shape, and cylinders for the projector plate and beam).
- SFX: `step` times are the real foot contacts (5.25, 5.603, 5.96). Ranges use an optional `end`, and `anchor` is a comment. `rain` and `holo_hum` run to the end as briefed; cut them at `freeze` (20.57) for a dead stop. The 19.69 lightning has no thunder cue, since the brief lists only 10.435.

## Checked (headless Chromium, SwiftShader)
`node --check`; forbidden-pattern greps; all 650 frames render without errors; 18 test times give identical pixels in forward and reverse order; frames from 20.57 to 21.6667 are identical; `?h=` 640, 960, 1280, 1920.
Speed at 1080x1920 in the sandbox was about 0.3-0.4 s/frame (clip 6 base: 0.15-0.19 on the same machine).

## Not verified
No real GPU was available, so colours and speed on the render machine are untested. Nothing was checked against the narration audio; sync relies on `timeline.json`. `sfx_cues.json` was not auditioned.
