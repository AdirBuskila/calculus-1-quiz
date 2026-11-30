# -*- coding: utf-8 -*-
"""I08 · חקירה מלאה: פונקציה רציונלית — video script (build: tools/video/vid.py I08).

Source: courses/investigation/C08.js (lesson + goal). Exam anchor: 17A-A-Q1, the whole investigation of
(4x²-2x-1)/(x-1) = 4x + 2 + 1/(x-1) (max (1/2, 2), min (3/2, 10), f'' = 2/(x-1)³ with no inflection, vertical x = 1,
slant y = 4x + 2, intercepts (0,1) and ((1±√5)/4, 0)), an open question (bank key None) that no guided quiz uses.
Avoided on purpose: the C08 quiz function (x²-2x+2)/(x-1) (domain, division remainder, extrema, inflection,
asymptotes, max/min gap), the lesson's x²/(x-1), and the boss functions (x³-1)/x², x³/(x²-1).
Worked example: (x²+3)/(x+1) = x - 1 + 4/(x+1) (max (-3,-6), min (1,2): the max is below the min; no inflection;
vertical x = -1, slant y = x - 1). Every value is computed with sympy and asserted.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w

x = w.X
oo = sp.oo

# ---------------------------------------------------------------- example: (x^2+3)/(x+1)
F1 = (x**2 + 3) / (x + 1)
q, r = sp.div(x**2 + 3, x + 1, x)
assert q == x - 1 and r == 4
assert w.domain(F1) == sp.S.Reals - sp.FiniteSet(-1)
assert F1.subs(x, 0) == 3 and w.zeros(F1) == []
D1 = sp.diff(F1, x)
assert sp.simplify(D1 - (1 - 4 / (x + 1)**2)) == 0
assert sp.simplify(D1 - (x + 3) * (x - 1) / (x + 1)**2) == 0
P1 = [-3, -1, 1]
S1 = [w.signs(x + 3, P1), w.signs(x - 1, P1), w.signs((x + 1)**2, P1), w.signs(D1, P1)]
S1[2][3] = "x"
assert S1[3] == ["+", "0", "-", "x", "-", "0", "+"]
assert F1.subs(x, -3) == -6 and F1.subs(x, 1) == 2
DD1 = sp.diff(F1, x, 2)
assert sp.simplify(DD1 - 8 / (x + 1)**3) == 0
assert w.signs(DD1, [-1]) == ["-", "x", "+"]
assert sp.limit(F1, x, -1, "+") == oo and sp.limit(F1, x, -1, "-") == -oo
for s in (oo, -oo):
    assert sp.limit(F1 - (x - 1), x, s) == 0
T1 = w.SignTable("t1", ["$-3$", "$-1$", "$1$"], [
    ("$x+3$", S1[0]), ("$x-1$", S1[1]), ("$(x+1)^2$", S1[2]), ("$f'(x)$", S1[3]),
    ("$f(x)$", ["up", "max", "down", "x", "down", "min", "up"])], size=28)

# ---------------------------------------------------------------- exam 17A-A-Q1
Q = BANK["17A-A-Q1"]
assert Q.get("correctId") is None and "\\frac{4x^2-2x-1}{x-1}" in Q["question"]
sol = Q["solution"].replace(" ", "")
assert "y=4x+2" in sol and "y_{max}=y(0.5)=2" in sol and "y_{min}=y(1.5)=10" in sol and "y''=\\frac{2}{(x-1)^3}" in sol
F3 = (4 * x**2 - 2 * x - 1) / (x - 1)
q3, r3 = sp.div(4 * x**2 - 2 * x - 1, x - 1, x)
assert q3 == 4 * x + 2 and r3 == 1
assert w.domain(F3) == sp.S.Reals - sp.FiniteSet(1)
assert F3.subs(x, 0) == 1
Z3 = w.zeros(F3)
assert [sp.nsimplify(z) for z in Z3] == [(1 - sp.sqrt(5)) / 4, (1 + sp.sqrt(5)) / 4] or \
    sp.simplify(Z3[0] - (1 - sp.sqrt(5)) / 4) == 0 and sp.simplify(Z3[1] - (1 + sp.sqrt(5)) / 4) == 0
D3 = sp.diff(F3, x)
assert sp.simplify(D3 - (4 - 1 / (x - 1)**2)) == 0
assert sp.simplify(D3 - (2 * x - 1) * (2 * x - 3) / (x - 1)**2) == 0
H = sp.Rational(1, 2)
P3 = [H, 1, 3 * H]
S3 = w.signs(D3, P3)
assert S3 == ["+", "0", "-", "x", "-", "0", "+"]
assert F3.subs(x, H) == 2 and F3.subs(x, 3 * H) == 10
DD3 = sp.diff(F3, x, 2)
assert sp.simplify(DD3 - 2 / (x - 1)**3) == 0
assert w.signs(DD3, [1]) == ["-", "x", "+"]
assert sp.limit(F3, x, 1, "+") == oo and sp.limit(F3, x, 1, "-") == -oo
for s in (oo, -oo):
    assert sp.limit(F3 - (4 * x + 2), x, s) == 0
T3 = w.SignTable("t3", ["$\\frac12$", "$1$", "$\\frac32$"], [
    ("$f'(x)$", S3), ("$f(x)$", ["up", "max", "down", "x", "down", "min", "up"]),
    ("$f''(x)$", ["-", "", "-", "x", "+", "", "+"]), ("", ["cap", "", "cap", "x", "cup", "", "cup"])], size=30)
assert w.signs(DD3, P3) == ["-", "", "-", "x", "+", "", "+"]

# ---------------------------------------------------------------- figures
def graph1(pf, vis=()):
    h = lambda k: k not in vis
    g = w.Graph(pf, (-7, 5), (-14, 10), w=900, h=290, xticks=[(-5, "-5"), (-3, "-3"), (-1, "-1"), (1, "1"), (3, "3")],
                yticks=[(-10, "-10"), (-6, "-6"), (2, "2"), (6, "6")])
    g.fn(f"{pf}-s", x - 1, -7, 5, kind="d", dash=True, hidden=h("s"))
    g.fn(f"{pf}-f", F1, -7, 5, n=2000, hidden=h("f"))
    g.vline(f"{pf}-v", -1, kind="bad", hidden=h("v"))
    g.dot(f"{pf}-y", 0, 3, "(0, 3)", dx=16, dy=-14, kind="ink", hidden=h("y"))
    g.dot(f"{pf}-M", -3, -6, "(−3, −6) max", dx=-14, dy=-18, anchor="end", kind="ok", hidden=h("M"))
    g.dot(f"{pf}-m", 1, 2, "(1, 2) min", dx=18, dy=34, kind="ok", hidden=h("m"))
    return g


def graph3(pf, vis=()):
    h = lambda k: k not in vis
    g = w.Graph(pf, (-2, 4), (-10, 24), w=900, h=330, xticks=[(-1, "-1"), (1, "1"), (2, "2"), (3, "3")],
                yticks=[(-6, "-6"), (2, "2"), (10, "10"), (18, "18")])
    g.fn(f"{pf}-s", 4 * x + 2, -2, 4, kind="d", dash=True, hidden=h("s"))
    g.fn(f"{pf}-f", F3, -2, 4, n=2000, hidden=h("f"))
    g.vline(f"{pf}-v", 1, kind="bad", hidden=h("v"))
    g.dot(f"{pf}-M", 0.5, 2, "(½, 2) max", dx=-14, dy=-18, anchor="end", kind="ok", hidden=h("M"))
    g.dot(f"{pf}-m", 1.5, 10, "(3/2, 10) min", dx=18, dy=30, kind="ok", hidden=h("m"))
    g.label(f"{pf}-sl", 2.1, 18, "y = 4x + 2", kind="d", hidden=h("sl"))
    return g


g1, g1b = graph1("g1"), graph1("g1b", vis="f y M m".split())
g3, g3c = graph3("g3"), graph3("g3c", vis="f v M m".split())
T3c = w.SignTable("t3c", T3.points, T3.rows, size=30)

STEM = w.stem(Q["id"], 'חקרו את <span class="nobr">$y=\\dfrac{4x^2-2x-1}{x-1}$</span>: תחום, עלייה וירידה, קיצון, '
                       'קמירות, פיתול, אסימפטוטות.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחקור עד הסוף פונקציה רציונלית, עם אסימפטוטה אנכית ומשופעת."),
    P("הצעד החשוב: לחלק פולינומים **לפני** שגוזרים. נראה כמה עבודה זה חוסך."),
    P("ובסוף נחקור עד הסוף פונקציה ממבחן.", hold=0.4),
], stage='<div class="kicker">I08 · חקירת פונקציה</div><h1>חקירה מלאה: פונקציה רציונלית</h1>'
         '<p>לחלק פולינומים ולהריץ את כל רשימת החקירה על פונקציה רציונלית עם אסימפטוטה אנכית ומשופעת.</p>',
   layout="title")

ex1 = Scene("ex1", "דוגמה: חילוק ונגזרת", [
    P("הדוגמה: $f(x)=\\frac{x^2+3}{x+1}$. המונה גבוה בדרגה אחת מהמכנה, ולכן מחלקים קודם.",
      say="הדוגמה: אֶף של אִקְס שווה אִקְס בריבוע ועוד שלוש, חלקי אִקְס ועוד אחת. המונה גבוה בדרגה אחת מהמכנה, ולכן מחלקים קודם.",
      do=show("a-0")),
    P("$(x+1)(x-1)=x^2-1$. השארית: $4$.", say="אִקְס ועוד אחת, כפול אִקְס פחות אחת, הוא אִקְס בריבוע פחות אחת. השארית: ארבע.", do=show("a-1")),
    P("ולכן $f(x)=x-1+\\frac{4}{x+1}$.", say="ולכן הפונקציה היא אִקְס פחות אחת, ועוד ארבע חלקי אִקְס ועוד אחת.", do=show("a-2")),
    P("תחום: $x\\neq-1$. ציר $y$: $(0,3)$. והמונה $x^2+3$ לא מתאפס: אין חיתוך עם ציר $x$.", say="תחום: בלי מינוס אחת. ציר וַואי: אפס ושלוש. והמונה, אִקְס בריבוע ועוד שלוש, לא מתאפס: אין חיתוך עם ציר אִקְס.",
      do=show("a-3", "g1-f", "g1-v", "g1-y")),
    P("עכשיו הנגזרת קלה: $f'=1-\\frac{4}{(x+1)^2}$.", say="עכשיו הנגזרת קלה: אחת, פחות ארבע חלקי אִקְס ועוד אחת בריבוע.", do=show("a-4")),
    P("במכנה משותף: $f'=\\frac{(x+3)(x-1)}{(x+1)^2}$.", say="במכנה משותף: אִקְס ועוד שלוש, כפול אִקְס פחות אחת, חלקי אִקְס ועוד אחת בריבוע.",
      do=show("a-5", "t1-r0", "t1-r1", "t1-r2")),
    P("הסימנים: פלוס, מינוס, מינוס, פלוס. ומינוס אחת לא בתחום, באמצע.", do=show("t1-r3")),
    P("מקסימום מקומי במינוס שלוש, מינוס שש. ומינימום מקומי באחת, שתיים.", do=show("t1-r4", "g1-M", "g1-m")),
    P("המקסימום נמוך מהמינימום. זה תקין: האסימפטוטה האנכית מפרידה בין שני הענפים.", do=show("a-t"), hold=0.3),
], stage=f'<div class="iv-col">{g1.svg()}{T1.html()}</div>',
   panel=w.eqs("a", ["$f(x)=\\dfrac{x^2+3}{x+1}$", "$x^2+3=(x+1)(x-1)+4$", "$f(x)=x-1+\\dfrac{4}{x+1}$",
                     "$x\\neq{-1}$ · $(0,3)$", "$f'=1-\\dfrac{4}{(x+1)^2}$", "$f'=\\dfrac{(x+3)(x-1)}{(x+1)^2}$"],
               size=32, gap=6)
         + st.card("a-t", "trap", "⚠️ מקסימום מקומי נמוך ממינימום מקומי: תקין"))

ex1b = Scene("ex1b", "דוגמה: עקמומיות ואסימפטוטות", [
    P("נגזרת שנייה, שוב מהצורה המחולקת: $f''(x)=\\frac{8}{(x+1)^3}$.", say="נגזרת שנייה, שוב מהצורה המחולקת: שמונה חלקי אִקְס ועוד אחת בשלישית.", do=show("b-0")),
    P("היא אף פעם לא אפס. הסימן מתחלף רק במינוס אחת, שמחוץ לתחום. ולכן אין נקודת פיתול.", do=show("b-1")),
    P("משמאל למינוס אחת הגרף כלפי מטה, ומימין כלפי מעלה.", do=show("b-2")),
    P("אסימפטוטות: ליד $-1$ השבר $\\frac{4}{x+1}$ מתפוצץ: מימין ל-$\\infty$, ומשמאל ל-$-\\infty$.", say="אסימפטוטות: ליד מינוס אחת, השבר ארבע חלקי אִקְס ועוד אחת מתפוצץ. מימין לאינסוף, ומשמאל למינוס אינסוף.",
      do=show("b-3", "g1b-v")),
    P("ובשני הצדדים השבר שואף ל-$0$. ולכן $y=x-1$ אסימפטוטה משופעת, ישר מהחילוק.", say="ובשני הצדדים השבר שואף לאפס. ולכן וַואי שווה אִקְס פחות אחת אסימפטוטה משופעת, ישר מהחילוק.",
      do=show("b-4", "g1b-s"), hold=0.4),
], stage=f'<div class="iv-col">{g1b.svg()}</div>',
   panel=st.card("b-0", "ex", "$f''(x)=\\dfrac{8}{(x+1)^3}$")
         + st.card("b-1", "plain", "$f''\\neq0$, מחליפה סימן רק ב-${-1}$ (מחוץ לתחום): אין פיתול")
         + st.card("b-2", "plain", "$\\cap$ כש-$x&lt;{-1}$ · $\\cup$ כש-$x&gt;{-1}$")
         + st.card("b-3", "rule", "🔑 אנכית $x={-1}$")
         + st.card("b-4", "rule", "🔑 משופעת $y=x-1$ ב-$\\pm\\infty$"))

exam = Scene("exam", "שאלה ממבחן: חלק ראשון", [
    P("ועכשיו שאלה ממבחן: חקרו את $\\frac{4x^2-2x-1}{x-1}$.",
      say="ועכשיו שאלה ממבחן: חקרו את ארבע אִקְס בריבוע פחות שתיים אִקְס פחות אחת, חלקי אִקְס פחות אחת."),
    P("מחלקים: $(x-1)(4x+2)=4x^2-2x-2$. השארית: $1$.", say="מחלקים: אִקְס פחות אחת, כפול ארבע אִקְס ועוד שתיים, נותן ארבע אִקְס בריבוע פחות שתיים אִקְס פחות שתיים. השארית: אחת.",
      do=show("e-0")),
    P("ולכן $f(x)=4x+2+\\frac{1}{x-1}$. התחום: $x\\neq1$.", say="ולכן: ארבע אִקְס ועוד שתיים, ועוד אחת חלקי אִקְס פחות אחת. התחום: בלי אחת.", do=show("e-1")),
    P("הנגזרת: $f'=4-\\frac{1}{(x-1)^2}=\\frac{(2x-1)(2x-3)}{(x-1)^2}$.", say="הנגזרת: ארבע, פחות אחת חלקי אִקְס פחות אחת בריבוע. במכנה משותף ובפירוק: שתיים אִקְס פחות אחת, כפול שתיים אִקְס פחות שלוש.",
      do=show("e-2")),
    P("אפסים בחצי ובשלושה חצאים, ואחת באמצע, מחוץ לתחום. הסימנים: פלוס, מינוס, מינוס, פלוס.",
      do=show("t3-r0", "g3-f", "g3-v")),
    P("מקסימום מקומי בחצי. הערך: שתיים ועוד שתיים, ועוד אחת חלקי מינוס חצי. כלומר שתיים.",
      do=show("t3-r1", "g3-M", "e-3")),
    P("ומינימום מקומי בשלושה חצאים: שש ועוד שתיים, ועוד אחת חלקי חצי. כלומר עשר.", do=show("g3-m", "e-4"), hold=0.3),
], stage=f'<div class="iv-col">{g3.svg()}{T3.html()}</div>',
   panel=STEM
         + w.eqs("e", ["$4x^2-2x-1=(x-1)(4x+2)+1$", "$f(x)=4x+2+\\dfrac{1}{x-1}$",
                       "$f'=\\dfrac{(2x-1)(2x-3)}{(x-1)^2}$"], size=30, gap=6)
         + st.card("e-3", "rule", "max $\\left(\\frac12,\\ 2\\right)$")
         + st.card("e-4", "rule", "min $\\left(\\frac32,\\ 10\\right)$"))

exam2 = Scene("exam2", "שאלה ממבחן: חלק שני", [
    P("נגזרת שנייה, מהצורה המחולקת: $f''(x)=\\frac{2}{(x-1)^3}$.", say="נגזרת שנייה, מהצורה המחולקת: שתיים חלקי אִקְס פחות אחת בשלישית.", do=show("f-0")),
    P("שלילית משמאל לאחת, וחיובית מימין. הסימן מתחלף רק באחת, שמחוץ לתחום: אין נקודת פיתול.",
      do=show("t3c-r2", "t3c-r3", "f-1")),
    P("אנכית: ליד $1$, השבר $\\frac{1}{x-1}$ שואף ל-$\\infty$ מימין, ול-$-\\infty$ משמאל.", say="אסימפטוטה אנכית: ליד אחת, השבר אחת חלקי אִקְס פחות אחת שואף לאינסוף מימין, ולמינוס אינסוף משמאל.",
      do=show("f-2")),
    P("ומשופעת: השבר שואף ל-$0$ בשני הצדדים, ולכן $y=4x+2$.", say="ומשופעת: השבר שואף לאפס בשני הצדדים, ולכן וַואי שווה ארבע אִקְס ועוד שתיים.", do=show("f-3", "g3c-s", "g3c-sl")),
    P("חיתוכים: $f(0)=1$. והמשוואה הריבועית במונה נותנת $x=\\frac{1\\pm\\sqrt5}{4}$.", say="חיתוכים: אֶף של אפס שווה אחת. ומשוואה ריבועית במונה נותנת אחת פלוס מינוס שורש חמש, חלקי ארבע.",
      do=show("f-4")),
    P("וכל התשובות האלה מופיעות בפתרון הרשמי. והכול יצא מהר, בזכות החילוק בהתחלה.", do=show("f-r"), hold=0.5),
], stage=f'<div class="iv-col">{g3c.svg()}{T3c.html().replace('id="t3c-r0" class="iv-st-r h"', 'id="t3c-r0" class="iv-st-r"').replace('id="t3c-r1" class="iv-st-r h"', 'id="t3c-r1" class="iv-st-r"')}</div>',
   panel=st.card("f-0", "ex", "$f''(x)=\\dfrac{2}{(x-1)^3}$")
         + st.card("f-1", "plain", "$\\cap$ כש-$x&lt;1$ · $\\cup$ כש-$x&gt;1$ · אין פיתול")
         + st.card("f-2", "plain", "אנכית $x=1$: $-\\infty$ משמאל, $+\\infty$ מימין")
         + st.card("f-3", "rule", "🔑 משופעת $y=4x+2$ ב-$\\pm\\infty$")
         + st.card("f-4", "plain", "$(0,1)$ · $\\left(\\frac{1\\pm\\sqrt5}{4},\\ 0\\right)$")
         + st.card("f-r", "rule", "🔑 מחלקים <b>לפני</b> שגוזרים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בפונקציה רציונלית שהמונה גבוה בדרגה אחת, מחלקים פולינומים לפני הכול.", do=show("r-1")),
    P("הישר שיוצא מהחילוק הוא האסימפטוטה המשופעת, והנגזרות נעשות פשוטות.", do=show("r-2")),
    P("החלפת סימן ליד אסימפטוטה אנכית היא לא פיתול ולא קיצון.", do=show("r-3")),
    P("ומקסימום מקומי יכול להיות נמוך ממינימום מקומי. נתראה במבחן המסכם.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$f(x)=ax+b+\\dfrac{r}{x-c}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 מחלקים לפני שגוזרים")
         + st.card("r-2", "rule", "🔑 הישר מהחילוק = המשופעת")
         + st.card("r-3", "trap", "⚠️ ליד אנכית: לא פיתול, לא קיצון")
         + st.card("r-4", "trap", "⚠️ max מקומי יכול להיות מתחת ל-min מקומי"))

VIDEO = Video("I08", "investigation", "חקירה מלאה: פונקציה רציונלית",
              [title, ex1, ex1b, exam, exam2, recap], bank={"17A-A-Q1": None})
