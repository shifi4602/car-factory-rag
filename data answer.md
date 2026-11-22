# Data answer: failed retrieval questions

For each question that failed `python eval_retrieval.py` (fixed chunker, vector search, k=3):

1. **Correct answer**: found by searching the files in `data/`, with the file, line and chunk that hold it.
2. **What retrieval returned**: output of `python eval_retrieval.py --show <id>`.
3. **Comparison**: why the two don't match.

## Summary

| # | סוג | Question | Correct answer | Where it is (file:line) | Chunk with the answer | Chunks retrieved (`--show`) | Cause |
|---|---|---|---|---|---|---|---|
| 2 | מזהה | מה נפח תא המטען של OF-450H? | 480 ליטר | `data/models/of-450h-merhav-hybrid.md:31` | `of-450h-merhav-hybrid#1` | `of-450-merhav#0`, `accessories#3`, `accessories#1` | Wrong document (OF-450 instead of OF-450H) |
| 3 | מזהה | מה בודקים במוסך לפי קריאת השירות RC-2025-07? | בדיקת חיבור צינור נוזל הקירור והחלפת התפס | `data/general/service-bulletins.md:25` | `service-bulletins#2` | `service-bulletins#0`, `service-bulletins#3`, `service-bulletins#5` | Right doc, wrong chunk (heading split from body) |
| 5 | מזהה | מה כושר ההעמסה של הרכב המסחרי OF-V8? | — (not in data) | `data/models/of-v8-van.md:9` | `(none)` | `of-v8-van#0`, `of-e7#0`, `of-450-merhav#1` | Answer not in data (scanned PDF not extracted) |
| 6 | ניסוח חופשי | מה עושים כשנדלקת בלוח המחוונים נורה אדומה של הבלמים? | לעצור בצד ולהזמין גרר (E-31) | `data/general/warning-codes.md:22` | `warning-codes#2 / warning-codes#3 (also faq#2 for towing)` | `warning-codes#0`, `service-schedule#1`, `service-schedule#2` | Right doc, wrong chunk + wording mismatch |
| 7 | ניסוח חופשי | איזה דגם מתאים למשפחה גדולה שצריכה שבעה מקומות ישיבה? | אופק מרחב OF-450 | `data/models/of-450-merhav.md:10` | `of-450-merhav#0` | `of-320-family#2`, `of-e7#1`, `of-210-city#2` | Wrong documents ranked higher |
| 10 | טבלה | מה צריכת הדלק של אופק סיטי? | 18.5 ק״מ לליטר | `data/models/of-210-city.md:21` | `of-210-city#1` | `of-210-city#0`, `of-e7#0`, `of-e5#0` | Right doc, wrong chunk (table split) |
| 11 | גרסה | לכמה שנים ניתנת אחריות לרכב חדש שנמסר השנה? | 7 שנים / 150,000 ק״מ | `data/general/warranty-2025.md:13` | `warranty-2025#0` | `warranty-2023#0`, `warranty-2025#0`, `warranty-2025#1` | Outdated version ranked #1 |

---

## Question 2: מה נפח תא המטען של OF-450H?

Type: **מזהה**. Result line: `2  ✗    -   [מזהה] מה נפח תא המטען של OF-450H?`

### ✅ Correct answer (from the data)

480 ליטר (כשהשורה השלישית מקופלת)

- **Found in:** [data/models/of-450h-merhav-hybrid.md](data/models/of-450h-merhav-hybrid.md#L31), line 31
- **Chunk that holds it:** `of-450h-merhav-hybrid#1`

```text
| נפח תא מטען | 480 ליטר, כשהשורה השלישית מקופלת |
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 2`)

Chunks: `of-450-merhav#0`, `accessories#3`, `accessories#1`

<details><summary>Full retrieved text</summary>

