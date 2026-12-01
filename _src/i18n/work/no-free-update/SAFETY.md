# Safety review: 19 updated texts, 23 languages

What I checked, for each <lang>/final.json against en_new.json:
- the word "free" in any form, and set phrases that stand in for "free of charge"
- no promise of "no ads"
- ads described as playing between levels, once every 10 levels, never during a level
- Remove ads takes away only those ads, and ads the player chooses to watch stay
- 3,000 and 2,995 are correct and use the local number format of the current translation
- brand names are exact
- no dashes, semicolons or exclamation marks
- nothing offensive

All 23 files are valid JSON with 19 keys in task order. All brand counts match English. No forbidden punctuation. No banner mention and no "no ads" promise. Every faq_ads_a carries the full ad model correctly. Numbers are correct and use the same local format as the current 1,200 and 1,195 in every language.

How I judged "free" phrases: a fixed formula that conventionally replaces the word "free" ("without fee", "without payment", "at no charge" in the legal or marketing sense) is a **fix**. A plain statement that something costs nothing, or that there is no download cost or fee, is acceptable, because it says what the English says.

Totals: block 0, fix 7, note 3. Pass: 18 languages. With findings: fr, hr, pl, sl, th.

## de
pass (press_price_v "Download ohne Kosten" says "without costs", a literal "no cost", accepted)

## es
pass ("sin coste" is literal, accepted)

## es-419
pass ("sin costo" is literal, accepted)

## fr
| key | issue | fix | severity |
|---|---|---|---|
| press_price_v | "Téléchargement sans frais, ..." uses "sans frais", the fixed formula for "free of charge" (as in "livraison sans frais") | Aucun coût de téléchargement, avec achats intégrés facultatifs et publicités | fix |

## hi
pass ("डाउनलोड करने का कोई शुल्क नहीं" means "no fee for downloading", literal, accepted)

## hr
| key | issue | fix | severity |
|---|---|---|---|
| press_price_v | "Preuzimanje bez naknade, ..." uses "bez naknade", the standard legal set phrase for "free of charge" | Preuzimanje ne košta ništa, uz neobavezne kupnje u aplikaciji i oglase | fix |
| faq_free_a | "se preuzima i igra bez ikakvih troškova" means "without any costs", a literal "costs nothing", not the "bez naknade" formula | none needed | note |

## id
pass ("Tanpa biaya unduh" and "tidak dikenai biaya apa pun" are literal, accepted)

## it
pass ("senza costi" is literal, accepted)

## ja
pass ("ダウンロード料金なし" means no download fee. 不要 in fact_free and demo_free means "not needed")

## ko
pass

## nl
pass ("zonder kosten" is literal, accepted)

## pl
| key | issue | fix | severity |
|---|---|---|---|
| press_price_v | "Pobieranie bez opłat, ..." uses "bez opłat", the fixed marketing formula for "free of charge" (as in "konto bez opłat") | Pobranie nic nie kosztuje, w aplikacji są opcjonalne zakupy i reklamy | fix |
| faq_free_a | "Edgelings można pobrać i grać w nie bez żadnych opłat." is the same formula, intensified | Pobranie Edgelings i granie w nie nic nie kosztuje. Gra wyświetla reklamy i oferuje opcjonalne zakupy, takie jak monety, „Pakiet startowy” i „Usuń reklamy”. Do ukończenia poziomu nigdy nie trzeba niczego kupować. | fix |

## pt
pass ("Sem custo" is literal, accepted)

## pt-BR
pass ("Sem custo" is literal, accepted)

## ro
pass ("fără cost" and "fără niciun cost" are literal, accepted)

## ru
pass

## sl
| key | issue | fix | severity |
|---|---|---|---|
| press_price_v | "Prenos brez plačila, ..." uses "brez plačila", the standard set phrase for "free of charge" | Prenos ne stane nič, z neobveznimi nakupi v aplikaciji in oglasi | fix |

## th
| key | issue | fix | severity |
|---|---|---|---|
| faq_free_a | "ดาวน์โหลดและเล่นได้โดยไม่เสียค่าใช้จ่าย" uses "โดยไม่เสียค่าใช้จ่าย", the formal fixed phrase for "free of charge" that Thai uses in place of ฟรี | Edgelings ดาวน์โหลดและเล่นได้โดยไม่ต้องจ่ายเงิน ในเกมมีโฆษณาและมีรายการให้ซื้อตามความสมัครใจ เช่น เหรียญ แพ็กเริ่มต้น และ "ลบโฆษณา" คุณไม่จำเป็นต้องซื้ออะไรเลยเพื่อผ่านด่าน | fix |
| press_price_v | "ดาวน์โหลดได้โดยไม่เสียค่าใช้จ่าย ..." uses the same fixed phrase | ไม่มีค่าดาวน์โหลด มีการซื้อในแอปตามความสมัครใจและมีโฆษณา | fix |

## tr
pass ("hiçbir ücret gerektirmez" and "İndirme ücreti yok" are literal, accepted)

## uk
pass

## vi
pass ("không tốn đồng nào" and "không tốn phí" are literal, accepted)

## zh-Hans
| key | issue | fix | severity |
|---|---|---|---|
| faq_free_a | "下载和游玩都不收取任何费用" means "no fee is charged", a literal statement and not 免费 | none needed. If the owner wants it stricter: Edgelings 下载和游玩都不花一分钱。 | note |

## zh-Hant
| key | issue | fix | severity |
|---|---|---|---|
| faq_free_a | "下載和遊玩都不收取任何費用" means "no fee is charged", a literal statement and not 免費 | none needed. If the owner wants it stricter: Edgelings 下載和遊玩都不用花一毛錢。 | note |
