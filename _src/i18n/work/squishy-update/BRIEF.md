# Edgelings website: squishy update, 11 texts, 23 languages
Work folder /home/claude/sq. Edgelings is a mobile game: pull a slime back in a sling, flick it across a table, stop near the far edge, merge 2 of a kind, build a world. CONTEXT_WEB.md explains the site.
Goal: people who search on Google for a squishy game or a slime game in your country find the site and want to play. The texts must read as if a top native game studio wrote them, never as a list of keywords.
Each <lang>/task.json has: "english" (the 11 texts), "live_context" (live approved translations of related texts, with their English), "store_texts" (approved App Store and Google Play texts), "search_words" (what people in your country really type, measured on 30 December 2026). <lang>/GLOSSARY.md has the terms and the register.

## The 11 texts
- meta_index_title: Google title of the home page. Starts with "Edgelings: ". Sentence case (NOT every word capitalised). Must contain the local search word for squishy plus "slime" word plus "game" word if natural. Aim for 60 characters or fewer (Japanese, Korean, Chinese: 32 or fewer).
- meta_index_desc: Google description of the home page. Aim for 160 characters or fewer (CJK 80). Keep the feeling: soft, squishy, 1 table edge, a dare, "too far, and they are gone", satisfying game, iPhone, iPad and Android. Here "one" may stay a word.
- hero_lead: text under the headline on the home page. ONLY the adjective changes from "glossy" to "squishy" against live_context.hero_lead. Keep all the rest of the live text.
- meta_play_title, meta_play_desc: Google title and description of the new page /play, which holds the playable browser demo. Same length limits. Sentence case. Use the local words for "squishy game online" and "no download". The English word order is not important, the local search phrase is.
- play_h1 (page headline, short), play_lead (1 to 2 short sentences below it).
- play_about_h, play_about_p: short section below the demo. play_more_h, play_more_p: section with the store buttons.

## Rules
- Use the search word where it is grammatical and natural. Prefer it over the store wording when they differ. At most once per text. If a search word would be misleading (the toy itself instead of a game that feels like it), phrase it honestly ("like a squishy", "squishy feel").
- Never use the word for "free" or "no cost" in any form. Never mention ads, NeeDoh, dumplings, trading, or children. Do not address children.
- Facts: 15 levels in 6 worlds (demo), 3,000 levels in 6 worlds (full game), 3 times the points, 2 of a kind, a new table every day. Number format, "gold zone", "daily table", "merge", "world" exactly as in live_context and GLOSSARY.
- No dashes (– or —), no semicolons, no exclamation marks, no emojis. Digits for numbers. Register as in the live texts. "Edgelings", "iPhone", "iPad", "Android" stay as they are.

## Roles (work only on your languages, use your own temp folder for scripts)
- Translator: write <lang>/new.json, the 11 keys in the English order.
- Reviewer A or B (native, independent; A weighs meaning, grammar, terms; B weighs natural sound, persuasion, search value, length): read task.json, GLOSSARY.md, new.json. Write <lang>/review_A.json or review_B.json: {"<key>": {"ok": true|false, "proposed": "<full text if changed>", "why": "<short>"}}. Do not edit new.json. Do not read the other review.
- Merge editor: decide per key, write <lang>/final.json (11 keys, English order) and <lang>/MERGE_LOG.md (1 line per changed key).
- Safety reviewer: all 23 languages, final.json against english: same meaning, facts and numbers right, rules kept, nothing offensive or misleading, no double meaning. Write SAFETY.md. Edit nothing.
Run python3 /home/claude/sq/check.py <file> on every new.json and final.json. It must print ok.
Reply briefly: only doubts, important changes and problems.
