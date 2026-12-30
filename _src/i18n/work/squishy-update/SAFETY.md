# Safety review: final.json, 23 languages, 11 texts each

Scope: every text read against english, live_context and glossary. Scripts: check.py (all 23 ok), number comparison, search for words for free, ads, children, dumplings and brands (0 hits), hero_lead comparison with the live text.

## Must change (1)
- nl, meta_index_title: "Edgelings: squishy slime game, schiet slijmpjes en voeg ze samen". Reason: "samenvoegen" needs an object, "schiet slijmpjes en voeg samen" is incomplete. 64 characters, check.py ok.

## Optional (2)
- de, meta_index_desc: "Squishy Slimes und eine Tischkante. Schnippen, verschmelzen, stoppen. Wie nah trauen Sie sich? Zu weit, und sie sind weg. Satisfying Game für iPhone, iPad und Android." "Zu weit, und weg" is clipped. 167 characters against an aim of 160, within the tolerance of check.py.
- ko, meta_index_desc: "너무 가면 사라져요" to "끝을 넘어가면 사라져요", says what is crossed and matches hero_lead.

## Checked, no change
- Facts: 15 levels in 6 worlds, 3,000 levels in 6 worlds, 3 times, 2 of a kind are right in all 23. An added digit 1 in hi, id, vi, zh-Hans and zh-Hant is "a / one" as a digit, not a new fact.
- hero_lead: only the adjective changed in all 23 (ru and uk as a compound, pl with the word order Polish needs).
- sl: every word read. Case endings, aspect, clitic position and numbers are right.
- "Satisfying": no wording with a sexual or school grade sense (de, nl, ro, ja checked first).
- Merge words 合体 (ja), 合體 (zh-Hant), 합체 (ko), รวมร่าง (th) can carry a second sense in slang, but are the approved glossary terms and clear in a slime game.
- Dropped for length, meaning kept: "soft" in de and ro, "one" before the table edge in several languages.

Applied by the lead: nl meta_index_title, de and ko meta_index_desc.
