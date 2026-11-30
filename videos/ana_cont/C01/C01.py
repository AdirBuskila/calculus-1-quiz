# -*- coding: utf-8 -*-
"""C01 · רציפות בנקודה — video script (build: tools/video/vid.py C01).

Source: courses/ana_cont/C01.js (lesson + goal). Exam anchor: 20B-C-Q3a (is a three-piece function continuous at 0:
(e^x-1)/sin2x on the left, the value 1/2, x·ln x + arcsin x/(2x) on the right), an open question (bank key None) that
no guided quiz uses and that is not a twin of any quiz item (24B-A-Q3 shares only the x·ln x piece). The official
solution uses L'Hôpital; the video uses the standard limits of the course instead (e^x-1 over x, sin u over u,
arcsin via the substitution x = sin t, x·ln x via x = e^{-t}).
Avoided on purpose: every C01 quiz item ((x²-4)/(x+2) at -2, sin x/x with f(0)=1, the x+1 / 3 / x²+1 piece function,
ax+1 | x²-1 at 2, the "continuous on R" list 1/x, tan x, ln|x|, 1/(x²+1)), the lesson's (x²-9)/(x-3), and the
other levels' quiz functions (tan x/x, arctan 1/x, e^{1/x}, sin 1/x, |x-1|/(x-1) ...).
Worked examples: three ways to fail ((x²-1)/(x-1) at 1, |x|/x at 0, x² with f(0)=1), filling a hole
(√x-3)/(x-9) with f(9)=k (conjugate, k = 1/6) and where ln x/(x-2) is continuous (the elementary-function rule).
Every limit and value is computed with sympy and asserted.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_ana_cont as ac

x = w.X
R = sp.Rational
lim = lambda e, a, d="+-": sp.limit(e, x, a, d)

# ---------------------------------------------------------------- three ways to fail
FA = (x**2 - 1) / (x - 1)
assert sp.cancel(FA) == x + 1 and lim(FA, 1) == 2 and FA.subs(x, 1) is sp.nan     # undefined at 1, limit 2
FB = sp.Abs(x) / x
assert lim(FB, 0, "-") == -1 and lim(FB, 0, "+") == 1                             # no two-sided limit
assert lim(x**2, 0) == 0                                                          # limit 0, but f(0) = 1

# ---------------------------------------------------------------- example 1: (sqrt x - 3)/(x - 9), f(9) = k
F1 = (sp.sqrt(x) - 3) / (x - 9)
for v in (R(1, 4), 1, 4, 8, 10, 25):
    assert sp.simplify(F1.subs(x, v) - 1 / (sp.sqrt(v) + 3)) == 0                   # the conjugate cancels √x - 3
assert lim(F1, 9) == R(1, 6)
K1 = R(1, 6)

# ---------------------------------------------------------------- example 2: ln x/(x - 2)
F2 = sp.log(x) / (x - 2)
assert w.domain(F2) == sp.Interval.open(0, 2) | sp.Interval.open(2, sp.oo)

# ---------------------------------------------------------------- exam 20B-C-Q3a
Q = BANK["20B-C-Q3a"]
assert Q.get("correctId") is None and "\\frac{e^x-1}{\\sin 2x}" in Q["question"] and "\\arcsin x}{2x}" in Q["question"]
assert "הפונקציה רציפה ב-$x=0$" in Q["solution"]
LEFT = (sp.exp(x) - 1) / sp.sin(2 * x)
RIGHT = x * sp.log(x) + sp.asin(x) / (2 * x)
assert lim((sp.exp(x) - 1) / x, 0) == 1 and lim(2 * x / sp.sin(2 * x), 0) == 1
assert lim(LEFT, 0, "-") == R(1, 2)
assert lim(x * sp.log(x), 0, "+") == 0
t = sp.Symbol("t", positive=True)
assert sp.limit(-t * sp.exp(-t), t, sp.oo) == 0                                  # x = e^{-t}
assert sp.limit(t / sp.sin(t), t, 0) == 1 and lim(sp.asin(x) / x, 0) == 1        # x = sin t
assert lim(RIGHT, 0, "+") == R(1, 2)
assert lim(RIGHT, 0, "+") == lim(LEFT, 0, "-") == R(1, 2)                          # = f(0): continuous

# ---------------------------------------------------------------- figures
def small(pfx, xr, yr, xt, yt):
    return w.Graph(pfx, xr, yr, w=300, h=260, xticks=xt, yticks=yt, pad=30)


ga = small("ga", (-1, 3), (-1, 4), [(1, "1")], [(2, "2")])
ga.fn("ga-f", x + 1, -1, 3, hidden=False)
ga.dot("ga-h", 1, 2, hollow=True, hidden=False)

gb = small("gb", (-2, 2), (-2, 2), [(-1, "-1"), (1, "1")], [(-1, "-1"), (1, "1")])
gb.fn("gb-l", lambda v: -1.0 if v < 0 else None, -2, -0.001, hidden=False)
gb.fn("gb-r", lambda v: 1.0 if v > 0 else None, 0.001, 2, hidden=False)
gb.dot("gb-h1", 0, -1, hollow=True, hidden=False)
gb.dot("gb-h2", 0, 1, hollow=True, hidden=False)

gc = small("gc", (-2, 2), (-1, 4), [(-1, "-1"), (1, "1")], [(1, "1"), (2, "2")])
gc.fn("gc-f", x**2, -2, 2, hidden=False)
gc.dot("gc-h", 0, 0, hollow=True, hidden=False)
gc.dot("gc-v", 0, 1, kind="b", hidden=False)


def fig(id_, g, cap):
    return (f'<div id="{id_}" class="h" style="display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'{g.svg(scale=0.8)}<div style="font-size:28px;direction:rtl">{cap}</div></div>')


g1 = w.Graph("g1", (-1, 17), (-0.05, 0.45), w=900, h=380, xticks=[(4, "4"), (9, "9"), (16, "16")],
             yticks=[(1 / 6, "1/6"), (1 / 3, "1/3")])
g1.fn("g1-f", lambda v: float(1 / (v**0.5 + 3)) if v >= 0 and abs(v - 9) > 1e-9 else None, 0, 17)
g1.dot("g1-h", 9, 1 / 6, hollow=True)
g1.dot("g1-k", 9, 1 / 6, "(9, 1/6)", dx=14, dy=-22, kind="ok")

g3 = w.Graph("g3", (-1.2, 1), (-0.3, 1.2), w=900, h=230, xticks=[(-1, "-1"), (1, "1")], yticks=[(0.5, "1/2"), (1, "1")])
g3.fn("g3-l", LEFT, -1.2, -0.0005, kind="a")
g3.fn("g3-r", lambda v: float(v * sp.log(v) + sp.asin(v) / (2 * v)) if v > 0 else None, 0.0005, 1, kind="b")
g3.dot("g3-p", 0, 0.5, "(0, 1/2)", dx=16, dy=-20, kind="ok")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נגדיר מתי פונקציה רציפה בנקודה."),
    P("נראה את שלושת התנאים, שלוש דרכים שונות להיכשל, ואיך מוצאים ערך שהופך פונקציה לרציפה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">C01 · מבוא לאנליזה: רציפות</div><h1>רציפות בנקודה</h1>'
         '<p>לבדוק את שלושת תנאי הרציפות ולמצוא ערך שהופך פונקציה לרציפה.</p>',
   layout="title")

idea = Scene("idea", "שלושה תנאים", [
    P("אינטואיטיבית, רציפות אומרת שמציירים את הגרף ליד הנקודה בלי להרים את העט. אבל בבחינה צריך הגדרה."),
    P("פונקציה $f$ רציפה בנקודה $a$ אם מתקיימים שלושה תנאים.",
      say="פונקציה אֶף רציפה בנקודה אֵיי אם מתקיימים שלושה תנאים."),
    P("ראשון: $f(a)$ מוגדר. יש ערך בנקודה עצמה.", say="ראשון: אֶף של אֵיי מוגדר. יש ערך בנקודה עצמה.",
      do=show("c-1")),
    P("שני: הגבול כש-$x$ שואף ל-$a$ קיים. כלומר שני הגבולות החד-צדדיים קיימים, סופיים ושווים.",
      say="שני: הגבול כשאִקְס שואף לאֵיי קיים. כלומר שני הגבולות החד-צדדיים קיימים, סופיים ושווים.",
      do=show("c-2")),
    P("שלישי, והחשוב ביותר: הגבול שווה לערך.", do=show("c-3")),
    P("בשפת אפסילון ודלתא: אם $x$ קרוב מספיק ל-$a$, אז $f(x)$ קרוב כרצוננו ל-$f(a)$.",
      say="בשפת אפסילון ודלתא: אם אִקְס קרוב מספיק לאֵיי, אז אֶף של אִקְס קרוב כרצוננו לאֶף של אֵיי.",
      do=show("c-e", "c-r"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("c-1", "ex", "1. $f(a)$ מוגדר")
         + st.card("c-2", "ex", "2. $\\lim\\limits_{x\\to a}f(x)$ קיים (סופי)")
         + st.card("c-3", "ex", "3. $\\lim\\limits_{x\\to a}f(x)=f(a)$")
         + st.card("c-e", "plain", "$|x-a|&lt;\\delta\\ \\Rightarrow\\ |f(x)-f(a)|&lt;\\varepsilon$")
         + "</div>",
   panel=st.card("c-r", "rule", "🔑 רציפה ב-$a$: הגבול <b>קיים</b> ו<b>שווה</b> לערך"))

fails = Scene("fails", "שלוש דרכים להיכשל", [
    P("כל תנאי יכול ליפול לבד. נראה שלוש פונקציות, וכל אחת נכשלת בתנאי אחר."),
    P("$\\frac{x^2-1}{x-1}$ באחת: אחרי צמצום זה $x+1$, והגבול שתיים. אבל באחת הפונקציה בכלל לא מוגדרת.",
      say="אִקְס בריבוע פחות אחת, חלקי אִקְס פחות אחת, באחת: אחרי צמצום זה אִקְס ועוד אחת, והגבול שתיים. "
          "אבל באחת הפונקציה בכלל לא מוגדרת, ובגרף יש חור.", do=show("fa", "f-1")),
    P("$\\frac{|x|}{x}$ באפס: משמאל מינוס אחת, ומימין אחת. אין גבול, והתנאי השני נופל.",
      say="הערך המוחלט של אִקְס חלקי אִקְס, באפס: משמאל מינוס אחת, ומימין אחת. אין גבול, והתנאי השני נופל.",
      do=show("fb", "f-2")),
    P("והשלישית: $x^2$, אבל בנקודה אפס הגדירו את הערך להיות אחת.",
      say="והשלישית: אִקְס בריבוע, אבל בנקודה אפס הגדירו את הערך להיות אחת.", do=show("fc")),
    P("הערך מוגדר, והגבול קיים ושווה לאפס. אבל אפס שונה מאחת, ולכן התנאי השלישי נופל.", do=show("f-3")),
    P("המלכודת: לראות ש-$f(a)$ מוגדר, או שהגבול קיים, ולעצור. צריך ששניהם יהיו שווים.",
      say="המלכודת: לראות שאֶף של אֵיי מוגדר, או שהגבול קיים, ולעצור. צריך ששניהם יהיו שווים.",
      do=show("f-t"), hold=0.4),
], stage='<div style="display:flex;gap:26px;justify-content:center;direction:ltr">'
         + fig("fa", ga, "$f(1)$ לא מוגדר")
         + fig("fb", gb, "אין גבול ב-$0$")
         + fig("fc", gc, "גבול $0$, ערך $1$")
         + "</div>",
   panel=st.card("f-1", "plain", "1. $\\frac{x^2-1}{x-1}$: אין ערך ב-$1$")
         + st.card("f-2", "plain", "2. $\\frac{|x|}{x}$: משמאל $-1$, מימין $1$")
         + st.card("f-3", "plain", "3. $\\lim\\limits_{x\\to0}x^2=0\\neq1=f(0)$")
         + st.card("f-t", "trap", "⚠️ מוגדר וגם גבול קיים: עדיין לא מספיק. צריך <b>שווים</b>"))

ex1 = Scene("ex1", "דוגמה: למלא חור", [
    P("דוגמה: $f(x)=\\frac{\\sqrt x-3}{x-9}$ כש-$x\\neq9$, ו-$f(9)=k$. לאיזה $k$ הפונקציה רציפה בתשע?",
      say="דוגמה: אֶף של אִקְס שווה שורש אִקְס פחות שלוש, חלקי אִקְס פחות תשע, כשאִקְס שונה מתשע. "
          "ואֶף של תשע שווה קֵיי. לאיזה קֵיי הפונקציה רציפה בתשע?", do=show("a-0")),
    P("לפי התנאי השלישי, קֵיי חייב להיות הגבול בתשע. אז מחשבים את הגבול."),
    P("הצבה ישירה נותנת אפס חלקי אפס. כשיש שורש, כופלים בצמוד.", do=show("a-1")),
    P("$x-9$ הוא הפרש ריבועים: $(\\sqrt x-3)(\\sqrt x+3)$.",
      say="אִקְס פחות תשע הוא הפרש ריבועים: שורש אִקְס פחות שלוש, כפול שורש אִקְס ועוד שלוש.", do=show("a-2")),
    P("מצמצמים, ונשאר אחת חלקי שורש אִקְס ועוד שלוש. עכשיו מותר להציב תשע.", do=show("a-3", "g1-f", "g1-h")),
    P("שורש תשע הוא שלוש, ולכן הגבול הוא אחת חלקי שש.", do=show("a-4")),
    P("בגרף יש חור בדיוק בגובה שישית. הערך $k=\\frac16$ סוגר את החור.",
      say="בגרף יש חור בדיוק בגובה שישית. הערך קֵיי שווה שישית סוגר את החור.", do=show("g1-k", "a-r")),
    P("לכל ערך אחר של $k$, הגבול קיים אבל שונה מהערך, והפונקציה לא רציפה בתשע.",
      say="לכל ערך אחר של קֵיי, הגבול קיים אבל שונה מהערך, והפונקציה לא רציפה בתשע.", hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$f(x)=\\dfrac{\\sqrt x-3}{x-9},\\quad f(9)=k$",
                     "$\\dfrac{0}{0}$",
                     "$x-9=(\\sqrt x-3)(\\sqrt x+3)$",
                     "$f(x)=\\dfrac{1}{\\sqrt x+3}$",
                     "$\\lim\\limits_{x\\to9}f(x)=\\dfrac{1}{3+3}=\\dfrac16$"], size=36, gap=12)
         + st.card("a-r", "rule", "🔑 $k=\\frac16$: הערך שווה לגבול"))

elem = Scene("elem", "פונקציות אלמנטריות", [
    P("בודקים את שלושת התנאים בכל נקודה? לא. יש כלל שחוסך את רוב העבודה.", do=show("r-0")),
    P("סכום, מכפלה, מנה כשהמכנה לא מתאפס, והרכבה של פונקציות רציפות, כולן רציפות.", do=show("r-1", "r-2")),
    P("פולינומים, שורשים, אקספוננט, לָן, סינוס וקוסינוס רציפים, ולכן כל צירוף שלהם רציף בתחום ההגדרה שלו.",
      do=show("r-3")),
    P("דוגמה: $\\frac{\\ln\\,x}{x-2}$. הלָן מוגדר כש-$x>0$, והמכנה מתאפס בשתיים.",
      say="דוגמה: לָן אִקְס חלקי אִקְס פחות שתיים. הלָן מוגדר כשאִקְס גדול מאפס, והמכנה מתאפס בשתיים.",
      do=show("e-0")),
    P("לכן הפונקציה רציפה בכל נקודה של אפס עד שתיים, ושל שתיים עד אינסוף. אין צורך בשום גבול.", do=show("e-1")),
    P("ובשתיים עצמה? שם היא לא מוגדרת, ולכן התנאי הראשון נופל. שם היא לא רציפה.", do=show("e-2")),
    P("כך שכל העבודה האמיתית היא בנקודות המיוחדות: אפסים של מכנה, ונקודות שבהן הנוסחה מתחלפת.",
      do=show("r-t"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("r-0", "plain", "$f,g$ רציפות ב-$a$:")
         + st.card("r-1", "ex", "$f+g,\\ \\ f\\cdot g,\\ \\ \\dfrac fg\\ \\ (g(a)\\neq0)$ רציפות")
         + st.card("r-2", "ex", "$f\\left(g(x)\\right)$ רציפה")
         + st.card("r-3", "rule", "🔑 אלמנטרית ← רציפה בכל תחום ההגדרה שלה")
         + "</div>",
   panel=w.eqs("e", ["$\\dfrac{\\ln\\,x}{x-2}$", "$D=(0,2)\\cup(2,\\infty)$", "$x=2$: לא מוגדרת"], size=38, gap=16)
         + st.card("r-t", "trap", "⚠️ העבודה: מכנים מתאפסים ונקודות תפר"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: האם הפונקציה המפוצלת הזו רציפה באפס? בודקים את שלושת התנאים."),
    P("הערך נתון: $f(0)=\\frac12$. תנאי ראשון מתקיים.", say="הערך נתון: אֶף של אפס שווה חצי. תנאי ראשון מתקיים.",
      do=show("x-0")),
    P("משמאל: מחלקים ומכפילים באִקְס ובשתיים אִקְס, כדי לקבל גבולות מוכרים.", do=show("x-1")),
    P("אִי בחזקת אִקְס פחות אחת, חלקי אִקְס, שואף לאחת. שתיים אִקְס חלקי סינוס שתיים אִקְס, גם לאחת.",
      do=show("x-2")),
    P("ונשאר חצי. הגבול משמאל הוא חצי.", do=show("x-3", "g3-l")),
    P("מימין יש שני מחוברים. הראשון, אִקְס לָן אִקְס, הוא אפס כפול מינוס אינסוף.", do=show("x-4")),
    P("מציבים אִקְס שווה אִי בחזקת מינוס טִי, ומקבלים מינוס טִי חלקי אִי בחזקת טִי. האקספוננט מנצח, והגבול אפס.",
      do=show("x-5")),
    P("השני: מציבים אִקְס שווה סינוס טִי. ארקסינוס אִקְס חלקי אִקְס הופך לטִי חלקי סינוס טִי, ששואף לאחת.",
      do=show("x-6")),
    P("לכן מימין: אפס ועוד חצי כפול אחת, כלומר חצי.", do=show("x-7", "g3-r")),
    P("שני הגבולות החד-צדדיים שווים חצי, וגם הערך חצי. הפונקציה רציפה באפס.", do=show("g3-p", "x-ok")),
    P("המלכודת: לבדוק צד אחד בלבד, או לשכוח את המחובר עם הארקסינוס. כאן כל חלק משנה את התשובה.",
      do=show("x-t"), hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>'
         + w.eqs("x", ["$f(0)=\\frac12$",
                       "$\\frac{e^x-1}{\\sin\\,2x}=\\frac{e^x-1}{x}\\cdot\\frac{2x}{\\sin\\,2x}\\cdot\\frac12$",
                       "$\\to1\\cdot1\\cdot\\frac12$",
                       "$\\lim\\limits_{x\\to0^-}f(x)=\\frac12$",
                       "$x\\,\\ln\\,x\\ \\ \\left(0\\cdot(-\\infty)\\right)$",
                       "$x=e^{-t}:\\ \\ -\\frac{t}{e^{t}}\\to0$",
                       "$x=\\sin\\,t:\\ \\ \\frac{\\arcsin\\,x}{x}=\\frac{t}{\\sin\\,t}\\to1$",
                       "$\\lim\\limits_{x\\to0^+}f(x)=0+\\frac12\\cdot1=\\frac12$"], size=27, gap=2),
   panel=w.stem(Q["id"], 'האם הפונקציה <span class="nobr">$f(x)=\\begin{cases}\\frac{e^x-1}{\\sin\\,2x}, &amp; x&lt;0\\\\ '
                         '\\frac{1}{2}, &amp; x=0\\\\ x\\,\\ln\\,x+\\frac{\\arcsin\\,x}{2x}, &amp; x&gt;0\\end{cases}$</span> '
                         'רציפה ב-$x=0$?')
         + st.card("x-ok", "rule", "🔑 $\\frac12=\\frac12=f(0)$: <b>רציפה</b>")
         + st.card("x-t", "trap", "⚠️ שני הצדדים, וכל המחוברים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: רציפות בנקודה היא שלושה תנאים: ערך מוגדר, גבול קיים, והם שווים.", do=show("s-1")),
    P("כל תנאי יכול ליפול לבד: חור, קפיצה, או ערך שהוזז.", do=show("s-2")),
    P("כדי לתקן חור, מגדירים את הערך להיות הגבול.", do=show("s-3")),
    P("ופונקציה אלמנטרית רציפה בכל תחום ההגדרה שלה. העבודה היא בנקודות המיוחדות. נתראה ברמה הבאה.",
      do=show("s-4"), hold=0.6),
], stage='<div class="iv-big">$\\lim\\limits_{x\\to a}f(x)=f(a)$</div>',
   panel=st.card("s-1", "rule", "🔑 ערך, גבול, ושוויון")
         + st.card("s-2", "plain", "חור · קפיצה · ערך שהוזז")
         + st.card("s-3", "rule", "🔑 לתקן חור: $f(a)=$ הגבול")
         + st.card("s-4", "trap", "⚠️ העבודה: מכנים ונקודות תפר"))

VIDEO = Video("C01", "ana_cont", "רציפות בנקודה", ac.bidi([title, idea, fails, ex1, elem, exam, recap]),
              bank={"20B-C-Q3a": None})
