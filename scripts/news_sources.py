"""Science-news RSS feeds from several outlets, merged into one candidate
pool. A feed that's down or malformed is skipped, not fatal -- one bad
outlet shouldn't cost the whole morning's narration.
"""

import datetime
import email.utils
import html
import re
import urllib.parse
import xml.etree.ElementTree as ET

import requests

# (name read aloud in the narration, feed url)
FEEDS = [
    ("사이언스 뉴스 익스플로어스", "https://www.snexplores.org/feed"),
    ("사이언스 뉴스 익스플로어스", "https://www.snexplores.org/topic/tech/feed"),
    ("스미소니언 매거진", "https://www.smithsonianmag.com/rss/innovation/"),
    ("사이언스데일리", "https://www.sciencedaily.com/rss/computers_math/robotics.xml"),
    ("미국항공우주국 나사", "https://www.nasa.gov/news-release/feed/"),
    ("스미소니언 매거진", "https://www.smithsonianmag.com/rss/smartnews-science/"),
    ("라이브 사이언스", "https://www.livescience.com/feeds/all"),
    ("사이언스 뉴스", "https://www.sciencenews.org/feed"),
    ("사이언스데일리", "https://www.sciencedaily.com/rss/plants_animals.xml"),
    ("사이언스데일리", "https://www.sciencedaily.com/rss/space_time.xml"),
    ("사이언스데일리", "https://www.sciencedaily.com/rss/fossils_ruins.xml"),
    ("한겨레", "https://www.hani.co.kr/rss/science/"),
    ("경향신문", "https://www.khan.co.kr/rss/rssdata/science_news.xml"),
]

_TAG = re.compile(r"<[^<]+?>")
_UA = {"User-Agent": "Mozilla/5.0 (compatible; voice-story-narrator/1.0)"}
# some news sites only serve their article to an ordinary browser
_BROWSER = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", _TAG.sub("", text or "")).strip()


def fetch_feed(source: str, url: str, limit: int) -> list[dict]:
    resp = requests.get(url, headers=_UA, timeout=20)
    resp.raise_for_status()
    root = ET.fromstring(resp.content)
    items = []
    for item in root.iter("item"):
        link = (item.findtext("link") or "").strip()
        title = _clean(item.findtext("title"))
        if not link or not title:
            continue
        items.append(
            {
                "source": source,
                "title": title,
                "description": _clean(item.findtext("description"))[:400],
                "link": link,
            }
        )
        if len(items) >= limit:
            break
    return items


def fetch_all_candidates(per_feed_limit: int = 8) -> list[dict]:
    seen: set[str] = set()
    pool: list[dict] = []
    for source, url in FEEDS:
        try:
            items = fetch_feed(source, url, per_feed_limit)
        except Exception as exc:  # noqa: BLE001 -- any feed failure just drops that feed
            print(f"skipping feed {url}: {exc}")
            continue
        for it in items:
            if it["link"] not in seen:
                seen.add(it["link"])
                pool.append(it)
    print(f"collected {len(pool)} candidate articles from {len(FEEDS)} feeds")
    return pool


DONGA = "동아사이언스"
DONGA_LIST = "https://www.dongascience.com/ko/news"
# Columns that are announcements or digests, not a single discovery to tell kids about.
_DONGA_SKIP = re.compile(r"^\[(사이언스게시판|과기원NOW|이덕환의 과학세상|이달의 과학기술인|인사|부고)")


def fetch_dongascience(limit: int = 20) -> list[dict]:
    """동아사이언스 has no RSS feed: read its news list page (title + lead)."""
    resp = requests.get(DONGA_LIST, headers=_UA, timeout=20)
    resp.raise_for_status()
    items, seen = [], set()
    for m in re.finditer(r'<a[^>]+href="/ko/news/(\d+)"[^>]*>(.*?)</a>', resp.text, re.S):
        idx, inner = m.group(1), m.group(2)
        # the list card holds the title, then the lead; other links repeat just the title
        text = html.unescape(_clean(re.sub(r"<(/?)(strong|h\d|p|span|div)[^>]*>", "\n", inner)))
        if idx in seen or len(text) < 30:
            continue
        parts = [x.strip() for x in re.split(r"\s{2,}|\n", html.unescape(re.sub(r"<[^>]+>", "\n", inner))) if x.strip()]
        title = parts[0] if parts else text[:60]
        lead = " ".join(parts[1:]) if len(parts) > 1 else ""
        # old "popular" links show only a date under the title
        if _DONGA_SKIP.match(title) or re.match(r"^\d+$", title) or re.match(r"^\d{4}-\d{2}-\d{2}", lead):
            continue
        seen.add(idx)
        items.append({"source": DONGA, "title": title, "description": lead[:400],
                      "link": f"https://www.dongascience.com/ko/news/{idx}"})
        if len(items) >= limit:
            break
    return items


