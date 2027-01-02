# 《교감은 잠들지 않는다》 1부 리부트 · Clip C (둥근 플라스틱 블록 스타일)

25.0초, 750프레임 @30fps, 720×1280 세로. Clip A·B와 같은 방식(three.js 코드 렌더)입니다. 오디오는 없고, 효과음 메모와 대사 큐만 있습니다. 기준 문서는 지시서 v2입니다.

| 파일 | 내용 |
|---|---|
| `scene.html` | 장면 전체 (키트 + 8샷, 한 파일) |
| `timeline.json` | 샷, 대사, 단어별 시작 시각(`words`), 비트(`beats`), 강조색(`hl_colors`) |
| `sfx_cues.json` | 비트별 효과음 메모 (소리 파일은 없음) |
| `voice_cues.json` | 대사·나레이션 큐: 화자, 문장, 프레임, 음절 수. 음성은 미배정(`voice: null`) |

## 실행 방법

`scene.html` 옆에 아래 파일이 필요합니다. 이 폴더에는 넣지 않았습니다.

| 필요한 파일 | 가져오는 곳 |
|---|---|
| `vendor/three/three.module.js`, `vendor/three/addons/…` (three.js r169) | `bash .claude/kit/setup.sh` 실행 후 `.claude/kit/node_modules/three` |
| `fonts/montserrat-latin-800-normal.woff2` | `.claude/kit/fonts` |
| `fonts/BlackHanSans-Regular.ttf`, `fonts/NanumGothic-ExtraBold.ttf` | `claude/marvel-01-short` 브랜치의 `animation/fonts` (읽기만) |
| `fonts/Galmuri11-Bold.ttf` | 무료 npm 패키지 `galmuri` 2.40.3 |

저장소 맨 위 폴더에서 실행하면 `/tmp/clipC`에 한 벌이 준비됩니다.

```bash
OUT=/tmp/clipC; K=.claude/kit; T=$K/node_modules/three
mkdir -p $OUT/fonts $OUT/vendor/three/addons/{environments,geometries,utils}
cp robot_school_clipC_roblox/{scene.html,timeline.json} $OUT/
cp $T/build/three.module.js $OUT/vendor/three/
for f in environments/RoomEnvironment geometries/RoundedBoxGeometry utils/BufferGeometryUtils; do cp $T/examples/jsm/$f.js $OUT/vendor/three/addons/$f.js; done
cp $K/fonts/montserrat-latin-800-normal.woff2 $OUT/fonts/
git fetch -q origin claude/marvel-01-short
for f in BlackHanSans-Regular NanumGothic-ExtraBold; do git show FETCH_HEAD:animation/fonts/$f.ttf > $OUT/fonts/$f.ttf; done
(cd $OUT && npm pack galmuri@2.40.3 --silent && tar xzf galmuri-2.40.3.tgz package/dist/Galmuri11-Bold.ttf && mv package/dist/Galmuri11-Bold.ttf fonts/ && rm -r package galmuri-2.40.3.tgz)
```

그다음 웹 서버로 엽니다. 파일을 더블클릭하는 방식(`file://`)은 동작하지 않습니다.

```bash
python3 -m http.server 8000 --directory /tmp/clipC
```

WebGL이 되는 브라우저 창을 720×1280으로 두고 `http://127.0.0.1:8000/scene.html`을 엽니다. `window.__ready`가 `true`가 되면 `window.__setFrame(0)`부터 `__setFrame(749)`까지 부르며 한 장씩 저장합니다.

## 샷 목록

| 샷 | 프레임 | 화면 | 대사 |
|---|---|---|---|
| S01 앞 | 0–75 | Clip B 마지막과 같은 복도·같은 전광판. 감시 화면이 깜빡이고, 종이 울리며 교장이 나타나 지안을 부른다 | 교장 "지안!" |
| S01 뒤 | 76–165 | 소강당. 교장이 버튼을 누르면 나무 벽이 열린다(94프레임) | 내레이션 "교장이 데려간 곳은 교실이 아니었어." (94프레임부터) |
| S02 | 166–240 | 비밀 본부. 마루는 꺼진 듯 기대 있고, 교장이 지안을 연구팀에게 소개 | 교장 "지안, 이쪽은 연구팀이다." |
| S03 | 241–327 | 지안이 헬멧을 쓰고 어제 복도 기록을 체험. 대상 321이 지안 | 연구소장 "마루가 직접 너를 찾았어." |
| S04 | 328–413 | 마루가 직접 도움을 요청. 얼굴 인식은 지안만 켬 | 마루 "복도를 부딪히지 않고 지나가는 법, 알려줘." |
| S05 | 414–491 | 복도 B. 지안의 규칙, 종이 울리고 출발, 연구소장·중령은 5m 뒤 | 지안 "그냥 날 따라와. 내가 하는 걸 봐." |
| S06 | 492–593 | 혼잡한 복도. 마루가 넘어질 뻔하고, 친구가 균형 시험이라며 민다 | 친구 "균형 시험 한번 해볼까?" |
| S07 | 594–667 | 교실. 마루가 빈자리에 앉아 행성 순서를 정정, 교실 소란 | 마루 "그 순서는 틀렸어요." |
| S08 | 668–749 | 교실 카메라 렌즈 → 벽 화면의 오라클, 둘 다 벌점, 공동체 점수 하락 | 오라클 "둘 다 벌점이야." |

