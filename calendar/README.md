# Research calendar

[Open the private site](https://research-calendar-rh26.rharriszzz.chatgpt.site) · [Combined goals](../OBJECTIVES.md) · [Resume a conversation](../HANDOFF.md) · [Dated index](../data/digest.json)

Use **Recorded** to find what was in a digest. Use **Published** to find works by source date. The starting date is August 1, 2026, inclusive. Use the calendar to pick a day, select the displayed month or set both date fields. On a phone, tap the date range to expand it. **All dates** includes older publications. **Reset** restores the starting date and report view.

Search titles, topics, creators, credits, notes and source URLs. A slash focuses search. Choose **Recommendations** to see explicit selections. **Reports** opens the original notes, collections and the December 15 five-video route. Click an entry for its evidence, dates, sources and a link to that entry. A saved bookmark belongs to this browser. It conveys no reaction and never enters the Git repository. **Resume in ChatGPT** provides text to paste in a new chat with access to the private repository.

## Coverage through December 15, 2026

[Monthly counts, links and gaps](../reports/history/README.md) · [August recorded](https://research-calendar-rh26.rharriszzz.chatgpt.site/#recorded=2026-08) · [August published](https://research-calendar-rh26.rharriszzz.chatgpt.site/#published=2026-08)

The 343 entries include 282 from the documented history, of which 91 are explicit recommendations. The remaining 61 are [retrospective selections](../reports/history/retrospective-2026-12-15.md). These appear under **Published** and in the **Retrospective** filter. The **Recorded** view starts with the historical material. A month change filters results to the whole selected month. Use **All dates** to expand the interval. **Reports** also lists leads with no exact recommendation day. They appear separately in search results.

The calendar keeps New York dates for replies and reports, UTC dates for video uploads, premiere dates for plays and edition dates for poems. Research items retain the source date identified in the report, including submission or version dates where stated. A report can document an earlier claim that a later report corrected. Expand the entry to follow its history. See the [December 15 checkpoint](../reports/chatgpt-to-codex-2026-12-15.md) for the corrected Beal status.

## Add or recover a report

1. Save the source and the New York report date in a dated Markdown file under `reports/`. Keep distinct morning, afternoon and evening rounds if needed. Preserve earlier reports and link later corrections.
2. Add an object to `reports` in [digest.json](../data/digest.json) with `date`, `title`, `path` and lists of item IDs by role. The roles are `recommendations`, `updates`, `readings`, `references`, `studies` `leads`, `resources`, `corrections` and `retrospective`. A report can include `notes` keyed by its item IDs to record changes in context and corrections. For a monthly history in `reports/history/YYYY-MM.md`, index one report per documented New York date. Use `anchor` for an exceptional section heading. Store leads without a defensible date under `undated` with a title, summary and source path. The optional `route` lists selected video IDs in order. Each ID can occur in multiple reports and once per report apart from the route. A multi-day search displays an item under its latest matching date. Its detail view preserves the other reports.
3. Reuse the upload ID from [works.json](../data/works.json) or the URL from [poems.json](../data/poems.json) or [drama.json](../data/drama.json). For other material use a stable ID in `items` in the index. Include the subject tags, creator, format, short explanation, original URL and exact source date when known. Keep uncertainty explicit. For a film lead promoted to the full catalogue, use the same ID and remove the temporary item. Multi-subject records use one ID. When recovering an old recommendation, use the dated original report as evidence.
4. Update [HANDOFF.md](../HANDOFF.md) and [PROGRESS.md](../PROGRESS.md). Run the checks below. Keep private reactions, browsing history, credentials and media out of these inputs.

## Build and publish

From the repository root, use Python 3.10 or newer. The calendar build itself needs only the standard library. Listening tests also use NumPy and SciPy.

```sh
python3 tools/catalog.py check
python3 tools/catalog.py render
python3 tools/build_calendar.py
python3 -m unittest discover -s tools
node --check calendar/app.js
git diff --check
```

Open `calendar/dist/index.html` in Google Chrome. This self-contained file can be rebuilt offline. The build reads the four indexed JSON files and the three calendar templates. It checks that referenced reports exist. No GitHub token or external scripts are needed. The output is ignored by Git.

The hosted site is a private snapshot. Committing to GitHub alone does not update it. For a refresh, use the Sites skill to open the existing project `appgprj_6b21f187f23c8191b53498bb35efa1f7`. Preserve its owner-only access. Build to the Site checkout’s `dist/index.html` with `python3 tools/build_calendar.py --output /absolute/path/to/site/dist/index.html`. Check searches, cross-category results, mobile dates, sources, bookmarks and the prompt in Chrome. Publish the static output and verify deployment. Record the coverage date. No delivery schedule is configured by this project.