def article_body(article: dict, max_chars: int = 1800) -> str:
    """The article's own paragraphs, so the kids' version is written from
    the whole story, not just a two-line lead. Empty if the page can't be read."""
    try:
        resp = requests.get(article["link"], headers=_BROWSER, timeout=20)
        resp.raise_for_status()
    except Exception as exc:  # noqa: BLE001
        print(f"article body skipped: {exc}")
        return ""
    paras = [html.unescape(_clean(p)) for p in re.findall(r"<p[^>]*>(.*?)</p>", resp.text, re.S)]
    junk = ("{", "로그인", "무단", "재배포", "저작권", "Copyright", "구독", "기사제보")
    paras = [p for p in paras if len(p) > 40 and not any(j in p for j in junk)]
    return " ".join(paras)[:max_chars]


# 라온이의 관심사. 매일 아침 뉴스는 이 안에서만 고른다.
# 판매·행사 소식보다 실제로 새로 알아낸 사실(발견)이 중심: 바다 생물 발견과
# 지금 화제인 과학 발견이 레고·놀이보다 두 배 자주 나온다 (CATEGORY_WEIGHT).
INTERESTS = {
    "바다": [("해양생물 발견", "ko"), ("바다 생물 신종", "ko"), ("심해 생물 발견", "ko"), ("고래 연구 밝혀", "ko"),
             ("new deep sea species", "en"), ("marine animal discovery", "en"),
             ("scientists discover ocean creature", "en"), ("whale dolphin study finds", "en")],
    "발견": [("과학자들 새로운 발견", "ko"), ("신종 발견", "ko"), ("공룡 화석 발견", "ko"), ("우주 새로운 발견", "ko"),
             ("scientists discover", "en"), ("new species discovered", "en"), ("dinosaur fossil discovery", "en"),
             ("NASA discovery", "en"), ("animal study surprising finding", "en")],
    "레고": [("레고 닌자고", "ko"), ("레고 기네스 기록", "ko"), ("레고 거대 작품", "ko"),
             ("LEGO Ninjago", "en"), ("LEGO DREAMZzz", "en"), ("LEGO One Piece", "en"),
             ("LEGO world record", "en"), ("largest LEGO build", "en"), ("LEGO science engineering", "en")],
    "놀이": [("세계 최초 놀이기구", "ko"), ("놀이공원 신규 어트랙션", "ko"), ("키즈카페 새로운", "ko"),
             ("world record roller coaster", "en"), ("new theme park ride technology", "en"), ("LEGOLAND new attraction", "en")],
}
CATEGORY_WEIGHT = {"바다": 2, "발견": 2, "레고": 1, "놀이": 1}
# Outlets that report actual research findings, read straight from their feeds.
DISCOVERY_FEEDS = [
    ("바다", "사이언스데일리", "https://www.sciencedaily.com/rss/plants_animals/marine_biology.xml"),
    ("발견", "사이언스데일리", "https://www.sciencedaily.com/rss/plants_animals.xml"),
    ("발견", "사이언스데일리", "https://www.sciencedaily.com/rss/fossils_ruins.xml"),
    ("발견", "사이언스데일리", "https://www.sciencedaily.com/rss/space_time.xml"),
    ("발견", "사이언스데일리", "https://www.sciencedaily.com/rss/strange_offbeat.xml"),
    ("발견", "라이브 사이언스", "https://www.livescience.com/feeds/all"),
]
BING_RSS = {
    "ko": "https://www.bing.com/news/search?q={q}&format=rss&setlang=ko&cc=KR",
    "en": "https://www.bing.com/news/search?q={q}&format=rss&setlang=en&cc=US",
}
# Never for a child's morning, whatever the picker says: harm, money talk, ads and promotions.
_NOT_FOR_KIDS = re.compile(
    r"사고|사망|숨져|숨진|사체|죽은|부상|다쳐|추락|화재|폐사|멸종 위기|망가|오염|실적|주가|매출|영업이익|할인|경품|추첨|선거|의원|논란|소송|구속"
    r"|이벤트|선물|증정|프로모션|사은품|보따리|특가|세일|최저가|예약 판매|사전 예약|판매 시작|구매|가격"
    r"|\b(deals?|sale|discount|price[sd]?|pre-?orders?|buy|shopping|black friday|cyber monday|lowest|coupon|leak(ed|s)?|lawsuit|dies|died|death|dead|carcass|injur\w*|accident|crash|killed|stock|earnings)\b",
    re.I,
)
MAX_AGE_DAYS = 120
# A discovery is news while it is fresh; LEGO and rides change more slowly.
MAX_AGE = {"발견": 30, "바다": 45}


