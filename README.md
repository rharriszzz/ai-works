# Creative works about artificial intelligence

We seek songs, music videos, short films, drama, thoughtful satire and poetry that explore AI itself or relationships between humans and AI. We especially welcome works in which AI played a substantial creative role. Our starting points are *Working as Intended*, *Tell Me No* and *Hold Still*.

Include **iambic and dactylic poetry** in print, recitation, spoken word and song when its ideas, emotional force, humour or craft also illuminate these themes. Listen for the pleasure of a pattern and the freedom a poet or performer finds within it. Other meters and free verse remain welcome.

Start with [Who gets to say no?](reports/research.md), the first investigation dated 14 December 2026. It includes a short viewing route, close readings of three references, sources, open questions and a monitoring list.

- [What should I watch next?](prompts/what-to-watch-next.md) is a reusable prompt for ChatGPT. If GitHub access is available, ask ChatGPT to read that file in `rharriszzz/ai-works` and follow it.
- [Sixteen more works](reports/studies.md) have individual readings, credits and audience evidence.
- [The catalogue](reports/catalog.md) links 55 uploads with runtimes and dated engagement. Some have flashing imagery. Warnings are incomplete.
- [Method and handoff](METHOD.md) explains the strength and limits of each kind of evidence.
- [Structured records](data/works.json) and [discovery trails](data/trails.json) are the research data. The two generated indexes live in reports. The research essay is hand-written.

## Record a reaction

Tell the assistant the title and your reaction in ordinary conversation and ask to log it here. Or, from this folder, run a command like this with your own words.

```bash
python3 tools/catalog.py react "Tell Me No" "The moment with her sister stayed with me."
python3 tools/catalog.py find memory
python3 tools/catalog.py notes
```

Use the exact short title, full title or YouTube ID. Multiple reactions accumulate in **data/reactions.jsonl** with a UTC timestamp. You can edit or remove lines there. The file is local and ignored by Git, so keep a separate private backup if needed. No example was entered. There are no numerical ratings.

## Resume

1. Read the latest personal notes before choosing works. Preserve contradictions and distinguish song, argument, visuals and mood. Treat patterns across several notes as tentative. Try one close match and one contrasting work. Never treat an entry in the collection as an endorsement.
2. Search the local data first. Check the YouTube ID, then compare the underlying song, recording and edit. Append new records using the fields in an existing lead. Keep unknowns explicit. Keep upload credits separate from interpretation.
3. Run `python3 tools/catalog.py check` and `python3 tools/catalog.py render` with Python 3.10 or newer. Render rewrites only reports/catalog.md and reports/studies.md. Amend the dated essay manually or start a new one.
4. See [METHOD.md](METHOD.md) for optional metadata updates. Keep personal reactions, access files, media, comments and complete lyrics out of commits.

The [GitHub repository](https://github.com/rharriszzz/ai-works) is private. Personal reactions and private interest notes stay on the local machine.
