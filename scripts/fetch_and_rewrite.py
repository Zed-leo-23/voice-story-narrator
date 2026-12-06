"""Pick today's science story from several outlets (the one young kids
would find most exciting, skipping anything covered recently or unsuitable)
and rewrite it as a very easy Korean narration script, plus a short topic
keyword for the KakaoTalk message (scene-per-paragraph, matching
narrate.py's format).

Requires the ANTHROPIC_API_KEY environment variable.
"""

import json
import os
import re
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kst  # noqa: E402
from news_sources import CATEGORY_WEIGHT, article_body, fetch_all_candidates, fetch_interest_candidates, same_story  # noqa: E402
from topic_history import append_history, read_history  # noqa: E402

MODEL = "claude-haiku-5-5"

PICK_PROMPT = """당신은 7~10살 아이 라온이에게 매일 아침 들려줄 소식을 고르는 편집자입니다.
라온이에게 들려줄 소식은 아래 네 분야 안에서만 고르세요.
  1) 바다: 새로 발견된 바다 생물, 고래·돌고래·상어·문어 같은 해양동물에 대해 과학자들이 새로 알아낸 사실
  2) 발견: 지금 많이 보도되는 과학 발견 (새로 찾은 동물과 곤충, 공룡 화석, 우주, 동물의 신기한 행동)
  3) 레고: 닌자고, 드림즈, 원피스 레고, 세계 기록이나 거대한 레고 작품, 레고로 만든 신기한 발명
  4) 놀이: 세계 최초이거나 새로운 원리의 놀이기구, 새로 생긴 아이 놀이터

고르는 기준 (위에 있을수록 중요):
1. 빼야 할 것: 사고, 다침, 사망, 재난, 질병, 범죄, 정치, 선거, 주식과 실적, 회사 경영 이야기,
   어른 수집가용 비싼 제품, 할인 광고나 경품 이벤트만 있는 기사, 망가지거나 슬픈 내용,
   동물이 다치거나 죽는 내용. 이런 기사는 아무리 관련 있어도 고르지 마세요.
2. 판매 정보(신제품 출시, 가격, 예약)와 행사 정보(축제, 개장 행사, 시즌 이벤트)보다
   실제로 새로 알아낸 사실을 고르세요: 새로 발견된 생물, 과학자들이 새로 밝혀낸 사실, 세계 최초나 세계 기록.
   인터뷰, 영화·책·전시 소개, 칼럼도 새 사실이 아니니 피하세요.
3. 같은 발견이면 여러 곳에서 보도된 것(보도 N곳의 숫자가 큰 것), 날짜가 최근인 것이 지금 화제인 소식이에요.
4. 최근 다룬 소식과 같은 일을 다룬 기사는 고르지 마세요 (같은 동물, 같은 발견, 같은 제품, 같은 장소).
5. 아이가 듣자마자 우와 하고 놀랄 사실이 담긴 소식을 고르세요. 해외 소식(영어 기사)도 한국 소식과 똑같이 좋아요.

출력은 JSON 한 줄만: {"index": 후보 번호, "reason": "고른 이유 한 문장"}
알맞은 기사가 하나도 없으면 index를 -1로 하세요."""

REQUESTS_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "automation_state", "requests.json"
)


def todays_requested_category() -> str | None:
    """automation_state/requests.json maps a KST date ("2026-11-12") to a
    category the family asked for that morning. Edit it on GitHub to
    request a topic for a given day."""
    try:
        with open(REQUESTS_PATH, encoding="utf-8") as f:
            requests_by_date = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    return requests_by_date.get(kst.today().isoformat())

CHILD_NAME = os.environ.get("CHILD_NAME", "라온")
NARRATOR = os.environ.get("NARRATOR", "아빠")


def _has_final_consonant(word: str) -> bool:
    last = word[-1]
    return "가" <= last <= "힣" and (ord(last) - 0xAC00) % 28 != 0


# 라온 -> 라온아 (calling) / 라온이 (before 가, 의, 에게); 지우 -> 지우야 / 지우
CHILD_CALL = CHILD_NAME + ("아" if _has_final_consonant(CHILD_NAME) else "야")
CHILD_BASE = CHILD_NAME + ("이" if _has_final_consonant(CHILD_NAME) else "")

