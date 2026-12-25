"""Collect public leads for a digest. No API keys, media downloads or calendar edits."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import re
import sys
from time import monotonic
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zoneinfo import ZoneInfo

from build_calendar import ROOT, assemble, load

NY = ZoneInfo("America/New_York")
SNAPSHOT = ROOT / "data" / "last-scan.tsv"
SUBJECTS = (
    "math.NT math.CO math.HO math.AP cs.CC quant-ph astro-ph.EP physics.flu-dyn "
    "cs.AI cs.CY cs.HC cs.CL gr-qc astro-ph.CO hep-ex hep-ph physics.atom-ph "
    "physics.optics cond-mat.quant-gas cond-mat.str-el cs.SD eess.AS"
)
# These channels stay in video scans even after the recent-channel list turns over.
PINNED_CHANNELS = {
    "UC1yNl2E66ZzKApQdRuTQ4tw": "Sabine Hossenfelder",
    "UCxZd3YThMQKZZ49kqjOkyJg": "Sihun Lee",
}
HEXAGON_SUBJECTS = ("math.CO", "math.NT", "math-ph")


def feeds(works, channels):
    yield "Hexagon", "https://hexagonmath.org/rss/all"
    # The all-subject feed can roll past fifty papers in just a few hours.
    for code in HEXAGON_SUBJECTS:
        yield "Hexagon " + code, "https://hexagonmath.org/rss/" + code
    yield "OpenAI", "https://openai.com/news/rss.xml"
    yield "Google AI", "https://blog.google/technology/ai/rss/"
    for code in SUBJECTS.split():
        yield code, "https://rss.arxiv.org/rss/" + code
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
    if host in {"youtube.com", "youtu.be"}:
        key = parse_qs(p.query).get("v", [""])[0] or path.split("/")[-1]
        if re.fullmatch(r"[\w-]{11}", key):
            return ("video", key), 0
    if host in {"arxiv.org", "hexagonmath.org"}:
        m = re.fullmatch(r"/(?:(?:abs|pdf|html)/)?(\d{4}\.\d{4,5})(?:v(\d+))?(?:\.pdf)?", path)
        if m:
            return (host, m[1]), int(m[2] or 1)
    return (host, path, p.query), 0


def read_feed(xml):
    root = ElementTree.fromstring(xml)
    if root.tag.endswith("feed"):
        for entry in root.findall("{*}entry"):
            video = entry.findtext("{*}videoId")
            if not video:
                raise ValueError("missing video ID")
            stamp = datetime.fromisoformat(entry.findtext("{*}published").replace("Z", "+00:00"))
            yield stamp, "https://www.youtube.com/watch?v=" + video, entry.findtext("{*}title")
    elif root.tag == "rss" and root.find("channel") is not None:
        for item in root.iter("item"):
            link = item.findtext("link")
            # arXiv's link omits the version. Its guid includes it.
            version = re.fullmatch(r"oai:arXiv.org:(\d{4}\.\d{4,5}v\d+)", item.findtext("guid", ""))
            if version:
                link = "https://arxiv.org/abs/" + version[1]
            yield parsedate_to_datetime(item.findtext("pubDate")), link, item.findtext("title")
    else:
        raise ValueError("unexpected feed format")


def fetch(source):
    name, url = source
    start = monotonic()
    try:
        with urlopen(Request(url, headers={"User-Agent": "AI-Works digest reader/1.0"}), timeout=12) as r:
            rows = list(read_feed(r.read()))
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
    args = parser.parse_args()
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
    lines = [f"{stamp.astimezone(NY):%Y-%m-%d %H:%M}\t{kind}\t{name}\t{title}\t{url}"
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
