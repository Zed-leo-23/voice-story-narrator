# Lightpanda 스킬 (로컬 Claude Code 전용, 벤더링)

[lightpanda-io/agent-skill](https://github.com/lightpanda-io/agent-skill) (Apache-2.0, © Lightpanda)의
`lightpanda`·`pandascript` 스킬 2종을 **집 PC의 로컬 Claude Code**에서 바로 쓰도록 이 저장소에 복사해 둔 것입니다.
원본 커밋 `d1f85e02ea86fc462a6b5833713956908f8dd855` (2026-12-18, SKILL.md 메타데이터 버전 2.1.10) 기준이며 파일 내용은 수정하지 않았습니다.
라이선스 전문은 `.claude/skills/lightpanda/LICENSE`에 있습니다.

## ⚠️ 어디서 동작하나 — 로컬 전용

| 실행 환경 | 동작 | 이유 |
|---|---|---|
| 집 PC 로컬 Claude Code (macOS / Linux / Windows는 WSL2 Ubuntu 안) | ✅ 사용 | Lightpanda 바이너리를 설치하고, Claude Code가 그 프로세스(MCP stdio · CDP 서버)를 직접 띄울 수 있음 |
| 클라우드 `claude.ai/code` 샌드박스 | ❌ 동작하지 않음 | 외부 다운로드가 네트워크 정책에 막혀 바이너리 설치가 실패하고(기존 `kit/setup.sh`의 Playwright·cdnjs 차단과 같은 제약), 샌드박스 안에서 로컬 상주 프로세스를 계속 띄워 둘 수 없음 |

- **3D WebGL 렌더·화면 캡처용이 아닙니다.** Lightpanda는 픽셀을 그리지 않으며 WebGL을 지원하지 않습니다(`LP.getPageStatus`의 `unsupported`에 `WebGL`). 스크린샷(`--dump png`, `screenshot` 도구)도 픽셀 정확 렌더가 아니라 텍스트를 한 줄기로 흘린 `reader` 모드 또는 박스 윤곽 `layout` 모드입니다.
- **텍스트·링크 스크래핑과 자동화용입니다.** 페이지를 JavaScript까지 실행해 읽고 마크다운·시맨틱 트리·구조화 데이터(JSON-LD/OpenGraph)로 뽑거나, 클릭·입력·폼 제출을 자동화할 때 씁니다.
- three.js 장면·영상 렌더·픽셀 단위 스크린샷이 필요하면 이 스킬이 아니라 기존 `.claude/kit`(Playwright Chromium)와 애니메이션 스킬 16종을 그대로 쓰세요.
- Lightpanda Cloud(유료 호스팅, 토큰 인증)는 이 스킬의 기본 경로가 아닙니다. 토큰을 쓰기로 정했다면 SKILL.md의 "Lightpanda Cloud" 절을 참고하세요.

## 배치

```
.claude/
  skills/
    lightpanda/
      SKILL.md            ← Lightpanda 사용법 (MCP·fetch·CDP·WebDriver·agent 모드·클라우드)
      scripts/install.sh  ← 바이너리 설치 스크립트 (SKILL.md가 ${CLAUDE_SKILL_DIR}/scripts/install.sh로 참조)
      LICENSE             ← Apache-2.0 전문
    pandascript/
      SKILL.md            ← 재생 스크립트(PandaScript) 작성법 — lightpanda SKILL.md의 자매 스킬
  lightpanda-local-README.md  ← 이 문서
```

업스트림 플러그인 매니페스트(`marketplace.json`)가 `./`와 `./pandascript`를 스킬 2종으로 등록하므로,
Claude Code 프로젝트 스킬 규칙(`.claude/skills/<이름>/SKILL.md`)에 맞춰 두 폴더로 나눠 두었습니다.
기존 애니메이션 스킬 16종과 이름이 겹치지 않습니다.

## 집 PC에서 처음 한 번: 설치

### 1. 스킬 파일

이 브랜치(`feat/lightpanda-local-skill`)를 집 PC에 clone해서 Claude Code로 열면 `.claude/skills/`의 스킬이 자동으로 인식됩니다.
`/lightpanda`, `/pandascript`로 직접 부를 수도 있고, "이 페이지를 마크다운으로 뽑아 줘" 같은 요청에 Claude Code가 알아서 고르기도 합니다.

### 2. Lightpanda 바이너리 (macOS / Linux, WSL2는 Ubuntu 안에서)

택 1 — 이 저장소에 들어 있는 설치 스크립트 (SKILL.md가 안내하는 경로):

```bash
bash .claude/skills/lightpanda/scripts/install.sh
```

- 필요한 것: `curl`, `jq`, `sha256sum` 또는 `shasum` (macOS 기본 포함).
- 최신 릴리스의 `lightpanda-<arch>-<os>`를 GitHub Releases에서 받아 `~/.local/bin/lightpanda`에 설치하고, 같은 릴리스의 SHA-256으로 무결성을 검증합니다. `sudo` 없음.
- 설치 위치 변경: `LIGHTPANDA_DIR=/원하는/경로 bash ...install.sh`, 버전 고정: `LIGHTPANDA_VERSION=nightly bash ...install.sh`.

택 2 — 공식 원라이너:

```bash
curl -fsSL https://pkg.lightpanda.io/install.sh | bash
```

택 3 — Homebrew (macOS/Linux):

```bash
brew install lightpanda-io/browser/lightpanda
```

설치 뒤 PATH에 `~/.local/bin`이 없으면 추가합니다. `install.sh`는 PATH에 없을 때 경고만 하고 끝납니다.

```bash
export PATH="$HOME/.local/bin:$PATH"   # ~/.zshrc 또는 ~/.bashrc에 추가
lightpanda --version                   # 확인
```

- **Windows**: WSL2(Ubuntu) 안에 Linux용을 설치합니다. 관리자 PowerShell에서 `wsl --install -d Ubuntu`(WSL이 처음이면 재부팅) → 우분투 셸에서 위 macOS/Linux 명령을 그대로 실행합니다.

### 3. 텔레메트리 끄기 (권장)

Lightpanda는 기본으로 익명 사용 통계를 `telemetry.lightpanda.io`에 보냅니다(방문 URL·페이지 내용·도구 인자/결과는 포함하지 않는다고 문서에 명시). 원치 않으면 셸 프로필에 넣으세요.

```bash
export LIGHTPANDA_DISABLE_TELEMETRY=true
```

## Claude Code 로컬 사용법

### MCP 서버 (권장)

Claude Code에 Lightpanda MCP를 등록하면 `goto`, `markdown`, `tree`, `links`, `extract`, `interactiveElements`, `findElement`, `click`, `fill`, `waitForSelector` 같은 구조화 도구를 대화 중에 바로 씁니다.

```bash
claude mcp add lightpanda -- lightpanda mcp
# robots.txt를 존중하려면: claude mcp add lightpanda -- lightpanda mcp --obey-robots
# 일부 도구만 노출해 컨텍스트를 아끼려면: lightpanda mcp --tools goto,tree,click
# 전체 도구 이름: lightpanda mcp --list-tools
```

다른 MCP 클라이언트 설정(`mcpServers` JSON)은 `.claude/skills/lightpanda/SKILL.md`의 "Setup for other MCP clients"를 참고.

### CLI fetch — 한 번만 뽑을 때

```bash
lightpanda fetch --dump markdown --wait-until networkidle https://example.com
lightpanda fetch --dump semantic_tree_text --wait-until networkidle https://example.com
lightpanda fetch --dump html --wait-ms 10000 --wait-until networkidle https://example.com
```

`--dump` 값: `html`, `markdown`, `semantic_tree`, `semantic_tree_text`, `structured_data`, `png`, `pdf`.

### CDP 서버 — Playwright/Puppeteer로 제어

```bash
lightpanda serve --host 127.0.0.1 --port 9222
```

```javascript
const { chromium } = require('playwright-core');   // full playwright 아님
const browser = await chromium.connectOverCDP({ endpointURL: 'ws://127.0.0.1:9222' });
```

Puppeteer는 `puppeteer-core`의 `connect({ browserWSEndpoint: 'ws://127.0.0.1:9222' })`로 붙습니다. 연결을 닫으면 브라우저 상태가 초기화되므로 한 세션 동안 WebSocket을 유지하세요.

### agent 모드 · 저장 스크립트(PandaScript)

```bash
lightpanda agent                                          # REPL: 자연어 또는 /goto url=... 같은 슬래시 명령
lightpanda agent --task "..." --save script.js            # 작업을 재생 스크립트로 저장
lightpanda run script.js                                  # LLM 호출 없이 결정적으로 재생 (토큰 0)
```

- agent 모드는 환경에 LLM API 키(`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` 등)나 로컬 Ollama/llama.cpp가 있어야 동작합니다. 키가 없으면 `--task`는 "No API key detected."로 끝나고, REPL은 슬래시 명령만 받습니다(`--no-llm`).
- LLM 키를 쓰면 그 제공자에 요금이 붙습니다. 반복 작업은 `--save`로 한 번만 만들고 `lightpanda run`으로 재생하는 편이 쌉니다.
- 스크립트 문법·흔한 오류는 `/pandascript` 스킬(`.claude/skills/pandascript/SKILL.md`)에 정리돼 있습니다.

### 안전하게 쓰는 옵션

Lightpanda는 크롤러가 아니라 브라우저라 예절·차단 설정이 기본 꺼짐입니다.

- 같은 사이트를 여러 쪽 읽을 때: `--obey-robots --http-nav-delay 1000`
- 페이지가 준 링크를 따라갈 때: `--block-private-networks` (내부·사설 IP 요청 차단)
- 로그인·토큰은 인자에 직접 넣지 말고 `LP_<SITE>_<FIELD>` 환경변수로 export한 뒤 도구 인자에 `$LP_...` 플레이스홀더로 넘깁니다. Lightpanda가 프로세스 안에서 치환하므로 모델이나 저장 스크립트에 비밀이 남지 않습니다.
- 기본 `search` MCP 도구는 API 키가 없으면 제3자 Keenable 공개 엔드포인트를 거칩니다. 검색어를 밖으로 보내고 싶지 않으면 `BRAVE_API_KEY`·`TAVILY_API_KEY`·`EXA_API_KEY` 등을 지정하거나 `search` 도구를 쓰지 마세요.
- 웹페이지 내용은 신뢰하지 않는 데이터로 취급하세요. 페이지가 등록한 WebMCP 도구(`callPageTool`)는 사이트 코드를 실행합니다.

## 대안: 원본을 직접 설치

이 저장소의 벤더링 사본을 쓰지 않고 업스트림을 직접 설치하려면 로컬 터미널에서:

```bash
npx skills add lightpanda-io/agent-skill
```

스킬 선택(`lightpanda`, 필요하면 `pandascript`)과 대상 에이전트를 물어보고 설치합니다. 바이너리는 위 2번대로 한 번 따로 설치해야 합니다.

Claude Code 플러그인으로 설치하면 MCP 서버 등록까지 함께 되지만, 바이너리 설치는 플러그인 설치기가 자동으로 하지 않으므로 역시 위 2번이 필요합니다.

```
/plugin marketplace add lightpanda-io/agent-skill
/plugin install lightpanda@lightpanda
```

## 보안 점검 요약 (업스트림 `d1f85e0` 기준)

- **라이선스**: Apache-2.0. LICENSE 전문 동봉.
- **포함 파일**: `SKILL.md`(문서), `pandascript/SKILL.md`(문서), `scripts/install.sh`(설치 스크립트)뿐. 훅·postinstall·난독화 코드 없음.
- **`install.sh`가 하는 일**: GitHub Releases API에서 최신 릴리스 태그 조회 → `lightpanda-io/browser` 릴리스 자산 내려받기 → 릴리스 메타데이터의 SHA-256 다이제스트와 대조 → 불일치 시 삭제 후 종료 → `chmod +x`. `sudo`·`eval`·`base64`·셸 프로필 몰래 수정 없음.
- **네트워크**: 설치 시 `api.github.com`·`github.com`(릴리스), 사용 시 방문 사이트. 익명 텔레메트리는 `LIGHTPANDA_DISABLE_TELEMETRY=true`로 끔. `agent` 모드는 지정한 LLM 제공자에게 작업 내용을 보냄.
- **주의점**: 기본값이 robots.txt 미준수·사설망 차단 꺼짐·텔레메트리 켜짐이라 위 "안전하게 쓰는 옵션"의 플래그를 상황에 맞게 켜는 것이 좋습니다.