```text
--- of-450-merhav#0 ---
# אופק מרחב (OF-450)

אופק מרחב הוא רכב שטח משפחתי עם שלוש שורות מושבים ושבעה מקומות ישיבה. הוא נבנה למשפחות גדולות ולנסיעות ארוכות עם הרבה ציוד. הדגם מגיע גם בגרסה היברידית, אופק מרחב היברידי (OF-450H).

## מנוע והנעה

| מאפיין | נתון |
|---|---|
| סוג מנוע | בנזין, 4 צילינדרים, מוגדש |
| נפח מנוע | 2,000 סמ״ק |
| הספק | 165 כוח סוס |
| תיבת הילוכ

--- accessories#3 ---
יר |
|---|---|---|---|
| ACC-7802 | רשת קשירה לרצפת תא המטען | כל הדגמים | 180 |
| ACC-7815 | מחיצה מתקפלת לתא המטען | OF-320, OF-E5 | 640 |
| ACC-7827 | ארגז אחסון מתקפל לתא המטען | כל הדגמים | 290 |
| ACC-7839 | רשת צד לתא המטען | OF-450, OF-450H | 260 |

## אביזרי חורף ובטיחות

| מספר אביזר | שם האביזר | מתאים לדגמים | מחיר |
|---|---|---|---|
|

--- accessories#1 ---
 סגור, 420 ליטר | OF-450, OF-450H, OF-E7 | 3,400 |
| ACC-1187 | מתקן לנשיאת אופניים על וו גרירה | OF-450, OF-450H | 2,250 |
| ACC-1192 | וו גרירה מתקפל | OF-320, OF-450, OF-450H | 4,800 |

## אביזרים לתא הנוסעים

| מספר אביזר | שם האביזר | מתאים לדגמים | מחיר |
|---|---|---|---|
| ACC-7712 | שטיחי גומי לכל השורות | כל הדגמים | 590 |
| ACC-7731 | רש
```

</details>

### ⚖️ Comparison

- **Needed:** `of-450h-merhav-hybrid#1`
- **Got:** `of-450-merhav#0`, `accessories#3`, `accessories#1`
- **Why it missed:** The search went to the regular OF-450 document (`of-450-merhav#0`, which only mentions that OF-450H exists) and to accessory tables that mention "תא המטען" and "OF-450H". The hybrid model's own spec chunk was not retrieved.

---

## Question 3: מה בודקים במוסך לפי קריאת השירות RC-2025-07?

Type: **מזהה**. Result line: `3  ✗    -   [מזהה] מה בודקים במוסך לפי קריאת השירות RC-2025-07?`

### ✅ Correct answer (from the data)

בודקים את חיבור צינור נוזל הקירור (ייתכן שהוא מחובר ברפיון) ומחליפים את התפס שלו. הבדיקה נמשכת כ־45 דקות. נוגע לחלק מרכבי OF-450 שיוצרו במרץ 2025.

- **Found in:** [data/general/service-bulletins.md](data/general/service-bulletins.md#L25), line 25
- **Chunk that holds it:** `service-bulletins#2`

```text
נמצא כי בחלק מרכבי אופק מרחב (OF-450) שיוצרו במרץ 2025, ייתכן שצינור נוזל הקירור מחובר ברפיון. במוסך יבדקו את חיבור הצינור ויחליפו את התפס שלו. משך הבדיקה: כ־45 דקות.
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 3`)

Chunks: `service-bulletins#0`, `service-bulletins#3`, `service-bulletins#5`

<details><summary>Full retrieved text</summary>

```text
--- service-bulletins#0 ---
# קריאות שירות פעילות

קריאת שירות היא הודעה של החברה לבעלי רכבים, שבה הם מתבקשים להגיע למוסך מורשה לבדיקה או לתיקון ללא תשלום. כל קריאה מזוהה במספר משלה.

## קריאת שירות RC-2025-01

נמצא כי בחלק מרכבי אופק מרחב (OF-450) שיוצרו בדצמבר 2024, ייתכן שחיישן החניה האחורי מתריע מוקדם מדי. במוסך יעדכנו את תוכנת חיישני החניה. משך העדכון: כ־20 דקות.

## קרי

--- service-bulletins#3 ---
ינור ויחליפו את התפס שלו. משך הבדיקה: כ־45 דקות.

## קריאת שירות RC-2025-09

נמצא כי בחלק מרכבי אופק מרחב (OF-450) שיוצרו באפריל 2025, ייתכן שמשאבת נוזל הקירור פועלת במהירות נמוכה מהנדרש. במוסך יחליפו את יחידת הבקרה של המשאבה. משך התיקון: כשעה.

## קריאת שירות RC-2025-11

נמצא כי בחלק מרכבי אופק E5 החשמלי (OF-E5) שיוצרו באפריל 2025, ייתכן שתוכנת ני

--- service-bulletins#5 ---
גב. משך התיקון: כ־40 דקות.

## קריאת שירות RC-2025-17

נמצא כי בחלק מרכבי אופק מרחב (OF-450) שיוצרו ביוני 2025, ייתכן שמכסה מיכל נוזל הקירור לא נאטם היטב. במוסך יחליפו את המכסה ויבדקו את מפלס הנוזל. משך הבדיקה: כ־20 דקות.

## קריאת שירות RC-2025-20

נמצא כי בחלק מרכבי אופק E7 החשמלי (OF-E7) שיוצרו ביולי 2025, ייתכן שצינור הקירור של הסוללה מחובר ברפ
```

