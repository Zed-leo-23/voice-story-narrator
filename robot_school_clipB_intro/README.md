# 교감은 잠들지 않는다 · Part 1 Reboot · Clip B (rewind + bright intro)

`scene.html` (Three.js r160, 1080x1920, 30 fps, 750 frames) + `timeline.json` (byte copy of the brief's file) + `sfx_cues.json`.
Render: put `lib/three.module.min.js` and `fonts/` next to `scene.html`, open `scene.html?h=1920`, wait for `__ready`, call `__setTime(t)` / `frameAt(t)`.

## Shots (all times are read from `timeline.json`)
| shot | s | picture |
|---|---|---|
| S01 | 0.00 | Clip A's last 3-panel frame on tape: `REW` and timecode 0.12, tracking noise 0.85, jolts 1.55 / 2.05, white from 2.50 to the cut |
| S02 | 2.80 | sunny campus, two files of pupils walk to the gate; `AI` emblem pops 3.79, punches 4.13 / 4.67, push to the entrance |
| S03 | 6.30 | sunny hallway, two files walk past, silent cyan 오라클 under the wall screen; chime 6.32, `100점` cards 8.12, rule ticks 9.30 |
| S04 | 10.00 | classroom: scoreboard, then 지안 and the class with raised hands and tablets; red flickers 11.70 / 11.95, everything freezes 12.22 |
| S05 | 13.25 | auditorium: 교장 at the podium mumbles 13.55-16.78, 마루 bows at `마루를` 15.87; chip `교장` |
| S06 | 17.05 | pupils whisper 17.25-18.72, `!` and `?` icons; 지안 only looks, curious at 18.03; chip `학생들` |
| S07 | 19.30 | 마루 close-up: speaks 19.60-20.32 and 20.88-21.96, smile 21.62, bow 21.70-22.25 |
| S08 | 22.70 | 지안 by the window, slow pan from 22.85 to the red `관찰 중` monitor, LED blink 23.4, hold to 25.00 |

## Reused from `robot_school_clipA_action/scene.html`
- Verbatim: base helpers, `holoShader holoMat`, `buildHair drawFace`, `createJian createOracle`, `createSchoolHallway` with its textures, windows, `sunPools` and `sunShafts`, `createProjector createMotes createSparks createDust createLines createRings`, `reachArm reachLeg walkPose`, `springTrack poseTrack applyPose`, the camera set (`expo camShot camSeq bellAmt kickAt shoutAt addShake shoot setCam`), `sliceBands captionGap updateCaptions`, caption CSS.
- For the frozen S01 frame only: `createRoom43Lab createNightOffice`, arms, torn sleeve, `PANELS panelRects renderSplit slowCam` and the pose tracks those panels need. They read a hard-coded `CA` object with Clip A's beats, evaluated at 24.600.
- Changed: `createMaru(torn)` (clean uniform by default, softer LED halo in daylight), `drawEX` (extra expressions `calm`, `curious`, `happy`, `excited`), `makeCharacter` (face textures shared between equal faces), `mood()` also blends fog and exposure, `buildHud drawLayers` (tape layer), `buildCaptions` also keeps the lines per page for the chip.

## Reused from `scene_clip02_ref.html`
`createPrincipal`, `createStudent` and the `STUDENTS` palette, adapted to this scene's `makeCharacter` and `x:` faces.

## Added
- `createCampus createClassroom createAuditorium dressDayHall` (the last one dresses the hallway for S03 and S08), `createBoard` with three pages, `createEmblem pixelWord createHoloTag createTablet createBand`.
- `buildVhs drawVhs tapeCode` (2D tape layer), `updateChip` (speaker chip), `flap said wordAt` (mouths), moods `day hallDay classDay auditorium audReverse maruDay screenRedIdle`.

## Deviations and why
- S01 renders the three panels once at boot and keeps them as a canvas; each S01 frame is then a 2D composite. The picture is frozen, so this gives the same result and takes about 25 ms per frame.
- The speaker chip sits 20 px above the first caption line, not at a fixed y of 1382, so it keeps its distance with one or two lines.
- S04: the scoreboard hangs on the wall behind the pupils. This puts their faces and the score in one frame; 지안 glances back over her shoulder at the flicker.
- S04: the first flicker is only in the screen corner. The second one also reaches the ceiling lamp.
- S07 stays on the auditorium stage. Two class representatives stand behind 마루 instead of a seated audience, because the camera looks toward the back of the stage.
- S08 uses the hallway from S03 with a monitor on the door side. 오라클 is the same rig, flattened and tinted dark red, with half-closed eyes and no smile.
- In-world texts chosen here: gate sign `AI 중학교`, stage screen `새 친구를 환영합니다`, rules `정시 등교 / 바른 자세 / 조용한 복도`.
- `sfx_cues.json` also has `skip_2`, `bow_1`, `bow_2` and `led_blink`. They are picture events without a beat of their own.
- Non-box geometry is limited to Clip A's flat helpers (plane, circle, ring, shape, projector cylinders). A few unused Clip A helpers are still in the file.

## Checked (headless Chromium, SwiftShader)
- `node --check`, forbidden-pattern greps, and every beat read exists in `timeline.json`.
- All 750 frames render without errors (run at 360x640). Captions and chips match the timeline on every frame, and mouths open only inside the windows above.
- 42 test frames give identical pixels in forward and reverse order at 1080x1920.
- S01 frame 0 is pixel-identical to Clip A's frame at 24.600.
- Speed at 1080x1920 in the sandbox was about 0.2-0.4 s per frame, with at most 232 draw calls.

## Not verified
No real GPU was available, so colours and speed on the render machine are untested. Nothing was checked against the voice audio, and `sfx_cues.json` was not auditioned.
