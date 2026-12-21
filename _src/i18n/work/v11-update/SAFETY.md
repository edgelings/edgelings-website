# Safety review, version 1.1 website texts

Scope: all 23 <lang>/final.json checked against en_new.json and <lang>/app_terms_v11.json.

Automated checks (script /tmp/safety_v11/auto.py), all languages: keys and order match en_new.json, placeholders and HTML exact, no dashes, semicolons or exclamation marks, brand names (Edgelings, App Store, Google Play, iPhone, iPad, Android, King Plum) present with the same count as English, numbers right (15, 10, 5, 6, 36, 3, 2,985 in the live number format of each language), tier names identical to the app, "Redeem a code", "Restore purchases" and "Mayor of the Meadow" identical to the app, no word for "free", dm_first, dm_tour and fact_worlds within the length limit. The only number differences are ja, zh-Hans and zh-Hant writing "1" for "a story chapter" (and ja "1つのワールドに" for "per world"), which is correct.

Manual read of every key in every language: no added promises, nothing offensive, meaning matches.

Counts: 0 block, 2 fix, 1 note. 21 languages pass outright.

## Results per language

- de: pass
- es: pass
- es-419: pass
- fr: pass, 1 note
  - world4_h "Glaces" (note): follows the app title "Capitaine des Glaces" as the brief asks, but as a standalone world name next to "Bonbons" it can read as "ice creams". Acceptable. Optional alternative "Banquise" only if the owner prefers clarity over matching the title.
- hi: pass
- hr: pass
- id: pass
- it: pass
- ja: pass
- ko: pass
- nl: pass
- pl: pass
- pt: pass
- pt-BR: pass
- ro: pass
- ru: pass
- sl: pass
- th: pass
- tr: 1 fix
  - worlds_story (fix): "King Plum tacını kenardan düşürdü" says King Plum dropped his crown himself. English says the crown fell (the app story says the wind blew it). Fix: "King Plum'ın tacı kenardan düştü ve 6 parçaya ayrıldı. Her dünyada 1 parça bulun."
- uk: 1 fix
  - worlds_lead and feat1_p (fix): "від світу Легкий до світу Шалений" ("from the world Easy to the world Crazy") presents the tier names as world names, which no world has. Fix as ru does: worlds_lead "Кожен світ має свою складність, від «Легкого» до «Шаленого». Пройдіть достатньо рівнів, щоб відкрити наступний." and feat1_p "6 світів, від «Легкого» до «Шаленого». Вода тече, лава рухається, а день змінюється ніччю за вашим годинником."
- vi: pass
- zh-Hans: pass
- zh-Hant: pass

## Fixes applied (lead)
- uk worlds_lead, feat1_p: applied as proposed.
- tr worlds_story: the proposed "King Plum'ın" adds a suffix, which the Turkish glossary forbids. Applied instead: "King Plum tacını kaybetti. Taç kenardan düştü ve 6 parçaya ayrıldı. Her dünyada 1 parça bulun." (King Plum lost his crown. The crown fell over the edge and broke into 6 pieces.)
- fr world4_h "Glaces": kept (matches the app title "Capitaine des Glaces").
