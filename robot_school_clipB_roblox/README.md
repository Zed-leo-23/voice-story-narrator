# 《교감은 잠들지 않는다》 1부 리부트 · Clip B (둥근 플라스틱 블록 스타일)

25.0초, 750프레임 @30fps, 720×1280 세로. Clip A와 같은 방식(three.js 코드 렌더)입니다. 오디오는 없고 효과음 메모만 있습니다.

| 파일 | 내용 |
|---|---|
| `scene.html` | 장면 전체 (키트 + 8샷, 한 파일) |
| `timeline.json` | 받은 타임라인 그대로 + 단어별 시작 시각(`words`), 문장(`sentences`), 비트(`beats`), 강조색(`hl_colors`) |
| `sfx_cues.json` | 비트별 효과음 메모 (소리 파일은 없음) |

## 실행 방법

`scene.html` 옆에 아래 파일이 필요합니다. 이 폴더에는 커밋하지 않았습니다.

| 필요한 파일 | 가져오는 곳 |
|---|---|
| `vendor/three/three.module.js`, `vendor/three/addons/…` (three.js r169) | `bash .claude/kit/setup.sh` 실행 후 `.claude/kit/node_modules/three` |
| `fonts/montserrat-latin-800-normal.woff2` | `.claude/kit/fonts` |
| `fonts/BlackHanSans-Regular.ttf`, `fonts/NanumGothic-ExtraBold.ttf` | `claude/marvel-01-short` 브랜치의 `animation/fonts` (읽기만) |
| `fonts/Galmuri11-Bold.ttf` | 무료 npm 패키지 `galmuri` 2.40.3 |

저장소 맨 위 폴더에서 실행하면 `/tmp/clipB`에 한 벌이 준비됩니다.

```bash
OUT=/tmp/clipB; K=.claude/kit; T=$K/node_modules/three
mkdir -p $OUT/fonts $OUT/vendor/three/addons/{environments,geometries,utils}
cp robot_school_clipB_roblox/{scene.html,timeline.json} $OUT/
cp $T/build/three.module.js $OUT/vendor/three/
for f in environments/RoomEnvironment geometries/RoundedBoxGeometry utils/BufferGeometryUtils; do cp $T/examples/jsm/$f.js $OUT/vendor/three/addons/$f.js; done
cp $K/fonts/montserrat-latin-800-normal.woff2 $OUT/fonts/
git fetch -q origin claude/marvel-01-short
for f in BlackHanSans-Regular NanumGothic-ExtraBold; do git show FETCH_HEAD:animation/fonts/$f.ttf > $OUT/fonts/$f.ttf; done
(cd $OUT && npm pack galmuri@2.40.3 --silent && tar xzf galmuri-2.40.3.tgz package/dist/Galmuri11-Bold.ttf && mv package/dist/Galmuri11-Bold.ttf fonts/ && rm -r package galmuri-2.40.3.tgz)
```

그다음 웹 서버로 엽니다. 파일을 더블클릭하는 방식(`file://`)은 동작하지 않습니다.

```bash
python3 -m http.server 8000 --directory /tmp/clipB
```

WebGL이 되는 브라우저 창을 720×1280으로 두고 `http://127.0.0.1:8000/scene.html`을 엽니다. `window.__ready`가 `true`가 되면 `window.__setFrame(0)`부터 `__setFrame(749)`까지 부르며 한 장씩 저장합니다.

렌더러 연결: `__ready`, `__bootError`, `__setFrame(i)`, `__setTime(t)`, `frameAt(t)`, `__frames`, `__glLost()`, `hf-seek`. 글꼴이 없으면 기본 글꼴로 계속 진행합니다.

## 샷 목록

| 샷 | 프레임 | 화면 |
|---|---|---|
| S01 | 0–83 | 되감기 3분할. 1 마루(통제실, `침입자`, 관찰창 너머 연구소장·중령·대령) / 2 지안 / 3 오라클 → 흰 화면 |
| S02 | 84–188 | AI 중학교 정문, 두 줄 등교, `교감 오라클` `출석 100%` |
| S03 | 189–299 | 비틀거리며 지안을 따라 걷는 마루 → 마루 시점 HUD → 규칙 전광판과 오라클 홀로그램 |
| S04 | 300–397 | 전 과목 100점 교실, 붉은 경고 두 번(351·359프레임부터) |
| S05 | 398–511 | 교장이 마루를 소개 |
| S06 | 512–578 | 친구 둘과 학생들의 반응, `?` `!` |
| S07 | 579–680 | 마루 인사, 긴장 → 고개 숙임 → 미소 |
| S08 | 681–749 | 전광판이 붉게 바뀌고, 그 화면을 뒤에서 지켜보는 연구팀 |

