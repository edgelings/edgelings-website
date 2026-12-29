# Edgelings website: 3 text updates
Work folder /home/claude/v12. Edgelings is a mobile game: flick slimes across a table, stop near the edge, merge 2 of a kind. The website must match the current version of the game. 3 texts, in en_new.json:
- video_lead: 1 line above the trailer on the home page.
- press_content_v: value in the press kit fact table, row "Content". No final full stop.
- press_long3: 3rd paragraph of the long description in the press kit.
Each <lang>/task.json has: "task" (new English, old English, live translation of the old English) and "live_context" (live, approved translations of related texts). <lang>/GLOSSARY.md has the terms and the register of your language.
Rules: reuse the live wording wherever the English did not change. Take world names, "crown", "items", "leagues", "daily table" and number formats exactly as in live_context. King Plum stays in English, never declined, handled as in worlds_story. No dashes (– or —), semicolons or exclamation marks. Digits for numbers. Formal register as in the live texts. Never use the word for "free". It must read as if written by a native game copywriter.
Roles (work only on your languages, use your own temp folder for scripts):
- Translator: write <lang>/new.json, 3 keys.
- Reviewer A or B (native, independent): read task.json, GLOSSARY.md, new.json. Write <lang>/review_A.json or review_B.json: {"<key>": {"ok": true|false, "proposed": "<full text if changed>", "why": "<short>"}}. Do not edit new.json. B does not read review_A.json.
- Merge editor: decide per key, write <lang>/final.json (3 keys) and <lang>/MERGE_LOG.md (1 line per key).
- Safety reviewer: all 23 languages, final.json against en_new.json: same meaning, no more and no less, numbers 3,000 / 6 / 36 right, rules kept, nothing offensive. Write SAFETY.md. Edit nothing.
Reply briefly: only doubts, changes and problems.