## 등장인물

- Clip B에서 확정한 모습을 그대로 씁니다: 마루, 지안(갈색 긴 머리), 오라클, 교장, 연구소장, 중령, 친구 둘, 청소부 로봇(S05 복도 뒤쪽에 잠깐).
- 새로 만든 것: 기술자 2명(레퍼런스가 없어 임의로 디자인), 기록 재생 헬멧, 마루의 꺼진 얼굴(뺨 LED 회색).
- 넣지 않은 인물: 대령, 해커 둘, 지안 부모님, 연방 교육 사람.

## 지시서와 다른 점, 지시서에 없어 정한 것

- **Clip B와 이어지는 부분**: S01 첫 프레임은 Clip B 749프레임의 카메라·조명·전광판 값을 그대로 씁니다. Clip B의 실제 마지막 화면은 이 복도를 관제실 모니터로 보는 구도이고 대령이 함께 보입니다. 대령은 이번 클립에 넣지 않으므로 관제실과 모니터 테두리는 빼고, 모니터 주사선만 0.5초 동안 겹쳤다가 지웁니다.
- **더한 대사**: 교장 "지안!" 한마디. 부르는 장면이 소리 없이도 읽히도록 넣었습니다.
- **복도의 종**: Clip B 마지막 화면에서는 모니터 테두리에 가려지는 자리에 새로 달았습니다.
- **다른 샷의 길이**: S01이 76프레임 늘어난 만큼 S02–S08을 줄여 합계 750프레임을 유지합니다. 줄인 방법은 `timeline.json`의 `shots[].clock`에 있습니다(샷 안의 프레임 → 처음 만들 때의 시각).
- **마루의 상태**: 재부팅 장면은 없습니다. S04에서 눈을 뜨고 바로 말합니다.
- **기록의 시점**: S03 화면은 `어제 기록`과 재생 막대로 실시간이 아님을 표시합니다. S04의 얼굴 카드는 본부 벽 화면이며 HUD가 아닙니다.
- **학생의 오답**: S07에서 답한 학생은 화성과 지구의 순서를 바꿔 말한 것으로 정했습니다(대사 없이 홀로그램으로 표시).
- **공동체 점수**: 숫자가 지시서에 없어 100 → 98(한 사람당 1점)로 정했습니다.
- **더한 화면 글자**: `소강당`, `연구 본부`, `어제 기록`, `M-09 시야`, 경로·얼굴 인식 기록, `충돌!`, `얼굴 인식 · 지안만 켬`, `인식 끔`/`인식 켬`, `5m`, `행성 순서`·`학생 답`·`정정`과 행성 이름, `교감 오라클`, `벌점 +1`, `공동체 점수`, `M-09` 명찰.
- **대사 시각**: 음성이 없어 글자 수로 나눈 임시 시각입니다. 내레이션과 대사 모두 초당 5.0–6.9음절이고 모두 샷 안에 들어갑니다. 음성을 만든 뒤 `words`를 실제 길이에 맞춰야 합니다.
- **시간**: 프레임 `i/30`이 컷의 올바른 쪽에 오도록 내부에서 0.0001초를 더합니다.

## 키트에 추가한 것 (기존 기능은 그대로)

코드에 `+A`(Clip A), `+B`(Clip B), `+C`(이번)로 표시했습니다. `+C`는 마루의 LED가 꺼진 얼굴입니다.

## 검수 결과

- **전체 렌더**: 750프레임이 오류 없이 그려졌고, 컷 8곳이 모두 타임라인의 프레임(76, 166, 241, 328, 414, 492, 594, 668)에서 바뀝니다. 빈 화면과 앞 장과 똑같은 프레임은 없습니다.
- **결정성**: 750프레임 전체를 다른 순서(역순, 4장 간격)로 새 페이지에서 한 번 더 그려 대조했고, 바이트가 다른 프레임은 0장입니다.
- **Clip B와의 이음매**: Clip B 마지막 프레임과 이 클립 첫 프레임의 전광판이 같은 픽셀 위치에 있습니다(어긋남 0픽셀).
- **나레이션**: 숨은 문의 움직임과 나레이션 첫 단어가 모두 94프레임에서 시작합니다.
- **자막**: 단어 36개가 모두 `words`의 시작 프레임에 처음 나타나고, 화자 이름표와 화면 여백도 맞습니다. 대사 9개가 모두 자기 샷 안에서 끝납니다.
- **정적 검사**: 금지 이름, 실시간 난수·시계 호출 모두 0건. 외부 요청 없음. `setTimeout` 2곳은 시작할 때 글꼴을 기다리는 제한 시간이며 그림에는 쓰이지 않습니다.
- **확인하지 못한 것**: 음성과 효과음 파일이 없어 소리와의 싱크는 확인하지 않았습니다.
- **속도**(소프트웨어 WebGL): 브라우저 4개를 함께 돌릴 때 프레임당 0.7–1.0초.
