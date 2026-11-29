"""Science-news RSS feeds from several outlets, merged into one candidate
pool. A feed that's down or malformed is skipped, not fatal -- one bad
outlet shouldn't cost the whole morning's narration.
"""

import html
import re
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
    """The article's own paragraphs (동아사이언스 only), so the kids' version
    is written from the whole story, not just a two-line lead."""
    if article.get("source") != DONGA:
        return ""
    try:
        resp = requests.get(article["link"], headers=_UA, timeout=20)
        resp.raise_for_status()
    except Exception as exc:  # noqa: BLE001
        print(f"article body skipped: {exc}")
        return ""
    paras = [html.unescape(_clean(p)) for p in re.findall(r"<p[^>]*>(.*?)</p>", resp.text, re.S)]
    paras = [p for p in paras if len(p) > 40 and "{" not in p and "로그인" not in p]
    return " ".join(paras)[:max_chars]