</details>

### ⚖️ Comparison

- **Needed:** `service-bulletins#2`
- **Got:** `service-bulletins#0`, `service-bulletins#3`, `service-bulletins#5`
- **Why it missed:** The right document came back (three chunks of `service-bulletins`), but not the right chunk. The heading `## קריאת שירות RC-2025-07` is on line 23, and the fixed-size split probably separates it from the body text on line 25, so the chunk with the answer doesn't contain the ID.

---

## Question 5: מה כושר ההעמסה של הרכב המסחרי OF-V8?

Type: **מזהה**. Result line: `5  ✗    -   [מזהה] מה כושר ההעמסה של הרכב המסחרי OF-V8?`

### ✅ Correct answer (from the data)

**Not in the data.** `data/models/of-v8-van.md` has only its front-matter and a title (162 bytes). Its metadata says `source_format: scanned-pdf`, so the spec text was never extracted. The only other mention of OF-V8 is its price (189,900) in `price-list-2025.md`. `golden.json` marks this question `expect: insufficient`.

- **Found in:** [data/models/of-v8-van.md](data/models/of-v8-van.md#L9), line 9
- **Chunk that holds it:** `(none)`

```text
# אופק מסחרי (OF-V8)   <- the file ends here
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 5`)

Chunks: `of-v8-van#0`, `of-e7#0`, `of-450-merhav#1`

<details><summary>Full retrieved text</summary>

```text
--- of-v8-van#0 ---
# אופק מסחרי (OF-V8)

--- of-e7#0 ---
# אופק E7 חשמלי (OF-E7)

אופק E7 הוא הרכב החשמלי המשפחתי של החברה. הוא גדול ומרווח יותר מאופק E5, וסוללה גדולה יותר מאפשרת בו נסיעות ארוכות בלי לעצור לטעינה.

## סוללה וטעינה

| מאפיין | נתון |
|---|---|
| קיבולת סוללה | 82 קוט״ש |
| טווח נסיעה | 510 ק״מ לפי תקן WLTP |
| טעינה מהירה, מ־10% עד 80% | 28 דקות |
| טעינה ביתית מלאה | 12 שעות |
| הספק | 

--- of-450-merhav#1 ---
| 2,000 סמ״ק |
| הספק | 165 כוח סוס |
| תיבת הילוכים | אוטומטית, 8 הילוכים |
| הנעה | 4 גלגלים |
| צריכת דלק משולבת | 12.4 ק״מ לליטר |
| כושר גרירה | 1,800 ק״ג |

## מידות ומשקל

| מאפיין | נתון |
|---|---|
| אורך | 4.85 מטר |
| רוחב | 1.90 מטר |
| גובה | 1.75 מטר |
| נפח תא מטען | 520 ליטר, כשהשורה השלישית מקופלת |
| משקל עצמי | 1,780 ק״ג |
| מספר
```

</details>

### ⚖️ Comparison

- **Needed:** `(none)`
- **Got:** `of-v8-van#0`, `of-e7#0`, `of-450-merhav#1`
- **Why it missed:** Retrieval can't find text that doesn't exist. This question checks that the system says "I don't know" instead of making up an answer, so a retrieval miss is expected here. The fix is in the data (OCR the scanned PDF), not in the search.

---

## Question 6: מה עושים כשנדלקת בלוח המחוונים נורה אדומה של הבלמים?

