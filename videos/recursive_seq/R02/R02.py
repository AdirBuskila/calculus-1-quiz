# -*- coding: utf-8 -*-
"""R02 · נקודת שבת: הגבול המועמד — video script (build: tools/video/vid.py R02).

Source: courses/recursive_seq/C02.js (lesson + goal). Exam part: an original "בסגנון מבחן" question (bank={}):
a_1=2, a_{n+1}=(a_n²+3)/4 is given decreasing and convergent; candidates 1 and 3, the limit is 1 since L <= a_1 = 2.
Why no bank anchor: the planned 17B-A-Q2 (2-1/(2+a_n)) is solved in full in the boss video R08, and within one
course an anchor is used once; every other fixed-point candidate in the bank is a quiz item or a twin of one.
Avoided on purpose: every recursive_seq quiz sequence (a_n/2+1, √(2+a_n), 6/(5-a_n), 2a_n+1, ½(a_n+7/a_n),
√(6+a_n), …) and the lesson's own √(2+a_n).
Worked examples: √(3a_n+4) (squaring gives 4 and -1; -1 is not even a solution of L=√(3L+4)) and a_n² (fixed
points 0 and 1; from 1/2 to 0, from 2 to infinity, from 1 constant). Everything is computed with sympy and asserted.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_recursive_seq as r

Ls = sp.Symbol("L", real=True)
R = sp.Rational

# ---------------------------------------------------------------- example 1: sqrt(3a+4)
assert sp.factor(Ls**2 - 3 * Ls - 4) == (Ls - 4) * (Ls + 1)
assert r.fixed_points(sp.sqrt(3 * Ls + 4), Ls) == [4]                    # -1 is not a solution of L = sqrt(3L+4)
assert sp.sqrt(3 * (-1) + 4) == 1                                         # sqrt(1) = 1, not -1
f1 = lambda a: sp.sqrt(3 * a + 4)
T1 = r.terms(f1, 1, 6)
assert T1[1] == sp.sqrt(7) and all(T1[i] < T1[i + 1] < 4 for i in range(5))

# ---------------------------------------------------------------- example 2: a^2
assert r.fixed_points(Ls**2, Ls) == [0, 1]
f2 = lambda a: a**2
assert r.terms(f2, R(1, 2), 4) == [R(1, 2), R(1, 4), R(1, 16), R(1, 256)]
assert r.terms(f2, 2, 4) == [2, 4, 16, 256]
assert r.terms(f2, 1, 4) == [1, 1, 1, 1]

# ---------------------------------------------------------------- exam-style: (a^2+3)/4 from 2
f3 = lambda a: (a**2 + 3) / 4
assert r.fixed_points((Ls**2 + 3) / 4, Ls) == [1, 3]
assert sp.factor(Ls**2 - 4 * Ls + 3) == (Ls - 1) * (Ls - 3)
T3 = r.terms(f3, 2, 4)
assert T3 == [2, R(7, 4), R(97, 64), R(21697, 16384)]
num = [2.0]
for _ in range(200):
    num.append((num[-1] ** 2 + 3) / 4)
assert all(num[i + 1] <= num[i] for i in range(200)) and abs(num[-1] - 1) < 1e-6 and num[4] < num[3]   # decreasing to 1
assert 3 > 2                                                                       # L <= a_1 = 2 rules out 3

# ---------------------------------------------------------------- figures
g1 = w.Graph("g1", (-1.6, 6), (-1.6, 6), w=640, h=600, xticks=[(-1, "-1"), (1, "1"), (4, "4")],
             yticks=[(-1, "-1"), (1, "1"), (4, "4")])
g1.fn("g1-id", lambda t: t, -1.5, 6, kind="d", width=3)
g1.fn("g1-f", lambda t: math.sqrt(3 * t + 4) if 3 * t + 4 >= 0 else None, -4 / 3, 6, kind="a")
g1.label("g1-lf", 4.3, 5.6, "y = √(3x+4)", kind="a", size=26, anchor="end")
g1.label("g1-li", 5.9, 5.0, "y = x", kind="d", size=26, anchor="end")
r.cobweb(g1, "g1-cw", lambda t: math.sqrt(3 * t + 4), 1, 5)
g1.dot("g1-p", 4, 4, "(4, 4)", dx=-14, dy=36, anchor="end", kind="ok")
g1.dot("g1-q", -1, -1, "(−1, −1)?", dx=16, dy=-14, kind="bad", hollow=True)

g2 = w.Graph("g2", (-0.3, 2.3), (-0.3, 2.3), w=600, h=560, xticks=[(0.5, "½"), (1, "1"), (2, "2")],
             yticks=[(1, "1"), (2, "2")])
g2.fn("g2-id", lambda t: t, -0.3, 2.3, kind="d", width=3)
g2.fn("g2-f", lambda t: t * t, -0.3, 1.6, kind="a")
r.cobweb(g2, "g2-cw", lambda t: t * t, 0.5, 4, kind="ok")
g2.dot("g2-p0", 0, 0, "0", dx=-14, dy=-14, anchor="end", kind="ok")
g2.dot("g2-p1", 1, 1, "1", dx=-14, dy=-14, anchor="end", kind="b")

g3 = r.seq_graph("g3", num[:5],
                 (0, 3.6), w_=860, h=330, yticks=[(1, "1"), (2, "2"), (3, "3")], kind="a")
g3.hline("g3-1", 1, "1", kind="ok", lx=5.1)
g3.hline("g3-3", 3, "3", kind="bad", lx=5.1)

STEM = w.stem("בסגנון מבחן", 'נתון שהסדרה <span class="nobr">$a_1=2,\\ a_{n+1}=\\dfrac{a_n^2+3}{4}$</span> '
                             'יורדת ומתכנסת. מצאו את הגבול שלה.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הקודם ניחשנו לאן סדרה הולכת מתוך האיברים שלה."),
    P("הפעם נמצא את המספרים שהגבול **יכול** להיות, ישר מהכלל, ונלמד לבחור ביניהם.", hold=0.4),
], stage='<div class="kicker">R02 · סדרות רקורסיביות</div><h1>נקודת שבת: הגבול המועמד</h1>'
         '<p>למצוא מהכלל הרקורסיבי את הערכים שהגבול יכול לקבל, ולבחור ביניהם.</p>',
   layout="title")

idea = Scene("idea", "המשוואה L=f(L)", [
    P("נניח שהסדרה מתכנסת למספר שנקרא לו $L$.", do=show("i-0")),
    P("אז $a_n$ שואף ל-$L$. וגם $a_{n+1}$ שואף ל-$L$, כי זו אותה סדרה, רק מוזזת באיבר אחד.", do=show("i-1")),
    P("מצד שני, $a_{n+1}=f(a_n)$. ואם $f$ רציפה, הצד הימני שואף ל-$f(L)$.", do=show("i-2")),
    P("לסדרה יש גבול אחד בלבד, ולכן $L=f(L)$.", do=show("i-3")),
    P("כל פתרון של המשוואה הזו נקרא נקודת שבת: אם מציבים אותו בכלל, יוצא אותו מספר.", do=show("i-4")),
    P("בגרף, נקודת שבת היא מקום שבו הגרף של $f$ חותך את הישר $y=x$.", do=show("i-5")),
    P("אבל שימו לב: כל זה התחיל ב**נניח** שיש גבול. הפתרונות הם רק **מועמדים**.", do=show("i-t"), hold=0.4),
], stage='<div class="iv-col">'
         + w.eqs("i", ["$a_n\\to L$", "$a_{n+1}\\to L$", "$a_{n+1}=f(a_n)\\to f(L)$", "$L=f(L)$"], size=46, gap=22)
         + "</div>",
   panel=st.card("i-4", "rule", "🔑 נקודת שבת: $f(L)=L$")
         + st.card("i-5", "ex", "בגרף: חיתוך של $y=f(x)$ עם $y=x$")
         + st.card("i-t", "trap", "⚠️ מניחים שיש גבול: הפתרונות הם <b>מועמדים</b>"))

ex1 = Scene("ex1", "דוגמה: סדרת שורש", [
    P("דוגמה: $a_{n+1}=\\sqrt{3a_n+4}$, עם $a_1=1$.",
      say="דוגמה: אֵיי אֶן ועוד אחת שווה שורש של שלוש אֵיי אֶן ועוד ארבע, עם אֵיי אחת שווה אחת.",
      do=show("a-0", "g1-id", "g1-f", "g1-lf", "g1-li")),
    P("כותבים $L=\\sqrt{3L+4}$, ומעלים בריבוע: $L^2=3L+4$.",
      say="כותבים: אֶל שווה שורש של שלוש אֶל ועוד ארבע, ומעלים בריבוע: אֶל בריבוע שווה שלוש אֶל ועוד ארבע.",
      do=show("a-1", "a-2")),
    P("מעבירים אגף ומפרקים: $(L-4)(L+1)=0$. יש שני פתרונות: ארבע, ומינוס אחת.",
      say="מעבירים אגף ומפרקים: אֶל פחות ארבע, כפול אֶל ועוד אחת, שווה אפס. יש שני פתרונות: ארבע, ומינוס אחת.",
      do=show("a-3")),
    P("ארבע הוא החיתוך של הגרף עם האלכסון.", do=show("g1-p")),
    P("ומינוס אחת? נציב אותו: שורש של מינוס שלוש ועוד ארבע הוא שורש של אחת, כלומר אחת, לא מינוס אחת.",
      do=show("g1-q", "a-4")),
    P("הוא נולד מההעלאה בריבוע. וחוץ מזה, שורש תמיד אי-שלילי, אז הגבול לא יכול להיות שלילי.", do=show("a-5")),
    P("והקו המדרגות מראה את הסדרה עצמה: מאחת עולים לגרף, עוברים לאלכסון, וחוזר חלילה, עד ארבע.",
      do=show("g1-cw"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$a_{n+1}=\\sqrt{3a_n+4}$", "$L=\\sqrt{3L+4}$", "$L^2=3L+4$", "$(L-4)(L+1)=0$"],
               size=38, gap=12)
         + st.card("a-4", "trap", "⚠️ $L=-1$: $\\sqrt{1}=1\\neq -1$")
         + st.card("a-5", "rule", "🔑 שורש $\\ge 0$, ולכן $L=4$"))

ex2 = Scene("ex2", "דוגמה: מועמד אינו גבול", [
    P("דוגמה שנייה: $a_{n+1}=a_n^2$. המשוואה $L=L^2$ נותנת אפס ואחת.",
      say="דוגמה שנייה: אֵיי אֶן ועוד אחת שווה אֵיי אֶן בריבוע. המשוואה אֶל שווה אֶל בריבוע נותנת אפס ואחת.",
      do=show("b-0", "g2-id", "g2-f", "g2-p0", "g2-p1")),
    P("מחצי: רבע, אחת חלקי שש עשרה, ועוד ועוד קטן. הסדרה הולכת לאפס.", do=show("b-1", "g2-cw")),
    P("מאחת: אחת, אחת, אחת. הסדרה קבועה, והגבול אחת.", do=show("b-2")),
    P("ומשתיים: ארבע, שש עשרה, מאתיים חמישים ושש. אין גבול בכלל.", do=show("b-3")),
    P("אותה משוואה, אותם מועמדים, ושלוש התנהגויות שונות. האיבר הראשון מכריע.", do=show("b-4")),
    P("והלקח: פתרון המשוואה לא מוכיח שהסדרה מתכנסת. את זה מוכיחים בנפרד, ברמות הבאות.", do=show("b-t"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=w.eqs("b", ["$L=L^2:\\ \\ L=0,\\ L=1$"], size=38)
         + st.card("b-1", "ex", "$a_1=\\frac12$: $\\frac14,\\ \\frac1{16},\\ \\dots\\to 0$")
         + st.card("b-2", "ex", "$a_1=1$: $1,\\ 1,\\ 1,\\ \\dots$")
         + st.card("b-3", "ex", "$a_1=2$: $4,\\ 16,\\ 256,\\ \\dots$ אין גבול")
         + st.card("b-4", "rule", "🔑 האיבר הראשון מכריע")
         + st.card("b-t", "trap", "⚠️ $L=f(L)$ אינה הוכחת התכנסות"))

choose = Scene("choose", "איך בוחרים", [
    P("אז כשיש כמה מועמדים, איך בוחרים? לפי מה שכבר ידוע על הסדרה.", do=show("c-0")),
    P("סימן: אם כל האיברים חיוביים, הגבול לא יכול להיות שלילי.", do=show("c-1")),
    P("כיוון: סדרה עולה לא יכולה להגיע לערך שקטן מהאיבר הראשון שלה.", do=show("c-2")),
    P("וסדרה יורדת לא יכולה להגיע לערך שגדול מהאיבר הראשון.", do=show("c-3")),
    P("וחסם: אם כל האיברים קטנים או שווים לחמש, גם הגבול קטן או שווה לחמש.", do=show("c-4"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("c-0", "plain", "<b>בוחרים מועמד לפי עובדה על הסדרה:</b>")
         + st.card("c-1", "ex", "סימן: $a_n&gt;0$, ולכן $L\\ge 0$")
         + st.card("c-2", "ex", "עולה: $L\\ge a_1$")
         + st.card("c-3", "ex", "יורדת: $L\\le a_1$")
         + st.card("c-4", "ex", "חסם: $a_n\\le 5$, ולכן $L\\le 5$")
         + "</div>",
   layout="full")

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: נתון ש-$a_1=2$, והכלל הוא $a_n^2$ ועוד שלוש, חלקי ארבע.",
      say="ועכשיו שאלה בסגנון מבחן: נתון שאֵיי אחת שווה שתיים, והכלל הוא אֵיי אֶן בריבוע ועוד שלוש, חלקי ארבע."),
    P("נתון גם שהסדרה יורדת ומתכנסת. מה הגבול?", do=show("e-0")),
    P("מציבים $L$ בשני הצדדים, וכופלים בארבע: $4L=L^2+3$.",
      say="מציבים אֶל בשני הצדדים, וכופלים בארבע: ארבע אֶל שווה אֶל בריבוע ועוד שלוש.", do=show("e-1")),
    P("כלומר $L^2-4L+3=0$, ובפירוק $(L-1)(L-3)=0$. המועמדים: אחת ושלוש.",
      say="כלומר אֶל בריבוע פחות ארבע אֶל ועוד שלוש שווה אפס, ובפירוק: אֶל פחות אחת, כפול אֶל פחות שלוש. המועמדים: אחת ושלוש.",
      do=show("e-2", "g3-1", "g3-3")),
    P("שניהם חיוביים, אז הסימן לא עוזר כאן. צריך נימוק אחר.", do=show("e-3")),
    P("הסדרה יורדת ומתחילה בשתיים, ולכן כל האיברים קטנים או שווים לשתיים. גם הגבול.",
      do=show("e-4", "g3-d-1", "g3-d-2", "g3-d-3", "g3-d-4", "g3-d-5")),
    P("שלוש גדול משתיים, ולכן הוא נפסל. הגבול הוא אחת.", do=show("e-5")),
    P("המלכודת: לבחור את שלוש כי הוא גדול יותר, או בלי נימוק. כל פסילה צריכה סיבה.", do=show("e-t"), hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>',
   panel=STEM + '<div style="display:flex;flex-direction:column;gap:6px;font-size:28px">'
         + st.card("e-0", "plain", "מועמדים: $L=\\dfrac{L^2+3}{4}$")
         + st.card("e-1", "plain", "$4L=L^2+3$")
         + st.card("e-2", "plain", "$(L-1)(L-3)=0$")
         + st.card("e-3", "plain", "שניהם חיוביים: הסימן לא מכריע")
         + st.card("e-4", "ex", "יורדת מ-$a_1=2$, ולכן $L\\le 2$")
         + st.card("e-5", "rule", "🔑 $L=1$")
         + st.card("e-t", "trap", "⚠️ פוסלים מועמד רק עם נימוק") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: אם הסדרה מתכנסת, הגבול שלה מקיים $L=f(L)$.", do=show("r-1")),
    P("הפתרונות הם מועמדים. בודקים כל אחד בכלל המקורי, במיוחד אחרי העלאה בריבוע.", do=show("r-2")),
    P("בוחרים ביניהם לפי סימן, כיוון או חסם, תמיד עם נימוק.", do=show("r-3")),
    P("והמשוואה לא מוכיחה שיש גבול. ברמה הבאה נתחיל להוכיח, עם חסם באינדוקציה.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$L=f(L)$</div>'
         '<div class="iv-mid" style="color:var(--muted)">$y=f(x)\\ \\cap\\ y=x$</div></div>',
   panel=st.card("r-1", "rule", "🔑 גבול מקיים $L=f(L)$")
         + st.card("r-2", "rule", "🔑 פתרונות = מועמדים")
         + st.card("r-3", "rule", "🔑 בוחרים לפי סימן, כיוון או חסם")
         + st.card("r-4", "trap", "⚠️ המשוואה אינה הוכחת התכנסות"))

VIDEO = Video("R02", "recursive_seq", "נקודת שבת: הגבול המועמד",
              [title, idea, ex1, ex2, choose, exam, recap], bank={})
