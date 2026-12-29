"""Collect public leads for a digest. No API keys, media downloads or calendar edits."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from html.parser import HTMLParser
import re
import sys
from time import monotonic
from urllib.parse import parse_qs, urljoin, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zoneinfo import ZoneInfo

from build_calendar import ROOT, assemble, load

NY = ZoneInfo("America/New_York")
SNAPSHOT = ROOT / "data" / "last-scan.tsv"
LIU_DAYS = ROOT / "data" / "liu-visits"
AZIMUTH = "https://johncarlosbaez.wordpress.com"
SUBJECTS = (
    "math.NT math.CO math.HO math.AP cs.CC quant-ph astro-ph.EP physics.flu-dyn "
    "cs.AI cs.CY cs.HC cs.CL gr-qc astro-ph.CO hep-ex hep-ph physics.atom-ph "
    "physics.optics cs.SD eess.AS astro-ph.HE astro-ph.SR astro-ph.GA astro-ph.IM "
    "physics.app-ph physics.plasm-ph physics.ins-det physics.acc-ph physics.chem-ph "
    "physics.class-ph physics.comp-ph hep-th hep-lat nucl-ex nucl-th math-ph "
    "cond-mat.dis-nn cond-mat.mes-hall cond-mat.mtrl-sci cond-mat.other "
    "cond-mat.quant-gas cond-mat.soft cond-mat.stat-mech cond-mat.str-el "
    "cond-mat.supr-con eess.SY eess.SP cs.ET cs.AR"
)
# These channels stay in video scans even after the recent-channel list turns over.
PINNED_CHANNELS = {
    "UCivA7_KLKWo43tFcCkFvydw": "Applied Science",
    "UCKxRARSpahF1Mt-2vbPug-g": "The Signal Path",
    "UC1yNl2E66ZzKApQdRuTQ4tw": "Sabine Hossenfelder",
    "UCxZd3YThMQKZZ49kqjOkyJg": "Sihun Lee",
}
HEXAGON_SUBJECTS = ("math.CO", "math.NT", "math-ph", "cond-mat.mtrl-sci",
                    "cond-mat.mes-hall", "cond-mat.supr-con", "physics.app-ph")
# Research, reporting and product announcements have different evidentiary roles.
# See reports/sources-2026-12-28.md before promoting a lead to the calendar.
APS = ("physics", "prl", "prx", "pra", "prb", "prd", "prapplied", "prmaterials",
       "prresearch", "prfluids", "prxquantum")
IEEE_TOC = {"Electron Devices": 16, "Electron Device Letters": 55,
            "Solid-State Circuits": 4, "Power Electronics": 63,
            "Photonics Technology Letters": 68}
TECH_FEEDS = {
    "Physics World": "https://physicsworld.com/feed/",
    "LIGO": "https://ligo.org/feed/",
    "IEEE Spectrum · Semiconductors": "https://spectrum.ieee.org/feeds/topic/semiconductors.rss",
    "Semiconductor Engineering": "https://semiengineering.com/feed/",
    "Semiconductor Digest": "https://www.semiconductor-digest.com/feed/",
    "EE Times": "https://www.eetimes.com/feed/",
    "eeNews Europe": "https://www.eenewseurope.com/en/feed/",
    "EDN": "https://www.edn.com/feed/",
    "All About Circuits": "https://www.allaboutcircuits.com/rss/",
    "Power Electronics News": "https://www.powerelectronicsnews.com/feed/",
    "STMicroelectronics": "https://newsroom.st.com/feed/",
    "Vishay": "https://ir.vishay.com/rss/news-releases.xml",
    "Raspberry Pi": "https://www.raspberrypi.com/news/feed/",
}


COMPOUND = "https://www.semiconductor-today.com/"


class CompoundHeadlines(HTMLParser):
    """Read dated article links from Semiconductor Today’s public front page."""

    def __init__(self):
        super().__init__()
        self.rows = []
        self.article = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            path = dict(attrs).get("href") or ""
            m = re.fullmatch(r"news_items/(20\d\d)/[a-z]{3}/[\w-]+-(\d{6})[a-z]?\.shtml", path)
            self.article = None
            if m:
                day = datetime.strptime(m[2], "%d%m%y")
                if str(day.year) == m[1]:
                    self.article = day, urljoin(COMPOUND, path), []

    def handle_data(self, data):
        if self.article:
            self.article[2].append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.article:
            day, link, parts = self.article
            self.article = None
            title = "".join(parts).strip()
            if title:
                # The index supplies a date only. Anchor at the start of the NY day.
                self.rows.append((day.replace(tzinfo=NY), link, title))


def claim_liu_day(folder, now):
    """Reserve the one manual Chrome check allowed per New York date."""
    folder.mkdir(parents=True, exist_ok=True)
    marker = folder / now.astimezone(NY).date().isoformat()
    try:
        marker.touch(exist_ok=False)
    except FileExistsError:
        return False
    return True


def feeds(works, channels):
    yield "John Baez · Azimuth", AZIMUTH + "/feed/"
    yield "John Baez · comments", AZIMUTH + "/comments/feed/"
    yield "Hexagon", "https://hexagonmath.org/rss/all"
    # The all-subject feed can roll past fifty papers in just a few hours.
    for code in HEXAGON_SUBJECTS:
        yield "Hexagon " + code, "https://hexagonmath.org/rss/" + code
    yield "OpenAI", "https://openai.com/news/rss.xml"
    yield "Google AI", "https://blog.google/technology/ai/rss/"
    for code in SUBJECTS.split():
        yield code, "https://rss.arxiv.org/rss/" + code
    for code in APS:
        yield "APS " + code, f"https://feeds.aps.org/rss/recent/{code}.xml"
    for name, journal in IEEE_TOC.items():
        yield "IEEE " + name, f"https://ieeexplore.ieee.org/rss/TOC{journal}.XML"
    yield from TECH_FEEDS.items()
    yield "Semiconductor Today", COMPOUND
    if not channels:
        return
    selected = PINNED_CHANNELS.copy()
    for work in reversed(works):
        channel = work["channel_url"].rsplit("/", 1)[-1]
        if re.fullmatch(r"UC[\w-]{22}", channel):
            selected.setdefault(channel, work["creator"])
            if len(selected) == len(PINNED_CHANNELS) + channels:
                break
    for channel, name in selected.items():
        yield name, "https://www.youtube.com/feeds/videos.xml?channel_id=" + channel


def identity(url):
    """Compare papers by repository and number, retaining their version separately."""
    p = urlsplit(url)
    host = (p.hostname or "").removeprefix("www.")
    path = p.path.rstrip("/")
    if host == urlsplit(AZIMUTH).hostname and re.fullmatch(r"comment-\d+", p.fragment):
        return (host, path, p.fragment), 0
    if host in {"doi.org", "dx.doi.org", "link.aps.org", "journals.aps.org"}:
        doi = re.search(r"/(10\.\d{4,9}/.+)", path)
        if doi:
            return ("doi", doi[1].lower()), 0
    if host in {"youtube.com", "youtu.be"}:
        key = parse_qs(p.query).get("v", [""])[0] or path.split("/")[-1]
        if re.fullmatch(r"[\w-]{11}", key):
            return ("video", key), 0
    if host in {"arxiv.org", "hexagonmath.org"}:
        m = re.fullmatch(r"/(?:(?:abs|pdf|html)/)?(\d{4}\.\d{4,5})(?:v(\d+))?(?:\.pdf)?", path)
        if m:
            return (host, m[1]), int(m[2] or 1)
    return (host, path, p.query), 0


def read_feed(xml, *, author=None):
    root = ElementTree.fromstring(xml)
    if root.tag.endswith("feed"):
        for entry in root.findall("{*}entry"):
            video = entry.findtext("{*}videoId")
            if not video:
                raise ValueError("missing video ID")
            stamp = datetime.fromisoformat(entry.findtext("{*}published").replace("Z", "+00:00"))
            yield stamp, "https://www.youtube.com/watch?v=" + video, entry.findtext("{*}title")
    elif root.tag in {"rss", "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}RDF"} and root.find("{*}channel") is not None:
        for item in root.findall(".//{*}item"):
            if author and item.findtext("{*}creator", "").strip() != author:
                continue
            link = item.findtext("{*}link", "").strip()
            if link.startswith(("http://link.aps.org/", "http://ieeexplore.ieee.org/",
                                "http://physics.aps.org/")):
                link = "https:" + link[5:]
            # arXiv's link omits the version. Its guid includes it.
            version = re.fullmatch(r"oai:arXiv.org:(\d{4}\.\d{4,5}v\d+)", item.findtext("guid", ""))
            if version:
                link = "https://arxiv.org/abs/" + version[1]
            title = unescape(item.findtext("{*}title", "")).strip()
            if link.startswith("https://ieeexplore.ieee.org/") and title in {
                    "Front Cover", "Back Cover", "Table of Contents", "Front Matter"}:
                continue
            # RSS 1.0 (APS) and some RSS 2.0 publishers use ISO Dublin Core dates.
            iso = item.findtext("{http://purl.org/dc/elements/1.1/}date")
            stamp = (datetime.fromisoformat(iso.strip().replace("Z", "+00:00"))
                     if iso else parsedate_to_datetime(item.findtext("pubDate").strip()))
            yield stamp, link, re.sub(r"</?(?:span|sub|sup|i|b|em)(?: [^>]*)?>", "", title) if iso else title
    else:
        raise ValueError("unexpected feed format")


def fetch(source):
    name, url = source
    start = monotonic()
    try:
        headers = {"User-Agent": "AI-Works digest reader/1.0"}
        if name in TECH_FEEDS:
            headers["Accept"] = "application/rss+xml, application/xml, text/xml, */*"
        with urlopen(Request(url, headers=headers), timeout=12) as r:
            if url == COMPOUND:
                parser = CompoundHeadlines()
                parser.feed(r.read().decode("utf-8"))
                parser.close()
                rows = parser.rows
                if not rows:
                    raise ValueError("no dated Semiconductor Today headlines")
            else:
                author = "John Baez" if url == AZIMUTH + "/comments/feed/" else None
                rows = list(read_feed(r.read(), author=author))
        if any(not t.tzinfo or not u or not title for t, u, title in rows):
            raise ValueError("incomplete feed entry")
        return name, rows, None, monotonic() - start
    except Exception as exc:
        return name, [], str(exc), monotonic() - start


def compare(rows, recorded, since, now):
    known = {}
    for url in recorded:
        key, v = identity(url)
        known[key] = max(v, known.get(key, 0))
    unique = {}
    for stamp, url, title, name in rows:
        if not since <= stamp <= now:
            continue
        key, version = identity(url)
        if version <= known.get(key, -1):
            continue
        kind = "check version" if key in known else "lead"
        row = (version, stamp, url, " ".join(title.split()), name, kind)
        if key not in unique or row[:2] > unique[key][:2]:
            unique[key] = row
    return sorted(unique.values(), key=lambda r: r[1], reverse=True)


def changes(lines, path, complete, *, keep_arxiv=False):
    """Keep the previous snapshot on failure. Match by title and versioned URL."""
    def signature(line):
        return tuple(line.split("\t")[-2:])

    old = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    seen = {signature(line) for line in old}
    if complete:
        temp = path.with_suffix(".tsv.tmp")
        # At midnight the whole arXiv batch can briefly return valid, empty RSS.
        # Keep its previous comparison set without showing stale results.
        saved = list(lines)
        if keep_arxiv:
            saved.extend(line for line in old
                         if line.split("\t")[-1].startswith("https://arxiv.org/abs/"))
        temp.write_text("".join(line + "\n" for line in saved), encoding="utf-8")
        temp.replace(path)
    return [line for line in lines if signature(line) not in seen]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--hours", type=int, default=48)
    parser.add_argument("--channels", type=int, default=20, help="recent channels in addition to pinned channels (0 disables YouTube)")
    parser.add_argument("--match", type=re.compile, help="regular expression on the displayed line")
    parser.add_argument("--changes", action="store_true",
                        help="show changes since last --changes and refresh the local snapshot")
    parser.add_argument("--claim-liu", action="store_true",
                        help="reserve today's manual Liu visit and exit without fetching any feeds")
    args = parser.parse_args()
    if args.claim_liu:
        if claim_liu_day(LIU_DAYS, datetime.now(timezone.utc)):
            print("Reserved one Chrome visit. Read the full list once and select ★★★ locally.")
        else:
            print("Skip Jihao Liu's site. Today's New York visit is already recorded.")
        return 0
    if args.hours <= 0 or args.channels < 0:
        parser.error("use positive hours and nonnegative channel count")
    recorded = [i["url"] for i in assemble(load("digest"))["items"] if i.get("url")]
    start = monotonic()
    rows, failures, elapsed = [], [], []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for name, entries, error, seconds in pool.map(fetch, feeds(load("works"), args.channels)):
            elapsed.append(seconds)
            if error:
                failures.append(name)
                print(f"Check manually — {name} — {error}", file=sys.stderr)
            rows.extend((*row, name) for row in entries)
    empty_arxiv = set(SUBJECTS.split()).isdisjoint(row[-1] for row in rows)
    if empty_arxiv:
        print("No arXiv entries returned. Check the dated listings separately.", file=sys.stderr)
    now = datetime.now(timezone.utc)
    results = compare(rows, recorded, now - timedelta(hours=args.hours), now)

    def shown_date(stamp, name):
        return stamp.astimezone(NY).strftime("%Y-%m-%d" if name == "Semiconductor Today" else "%Y-%m-%d %H:%M")

    lines = [f"{shown_date(stamp, name)}\t{kind}\t{name}\t{title}\t{url}"
             for _, stamp, url, title, name, kind in results]
    if args.changes:
        lines = changes(lines, SNAPSHOT, not failures, keep_arxiv=empty_arxiv)
    if args.match:
        lines = [line for line in lines if args.match.search(line)]
    for line in lines:
        print(line)
    print(f"{len(elapsed)-len(failures)}/{len(elapsed)} feeds, {len(rows)} rows, "
          f"{len(results)} candidates, {len(lines)} shown. {monotonic()-start:.2f}s elapsed, "
          f"{sum(elapsed):.2f}s summed request time. Feed dates in New York.", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
