# Edgelings website: store launch texts (App Store live, Google Play later)

Work folder: /home/claude/upd2. The game is now live on the App Store (iPhone, iPad). Google Play (Android) follows in about 2 weeks. The website shows different texts depending on which stores are live. You translate 7 new texts, listed in en_new.json:
- *_ios: App Store live, Google Play coming soon. Shown now.
- *_all: both stores live. Shown after the Google Play launch.

Where they appear: band_p = short line in the closing banner of the home page. faq_release_a = answer to "When does Edgelings come out?". press_release_v = value in the press kit fact table, row "Release" (no full stop, like the current text). get_soon = line under "Get Edgelings" on the /get page.

Each language folder <lang>/ has task.json: for each new key, en_new, the English of the version used until now (en_old_version) and its live translation (current_old_version). Reuse the live wording, register and terms of the old version wherever the English allows. Also APP_GLOSSARY.md, app_terms.json and GLOSSARY_WEB.md: terms, register, quote style. CONTEXT_WEB.md has the website rules and earlier decisions; follow them.

Rules: no dashes (– or —), no semicolons, no exclamation marks, digits for numbers, brand names in Latin letters exactly: Edgelings, App Store, Google Play, iPhone, iPad, Android. Use the store names as the official badges in your language do (App Store and Google Play are never translated). "Out now" means available today: use the natural phrase a store page or game site in your language uses. Keep press_release_v without a final full stop.

## Roles and output files (per language)
- Translator: write <lang>/new.json with all 7 keys. Reply with 1 line per language: done, plus any doubt.
- Reviewer A or B (native, independent): read task.json, new.json and the glossaries. Write <lang>/review_A.json or review_B.json: {"<key>": {"ok": true|false, "proposed": "<full text if changed>", "why": "<short>"}} for all 7 keys. Do not edit new.json. Reviewer B does not read review_A.json. Reply with a short summary per language.
- Merge editor: read new.json and both reviews. Decide per key. Write <lang>/final.json with all 7 keys and <lang>/MERGE_LOG.md (1 line per decision: accepted, adapted or rejected, with reason). Verify: valid JSON, 7 keys, no forbidden punctuation, brand names exact. Reply with a short summary.
- Safety reviewer: check each final.json against en_new.json: same meaning and no more (App Store live now, Google Play only coming soon in *_ios, no dates or promises added), brand names exact, no forbidden punctuation, nothing offensive. Write /home/claude/upd2/SAFETY.md: per language "pass" or findings (key, issue, fix, severity block/fix/note). Reply with counts and every block in full.

## Added: 8th key get_demo_live
get_demo_live is the line under the store badges on the /get page once at least 1 store is live (it replaces "Until then, play ..."). Keep the HTML link exactly: <a href="{base}/#play">...</a> with {base} unchanged. Translators: add this key to the existing new.json (do not change the other 7 keys). Reviewers and merge editors: new.json and final.json have 8 keys.
Correction for the 8th key: reviewers of get_demo_live write it to separate files, review_A2.json and review_B2.json (only that key). Merge editors read review_A.json, review_B.json, review_A2.json and review_B2.json, and write final.json with all 8 keys.
Decision for Croatian: the live site declines store names ("na App Storeu i Google Playu"). Declined forms that keep the brand name unchanged are allowed in hr, for consistency with the live site.
