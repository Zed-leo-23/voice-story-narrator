"""Science-news RSS feeds from several outlets, merged into one candidate
pool. A feed that's down or malformed is skipped, not fatal -- one bad
outlet shouldn't cost the whole morning's narration.
"""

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


# 라온이가 좋아하는 세 가지. 매일 아침 뉴스는 이 안에서만 고른다.
INTERESTS = {
    "레고": ["레고 닌자고", "레고 드림즈", "레고 원피스", "레고 신제품", "레고랜드"],
    "바다": ["해양생물 발견", "바다 생물 신종", "고래 돌고래", "해양 환경 보호", "아쿠아리움 새로운"],
    "놀이": ["키즈카페 오픈", "키즈카페 새로운", "놀이공원 신규 어트랙션", "놀이기구 신규", "테마파크 개장"],
}
BING_RSS = "https://www.bing.com/news/search?q={q}&format=rss&setlang=ko&cc=KR"
# Never for a child's morning, whatever the picker says.
_NOT_FOR_KIDS = re.compile(r"사고|사망|숨져|숨진|부상|다쳐|추락|화재|폐사|멸종 위기|망가|오염|실적|주가|매출|영업이익|할인|경품|추첨|선거|의원|논란|소송|구속")


def _real_link(link: str) -> str:
    """Bing wraps each article link in a click-tracking URL; the article is in its url= part."""
    q = urllib.parse.parse_qs(urllib.parse.urlparse(link).query)
    return q.get("url", [link])[0]


def fetch_interest_candidates(per_query: int = 6) -> list[dict]:
    """News search for each interest keyword (Bing News RSS: no key needed,
    and each item carries a short lead). Older items are kept too -- the
    picker prefers recent ones and skips anything already told."""
    pool, seen_links, seen_titles = [], set(), set()
    for category, queries in INTERESTS.items():
        for query in queries:
            try:
                resp = requests.get(BING_RSS.format(q=urllib.parse.quote(query)), headers=_UA, timeout=20)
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
                seen_links.add(link)
                seen_titles.add(key)
                pool.append({"source": source, "title": title, "category": category, "date": date,
                             "description": html.unescape(_clean(item.findtext("description")))[:400], "link": link})
    print(f"collected {len(pool)} interest articles")
    return pool
