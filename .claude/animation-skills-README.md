# Claude Code 애니메이션 스킬 (벤더링)

[artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) (MIT, © 2026 Artem Novitckii)의
16개 애니메이션 스킬을 Claude Code(`claude.ai/code` 포함) 프로젝트 스킬로 바로 인식되도록 이 저장소에 복사해 둔 것입니다.
원본 커밋 `e225238a715e5533c0c8f1579eb159a2b849760a` (2026-12-14, v1.2.0) 기준이며 파일은 수정하지 않았습니다. 라이선스 전문은
`animation-skills-LICENSE.txt`, 원문 안내는 `animation-skills-UPSTREAM-README.md`에 있습니다.

## 배치

```
.claude/
  skills/<16개 스킬>/SKILL.md   ← Claude Code가 자동으로 읽는 프로젝트 스킬
  kit/                          ← 공용 렌더 키트 (anim.py, words.py, setup.sh, fonts …)
```

각 `SKILL.md`와 `build.py`는 자기를 기준으로 `../../kit`(또는 `engine/../../../kit`)을 찾으므로,
업스트림의 `skills/<이름>` + `kit/` 형제 구조를 그대로 `.claude/` 아래로 옮겼습니다. 경로 수정은 없습니다.

## 스킬 16종

| 명령 | 만드는 것 | 예시 요청 |
|---|---|---|
| `/ps2` | PS2 시절 오픈월드 게임 장면 (레이더, 수배 별, MISSION PASSED) | `grandma outruns the cops` |
| `/sims` | 2004년 생활 시뮬 (단면 집, 수정 아이콘, 욕구 바) | `my Sim tries to make toast` |
| `/roblox` | 블록 게임 월드 스토리 + 한 단어 캡션 | `the floor is lava, at school` |
| `/anthropic` | 조용한 론치 필름 (한 줄 수평선 매치컷) | `every horizon humans have crossed` |
| `/vox` | 종이 콜라주 설명 영상 (팝업 지도, 빨간 실, 형광펜) | `why planes avoid Tibet` |
| `/low-poly` | PS1풍 로우폴리 3D | `the dog who waited at the station for 10 years` |
| `/minecraft` | 복셀 블록이 블록별로 쌓이는 장면 | `build a tiny cottage block by block` |
| `/zach-d-films` (별칭 `/zach-3d-films`) | 3D 카툰 "what if" 설명 쇼츠 (음성 타이밍) | `could ancient armour stop an arrow?` |
| `/kurzgesagt` | 플랫 벡터 우주 (행성, 라벨 태그) | `do all the planets fit between Earth and the Moon?` |
| `/dan-koe` | 흑백 라인 아트 | `one choice, then the next` |
| `/stick-figure` | 막대인간 설명 릴스 (음성 타이밍) | `why did pirates wear eye patches?` |
| `/map-route` | 경로가 그려지는 3D 도시 지도 | `home to the gym, 2.8 km` |
| `/breakdown` | 부품이 분해되는 3D 폭발도 + 라벨 | `my phone, every part labelled` |
| `/graph` | 한 줄 그래프 + 카운트업 숫자 | `0 to 100K followers in 9 months` |
| `/minimalistic-graphics` | 머리카락 굵기 계단 + 흰 점 | `every step feels small until you look back` |

`/roblox`·`/ps2`·`/sims`·`/vox`·`/anthropic` 5종은 캐릭터·방·소품·표정 키트가 통째로 들어 있습니다.
기본 내장 장면과 캡션은 영어 짧은 릴스 기준이라, 한국어 대사나 영화 《교감은 잠들지 않는다》의 등장인물(마루·지안)에는
키트를 참고해 새 씬을 쓰는 편이 맞습니다.

## 처음 한 번만: 렌더 키트 설치

`claude.ai/code` 터미널(또는 로컬 클론)에서:

```bash
bash .claude/kit/setup.sh
```

