# Safety review: store launch texts (8 keys)

Checked each <lang>/final.json against en_new.json. Automated checks on all 23: valid JSON, exactly 8 keys, no – — ; ! (or fullwidth ！；), press_release_v_* without final full stop, no years or dates, get_demo_live has exactly 1 link with `<a href="{base}/#play">` unchanged. Manual check: meaning of every key.

Result: 23 pass. Blocks 0, fixes 0, notes 0.

Key points confirmed for all 23:
- *_ios keys: App Store (iPhone, iPad) is stated as available now, Google Play (Android) only as coming soon. No language presents Android or Google Play as live in an *_ios key.
- *_all keys: both stores stated as available now.
- No dates, time frames or extra promises added. "Very soon" style phrases (es "Muy pronto", tr "Çok yakında") and the "first" particle in zh get_demo_live ("先") are carried over from the live old version, not new claims.
- Brand names exact in Latin letters: Edgelings, App Store, Google Play, iPhone, iPad, Android. hr uses declined forms (App Storeu, Google Playu) with the brand unchanged, allowed by the brief. tr uses standard apostrophe suffixes (App Store'da, Google Play'de, iPad'de, Android'de), brand unchanged.
- ja "基本プレイ無料" (standard Japanese for free to play) matches the live wording.
- Nothing offensive.

## Per language
- de: pass
- es: pass
- es-419: pass
- fr: pass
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
- tr: pass
- uk: pass
- vi: pass
- hi: pass
- zh-Hans: pass
- zh-Hant: pass
