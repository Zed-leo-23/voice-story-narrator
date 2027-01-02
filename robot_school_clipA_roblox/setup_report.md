# STEP 0: `.claude/kit/setup.sh` 검증 기록

**결과: 첫 실행에 exit 0. 소요 12.15초. `setup.sh`는 고치지 않았습니다.**

- 환경: claude.ai/code 클라우드 샌드박스, `main`(217ce76)에서 갈라진 작업 브랜치, `node_modules`와 `vendor`가 없는 새 체크아웃
- 명령: `bash .claude/kit/setup.sh > /tmp/kit_setup.log 2>&1; echo "EXIT=$?" >> /tmp/kit_setup.log`

## 막힌 곳과 대체 경로 (PR #3의 폴백이 모두 작동)

| 단계 | 이 샌드박스에서 | 스크립트가 한 일 |
|---|---|---|
| Playwright Chromium 내려받기 | `playwright.azureedge.net`, `-akamai`, `-verizon` 모두 403 | 이미 있는 `/usr/bin/google-chrome`을 찾아 `.claude/kit/.browser_path`에 저장 |
| GSAP (cdnjs) | 403 | npm `gsap@3.12.5`에서 가져옴 |
| HyperFrames 준비 | 정상 | 텔레메트리 끈 상태로 첫 실행 완료 |

- 로그의 `could not unzip the browsers here`는 스크립트의 문구일 뿐이고, 실제 원인은 바로 위의 403입니다.
- `/usr/bin/google-chrome`은 이 이미지에 미리 깔린 Chromium을 실행하는 래퍼입니다.

## 확인 항목

```
$ ls -l (크기만)
  72214  .claude/kit/vendor/gsap.min.js
1304820  .claude/kit/node_modules/three/build/three.module.js      (three 0.169.0)
   1800  .claude/kit/node_modules/playwright/package.json          (playwright 1.49.1)
$ cat .claude/kit/.browser_path
/usr/bin/google-chrome
$ ffmpeg -version | head -1
ffmpeg version 6.1.1-3ubuntu5 Copyright (c) 2000-2023 the FFmpeg developers
$ node --version
v22.24.0
$ python3 --version
Python 3.13.18
$ cd .claude/kit && npx --yes hyperframes@0.8.34 --version
0.8.34        (exit 0)
```

## 참고: 커밋되지 않는 생성물

`setup.sh`가 만드는 `.claude/kit/node_modules/`, `.claude/kit/vendor/`, `.claude/kit/.browser_path`는 저장소의 `.gitignore`에 없습니다. 그래서 실행 뒤 `git status`에 미추적 파일로 보입니다. 기존 파일을 고치지 말라는 규칙에 따라 `.gitignore`는 그대로 두고, 이 샌드박스의 로컬 `.git/info/exclude`에만 적었습니다. `.gitignore`에 세 줄을 추가하면 다른 환경에서도 깔끔해집니다.

## `/tmp/kit_setup.log` (전체 54줄 중 마지막 54줄, 색상 코드만 제거)

```
installing three.js and Playwright into kit/node_modules
installing Playwright's Chromium (the /zach-d-films and /stick-figure engines render with it)
  chromium-1148
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
curl: (22) The requested URL returned error: 403
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
curl: (22) The requested URL returned error: 403
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
curl: (22) The requested URL returned error: 403
  could not unzip the browsers here; handing over to Playwright's installer
Error: Download failed: server returned code 403 body 'request blocked: no rule or allowlist entry allows host "playwright.azureedge.net"'. URL: https://playwright.azureedge.net/builds/chromium/1148/chromium-linux.zip
    at IncomingMessage.handleError (/home/user/voice-story-narrator/.claude/kit/node_modules/playwright-core/lib/server/registry/oopDownloadBrowserMain.js:62:23)
    at IncomingMessage.emit (node:events:531:35)
    at endReadableNT (node:internal/streams/readable:1698:12)
    at process.processTicksAndRejections (node:internal/process/task_queues:89:21)
Error: Download failed: server returned code 403 body 'request blocked: no rule or allowlist entry allows host "playwright-akamai.azureedge.net"'. URL: https://playwright-akamai.azureedge.net/builds/chromium/1148/chromium-linux.zip
    at IncomingMessage.handleError (/home/user/voice-story-narrator/.claude/kit/node_modules/playwright-core/lib/server/registry/oopDownloadBrowserMain.js:62:23)
    at IncomingMessage.emit (node:events:531:35)
    at endReadableNT (node:internal/streams/readable:1698:12)
    at process.processTicksAndRejections (node:internal/process/task_queues:89:21)
Error: Download failed: server returned code 403 body 'request blocked: no rule or allowlist entry allows host "playwright-verizon.azureedge.net"'. URL: https://playwright-verizon.azureedge.net/builds/chromium/1148/chromium-linux.zip
    at IncomingMessage.handleError (/home/user/voice-story-narrator/.claude/kit/node_modules/playwright-core/lib/server/registry/oopDownloadBrowserMain.js:62:23)
    at IncomingMessage.emit (node:events:531:35)
    at endReadableNT (node:internal/streams/readable:1698:12)
    at process.processTicksAndRejections (node:internal/process/task_queues:89:21)
  Playwright could not download Chromium here; looking for a browser already on this machine
using the browser already on this machine: /usr/bin/google-chrome
  saved to .claude/kit/.browser_path; in another shell run before rendering:
    export HYPERFRAMES_BROWSER_PATH="$(cat .claude/kit/.browser_path)"
    export HYPERFRAMES_NO_TELEMETRY=1
fetching GSAP
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed

  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
  0     0    0     0    0     0      0      0 --:--:-- --:--:-- --:--:--     0
curl: (22) The requested URL returned error: 403
cdnjs did not answer; fetching GSAP from npm (gsap@3.12.5) instead
warming up HyperFrames (first run downloads it)
ready
EXIT=0
```