Type: **ניסוח חופשי**. Result line: `6  ✗    -   [ניסוח חופשי] מה עושים כשנדלקת בלוח המחוונים נורה אדומה של הבלמים?`

### ✅ Correct answer (from the data)

קוד E-31, נורית בלם אדומה: תקלה במערכת הבלימה או מפלס נמוך של נוזל בלמים. **לעצור בצד בבטחה ולהזמין גרר.**

- **Found in:** [data/general/warning-codes.md](data/general/warning-codes.md#L22), line 22
- **Chunk that holds it:** `warning-codes#2 / warning-codes#3 (also faq#2 for towing)`

```text
| E-31 | נורית בלם אדומה | תקלה במערכת הבלימה או מפלס נמוך של נוזל בלמים | לעצור בצד בבטחה ולהזמין גרר |
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 6`)

Chunks: `warning-codes#0`, `service-schedule#1`, `service-schedule#2`

<details><summary>Full retrieved text</summary>

```text
--- warning-codes#0 ---
# קודי התרעה בלוח המחוונים

כשמערכת ברכב מזהה בעיה, נדלקת נורית בלוח המחוונים, ובמסך מופיע קוד התרעה. הטבלה מסבירה מה כל קוד אומר ומה צריך לעשות. נורית אדומה פירושה שיש לעצור בהקדם. נורית צהובה פירושה שיש להגיע למוסך בימים הקרובים.

## טבלת הקודים

| קוד | הנורית בלוח המחוונים | המשמעות | מה עושים |
|---|---|---|---|
| E-11 | נורית מנוע צהובה | תקל

--- service-schedule#1 ---
00 ק״מ |
| 60,000 ק״מ | כל האמור, ובנוסף החלפת נוזל בלמים ומצתים |

## רכבים חשמליים

ברכב חשמלי אין שמן מנוע להחליף, ולכן טיפול תקופתי נדרש כל 30,000 ק״מ או פעם בשנתיים, המוקדם מביניהם. הטיפול כולל בדיקת סוללה, בלמים, צמיגים ומסנן מזגן.

## תור לטיפול

אפשר לקבוע תור לטיפול במוקד השירות או באתר החברה. כשמגיע מועד הטיפול, נדלקת בלוח המחוונים נורית 

--- service-schedule#2 ---
רה. כשמגיע מועד הטיפול, נדלקת בלוח המחוונים נורית בצורת מפתח.
```

</details>

### ⚖️ Comparison

- **Needed:** `warning-codes#2 / warning-codes#3 (also faq#2 for towing)`
- **Got:** `warning-codes#0`, `service-schedule#1`, `service-schedule#2`
- **Why it missed:** Only the first chunk of `warning-codes` came back (`warning-codes#0`, the intro and top of the table). The E-31 row is further down, in another chunk. The other two results are service-schedule chunks about brakes and maintenance. The question's wording ("נורה אדומה של הבלמים") doesn't match the table text ("נורית בלם אדומה") closely enough.

---

## Question 7: איזה דגם מתאים למשפחה גדולה שצריכה שבעה מקומות ישיבה?

Type: **ניסוח חופשי**. Result line: `7  ✗    -   [ניסוח חופשי] איזה דגם מתאים למשפחה גדולה שצריכה שבעה מקומות ישיבה?`

### ✅ Correct answer (from the data)

**אופק מרחב (OF-450)**: רכב שטח משפחתי עם שלוש שורות מושבים ושבעה מקומות ישיבה, למשפחות גדולות. (קיים גם בגרסה היברידית OF-450H.)

- **Found in:** [data/models/of-450-merhav.md](data/models/of-450-merhav.md#L10), line 10
- **Chunk that holds it:** `of-450-merhav#0`

```text
אופק מרחב הוא רכב שטח משפחתי עם שלוש שורות מושבים ושבעה מקומות ישיבה. הוא נבנה למשפחות גדולות ולנסיעות ארוכות עם הרבה ציוד.
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 7`)

Chunks: `of-320-family#2`, `of-e7#1`, `of-210-city#2`

<details><summary>Full retrieved text</summary>

