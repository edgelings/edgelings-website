# Edgelings website: update of 2 FAQ texts (sign-in is now live)

Work folder: /home/claude/upd. Source of truth for meaning: en_new.json. CONTEXT_WEB.md has the general website rules and earlier decisions; follow them.

Sign-in with Google (Android, iPhone, iPad) and Apple (iPhone, iPad) is now live in the app. Two FAQ answers change:
- faq_phone_a: no longer says sign-in "is coming". It says where to sign in (Settings) and how to get the game back on a new phone.
- faq_data_a: one sentence added: if you sign in with Apple or Google, the email address is also stored.

Each language folder <lang>/ has:
- task.json: for each key, en_old, en_new and current (the live translation of en_old).
- app_signin.json: the app's exact texts for Settings and the sign-in buttons. Use the word for Settings exactly as there. If you name sign-in, keep it consistent with the app's wording.
- APP_GLOSSARY.md, app_terms.json, GLOSSARY_WEB.md: terms, register and style. Keep the register, quote style for UI labels and term choices of the current translation.

Rules (from the website style): no dashes (– or —), no semicolons, no exclamation marks, digits for numbers, keep HTML exactly (<a href="/privacy.html">...</a> unchanged), keep brand names (Edgelings, Google, Apple, iPhone, iPad) in Latin letters. Change only what the English change requires. Reuse the current translation's wording for the unchanged sentences.

## Roles and output files (per language)
- Translator: write <lang>/new.json with the 2 keys and your translation. Then reply with 1 line per language: done, plus any doubt.
- Reviewer A or B (native reviewer, independent): read task.json, new.json and the glossaries. Write <lang>/review_A.json or review_B.json: {"<key>": {"ok": true|false, "proposed": "<full text if changed>", "why": "<short>"}}. Do not edit new.json. Reply with a short summary per language.
- Merge editor: read new.json, review_A.json, review_B.json. Decide per key. Write <lang>/final.json with the 2 keys and <lang>/MERGE_LOG.md (1 line per decision: accepted, adapted or rejected, with reason). Reply with a short summary.
- Safety reviewer: for each assigned language, check final.json against en_new.json: same meaning and no more (in particular: sign-in optional, email only if signed in, nothing promised beyond the English), HTML and link unchanged, no forbidden punctuation, no offensive wording. Write /home/claude/upd/SAFETY.md with per language "pass" or findings (key, issue, fix, severity block/fix/note). Reply with the counts and every block in full.

## Added after translation
task.json and new.json now also hold faq_restore_a. Its English did not change. In new.json it is the current live text. Reviewers and merge editors: change it only if the word for sign in must match the wording chosen in the other 2 keys and the app. Otherwise keep it exactly as it is. final.json must contain all 3 keys.
