# LLM usage

Each significant use of an LLM tool: the tool, what we asked, and how we used or changed the answer.

| # | Date | Member | Tool | What we asked | How we used / changed the answer |
|---|---|---|---|---|---|
| 1 | 2026-11-25 | Vo Thai Thanh | Claude (Claude Code) | What kinds of questions fit this dataset; pitfalls (duplicate tracks across playlists, popularity = 0, old vs new songs) | TODO |
| 2 | 2026-11-25 | Vo Thai Thanh | Claude (Claude Code) | Example draft questions mapped to criteria D1-D6, and ML question ideas | TODO |
| 3 | 2026-11-25 | Vo Thai Thanh | Claude (Claude Code) | Ideas for a D1 question (merging a second dataset, e.g. Billboard Hot 100) | TODO |
| 4 | 2026-11-26 | Vo Thai Thanh | Claude (Claude Code) | Create the repository skeleton (folders, .gitignore, environment.yml, data download script, README/notebook templates with section headings only) | TODO |
| 5 | 2026-11-28 | Vo Thai Thanh | Antigravity (Gemini 4H / Claude Sonnet) | Build notebook code structure, suggest code patterns and analysis strategy for Q4 (song duration trends) and Q6 (genre classification ML) based on the agreed questions and preprocessing conventions in 01a/01b | Reviewed and adapted all suggested code: verified column names, genre_rule decisions, GroupKFold split strategy, Bootstrap CI implementation, permutation importance, and sensitivity checks match our data findings. Rewrote all markdown narrative (motivation, preprocessing notes, conclusions) in own words. |
