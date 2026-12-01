# Edgelings website: update of 19 texts (no "free", 3,000 levels, ads between levels)

Work folder: /home/claude/upd3. Source of truth for meaning: en_new.json. CONTEXT_WEB.md has the general website rules and earlier decisions; follow them.

3 changes drive this update:
1. **The word "free" is gone.** New marketing rule: the website never uses the word for "free" (gratis, kostenlos, gratuit, gratuito, besplatno, brezplačno, darmowy, ücretsiz, бесплатно, безкоштовно, miễn phí, 無料, 免费, 免費, 무료, ฟรี, मुफ़्त and any equivalent, including "free to play" phrases such as 基本プレイ無料). Not in any form, compound or idiom. Say what the English says instead: it costs nothing to download or play, no purchase is needed, or simply leave it out where the English leaves it out.
2. **3,000 levels** instead of 1,200 (2,995 more after the 5 demo levels). Use the local number format for 3,000 and 2,995 as the current translation does for 1,200 and 1,195.
3. **Ads:** there is no banner any more. A short ad plays between levels, once every 10 levels, never during a level. Remove ads takes away these ads between levels for good. Ads the player chooses to watch (for an extra slime or an extra try) stay available.

Other changes: "Free to play" removed from the banner lines (band_p, band_p_ios, band_p_all), the press kit line now says "Use it for coverage, reviews and videos", the FAQ question is now "What does Edgelings cost?".

Each language folder <lang>/ has:
- task.json: for each key, en_old, en_new and current (the live translation of en_old).
- APP_GLOSSARY.md, app_terms.json, GLOSSARY_WEB.md: terms, register and style. Keep the register, quote style for UI labels (for example Remove ads) and term choices of the current translation.

Rules (website style): no dashes (– or —), no semicolons, no exclamation marks, digits for numbers, brand names in Latin letters exactly: Edgelings, App Store, Google Play, iPhone, iPad, Android. Change only what the English change requires. Reuse the current translation's wording for unchanged parts. Keep meta_index_title short enough for a search result title. fact_* and short labels stay short.

## Roles and output files (per language)
- Translator: write <lang>/new.json with all 19 keys of task.json, in that order. Validate: valid JSON, 19 keys, no forbidden punctuation, no word for "free". Reply with 1 line per language: done, plus any doubt.
- Reviewer A or B (native, independent): read task.json, new.json and the glossaries. Write <lang>/review_A.json or review_B.json: {"<key>": {"ok": true|false, "proposed": "<full text if changed>", "why": "<short>"}} for all 19 keys. Do not edit new.json. Do not read the other reviewer's file. Reviewer A weighs meaning, precision, terms and grammar most. Reviewer B weighs natural sound, persuasion, tone, length and the SEO title and description most. Both check everything, including that no word for "free" remains. Reply with a short summary per language.
- Merge editor: read new.json and both reviews. Decide per key. Write <lang>/final.json with all 19 keys and <lang>/MERGE_LOG.md (1 line per decision: accepted, adapted or rejected, with reason). Verify: valid JSON, 19 keys, no forbidden punctuation, brand names exact, no word for "free". Reply with a short summary.
- Safety reviewer: check each final.json against en_new.json: same meaning and no more (no "free" in any form, no "no ads" promise, ads described as between levels once every 10 levels and never during a level, Remove ads removes only those ads, numbers 3,000 and 2,995 correct), brand names exact, no forbidden punctuation, nothing offensive. Write /home/claude/upd3/SAFETY.md: per language "pass" or findings (key, issue, fix, severity block/fix/note). Reply with counts and every block in full.
