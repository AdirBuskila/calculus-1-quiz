# -*- coding: utf-8 -*-
"""R03 · חסימה באינדוקציה — video script (build: tools/video/vid.py R03).

Source: courses/recursive_seq/C03.js (lesson + goal). Exam part: an original "בסגנון מבחן" question (bank={}):
a_1=1, a_{n+1}=√(5a_n+6): prove a_n<6, and find where a proof of a_n<4 breaks (the step gives only √26; a_3>4).
Why no bank anchor: the planned 18B-A-Q2 (3a_n/(2a_n+1), a_1=2) is the same sequence as the boss item 24B-B-Q2b
(3/(2+1/a_n), a_1=2), a content twin of a boss question; the other bound-type exam parts are used by other levels.
Avoided on purpose: every recursive_seq quiz sequence, in particular √(2+a_n) (C03 quiz), √(a_n+12), √(3a_n+10)
(C03-Q6: M=5), a_n/2+1, √(6+a_n) (C02-Q6 / C04-Q3: the plan's example was dropped for that reason).
Worked examples: √(2a_n+3) from 1 (a_n<3) and from 5 (a_n<3 fails at the base; a_n>=3 instead). All asserted.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_recursive_seq as r

Ls = sp.Symbol("L", real=True)
a = sp.Symbol("a", real=True)

# ---------------------------------------------------------------- example 1/2: sqrt(2a+3)
f = lambda t: sp.sqrt(2 * t + 3)
assert r.fixed_points(sp.sqrt(2 * Ls + 3), Ls) == [3]
assert sp.factor(Ls**2 - 2 * Ls - 3) == (Ls - 3) * (Ls + 1)
T1 = r.terms(f, 1, 6)
assert T1[1] == sp.sqrt(5) and all(0 < t < 3 for t in T1)
assert sp.solveset(sp.sqrt(2 * a + 3) < 3, a, sp.Interval(-sp.Rational(3, 2), sp.oo)) == sp.Interval.Ropen(-sp.Rational(3, 2), 3)
T2 = r.terms(f, 5, 6)
assert T2[1] == sp.sqrt(13) and all(t >= 3 for t in T2) and all(T2[i + 1] < T2[i] for i in range(5))
assert not (T2[0] < 3)                                                     # the claim a_n < 3 fails at n = 1

# ---------------------------------------------------------------- exam-style: sqrt(5a+6) from 1
g = lambda t: sp.sqrt(5 * t + 6)
assert r.fixed_points(sp.sqrt(5 * Ls + 6), Ls) == [6]
assert sp.factor(Ls**2 - 5 * Ls - 6) == (Ls - 6) * (Ls + 1)
T3 = r.terms(g, 1, 6)
assert T3[1] == sp.sqrt(11) and all(0 < t < 6 for t in T3)
assert sp.sqrt(5 * 4 + 6) == sp.sqrt(26) and 5 < math.sqrt(26) < 5.1           # the step from a_n<4 only gives √26
assert T3[2] > 4 and abs(float(T3[2]) - 4.752) < 1e-3                           # and a_n < 4 is false: a_3 ≈ 4.75

# ---------------------------------------------------------------- figures
g1 = r.seq_graph("g1", T1, (0, 5.6), w_=880, h=300, yticks=[(1, "1"), (3, "3"), (5, "5")], n_max=6)
g1.hline("g1-M", 3, "M = 3", kind="ok", lx=0.1)
g2 = r.seq_graph("g2", T2, (0, 5.6), w_=880, h=360, yticks=[(1, "1"), (3, "3"), (5, "5")], n_max=6, kind="b")
g2.hline("g2-M", 3, "3", kind="ok", lx=0.1)

g3 = r.seq_graph("g3", T3, (0, 6.8), w_=880, h=330, yticks=[(1, "1"), (4, "4"), (6, "6")], n_max=6)
g3.hline("g3-6", 6, "6", kind="ok", lx=6.1)
g3.hline("g3-4", 4, "4", kind="bad", lx=6.1)

PR1 = r.proof("p", [
    ("בסיס", "$a_1=1&lt;3$ ✓"),
    ("הנחה", "$a_n&lt;3$"),
    ("צעד", "$2a_n+3&lt;2\\cdot3+3=9$"),
    ("", "השורש עולה: $\\sqrt{2a_n+3}&lt;\\sqrt9=3$"),
    ("מסקנה", "$a_{n+1}&lt;3$, ולכן $a_n&lt;3$ לכל $n$"),
], size=32)

STEM = w.stem("בסגנון מבחן", 'נתונה $a_1=1,\\ a_{n+1}=\\sqrt{5a_n+6}$. (א) הוכיחו ש-$a_n&lt;6$ לכל $n$. '
                             '(ב) סטודנט ניסה להוכיח $a_n&lt;4$. איפה ההוכחה נשברת?')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב את ההוכחה הראשונה שלנו על סדרה רקורסיבית: שהיא חסומה."),
    P("נעשה את זה באינדוקציה, ונלמד לבחור חסם שבאמת עובד.", hold=0.4),
], stage='<div class="kicker">R03 · סדרות רקורסיביות</div><h1>חסימה באינדוקציה</h1>'
         '<p>להוכיח באינדוקציה שסדרה רקורסיבית חסומה, ולבחור חסם שמתאים גם לאיבר הראשון.</p>',
   layout="title")

idea = Scene("idea", "שלושת חלקי האינדוקציה", [
    P("סדרה חסומה מלמעלה אם יש מספר $M$ כך ש-$a_n\\le M$ לכל $n$. מלמטה: כל האיברים גדולים ממנו.",
      do=show("i-0")),
    P("בסדרה רקורסיבית מוכיחים את זה באינדוקציה, בשלושה חלקים.", do=show("i-1")),
    P("בסיס: בודקים שהטענה נכונה ל-$a_1$ עצמו, עם המספר האמיתי.", do=show("i-2")),
    P("הנחה: מניחים שהטענה נכונה ל-$a_n$.", do=show("i-3")),
    P("צעד: מפעילים על ההנחה את הכלל, פעולה אחרי פעולה, עד שמגיעים ל-$a_{n+1}$.", do=show("i-4")),
    P("ואיזה $M$ בוחרים? את נקודת השבת מהסרטון הקודם. הצעד עובד כי $f(M)=M$.", do=show("i-5")),
    P("ופעולה עולה, כמו שורש או הוספת מספר, שומרת על כיוון אי-השוויון.", do=show("i-6"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("i-0", "plain", "חסומה מלמעלה: $a_n\\le M$ לכל $n$")
         + st.card("i-1", "plain", "<b>אינדוקציה:</b>")
         + st.card("i-2", "ex", "בסיס: הטענה נכונה ל-$a_1$")
         + st.card("i-3", "ex", "הנחה: הטענה נכונה ל-$a_n$")
         + st.card("i-4", "ex", "צעד: מסיקים אותה ל-$a_{n+1}$")
         + "</div>",
   panel=st.card("i-5", "rule", "🔑 $M$ = נקודת שבת: $f(M)=M$")
         + st.card("i-6", "rule", "🔑 $f$ עולה: $a_n\\le M\\ \\Rightarrow\\ f(a_n)\\le f(M)=M$"))

ex1 = Scene("ex1", "דוגמה: חסם מלמעלה", [
    P("דוגמה: $a_1=1$, ו-$a_{n+1}=\\sqrt{2a_n+3}$.",
      say="דוגמה: אֵיי אחת שווה אחת, ואֵיי אֶן ועוד אחת שווה שורש של שתיים אֵיי אֶן ועוד שלוש.",
      do=show("a-0", *[f"g1-d-{i}" for i in range(1, 7)])),
    P("קודם מוצאים את המועמד: $L^2=2L+3$, כלומר $(L-3)(L+1)=0$, והחיובי הוא שלוש.",
      say="קודם מוצאים את המועמד: אֶל בריבוע שווה שתיים אֶל ועוד שלוש, כלומר אֶל פחות שלוש כפול אֶל ועוד אחת, והחיובי הוא שלוש.",
      do=show("a-1", "g1-M")),
    P("האיברים מתחילים באחת ועולים לכיוון שלוש. אז נוכיח: $a_n<3$ לכל $n$.", do=show("a-2")),
    P("בסיס: $a_1=1$, ואחת קטן משלוש.", do=show("p-0")),
    P("הנחה: $a_n<3$.", do=show("p-1")),
    P("צעד: כופלים בשתיים ומוסיפים שלוש. שני הצדדים: $2a_n+3<9$.",
      say="צעד: כופלים בשתיים ומוסיפים שלוש לשני הצדדים: שתיים אֵיי אֶן ועוד שלוש קטן מתשע.", do=show("p-2")),
    P("השורש הוא פונקציה עולה, אז מותר להפעיל אותו: השורש קטן משורש תשע, כלומר משלוש.", do=show("p-3")),
    P("ומה שבתוך השורש הוא בדיוק $a_{n+1}$. לכן $a_{n+1}<3$, וסיימנו.", do=show("p-4")),
    P("שימו לב: הצעד חזר בדיוק לשלוש, כי שלוש היא נקודת שבת. זה לא מקרה.", do=show("a-3"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}<div style="width:860px">{PR1}</div></div>',
   panel=w.eqs("a", ["$a_1=1,\\ \\ a_{n+1}=\\sqrt{2a_n+3}$", "$L^2=2L+3\\ \\Rightarrow\\ L=3$", "טענה: $a_n&lt;3$"],
               size=36, gap=14)
         + st.card("a-3", "rule", "🔑 $f(3)=\\sqrt9=3$: הצעד נסגר"))

ex2 = Scene("ex2", "דוגמה: הבסיס נכשל", [
    P("עכשיו אותו כלל, אבל $a_1=5$. האם עדיין $a_n<3$?", do=show("b-0", *[f"g2-d-{i}" for i in range(1, 7)])),
    P("לא! הבסיס נכשל מיד: חמש גדול משלוש. ובלי בסיס אין הוכחה, גם אם הצעד נראה תקין.", do=show("b-1")),
    P("הגרף מראה מה קורה: הסדרה מתחילה מעל שלוש, ויורדת לכיוונו.", do=show("g2-M")),
    P("אז החסם הנכון כאן הוא מלמטה: $a_n\\ge3$.", do=show("b-2")),
    P("בסיס: חמש גדול או שווה לשלוש. צעד: מ-$a_n\\ge3$ מקבלים $2a_n+3\\ge9$, ובשורש $a_{n+1}\\ge3$.",
      say="בסיס: חמש גדול או שווה לשלוש. צעד: מאֵיי אֶן גדול או שווה לשלוש מקבלים שתיים אֵיי אֶן ועוד שלוש גדול או שווה לתשע, ובשורש: אֵיי אֶן ועוד אחת גדול או שווה לשלוש.",
      do=show("b-3")),
    P("הלקח: נקודת ההתחלה קובעת אם החסם מלמעלה או מלמטה. תמיד בודקים קודם את $a_1$.", do=show("b-t"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=w.eqs("b", ["$a_1=5,\\ \\ a_{n+1}=\\sqrt{2a_n+3}$"], size=36)
         + st.card("b-1", "trap", "⚠️ $a_n&lt;3$? בסיס: $5&lt;3$ ✗")
         + st.card("b-2", "rule", "🔑 מתחילים מעל: חסם <b>מלמטה</b>")
         + st.card("b-3", "ex", "$a_n\\ge3\\ \\Rightarrow\\ 2a_n+3\\ge9\\ \\Rightarrow\\ a_{n+1}\\ge3$")
         + st.card("b-t", "trap", "⚠️ קודם בודקים את $a_1$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: $a_1=1$, ו-$a_{n+1}=\\sqrt{5a_n+6}$.",
      say="ועכשיו שאלה בסגנון מבחן: אֵיי אחת שווה אחת, ואֵיי אֶן ועוד אחת שווה שורש של חמש אֵיי אֶן ועוד שש.",
      do=show(*[f"g3-d-{i}" for i in range(1, 7)])),
    P("סעיף א: להוכיח ש-$a_n<6$. קודם בודקים ששש היא נקודת שבת: שורש של שלושים ועוד שש הוא שש.",
      do=show("e-1", "g3-6")),
    P("בסיס: אחת קטן משש. הנחה: $a_n<6$.", do=show("e-2")),
    P("צעד: $5a_n+6<36$, ובשורש, שהוא פונקציה עולה: $a_{n+1}<6$.",
      say="צעד: חמש אֵיי אֶן ועוד שש קטן משלושים ושש, ובשורש, שהוא פונקציה עולה: אֵיי אֶן ועוד אחת קטן משש.",
      do=show("e-3")),
    P("סעיף ב: סטודנט ניסה להוכיח $a_n<4$. הבסיס עובר: אחת קטן מארבע.", do=show("e-4", "g3-4")),
    P("אבל בצעד הוא מקבל $5a_n+6<26$, כלומר רק $a_{n+1}<\\sqrt{26}$, שזה בערך חמש ועשירית.",
      say="אבל בצעד הוא מקבל חמש אֵיי אֶן ועוד שש קטן מעשרים ושש, כלומר רק אֵיי אֶן ועוד אחת קטן משורש עשרים ושש, שזה בערך חמש ועשירית.",
      do=show("e-5")),
    P("זה לא ארבע, והצעד לא נסגר. וזה לא רק ההוכחה: הטענה עצמה שקרית, כי $a_3$ הוא בערך ארבע שלושה רבעים.",
      say="זה לא ארבע, והצעד לא נסגר. וזה לא רק ההוכחה: הטענה עצמה שקרית, כי אֵיי שלוש הוא בערך ארבע ושלושה רבעים.",
      do=show("e-6")),
    P("המלכודת: לבחור חסם שרק נראה טוב. החסם שסוגר את הצעד הוא נקודת השבת.", do=show("e-t"), hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>',
   panel=STEM + '<div style="display:flex;flex-direction:column;gap:6px;font-size:28px">'
         + st.card("e-1", "plain", "$f(6)=\\sqrt{36}=6$: נקודת שבת")
         + st.card("e-2", "plain", "בסיס: $1&lt;6$ ✓, הנחה: $a_n&lt;6$")
         + st.card("e-3", "rule", "צעד: $5a_n+6&lt;36\\ \\Rightarrow\\ a_{n+1}&lt;6$ ✓")
         + st.card("e-4", "plain", "(ב) $a_n&lt;4$: בסיס ✓")
         + st.card("e-5", "plain", "צעד: $a_{n+1}&lt;\\sqrt{26}\\approx5.1$ ✗")
         + st.card("e-6", "plain", "ואכן $a_3\\approx4.75&gt;4$")
         + st.card("e-t", "trap", "⚠️ חסם שאינו נקודת שבת לא סוגר את הצעד") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: חסם מוכיחים באינדוקציה. בסיס, הנחה וצעד.", do=show("r-1")),
    P("את הבסיס בודקים על $a_1$ עצמו. הוא קובע אם החסם מלמעלה או מלמטה.", do=show("r-2")),
    P("החסם הטבעי הוא נקודת השבת, ופונקציה עולה שומרת על הכיוון.", do=show("r-3")),
    P("ברמה הבאה נוכיח את החלק השני: שהסדרה עולה או יורדת. נתראה.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$a_n\\le M\\ \\Rightarrow\\ f(a_n)\\le f(M)=M$</div></div>',
   panel=st.card("r-1", "rule", "🔑 בסיס, הנחה, צעד")
         + st.card("r-2", "rule", "🔑 הבסיס על $a_1$ עצמו")
         + st.card("r-3", "rule", "🔑 $M$ = נקודת שבת")
         + st.card("r-4", "trap", "⚠️ חסם אחר לא סוגר את הצעד"))

VIDEO = Video("R03", "recursive_seq", "חסימה באינדוקציה", [title, idea, ex1, ex2, exam, recap], bank={})
