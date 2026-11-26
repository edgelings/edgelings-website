# Safety review: faq_phone_a, faq_data_a, faq_restore_a (23 languages)

Checked each <lang>/final.json against en_new.json and, for faq_restore_a, task.json en_new. Every file has all 3 keys. Checks: same meaning and nothing more, sign-in optional ("can sign in", "without signing in" kept), email only stored if the player signs in with Apple or Google, Apple tied to iPhone and iPad only, Google not limited to a platform, nothing promised beyond the English, HTML link `<a href="/privacy.html">...</a>` exact, no dash, semicolon or exclamation mark, brand names in Latin letters, Settings word exactly as in app_signin.json, no offensive wording.

Result: 21 pass, 2 fix, 0 block.

## Per language
- de: pass
- es: pass
- es-419: pass
- fr: pass
- hr: pass (inflected iPhoneu/iPadu matches live hr site usage)
- id: pass
- it: pass
- ja: pass (faq_restore_a changed サインイン to ログイン, matches the app and the other 2 keys, rest identical to current)
- ko: pass
- nl: pass
- pl: findings below
- pt: pass
- pt-BR: pass
- ro: pass (see Romanian judgement)
- ru: pass
- sl: findings below
- th: pass (faq_restore_a changed การลงชื่อเข้าใช้ to การเข้าสู่ระบบ, matches the app and the other 2 keys, rest identical to current)
- tr: pass
- uk: pass (no quotes around Налаштування is consistent with the uk current style, which also writes Прибрати рекламу without quotes)
- vi: pass
- hi: pass
- zh-Hans: pass (faq_restore_a identical to current)
- zh-Hant: pass

## Findings
- pl, faq_phone_a, severity fix. Issue: "na iPhonie i iPadzie" inflects the brand names. Site rule keeps "iPhone" and "iPad" unchanged, and the live pl site writes "Na iPhone i iPad". Fix: "a na iPhone i iPad także przez Apple" (or "a na urządzeniach iPhone i iPad także przez Apple"). Meaning is otherwise correct.
- sl, faq_phone_a, severity fix. Issue: "na iPhonu in iPadu" inflects the brand names. Live sl site writes "na napravah iPhone in iPad". Fix: "na napravah iPhone in iPad pa tudi z računom Apple". Meaning is otherwise correct.

## Romanian judgement: "conectare la cont"
Acceptable, pass. The app uses "Conectați-vă", so the conectare family is the right term, and replacing "autentificare" in faq_restore_a was allowed because it had to match the app and the other 2 keys. Adding "la cont" in "Fără conectare la cont" and "prin conectarea la cont" removes the reading "internet connection", which matters because the game plays offline. It adds no new fact and no promise, reads naturally, and the rest of faq_restore_a is identical to the current live text.