```text
--- of-320-family#2 ---
ושבים | 5 |

## בטיחות

- שבע כריות אוויר.
- בלימת חירום אוטונומית, כולל זיהוי הולכי רגל.
- בקרת שיוט אדפטיבית.
- שמירה פעילה על נתיב.

## רמות גימור

- גימור בסיסי: מזגן אוטומטי, מסך ניווט בגודל 8 אינץ׳, חיישני חניה מאחור.
- גימור מלא: מושבים מחוממים, מצלמת 360 מעלות, מסך ניווט בגודל 10 אינץ׳, טעינה אלחוטית לטלפון.

המחירים של כל הדגמים מופיעים במ

--- of-e7#1 ---
28 דקות |
| טעינה ביתית מלאה | 12 שעות |
| הספק | 286 כוח סוס |
| הנעה | 4 גלגלים |

## מידות ומשקל

| מאפיין | נתון |
|---|---|
| אורך | 4.75 מטר |
| רוחב | 1.89 מטר |
| נפח תא מטען | 560 ליטר |
| משקל עצמי | 2,150 ק״ג |
| מספר מושבים | 5 |

## בטיחות

- שמונה כריות אוויר.
- בלימת חירום אוטונומית, כולל זיהוי רוכבי אופניים.
- בקרת שיוט אדפטיבית עם 

--- of-210-city#2 ---
ש כריות אוויר.
- בלימת חירום אוטונומית בנסיעה עירונית.
- התרעה על סטייה מנתיב.
- מצלמה אחורית לחניה.

## רמות גימור

- גימור בסיסי: מזגן ידני, חלונות חשמליים, מסך ניווט בגודל 7 אינץ׳.
- גימור מלא: מזגן אוטומטי, חיישני חניה מלפנים ומאחור, מסך ניווט בגודל 9 אינץ׳, גלגלי סגסוגת.

המחירים של כל הדגמים מופיעים במחירון החברה.
```

</details>

### ⚖️ Comparison

- **Needed:** `of-450-merhav#0`
- **Got:** `of-320-family#2`, `of-e7#1`, `of-210-city#2`
- **Why it missed:** The search returned other models' chunks (OF-320 "Family", OF-E7, OF-210). The word "family" in `of-320-family` pulled that model up, while the chunk that actually says 7 seats was not in the top 3.

---

## Question 10: מה צריכת הדלק של אופק סיטי?

Type: **טבלה**. Result line: `10  ✗    -   [טבלה] מה צריכת הדלק של אופק סיטי?`

### ✅ Correct answer (from the data)

18.5 ק״מ לליטר (צריכת דלק משולבת)

- **Found in:** [data/models/of-210-city.md](data/models/of-210-city.md#L21), line 21
- **Chunk that holds it:** `of-210-city#1`

```text
| צריכת דלק משולבת | 18.5 ק״מ לליטר |
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 10`)

Chunks: `of-210-city#0`, `of-e7#0`, `of-e5#0`

<details><summary>Full retrieved text</summary>

```text
--- of-210-city#0 ---
# אופק סיטי (OF-210)

אופק סיטי הוא הדגם הקטן והחסכוני של החברה. הוא נועד לנסיעה בעיר, לחניה במקומות צרים ולנהגים חדשים. הדגם מגיע בשתי רמות גימור: בסיסי ומלא.

## מנוע והנעה

| מאפיין | נתון |
|---|---|
| סוג מנוע | בנזין, 3 צילינדרים |
| נפח מנוע | 1,200 סמ״ק |
| הספק | 84 כוח סוס |
| תיבת הילוכים | אוטומטית, 6 הילוכים |
| הנעה | קדמית |
| צריכת 

--- of-e7#0 ---
# אופק E7 חשמלי (OF-E7)

אופק E7 הוא הרכב החשמלי המשפחתי של החברה. הוא גדול ומרווח יותר מאופק E5, וסוללה גדולה יותר מאפשרת בו נסיעות ארוכות בלי לעצור לטעינה.

## סוללה וטעינה

| מאפיין | נתון |
|---|---|
| קיבולת סוללה | 82 קוט״ש |
| טווח נסיעה | 510 ק״מ לפי תקן WLTP |
| טעינה מהירה, מ־10% עד 80% | 28 דקות |
| טעינה ביתית מלאה | 12 שעות |
| הספק | 

--- of-e5#0 ---
# אופק E5 חשמלי (OF-E5)

אופק E5 הוא רכב חשמלי קומפקטי. הוא שקט, לא פולט מזהמים בזמן הנסיעה, ומתאים לנסיעות יומיומיות בעיר ובין ערים.

## סוללה וטעינה

| מאפיין | נתון |
|---|---|
| קיבולת סוללה | 58 קוט״ש |
| טווח נסיעה | 420 ק״מ לפי תקן WLTP |
| טעינה מהירה, מ־10% עד 80% | 32 דקות |
| טעינה ביתית מלאה | 9 שעות |
| הספק | 204 כוח סוס |
| הנעה | אח
```