WRITE_PROMPT = """당신은 __PARENT__입니다. 7~10살 아이 __CHILD__에게 아침마다 재미있는 소식을 들려줘요.
아래 뉴스 한 건을, 초등학교 1~3학년이 한 번 듣고 바로 이해할 수 있는
약 4분 분량(한국어 약 1400~1800자)의 이야기로 들려주세요.
__PARENT__가 __CHILD__에게 직접 말하듯, 다정하고 신나는 반말로 쓰세요.

출력 형식 (반드시 지키세요):
- 첫 줄에 "주제: " 뒤에 아이가 바로 알아듣는 쉬운 낱말 하나로 주제를 써주세요
  (예: 주제: 공룡 / 주제: 개미 / 주제: 달).
- 그다음 줄은 비워두세요.
- 그 아래부터 이야기 본문을 쓰세요.

쉽게 쓰는 규칙 (가장 중요해요):
- 한 문장은 짧게, 한 문장에는 한 가지만 말하세요.
- 기사 내용을 다 전하려 하지 마세요. 가장 신기한 사실 한두 개에만 집중하세요.
- 새로 발견되거나 새로 밝혀진 사실을 이야기의 중심에 두세요. 과학자들이 그걸 어떻게 알아냈는지도
  한 단계로 쉽게 들려주세요 (예: 바닷속 깊이 카메라를 내려보내 찍었대).
- 어려운 낱말, 전문 용어, 영어 이름, 연구 기관 이름은 되도록 빼세요.
  꼭 필요한 새 낱말은 이야기 전체에서 한두 개만 쓰고, 아이가 아는 것에 빗대어 바로 풀어주세요
  (예: 망원경은 아주 멀리까지 보는 커다란 눈이에요).
- 큰 숫자, 퍼센트, 단위는 아이가 아는 것으로 바꾸세요
  (예: 축구장 열 개만큼, 우리 반 친구들을 다 합친 것보다 무거워요).
- 원리를 설명할 때는 한 단계만, 집이나 학교에서 본 장면에 빗대어 말하세요.
- 중간중간 __CHILD__에게 묻거나 상상하게 해주세요 (예: __CHILD__가 개미라면 어떨 것 같아?).
- 실제 뉴스 내용을 바꾸거나 부풀리지 마세요.
- 제품이나 장소를 사라거나 가자고 조르게 만드는 광고처럼 말하지 마세요. 가격, 할인, 판매처는 빼세요.
- 소식과 이어지는 쉬운 과학 사실 하나를 과학 한 스푼이라고 부르며 짧게 들려주세요
  (예: 레고 블록이 꼭 맞물리는 이유, 놀이기구가 빙글 돌 때 몸이 밖으로 쏠리는 이유, 고래가 숨 쉬는 법).
  널리 알려진 확실한 사실만 쓰세요.

이야기 흐름:
- 첫 장면은 아래 세 가지를 이 순서로, 자연스럽게 이어서 말하세요. 문장은 그대로 베끼지 말고 조금씩 바꿔도 돼요.
  1) 인사: 안녕! __CALL__? 즐거운 아침이야!
  2) 오늘의 주제: 오늘의 소식은 주제 줄에 쓴 바로 그 낱말이야.
  3) 질문 안내: 듣다가 궁금한 게 생기면 __PARENT__한테 말해줘. 적어 뒀다가 __PARENT__가 꼭 대답해 줄게.
- 둘째 장면에서 이 소식을 어디서 가져왔는지 한 번 말하세요 (예: 이건 출처에 실린 소식이야).
- 끝에서 둘째 장면: 갑자기 끝내지 말고 천천히 정리하세요. 오늘 가장 신기했던 사실을 한 문장으로 다시 짚고,
  __CHILD__의 하루와 이어주세요 (예: 오늘 밤 창밖으로 달을 한번 찾아볼까?).
- 마지막 장면: 자, 오늘 이야기는 여기까지야 같은 마무리 신호를 먼저 말하고, 궁금한 게 생각나면
  __PARENT__한테 말해 달라고 한 번 더 부탁한 뒤, 따뜻한 작별 인사로 끝내세요. 두세 문장으로 여유 있게.
- 주제 줄을 뺀 본문은 7~9개 장면으로 나누고, 장면 사이는 반드시 빈 줄 하나로 구분하세요.
- 음성합성으로 자연스럽게 읽히는 완결된 문장만 쓰세요.
- 따옴표, 괄호, 별표, 이모지, 물결표 같은 특수문자는 쓰지 마세요. 물음표와 느낌표는 써도 돼요.
- 소리를 지르는 짧은 외침은 쓰지 마세요 (예: 와! 어! 으악! 그래! 됐다! 덤벼라!). 녹음하면 갑자기 크게 터져 귀가 아파요.
  놀람이나 기쁨은 쉼표로 이어 차분하게 쓰세요 (예: 그래, 세상에서 제일 센 건 해님이야.).
- 주제 줄과 본문만 출력하고, 제목이나 설명은 쓰지 마세요.""".replace("__CALL__", CHILD_CALL).replace("__CHILD__", CHILD_BASE)


