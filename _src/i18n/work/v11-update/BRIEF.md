# Edgelings website: version 1.1 update texts

Work folder: /home/claude/v11. The game Edgelings got a big update (version 1.1). The website now shows it. You translate the texts in en_new.json (new keys and changed keys). Read CONTEXT_WEB.md first for the website rules and tone. Note 2 facts changed since CONTEXT_WEB.md was written: the game has 3,000 levels (not 1,200), and it is live on the App Store (Google Play follows soon).

## What is new in the game
- 6 worlds, 1 per tier: Meadow (Easy), Candy (Medium), Jungle (Hard), Ice (Extra Hard), Lava (Ultimate), Space (Crazy). The map of each world is alive: water flows, lava moves, day and night follow the phone's clock.
- Build your world: spots on each world's map where the player builds items (houses, shops, gardens, 36 per world) with coins and upgrades them in 3 steps. Built items give hearts. Hearts unlock rewards: nets, aim helpers, a story chapter, a world costume, a ranking title.
- Story: King Plum's crown fell over the edge and broke into 6 pieces, 1 per world.
- Costumes (the app calls them skins in some places): change how the slimes look. Titles: 1 per world (for example "Mayor of the Meadow"), shown next to the player name in the rankings.
- Challenge a friend: send today's daily table to a friend.
- Redeem a code: a button in the shop next to Restore purchases.
- The browser demo now has 15 levels: 10 in the Meadow, then level 1 of each of the other 5 worlds.

## Where the keys appear
- fact_worlds: short chip under the hero headline, next to "3,000 levels", "Daily table", "Plays offline". Keep it as short as those.
- worlds_h2, worlds_lead: heading and lead of a new section with 6 world cards. worldN_h is the world name, worldN_t the tier name, worldN_p 1 line under the card. worlds_story: 1 line under the 6 cards.
- feat*: feature cards (heading plus 1 to 2 lines).
- demo_*: the playable demo block. dm_first and dm_tour: 2 lines on the demo's own menu screen inside the game canvas, read together: "Play {n} levels in the Meadow" / "then visit 5 more worlds" (dm_tour starts lowercase in English because it continues the line above, follow what reads naturally in your language). Keep them short, the canvas is small.
- faq_*: questions and answers on the home page (also read by search engines and AI assistants).
- get_demo_live: line on the /get page.

## Consistency (most important)
- World names and tier names: use EXACTLY the app's words from app_terms.json where present (tier names Easy, Medium, Hard, Extra Hard, Ultimate, Crazy, and the world titles such as "Mayor of the Meadow"). For the world names Meadow, Candy, Jungle, Ice, Lava, Space: if app_terms.json has them use them, otherwise use the natural word for that place, matching how the app's title for that world names it (for example the word used in the "Mayor of the Meadow" title).
- In-app names: "Redeem a code", "Restore purchases", "shop", "costume"/"skin", "hearts", "net", "aim helper": use the app's terms from app_terms.json and APP_GLOSSARY.md.
- Each language folder has task.json: per key, the new English (en_new), the previous English (en_old_version, null for a new key) and its live translation (current_old_version). Where a key changed only a little (for example 5 levels to 15 levels), keep the live wording and change only what the English changed.
- Slime names Blip, Mossy, Sunny, Pomme, King Plum stay in English, never declined.

## Rules
No dashes (– or —), no semicolons, no exclamation marks, digits for numbers (3,000 in your language's number format, as the live texts write it). Brand names exactly: Edgelings, App Store, Google Play, iPhone, iPad, Android. Keep HTML and placeholders exactly ({n}, {base}, <a href="{base}/#play">...</a>). Formal "you" as in the live texts. Never use the word for "free" in new texts.

## Roles and output files (per language)
- Translator: write <lang>/new.json with all keys of en_new.json, same order (json.dump ensure_ascii=False, indent=1). Reply with 1 line per language: done, plus any doubt.
- Reviewer A or B (native, independent): read task.json, new.json, the glossaries and app_terms.json. Write <lang>/review_A.json or review_B.json: {"<key>": {"ok": true|false, "proposed": "<full text if changed>", "why": "<short>"}} for every key. Do not edit new.json. Reviewer B does not read review_A.json. Reply with a short summary per language.
- Merge editor: read new.json and both reviews. Decide per key. Write <lang>/final.json with all keys and <lang>/MERGE_LOG.md (1 line per decision: accepted, adapted or rejected, with reason). Verify: valid JSON, all keys, no forbidden punctuation, brand names, HTML and placeholders exact. Reply with a short summary.
- Safety reviewer: check each final.json against en_new.json: same meaning and no more (no added promises, numbers right: 3,000, 2,985, 15, 10, 5, 6, 36, 3), brand names exact, app terms consistent, no forbidden punctuation, nothing offensive. Write /home/claude/v11/SAFETY.md: per language "pass" or findings (key, issue, fix, severity block/fix/note). Reply with counts and every block in full.

## Added for reviewers and merge editors: the app's 1.1 terms
The translators did not have the app's version 1.1 strings. Each language folder now has app_terms_v11.json: the app's live translations (English key: translation) of the world titles (Mayor of the Meadow, Candy Baron, Jungle Chief, Ice Captain, Lava Lord, Star Admiral), the tier names, "Redeem a code", "Restore purchases", "Shop", "Skins", hearts, nets, aim helper, the story of the lost crown and more. These are the authority. Where new.json uses a different word for the same thing (for example the title, the Redeem button, skins or costume, hearts, the tier names), the app's word wins. World names (Meadow, Candy, Jungle, Ice, Lava, Space): take them from how the app's titles and story lines name each world where they do (for example the word for Meadow inside the title "Mayor of the Meadow", the word for Star or Space inside "Star Admiral" if natural), otherwise the reviewer's best natural choice. "Costume" in the English means what the app calls skins: use the app's word.

## Decisions for merge editors
- King Plum stays "King Plum" in English on the website in every language (as on the live site), even though the app's story text translates it. Do not switch to the app's form.
- App titles and button names (Mayor of the Meadow and the other titles, Redeem a code, Upgrade, hearts, skins, nets) must match app_terms_v11.json exactly, letter case included. These reviewer changes are accepted.
- World names: follow the reviewers where both agree. Where they disagree, prefer the form that matches the app title, unless it reads unnatural as a standalone world name. Write world names consistently in all keys of 1 language (same case and form in world*_h, demo_lead, dm_first, faq_browser_a).
- Keep dm_first and dm_tour short (small canvas).