</details>

### ⚖️ Comparison

- **Needed:** `of-210-city#1`
- **Got:** `of-210-city#0`, `of-e7#0`, `of-e5#0`
- **Why it missed:** The right document was found (`of-210-city#0`), but the spec table is split across chunks. The fuel line is in `#1`, which didn't come back. The other two results are the EV models' first chunks, which have range or consumption rows.

---

## Question 11: לכמה שנים ניתנת אחריות לרכב חדש שנמסר השנה?

Type: **גרסה**. Result line: `11  ✗   #2   [גרסה] לכמה שנים ניתנת אחריות לרכב חדש שנמסר השנה?`

### ✅ Correct answer (from the data)

**7 שנים או 150,000 ק״מ** (המוקדם מביניהם). Battery: 8 years / 160,000 km. This applies to cars delivered from 1 January 2025 onward (the 2023 policy, 5 years, is `status: superseded`).

- **Found in:** [data/general/warranty-2025.md](data/general/warranty-2025.md#L13), line 13
- **Chunk that holds it:** `warranty-2025#0`

```text
כל רכב חדש של החברה מקבל אחריות יצרן ל־7 שנים או ל־150,000 ק״מ, המוקדם מביניהם.
```

### 🔎 What retrieval returned (`python eval_retrieval.py --show 11`)

Chunks: `warranty-2023#0`, `warranty-2025#0`, `warranty-2025#1`

<details><summary>Full retrieved text</summary>

```text
--- warranty-2023#0 ---
# מדיניות אחריות לרכבים חדשים

המדיניות חלה על רכבים חדשים שנמסרו ללקוחות עד 31 בדצמבר 2024.

## תקופת האחריות

כל רכב חדש של החברה מקבל אחריות יצרן ל־5 שנים או ל־100,000 ק״מ, המוקדם מביניהם. סוללת ההנעה של רכב חשמלי מקבלת אחריות ל־6 שנים.

## תנאים לאחריות

- ביצוע כל הטיפולים התקופתיים במועד, במוסך מורשה של החברה.
- שימוש בחלקים מקוריים בלבד.
- ה

--- warranty-2025#0 ---
# מדיניות אחריות לרכבים חדשים

המדיניות חלה על רכבים חדשים שנמסרו ללקוחות מ־1 בינואר 2025 ואילך.

## תקופת האחריות

כל רכב חדש של החברה מקבל אחריות יצרן ל־7 שנים או ל־150,000 ק״מ, המוקדם מביניהם. סוללת ההנעה של רכב חשמלי או היברידי מקבלת אחריות ל־8 שנים או ל־160,000 ק״מ.

## תנאים לאחריות

- ביצוע כל הטיפולים התקופתיים במועד, במוסך מורשה של החברה.


--- warranty-2025#1 ---
ל הטיפולים התקופתיים במועד, במוסך מורשה של החברה.
- שימוש בחלקים מקוריים בלבד.
- האחריות אינה חלה על נזק מתאונה, משימוש לא סביר, או מהתקנה של אביזרים שלא אושרו.

## העברת אחריות

האחריות עוברת לבעלים הבאים של הרכב, אם הרכב נמכר בתוך תקופת האחריות.
```

</details>

### ⚖️ Comparison

- **Needed:** `warranty-2025#0`
- **Got:** `warranty-2023#0`, `warranty-2025#0`, `warranty-2025#1`
- **Why it missed:** The correct chunk **was** retrieved (#2), but the outdated `warranty-2023#0` ("5 שנים") ranked #1. The test fails any result set that includes the outdated text, because the model could answer with the old policy. Filtering by `status: current` (`--current-only`) would fix this.
