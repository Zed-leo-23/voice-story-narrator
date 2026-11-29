# 엉뚱한 동화극장 — 이야기 하나를 영상으로 만드는 순서

| 단계 | 어디서 | 누가 | 결과 |
|---|---|---|---|
| 1. 이야기 음성 | 자동 (매일 파이프라인) | 자동 | Release `story-<id>`: full_story.wav, timeline.json |
| 2. 컷 목록 + 그림 문장 | 클라우드 Claude 세션 (휴대폰 OK) | Claude | `animation/stories/<id>.json`, `animation/manual/<id>/gemini_prompts.md` |
| 3. 캐릭터 그림 고르기 (새 캐릭터만) | 컴퓨터 Claude Code + 내장 브라우저 (Gemini) | 사람이 고르고 Claude가 만듦 | `animation/reference/<캐릭터>.png` |
| 4. 장면 그림 만들기 | 컴퓨터 Claude Code + 내장 브라우저 (Gemini) | Claude가 한 장씩, 사람이 OK | `animation/manual/<id>/shot_*.png` 푸시 |
| 5. 편집 페이지 | 클라우드 Claude 세션 | Claude | claude.ai 편집 페이지 링크 |
| 6. 편집 | 휴대폰 (편집 페이지) | 사람 | 그림 순서·자막·움직임·유튜브 정보 저장 |
| 7. 최종 영상 | 클라우드 Claude 세션 | Claude | 로고 들어간 mp4 (대화로 전달) |
| 8. 업로드 | 휴대폰 YouTube Studio 앱 | 사람 | 편집 페이지의 제목·설명·태그 붙여넣기 |

규칙
- 로고 `animation/branding/logo.png`는 모든 영상 오른쪽 위에 고정 (make_video.py가 자동).
- 그림에는 글자를 넣지 않는다 (제목·자막은 영상에서 넣음).
- 다른 채널·영화 캐릭터를 따라 그리지 않는다. 참고 그림은 분위기만.
- Gemini 웹은 한 장씩 천천히. 사용량 한도·캡차가 뜨면 멈추고 사람에게 알린다.
- API 키·토큰은 코드나 채팅에 적지 않는다.

## 4단계 — 컴퓨터 Claude Code 세션에 붙여넣을 문장

```
voice-story-narrator 저장소의 브랜치 claude/bold-darwin-lbl8qf 를 가져와 체크아웃해줘.
animation/manual/<id>/gemini_prompts.md 를 보고, Claude Code 내장 브라우저로 gemini.google.com 에서
컷 그림을 한 장씩 만들어 animation/manual/<id>/ 에 문서에 적힌 파일 이름으로 저장해줘.
- 로그인이 안 되어 있으면 멈추고 나에게 로그인해 달라고 해. 비밀번호는 묻거나 입력하지 마.
- 컷마다 새 대화를 쓰고, "첨부할 그림"(animation/reference/)을 올린 뒤 문장을 그대로 붙여넣어.
- 저장하기 전에 결과를 나에게 보여주고 OK를 받아. 캐릭터 생김새가 기준 그림과 다르면 다시 요청해.
- 한 번에 한 장씩. 사용량 한도·캡차·경고가 뜨면 바로 멈추고 알려줘.
- 끝나면 contact_sheet.jpg 를 만들어 보여주고, 내가 확인하면 커밋하고 푸시해줘.
```