## 등장인물

- 마루·지안·오라클은 Clip A의 얼굴과 머리를 그대로 씁니다. S01은 Clip A 의상 그대로이고, 학교 장면은 레퍼런스의 교복(버건디 넥타이, 회색 바지, 가방, 손목시계)과 오라클의 크림색 주름치마를 더했습니다.
- 레퍼런스로 새로 만든 인물: 대령, 중령, 연구소장(S01·S08), 교장(S05), 친구 둘(S06), 청소부 로봇(S08 첫 부분 복도 뒤쪽에 잠깐).
- 해커 둘, 지안 부모님, 연방 교육 사람은 넣지 않았습니다.

## 지시서와 다른 점과 이유

- **레퍼런스 영상**: mp4가 첨부되지 않아 타임라인과 스틸 모음으로 맞췄습니다. 받은 타임라인에는 단어별 시각이 없어, 이전 Clip B(`claude/marvel-01-short`, 읽기만 함)의 값을 썼습니다.
- **Clip A 규격**: 지시서에는 three.js r128, 1280×720 가로로 적혀 있지만 실제 Clip A는 r169, 1080×1920 세로입니다. 실제 Clip A에 맞췄습니다.
- **교장**: 지시서의 안경·남색 정장·빨간 넥타이 대신 레퍼런스의 회색 정장·검은 넥타이입니다.
- **지안 머리**: 레퍼런스는 검은 단발이지만 "클립 A 그대로"에 따라 갈색 긴 머리를 유지했습니다.
- **S03**: 레퍼런스에는 없던 지안·마루의 걷기와 마루 시점 HUD를 넣었습니다.
- **S06**: 레퍼런스의 학생 셋 대신 친구 둘을 앞에, 지안과 반 학생들을 뒤에 두었습니다.
- **S08**: 전광판에서 뒤로 빠지며 통제실이 드러나는 마무리를 더했습니다.
- **더한 화면 글자**: `우리 학교 벌점 0점`, `벌점 · 시험 점수 기록`, S04의 붉은 `경고` 화면, 마루 시점 기록, `M-09` 명찰, 감시 모니터의 `CAM` 표시.
- **시간**: 프레임 `i/30`이 컷의 올바른 쪽에 오도록 내부에서 0.0001초를 더합니다.

## 키트에 추가한 것 (기존 기능은 그대로)

코드에 `+A`(Clip A에서 추가), `+B`(이번 추가)로 표시했습니다. `+B`는 출력 크기 720×1280, 팔을 안쪽으로 모으는 값 둘(손 모으기·뒷짐), 눈썹 굵기, 나이 든 얼굴 주름, 반쯤 감은 눈입니다.

## 검수 결과

- **전체 렌더**: 750프레임이 오류 없이 그려졌고, 컷 7곳이 모두 타임라인의 프레임(84, 189, 300, 398, 512, 579, 681)에서 바뀝니다. 빈 화면은 의도한 흰 화면(S01 끝)뿐입니다.
- **결정성**: 750프레임 전체를 다른 순서(역순, 4장 간격)로 새 페이지에서 한 번 더 그려 대조했고, 바이트가 다른 프레임은 0장입니다.
- **자막**: 단어 33개가 모두 `words`의 시작 프레임에 처음 나타나고, 화자 이름표와 화면 여백도 맞습니다.
- **정적 검사**: 금지 이름, 실시간 난수·시계 호출 모두 0건. 외부 요청 없음. `setTimeout` 2곳은 시작할 때 글꼴을 기다리는 제한 시간이며 그림에는 쓰이지 않습니다.
- **전체 렌더에서 고친 것**: 마루가 인사할 때 교장의 손이 얼굴에 닿아 보이던 부분(S05), 화자 이름표 모서리 2픽셀의 미세한 결정성 오차(이름표를 캔버스에 직접 그리도록 변경).
- **속도**(소프트웨어 WebGL): 브라우저 4개를 함께 돌릴 때 프레임당 0.6–0.9초.