def _real_link(link: str) -> str:
    """Bing wraps each article link in a click-tracking URL; the article is in its url= part."""
    q = urllib.parse.parse_qs(urllib.parse.urlparse(link).query)
    return q.get("url", [link])[0]


def fetch_interest_candidates(per_query: int = 6) -> list[dict]:
    """News search for each interest keyword (Bing News RSS: no key needed,
    and each item carries a short lead). Older items are kept too -- the
    picker prefers recent ones and skips anything already told."""
    pool, seen_links, seen_titles = [], set(), set()
    today = datetime.date.today()
    for category, queries in INTERESTS.items():
        oldest = (today - datetime.timedelta(days=MAX_AGE.get(category, MAX_AGE_DAYS))).isoformat()
        for query, lang in queries:
            try:
                resp = requests.get(BING_RSS[lang].format(q=urllib.parse.quote(query)), headers=_UA, timeout=20)
                resp.raise_for_status()
                root = ET.fromstring(resp.content)
            except Exception as exc:  # noqa: BLE001 -- one failed search just drops that search
                print(f"skipping search {query}: {exc}")
                continue
            for item in list(root.iter("item"))[:per_query]:
                title = html.unescape(_clean(item.findtext("title")))
                link = _real_link((item.findtext("link") or "").strip())
                key = re.sub(r"\W", "", title)[:30]
                if not title or not link or link in seen_links or key in seen_titles or _NOT_FOR_KIDS.search(title):
                    continue
                source = next((html.unescape(c.text or "") for c in item if c.tag.lower().endswith("source")), "") or "인터넷 뉴스"
                source = re.sub(r"\s+on MSN$", "", source)
                try:
                    date = email.utils.parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
                except Exception:  # noqa: BLE001
                    date = ""
                if (date and date < oldest) or source.lower() in ("youtube", "tiktok", "instagram"):
                    continue
                seen_links.add(link)
                seen_titles.add(key)
                pool.append({"source": source, "title": title, "category": category, "date": date, "lang": lang,
                             "description": html.unescape(_clean(item.findtext("description")))[:400], "link": link})
    for category, source, url in DISCOVERY_FEEDS:
        oldest = (today - datetime.timedelta(days=MAX_AGE.get(category, MAX_AGE_DAYS))).isoformat()
        try:
            resp = requests.get(url, headers=_UA, timeout=20)
            resp.raise_for_status()
            items = list(ET.fromstring(resp.content).iter("item"))[:12]
        except Exception as exc:  # noqa: BLE001
            print(f"skipping feed {url}: {exc}")
            continue
        for item in items:
            title = html.unescape(_clean(item.findtext("title")))
            link = (item.findtext("link") or "").strip()
            key = re.sub(r"\W", "", title)[:30]
            if not title or not link or link in seen_links or key in seen_titles or _NOT_FOR_KIDS.search(title):
                continue
            try:
                date = email.utils.parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
            except Exception:  # noqa: BLE001
                date = ""
            if date and date < oldest:
                continue
            seen_links.add(link)
            seen_titles.add(key)
            pool.append({"source": source, "title": title, "category": category, "date": date, "lang": "en",
                         "description": html.unescape(_clean(item.findtext("description")))[:400], "link": link})
    mark_buzz(pool)
    print(f"collected {len(pool)} interest articles")
    return pool


def mark_buzz(pool: list[dict]) -> None:
    """How many other outlets report the same thing: a finding many outlets
    are writing about right now is the one people are talking about."""
    words = [_words(c["title"]) for c in pool]
    for i, c in enumerate(pool):
        others = {pool[j]["source"] for j in range(len(pool))
                  if j != i and pool[j]["source"] != c["source"] and len(words[i] & words[j]) >= 2}
        c["buzz"] = len(others)


_GENERIC = {"레고", "lego", "새로운", "신제품", "공개", "출시", "new", "sets", "set", "the", "and", "with", "for", "from",
            "this", "that", "your", "into", "will", "first", "바다", "해양", "놀이", "theme", "park", "ride",
            "scientists", "discover", "discovered", "discovery", "species", "study", "finds", "found", "researchers",
            "과학자", "과학자들", "발견", "신종", "연구", "연구진", "새로운", "밝혀"}


def _words(text: str) -> set[str]:
    words = {w.lower() for w in re.findall(r"[0-9A-Za-z가-힣]+", text or "")}
    return {w for w in words if len(w) >= (2 if re.search("[가-힣]", w) else 4) and w not in _GENERIC}


def same_story(title: str, told_titles: list[str]) -> bool:
    """Two or more telling words shared with something told recently means the
    same event ('레고랜드 크리스마스 선물…' vs '레고랜드 크리스마스 이벤트…')."""
    mine = _words(title)
    return any(len(mine & _words(t)) >= 2 for t in told_titles)
