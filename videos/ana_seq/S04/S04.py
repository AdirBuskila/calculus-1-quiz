# -*- coding: utf-8 -*-
"""S04 · חסומה כפול אפס וכלל הסנדוויץ' — video script (build: tools/video/vid.py S04).

Source: courses/ana_seq/C04.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}):
lim (3n^2 + n cos(n^2))/(n^2+1) = 3 (split into a rational part -> 3 and bounded-times-zero, then the same by a
sandwich). The bank's bounded-times-zero items are quiz/boss ids (20A-A-Q2a, 22A-A-Q2a) and 19A-A-Q2a (root sandwich)
is a boss id; no free item fits.
Worked examples: (n+1)cos(n!)/(n^2+3) -> 0 (bounded times zero) and the n-th root of n^2 + 2^n -> 2 (sandwich from
n = 4 on, since n^2 <= 2^n there). Avoided on purpose: every C04 quiz item (n sin n/(n^2+1), root of 5^n+4^n,
the sum of n/(n^2+k), 20A-A-Q2a, the bounds n/(n+1) <= b_n <= (n+2)/n) and the lesson's root of 2^n+3^n.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True)
lim = lambda e: sp.limit(e, n, sp.oo)

# ---------------------------------------------------------------- example 1: bounded times zero
assert lim((n + 1) / (n**2 + 3)) == 0
# |(n+1)cos(n!)/(n^2+3)| <= (n+1)/(n^2+3): checked numerically for many n
for k in range(1, 40):
    v = (k + 1) * sp.cos(sp.factorial(k)) / (k**2 + 3)
    assert abs(float(v)) <= float(sp.Rational(k + 1, k**2 + 3)) + 1e-15

# ---------------------------------------------------------------- example 2: n-th root of n^2 + 2^n
assert all(k**2 <= 2**k for k in range(4, 200)) and 3**2 > 2**3          # n^2 <= 2^n from n = 4 on (not at n = 3)
assert lim(2 * 2**(1 / n)) == 2
for k in range(4, 60):
    r = (k**2 + 2**k) ** (1 / k)
    assert 2 - 1e-12 <= r <= 2 * 2 ** (1 / k) + 1e-12

# ---------------------------------------------------------------- exam (original)
R = 3 * n**2 / (n**2 + 1)
T = n / (n**2 + 1)
assert lim(R) == 3 and lim(T) == 0
low, high = (3 * n**2 - n) / (n**2 + 1), (3 * n**2 + n) / (n**2 + 1)
assert lim(low) == 3 and lim(high) == 3
for k in range(1, 60):
    v = (3 * k**2 + k * sp.cos(k**2)) / (k**2 + 1)
    assert float(low.subs(n, k)) - 1e-12 <= float(v) <= float(high.subs(n, k)) + 1e-12

title = Scene("title", "", [
    P("בסרטון הזה נחשב גבולות שאריתמטיקה לבדה לא פותרת."),
    P("נכיר שני כלים: חסומה כפול סדרה ששואפת לאפס, וכלל הסנדוויץ'."),
    P("ובסוף נפתור שאלה בסגנון מבחן, בשתי הדרכים.", hold=0.4),
], stage='<div class="kicker">S04 · מבוא לאנליזה: סדרות וגבולות</div><h1>חסומה כפול אפס וסנדוויץ\'</h1>'
         '<p>לחשב גבולות בעזרת \'חסומה כפול שואפת ל-0\' ובעזרת כלל הסנדוויץ\'.</p>',
   layout="title")

idea = Scene("idea", "שני הכלים", [
    P("כלי ראשון: אם סדרה אחת שואפת לאפס, והשנייה חסומה, המכפלה שואפת לאפס.", do=show("i-0")),
    P("למה? כי הערך המוחלט של המכפלה קטן או שווה לחסם, כפול הסדרה ששואפת לאפס.", do=show("i-1")),
    P("וזה עובד גם כשלסדרה החסומה אין גבול בכלל, כמו סינוס או קוסינוס של משהו.", do=show("i-r")),
    P("כלי שני, כלל הסנדוויץ': סדרה שכלואה בין שתי סדרות.", do=show("i-2")),
    P("אם שתי הסדרות החיצוניות שואפות לאותו גבול, גם הסדרה שבאמצע שואפת אליו.", do=show("i-3")),
    P("ומספיק שהכליאה מתקיימת מאֶן מסוים והלאה. ההתחלה לא משנה גבול.", do=show("i-s"), hold=0.4),
], stage=w.eqs("i", ["$a_n\\to0,\\ \\ |b_n|\\le M\\ \\Rightarrow\\ a_nb_n\\to0$",
                      "$|a_nb_n|\\le M|a_n|\\to0$",
                      "$a_n\\le b_n\\le c_n\\quad(n\\ge N)$",
                      "$a_n\\to L,\\ c_n\\to L\\ \\Rightarrow\\ b_n\\to L$"], size=40, gap=28),
   panel=st.card("i-r", "rule", "🔑 לחסומה לא צריך להיות גבול")
         + st.card("i-s", "rule", "🔑 מספיק מ-$N$ מסוים והלאה"))

ex1 = Scene("ex1", "חסומה כפול אפס", [
    P("דוגמה: אֶן ועוד אחת, כפול קוסינוס של אֶן עצרת, חלקי אֶן בריבוע ועוד שלוש.", do=show("a-0")),
    P("לקוסינוס של אֶן עצרת אין גבול. הערכים שלו קופצים בלי סדר."),
    P("לכן מפרקים: קוסינוס כלשהו תמיד בין מינוס אחת לאחת. זו הסדרה החסומה.", do=show("a-1")),
    P("והשבר אֶן ועוד אחת חלקי אֶן בריבוע ועוד שלוש: מעלת המכנה גבוהה, מחלקים באֶן בריבוע, והוא שואף לאפס.",
      do=show("a-2")),
    P("חסומה כפול שואפת לאפס: הגבול אפס.", do=show("a-3")),
    P("המלכודת: לכתוב שהגבול הוא אפס כפול הגבול של הקוסינוס. אין לו גבול, ולכן אריתמטיקה לא עובדת כאן.",
      do=show("a-t"), hold=0.4),
], stage=w.eqs("a", ["$\\dfrac{(n+1)\\cos(n!)}{n^2+3}$",
                      "$|\\cos(n!)|\\le1$",
                      "$\\dfrac{n+1}{n^2+3}=\\dfrac{\\frac1n+\\frac{1}{n^2}}{1+\\frac{3}{n^2}}\\to0$",
                      "$\\Rightarrow\\ \\dfrac{n+1}{n^2+3}\\cdot\\cos(n!)\\to0$"], size=36, gap=18),
   panel=st.card("a-t", "trap", "⚠️ ל-$\\cos(n!)$ אין גבול: לא כופלים גבולות"))

ex2 = Scene("ex2", "סנדוויץ'", [
    P("דוגמה לסנדוויץ': השורש מסדר אֶן של, אֶן בריבוע ועוד שתיים בחזקת אֶן.", do=show("b-0")),
    P("מי גדל מהר יותר? שתיים בחזקת אֶן. ומאֶן שווה ארבע והלאה, אֶן בריבוע קטן או שווה לו.", do=show("b-1")),
    P("שימו לב שבאֶן שווה שלוש זה לא נכון: תשע גדול משמונה. לכן הכליאה רק מארבע והלאה.", do=show("b-2")),
    P("מלמטה: מורידים את אֶן בריבוע. השורש מסדר אֶן של שתיים בחזקת אֶן הוא שתיים.", do=show("b-3")),
    P("מלמעלה: מחליפים את אֶן בריבוע בשתיים בחזקת אֶן, ומקבלים שתיים כפול השורש מסדר אֶן של שתיים.",
      do=show("b-4")),
    P("השורש מסדר אֶן של שתיים שואף לאחת. שני הצדדים שואפים לשתיים.", do=show("b-5")),
    P("ולכן לפי הסנדוויץ', הגבול הוא שתיים.", do=show("b-r"), hold=0.4),
], stage=w.eqs("b", ["$\\sqrt[n]{n^2+2^n}$",
                      "$n^2\\le2^n\\quad(n\\ge4)$",
                      "$n=3:\\ 9&gt;8$",
                      "$2=\\sqrt[n]{2^n}\\le\\sqrt[n]{n^2+2^n}$",
                      "$\\sqrt[n]{n^2+2^n}\\le\\sqrt[n]{2\\cdot2^n}=2\\sqrt[n]{2}$",
                      "$2\\sqrt[n]{2}\\to2\\cdot1=2$"], size=36, gap=14),
   panel=st.card("b-r", "rule", "🔑 בסכום: הכי גדול מלמטה, פעמיים הכי גדול מלמעלה"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: חשבו את הגבול של השבר הזה."),
    P("במונה יש קוסינוס של אֶן בריבוע, ואין לו גבול. אז לא מציבים, אלא מפרקים.", do=show("e-t")),
    P("מפצלים לשני שברים: שלוש אֶן בריבוע חלקי אֶן בריבוע ועוד אחת, ועוד השאר.", do=show("e-0")),
    P("השבר הראשון: אותה מעלה, מחלקים באֶן בריבוע, והוא שואף לשלוש.", do=show("e-1")),
    P("השני: אֶן חלקי אֶן בריבוע ועוד אחת שואף לאפס, כפול קוסינוס חסום. ולכן הוא שואף לאפס.", do=show("e-2")),
    P("הגבול: שלוש ועוד אפס, כלומר שלוש.", do=show("e-3", "e-ok")),
    P("ואותה תשובה בסנדוויץ': הקוסינוס בין מינוס אחת לאחת, ולכן השבר כלוא בין שני שברים.", do=show("e-4")),
    P("שני השברים החיצוניים שואפים לשלוש, ולכן גם השבר שבאמצע.", do=show("e-5")),
    P("כך שבשתי הדרכים, הגבול שלוש. והמפתח: לא לחפש גבול לקוסינוס.", hold=0.5),
], stage=w.eqs("e", ["$=\\dfrac{3n^2}{n^2+1}+\\dfrac{n}{n^2+1}\\cos(n^2)$",
                      "$\\dfrac{3n^2}{n^2+1}=\\dfrac{3}{1+\\frac{1}{n^2}}\\to3$",
                      "$\\dfrac{n}{n^2+1}\\to0,\\ \\ |\\cos(n^2)|\\le1\\ \\Rightarrow\\ \\to0$",
                      "$\\to3+0=3$",
                      "$\\dfrac{3n^2-n}{n^2+1}\\le a_n\\le\\dfrac{3n^2+n}{n^2+1}$",
                      "$\\dfrac{3n^2\\pm n}{n^2+1}\\to3$"], size=32, gap=10)
         + g.tag("e-ok", "✓ הגבול 3"),
   panel=w.stem("בסגנון מבחן", "חשבו את הגבול <span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\dfrac{3n^2+n\\,\\cos(n^2)}{n^2+1}$</span>.")
         + st.card("e-t", "trap", "⚠️ ל-$\\cos(n^2)$ אין גבול: מפרקים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חסומה כפול סדרה ששואפת לאפס, שואפת לאפס. גם אם לחסומה אין גבול.", do=show("r-1")),
    P("סנדוויץ': כולאים בין שתי סדרות עם אותו גבול. מספיק מאֶן מסוים והלאה.", do=show("r-2")),
    P("בשורש מסדר אֶן של סכום, האיבר הגדול קובע את הגבול.", do=show("r-3")),
    P("ולסינוס או קוסינוס של משהו שגדל, לא מחפשים גבול: חוסמים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$|b_n|\\le M,\\ a_n\\to0\\ \\Rightarrow\\ a_nb_n\\to0$",
                       "$a_n\\le b_n\\le c_n,\\ \\ a_n,c_n\\to L$"], size=40, gap=50, shown=2),
   panel=st.card("r-1", "rule", "🔑 חסומה כפול אפס = אפס")
         + st.card("r-2", "rule", "🔑 סנדוויץ': אותו גבול משני הצדדים")
         + st.card("r-3", "rule", "🔑 בשורש: האיבר הגדול קובע")
         + st.card("r-4", "trap", "⚠️ $\\sin,\\cos$ של משהו שגדל: חוסמים"))

VIDEO = Video("S04", "ana_seq", "חסומה כפול אפס וסנדוויץ'", [title, idea, ex1, ex2, exam, recap], bank={})