- 필요한 것: `ffmpeg`, Node.js 18+, Python 3.9+. 스크립트가 하는 일: `.claude/kit/`에 `three`, `playwright`, Playwright Chromium,
  `gsap.min.js`(cdnjs), HyperFrames(`npx hyperframes@0.8.34`) 설치. 실패 시 `kit/setup.sh` 안의 안내대로 재실행.
- **`--voice`는 쓰지 않습니다.** 약 1GB(Kokoro 음성 + Parakeet 단어 타이밍 모델)를 내려받는 옵션이라 이 저장소에는 설치하지 않았습니다.
  `/stick-figure`·`/zach-3d-films`의 무료 음성·단어 타이밍이 정말 필요할 때만 `bash .claude/kit/setup.sh --voice`로 추가하세요.
- `setup.sh`가 만드는 `node_modules/`, `vendor/`, `.venv/`, `models/`, `.browser_path`는 커밋하지 않습니다.
- **클라우드(`claude.ai/code`) 자동 우회**: Playwright Chromium 다운로드가 막히면(403) 실패하지 않고 이미 설치된 `chrome-headless-shell`/`chromium`/`google-chrome`을 찾아 `.claude/kit/.browser_path`에 기록하며(렌더 전 `export HYPERFRAMES_BROWSER_PATH="$(cat .claude/kit/.browser_path)"`, `/stick-figure`는 `CHROME`에도 같은 경로), `cdnjs`가 막히면 GSAP을 npm `gsap@3.12.5`로 받고, HyperFrames 텔레메트리는 `HYPERFRAMES_NO_TELEMETRY=1`로 끕니다.

## 쓰는 법

`claude.ai/code`에서 이 저장소를 열고(이 스킬들이 들어 있는 브랜치) 슬래시 명령을 칩니다.

```
/roblox 교실 바닥이 용암이 됐다
/ps2 할머니가 경찰차를 따돌린다
/vox 비행기가 티베트를 피하는 이유
```

각 명령 뒤에는 만들고 싶은 장면을 한 줄로 적으면 됩니다. 결과물은 1080×1920·30fps mp4와 콘택트시트(`.sheet.jpg`)입니다.

## 대안: 플러그인 마켓플레이스로 설치 (로컬 Claude Code)

이 저장소를 거치지 않고 원본을 직접 쓰고 싶다면 로컬 Claude Code에서:

```
/plugin marketplace add artemnovitckii/claude-animation-skills
/plugin install animation-skills@claude-animation-skills
```

플러그인으로 설치하면 이름 앞에 접두사가 붙습니다(`/animation-skills:graph`). 업스트림도 테스트된 경로는 git clone + `install.sh`라고 안내합니다.

## 업스트림에서 의도적으로 뺀 것

- `docs/all-styles.gif` (8.7MB, README 미리보기용) — 저장소 용량을 줄이려고 제외.
- `skills/stick-figure/engine/template/audio/vo_kokoro.wav` (1.7MB, 예제 릴스 음성) — 이 저장소 `.gitignore`의 `*.wav` 규칙에 걸리고 데모 자산이라 제외.
- `.claude-plugin/` (마켓플레이스 매니페스트) — 프로젝트 스킬 직접 배치에는 필요 없음.

## 보안 점검 결과 (2027-01-02)

- `install.sh`는 `~/.claude/skills/`에 심볼릭 링크를 만들고 `kit/setup.sh`를 부르는 단순 스크립트입니다. 이 저장소에는 `install.sh`를 넣지 않고 스킬을 직접 복사했습니다.
- 외부 통신은 `kit/setup.sh`/`setup.ps1`의 npm·Playwright Chromium 다운로드, cdnjs GSAP, (옵션 `--voice`) GitHub 모델 다운로드뿐입니다.
- `skills/stick-figure/engine/tools/tts_elevenlabs.py`는 `ELEVENLABS_API_KEY` 환경변수가 있을 때만 api.elevenlabs.io로 호출합니다. 기본 경로에서는 쓰이지 않습니다.
- `kit/setup.sh`의 `rm -rf`는 스스로 만든 임시 폴더·다운로드 폴더 정리용뿐입니다. 파이프라인(`narrate.py`, Actions)이나 영화 파일은 건드리지 않습니다.