def write_prompt(narrator: str) -> str:
    """The narrator (엄마/아빠) follows whichever recorded voice reads the story."""
    return WRITE_PROMPT.replace("__PARENT__", narrator)


def _claude(system: str, user: str, max_tokens: int, think: bool = True) -> dict:
    resp = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={
            "x-api-key": os.environ["ANTHROPIC_API_KEY"],
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        json={
            "model": MODEL,
            "max_tokens": max_tokens,
            "system": system,
            "messages": [{"role": "user", "content": user}],
            # Haiku 5.5 thinks before answering by default; a one-line pick needs
            # no thinking, and with it the answer can run out of room entirely.
            **({} if think else {"thinking": {"type": "disabled"}, "output_config": {"effort": "low"}}),
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()


def _text(data: dict) -> str:
    return "".join(b["text"] for b in data["content"] if b.get("type") == "text").strip()


def _recent_lines(history: list[dict]) -> str:
    news = [h for h in history if not str(h.get("link", "")).startswith("script:")]
    return "\n".join(
        f"- {h.get('date', '')}: [{h.get('category') or '과학'}] {h.get('topic', '')} | {h.get('title', '')} ({h.get('source', '')})"
        for h in news[-15:]
    ) or "- 없음"


def pick_article(candidates: list[dict], history: list[dict], category: str | None) -> dict | None:
    """Returns the chosen article, or None when a category was requested
    and no candidate fits it (the caller then tells a story instead)."""
    cand_lines = "\n".join(
        f"[{i}] {c.get('category', '')} | {c.get('date', '')} | 보도 {c.get('buzz', 0) + 1}곳 | {c['source']} | {c['title']} | {c['description'][:160]}"
        for i, c in enumerate(candidates)
    )
    user = f"최근 다룬 주제:\n{_recent_lines(history)}\n\n"
    if category:
        user += f"오늘의 요청 분야: {category}\n\n"
    user += f"후보 기사:\n{cand_lines}"
    for attempt in (1, 2):
        try:
            data = _claude(PICK_PROMPT, user, 2000, think=False)
            raw = _text(data)
            if not raw:
                print(f"picker gave no text (stop_reason {data.get('stop_reason')})")
        except Exception as exc:  # noqa: BLE001 -- picking must never block the morning run
            print("picker failed:", exc)
            continue
        m = re.search(r'"index"\s*:\s*(-?\d+)', raw)
        reason = re.search(r'"reason"\s*:\s*"([^"]*)', raw)
        reason = reason.group(1) if reason else ""
        if not m:
            print(f"picker answer not understood (try {attempt}):", raw[:300])
            continue
        idx = int(m.group(1))
        if 0 <= idx < len(candidates):
            print("picked:", candidates[idx]["title"], "|", reason)
            return candidates[idx]
        if idx == -1 and reason:
            print("no news fits:", reason)
            return None
        print(f"picker gave index {idx} (try {attempt}):", raw[:300])
    if category:
        return None
    # No usable answer: newest article from the interest least recently told.
    told = [h.get("category") for h in history if h.get("category")]
    def staleness(c: dict) -> int:
        cat = c.get("category", "")
        return told[::-1].index(cat) if cat in told else len(told) + 1
    fallback = sorted(candidates, key=lambda c: (staleness(c), c.get("date", "")), reverse=True)[0]
    print("picker fallback:", fallback["title"])
    return fallback


def rewrite_for_kids(
    article: dict | None,
    category: str | None = None,
    history: list[dict] | None = None,
    narrator: str = NARRATOR,
) -> tuple[str, str]:
    if article:
        user = (
            f"오늘 날짜: {kst.today().isoformat()}\n"
            f"출처: {article['source']}\n"
            f"뉴스 제목: {article['title']}\n"
            f"뉴스 요약: {article['description']}\n\n"
            "위 뉴스로 아침 이야기를 써주세요. 둘째 장면에서 출처를 말해주세요."
            " 출처나 기사가 영어면 출처 이름은 한글로 읽기 쉽게 적고 외국 소식이라고 말해주세요."
            " 영어 제품 이름은 아이가 아는 한국 이름으로 바꾸세요 (예: 닌자고, 드림즈, 원피스)."
        )
    else:
        user = (
            f"오늘 날짜: {kst.today().isoformat()}\n"
            f"오늘의 요청 분야: {category}\n"
            f"최근 다룬 주제 (겹치지 않게):\n{_recent_lines(history or [])}\n\n"
            "오늘은 뉴스 대신, 위 분야에 맞는 이야기를 하나 들려주세요. 아이가 알 만한 장난감이나 물건,"
            " 기술 하나를 골라 그것이 처음 어떻게 만들어졌는지 들려주세요. 널리 알려진 확실한 사실만 쓰고,"
            " 확실하지 않은 숫자, 날짜, 이름은 빼세요. 둘째 장면에서 오늘은 뉴스 대신 신기한 탄생 이야기를"
            " 들려준다고 말해주세요."
        )
    data = _claude(write_prompt(narrator), user, 8000)
    text = _text(data)

    first_line, _, rest = text.partition("\n")
    topic = first_line.split(":", 1)[-1].strip() if ":" in first_line else first_line.strip()
    story = rest.lstrip("\n").strip()

    if data.get("stop_reason") == "max_tokens":
        print("warning: Claude response hit max_tokens -- trimming any incomplete trailing scene")
        story = _drop_incomplete_tail(story)

    return topic, story


_SENTENCE_ENDERS = (".", "!", "?")


def _drop_incomplete_tail(story: str) -> str:
    """If generation was cut off mid-sentence, drop the last (incomplete)
    scene so the narration never ends mid-word instead of just running
    short by one scene."""
    if story.endswith(_SENTENCE_ENDERS):
        return story
    scenes = story.split("\n\n")
    if len(scenes) <= 1:
        return story  # nothing safe to drop; ship it as-is rather than return empty
    return "\n\n".join(scenes[:-1]).strip()


SCRIPTS_DIR = os.path.join(os.path.dirname(REQUESTS_PATH), "scripts")
_UNSPEAKABLE = re.compile(r"[*#_~`>\[\]|]|[\U0001F000-\U0001FFFF☀-➿️]")


def todays_custom_script() -> tuple[str, str, str | None] | None:
    """automation_state/scripts/<KST date>.txt, if present, is read aloud as
    written instead of the day's news. Optional header lines "주제: 낱말"
    (topic) and "목소리: 엄마" (which recorded voice reads it) come first;
    scenes are separated by blank lines. Returns (topic, text, voice)."""
    requested = os.environ.get("STORY_SCRIPT", "").strip()
    if requested:
        # A manual run names a story file; it wins over the date file.
        if not re.fullmatch(r"[A-Za-z0-9_.-]+\.txt", requested) or ".." in requested:
            raise SystemExit(f"STORY_SCRIPT must be a plain .txt file name in automation_state/scripts/, got {requested!r}")
        path = os.path.join(SCRIPTS_DIR, requested)
        if not os.path.exists(path):
            raise SystemExit(f"STORY_SCRIPT file not found: {path}")
    else:
        path = os.path.join(SCRIPTS_DIR, f"{kst.today().isoformat()}.txt")
        if not os.path.exists(path):
            return None
    with open(path, encoding="utf-8") as f:
        text = f.read().strip()
    topic = "이야기"
    voice = None
    while True:
        first_line, _, rest = text.partition("\n")
        key, sep, value = first_line.partition(":")
        if not sep or key.strip() not in ("주제", "목소리"):
            break
        if key.strip() == "주제":
            topic = value.strip() or topic
        else:
            voice = value.strip() or None
        text = rest.strip()
    # Markdown marks and emoji get read out or mangled by TTS; keep words and punctuation.
    text = _UNSPEAKABLE.sub("", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return topic, text, voice


def build_todays_story(repo_slug: str, github_token: str, narrator: str = NARRATOR) -> tuple[str, str, str]:
    """Returns (topic, story_text, kind) where kind is "news" or "script"."""
    custom = todays_custom_script()
    if custom:
        topic, story, _voice = custom
        print(f"reading today's custom script (topic: {topic}, {len(story)} chars)")
        append_history(
            repo_slug,
            github_token,
            {
                "date": kst.today().isoformat(),
                "source": "보내준 스크립트",
                "title": f"{topic} 이야기",
                "link": f"script:{kst.today().isoformat()}",
                "topic": topic,
            },
        )
        return topic, story, "script"

    history = read_history(repo_slug, github_token)
    used_links = {h.get("link") for h in history}

    used_titles = {re.sub(r"\W", "", h.get("title", ""))[:30] for h in history}
    news_history = [h for h in history if not str(h.get("link", "")).startswith("script:")]
    told_titles = [h.get("title", "") for h in news_history[-14:]]
    # 라온이의 관심사(레고, 바다, 놀이) 뉴스가 먼저; 검색이 막힌 날만 예전 과학 뉴스로.
    pool = fetch_interest_candidates() or fetch_all_candidates()
    fresh = [c for c in pool if c["link"] not in used_links
             and re.sub(r"\W", "", c["title"])[:30] not in used_titles
             and not same_story(c["title"], told_titles)]
    print(f"{len(pool)} candidates, {len(fresh)} not told before")
    candidates = fresh or pool
    # Take turns, discoveries twice as often: each interest's score is how many
    # news days ago it was told times its weight (never told comes first).
    if not todays_requested_category():
        n = len(news_history)
        last_told = {cat: max((i for i, h in enumerate(news_history) if h.get("category") == cat), default=-10**6)
                     for cat in CATEGORY_WEIGHT}
        score = {cat: (n - last_told[cat]) * w for cat, w in CATEGORY_WEIGHT.items()}
        for cat in sorted(score, key=lambda c: (score[c], CATEGORY_WEIGHT[c]), reverse=True):
            in_cat = [c for c in candidates if c.get("category") == cat]
            if in_cat:
                print(f"today's interest: {cat} ({len(in_cat)} candidates)")
                candidates = in_cat
                break
    if not candidates:
        raise RuntimeError("No science news candidates from any feed")

    category = todays_requested_category()
    if category:
        print("requested category for today:", category)

    article = pick_article(candidates, history, category)
    if article is None and not category:
        # 알맞은 소식이 없는 날: 라온이가 좋아하는 것의 탄생 이야기로.
        category = "바다 생물이나 동물에 대해 과학자들이 알아낸 신기한 사실 중 최근에 덜 다룬 것"
    if article:
        print(f"source article: [{article['source']}] {article['title']}\n{article['link']}")
        body = article_body(article)
        if len(body) > len(article["description"]):
            article = {**article, "description": body}
    else:
        print("telling a category story instead of a news article")

    topic, story = rewrite_for_kids(article, category, history, narrator)
    print("topic:", topic)

    append_history(
        repo_slug,
        github_token,
        {
            "date": kst.today().isoformat(),
            "source": article["source"] if article else "탄생 이야기",
            "title": article["title"] if article else f"{category} 이야기",
            "link": article["link"] if article else f"story:{topic}",
            "topic": topic,
            "category": article.get("category", "") if article else "",
        },
    )
    return topic, story, "news"


if __name__ == "__main__":
    t, s, _kind = build_todays_story(
        repo_slug=os.environ.get("REPO_SLUG", "Zed-leo-23/voice-story-narrator"),
        github_token=os.environ["GITHUB_TOKEN"],
    )
    print("TOPIC:", t)
    print(s)
