# -*- coding: utf-8 -*-
"""I01 · תחום הגדרה וחיתוכים — video script (build: tools/video/vid.py I01).

Source: courses/investigation/C01.js (lesson + goal). Exam anchor: 23A-B-Q1 parts א-ב (domain and intercepts of
(ln x - 1)/ln x), an open question (bank key None) that no guided quiz uses; parts ג-ה are left for later levels.
Avoided on purpose: every C01 quiz function (x/(x²-9), ln(4-x²), √x/(x-1), (2x²+x-6)/(x-2), (x²-1)/(x-1),
x·e^{1/(x-3)}), the lesson's own example (x²-4)/(x+1), 25B-B-Q1 (x·e^{1/(x-2)}, a near twin of the C01 quiz item) and
the boss functions (24B-A-Q1, 24B-B-Q1, 24A-B-Q1, 23B-B-Q1).
Worked examples: (x+2)/(x²-4x) (two excluded points, no y-intercept) and √(x+1)·ln(3-x) (closed vs open endpoint,
three intercepts). Every domain, zero and value is computed with sympy (w_investigation.domain / zeros) and asserted.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w

x = w.X
I = sp.Interval

# ---------------------------------------------------------------- example 1: (x+2)/(x^2-4x)
F1 = (x + 2) / (x**2 - 4 * x)
assert sp.factor(x**2 - 4 * x) == x * (x - 4)
assert w.domain(F1) == sp.S.Reals - sp.FiniteSet(0, 4)
assert w.zeros(F1) == [-2]
assert not w.domain(F1).contains(0)                       # no y-intercept

# ---------------------------------------------------------------- example 2: sqrt(x+1) * ln(3-x)
F2 = sp.sqrt(x + 1) * sp.log(3 - x)
assert sp.solveset(x + 1 >= 0, x, sp.S.Reals) == I(-1, sp.oo)
assert sp.solveset(3 - x > 0, x, sp.S.Reals) == I.open(-sp.oo, 3)
assert w.domain(F2) == I.Ropen(-1, 3)                    # -1 belongs (√0 = 0), 3 does not (ln 0)
assert F2.subs(x, 0) == sp.log(3)                         # y-intercept (0, ln 3)
assert w.zeros(F2) == [-1, 2]
assert sp.log(3 - x).subs(x, 2) == 0 and sp.sqrt(x + 1).subs(x, -1) == 0
LN3 = float(sp.log(3))
assert abs(LN3 - 1.0986) < 1e-4

# ---------------------------------------------------------------- exam 23A-B-Q1 (parts א-ב)
Q = BANK["23A-B-Q1"]
assert Q.get("correctId") is None and "\\ln(x)-1" in Q["question"]
sol = Q["solution"].replace(" ", "")
assert "x>0,\\x\\neq1" in sol and "(e,0)" in sol
F3 = (sp.log(x) - 1) / sp.log(x)
assert w.domain(F3) == I.open(0, 1) | I.open(1, sp.oo)
assert sp.solveset(sp.log(x), x, I.open(0, sp.oo)) == sp.FiniteSet(1)   # the denominator vanishes at 1, not at 0
assert w.zeros(F3) == [sp.E]
assert sp.log(x).subs(x, sp.E) == 1                       # at x = e the denominator is 1, not 0
assert sp.limit(F3, x, 0, "+") == 1                       # (drawn near the y axis; not used as a claim)

# ---------------------------------------------------------------- figures
g1 = w.Graph("g1", (-4, 7), (-4, 4), w=900, h=440, yticks=[(-2, "-2"), (2, "2")],
             xticks=[(-2, "-2"), (2, "2"), (4, "4"), (6, "6")])
g1.fn("g1-f", F1, -4, 7)
g1.vline("g1-v0", 0, kind="bad")
g1.vline("g1-v4", 4, "x = 4", kind="bad")
g1.dot("g1-p", -2, 0, "(−2, 0)", dx=-14, dy=-20, anchor="end", kind="ok")

n1 = w.NumLine("n1", -4, 7, [(-2, "-2"), (0, "0"), (4, "4")], w=900, h=120)
n1.seg("n1-s0", None, 0)
n1.seg("n1-s1", 0, 4)
n1.seg("n1-s2", 4, None)
n1.cross("n1-c0", 0)
n1.cross("n1-c4", 4)


def cond_line(pfx, a, b, closed_a, closed_b, kind):
    L = w.NumLine(pfx, -3, 5, [(-1, "-1"), (0, "0"), (3, "3")], w=760, h=110)
    L.seg(f"{pfx}-s", a, b, kind, hidden=False)          # the whole row fades in at once
    if a is not None:
        L.end(f"{pfx}-ea", a, closed_a, kind, hidden=False)
    if b is not None:
        L.end(f"{pfx}-eb", b, closed_b, kind, hidden=False)
    return L.svg()


NL_ROOT = cond_line("m1", -1, None, True, None, "a")
NL_LN = cond_line("m2", None, 3, None, False, "b")
NL_D = cond_line("m3", -1, 3, True, False, "ok")


def nrow(id_, label, svg):
    return (f'<div id="{id_}" class="h" style="display:flex;align-items:center;gap:24px;direction:rtl">'
            f'<div style="width:220px;font-size:30px;text-align:right">{label}</div>{svg}</div>')


g2 = w.Graph("g2", (-2, 3.6), (-2.2, 1.8), w=900, h=560, xticks=[(-1, "-1"), (1, "1"), (2, "2"), (3, "3")],
             yticks=[(-2, "-2"), (-1, "-1"), (1, "1")])
g2.band("g2-band", -1, 3)
g2.fn("g2-f", F2, -1, 3)
g2.vline("g2-v3", 3, "x = 3", kind="bad", ly=1.8)
g2.dot("g2-py", 0, LN3, "(0, ln3)", dx=16, dy=-18, kind="b")
g2.dot("g2-p1", -1, 0, "(−1, 0)", dx=-14, dy=-20, anchor="end", kind="ok")
g2.dot("g2-p2", 2, 0, "(2, 0)", dx=14, dy=-20, kind="ok")

g3 = w.Graph("g3", (0, 6.5), (-4, 4), w=900, h=440, xticks=[(1, "1"), (2, "2"), (math.e, "e"), (4, "4"), (5, "5"), (6, "6")],
             yticks=[(-2, "-2"), (2, "2")])
g3.fn("g3-f", F3, 0.0005, 6.5, n=2000)
g3.vline("g3-v1", 1, "x = 1", kind="bad")
g3.dot("g3-p", math.e, 0, "(e, 0)", dx=14, dy=-20, kind="ok")

n3 = w.NumLine("n3", -1, 6.5, [(0, "0"), (1, "1"), (math.e, "e")], w=900, h=120)
n3.seg("n3-s0", 0, 1)
n3.seg("n3-s1", 1, None)
n3.end("n3-e0", 0, False)
n3.cross("n3-c1", 1)

STEM = w.stem(Q["id"], 'חקרו את הפונקציה <span class="nobr">$f(x)=\\dfrac{\\ln(x)-1}{\\ln(x)}$</span>: '
                       '(א) תחום הגדרה, (ב) נקודות חיתוך עם הצירים.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעשה את הצעד הראשון של כל חקירת פונקציה."),
    P("נמצא איפה הפונקציה בכלל מוגדרת, ואיפה היא חותכת את הצירים."),
    P("ובסוף נפתור את שני הסעיפים הראשונים של שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">I01 · חקירת פונקציה</div><h1>תחום הגדרה וחיתוכים</h1>'
         '<p>למצוא את תחום ההגדרה של פונקציה ואת נקודות החיתוך שלה עם הצירים, בלי להכניס נקודה שמחוץ לתחום.</p>',
   layout="title")

idea = Scene("idea", "תחום הגדרה", [
    P("חקירת פונקציה מתחילה תמיד באותה שאלה: איפה הפונקציה בכלל קיימת?"),
    P("תחום ההגדרה הוא כל ערכי $x$ שמותר להציב בפונקציה. בקורס הזה שלושה דברים מוציאים ממנו נקודות."),
    P("ראשון: מכנה. אסור לחלק באפס, ולכן המכנה חייב להיות שונה מאפס.", do=show("i-1")),
    P("שני: שורש. מה שמתחת לשורש חייב להיות גדול או שווה לאפס. אפס מותר, כי שורש של אפס הוא אפס.",
      do=show("i-2")),
    P("שלישי: לוגריתם. מה שבתוך הלָן חייב להיות גדול **ממש** מאפס. כאן אפס אסור.", do=show("i-3")),
    P("ואקספוננט לא מוציא כלום: אִי בחזקת משהו מוגדר בכל מקום שבו המעריך מוגדר.", do=show("i-4"), hold=0.3),
    P("וכשיש כמה תנאים, התחום הוא החיתוך שלהם: כל התנאים צריכים להתקיים יחד.", do=show("i-r")),
    P("את התחום כותבים לפני כל חישוב אחר. נקודה שנפסלה כאן לא תחזור בשום סעיף.", do=show("i-r2"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("i-1", "ex", "מכנה: $g(x)\\neq 0$")
         + st.card("i-2", "ex", "שורש $\\sqrt{g(x)}$: $g(x)\\ge 0$")
         + st.card("i-3", "ex", "לוגריתם $\\ln\\left(g(x)\\right)$: $g(x)&gt;0$")
         + st.card("i-4", "plain", "$e^{g(x)}$: אין תנאי נוסף")
         + "</div>",
   panel=st.card("i-r", "rule", "🔑 התחום = כל התנאים <b>יחד</b>")
         + st.card("i-r2", "rule", "🔑 קודם תחום, אחר כך כל השאר"))

axes = Scene("axes", "חיתוך עם הצירים", [
    P("אחרי התחום מחפשים את נקודות החיתוך עם הצירים."),
    P("ציר $y$: מציבים $x=0$. אבל רק אם אפס נמצא בתחום.", do=show("x-1")),
    P("ציר $x$: פותרים $f(x)=0$, ובודקים כל פתרון מול התחום.", do=show("x-2")),
    P("פתרון שנופל מחוץ לתחום הוא **לא** נקודת חיתוך: שם הפונקציה בכלל לא קיימת.", do=show("x-t")),
    P("ועוד עובדה שחוסכת עבודה: אִי בחזקת משהו תמיד חיובי, ולכן הוא אף פעם לא מאפס את הפונקציה.",
      do=show("x-3"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("x-1", "ex", "ציר $y$: מציבים $x=0$, אם $0$ בתחום")
         + st.card("x-2", "ex", "ציר $x$: פותרים $f(x)=0$, ובודקים מול התחום")
         + st.card("x-3", "plain", "$e^{g(x)}&gt;0$ תמיד: לא מתאפס")
         + "</div>",
   panel=st.card("x-t", "trap", "⚠️ פתרון של $f(x)=0$ מחוץ לתחום הוא <b>לא</b> חיתוך"))

ex1 = Scene("ex1", "דוגמה: מכנה", [
    P("דוגמה ראשונה: $f(x)=\\frac{x+2}{x^2-4x}$.",
      say="דוגמה ראשונה: אֶף של אִקְס שווה אִקְס ועוד שתיים, חלקי אִקְס בריבוע פחות ארבע אִקְס.", do=show("a-0")),
    P("יש כאן רק מכנה, ולכן יש תנאי אחד: המכנה שונה מאפס.", do=show("a-1")),
    P("מפרקים לגורמים: $x(x-4)$. מכפלה מתאפסת כשאחד הגורמים מתאפס.",
      say="מפרקים לגורמים: אִקְס, כפול אִקְס פחות ארבע. מכפלה מתאפסת כשאחד הגורמים מתאפס.", do=show("a-2")),
    P("ולכן מוציאים שתי נקודות: אפס וארבע.", do=show("a-3", "n1-c0", "n1-c4")),
    P("התחום: כל הישר, חוץ מאפס וחוץ מארבע.", do=show("n1-s0", "n1-s1", "n1-s2")),
    P("עכשיו ציר $y$. היינו מציבים אפס, אבל אפס **לא** בתחום.", do=show("a-4")),
    P("ולכן אין חיתוך עם ציר $y$. הגרף אפילו לא נוגע בו.", do=show("g1-f", "g1-v0", "g1-v4")),
    P("ציר $x$: שבר מתאפס כשהמונה מתאפס. $x+2=0$, כלומר $x=-2$.", do=show("a-5")),
    P("ומינוס שתיים נמצא בתחום, אז זו נקודת חיתוך: מינוס שתיים, אפס.", do=show("g1-p")),
    P("שימו לב לסדר: קודם תחום, ורק אחר כך חיתוכים. כך לא נופלים על נקודה אסורה.", hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}{n1.svg()}</div>',
   panel=w.eqs("a", ["$f(x)=\\dfrac{x+2}{x^2-4x}$", "$x^2-4x\\neq0$", "$x(x-4)\\neq0$", "$x\\neq0,\\ \\ x\\neq4$"],
               size=40, gap=16)
         + st.card("a-4", "trap", "ציר $y$: $0$ לא בתחום, אין חיתוך")
         + st.card("a-5", "rule", "ציר $x$: $x+2=0$, הנקודה $({-2},0)$"))

ex2 = Scene("ex2", "דוגמה: שורש ולוגריתם", [
    P("דוגמה שנייה, עם שורש ולוגריתם: $f(x)=\\sqrt{x+1}\\,\\ln(3-x)$.",
      say="דוגמה שנייה, עם שורש ולוגריתם: אֶף של אִקְס שווה שורש של אִקְס ועוד אחת, כפול לָן של שלוש פחות אִקְס.",
      do=show("b-0")),
    P("השורש: $x+1\\ge 0$, כלומר $x\\ge -1$. מינוס אחת עצמו מותר, ולכן העיגול מלא.",
      say="השורש: אִקְס ועוד אחת גדול או שווה לאפס, כלומר אִקְס גדול או שווה למינוס אחת. "
          "מינוס אחת עצמו מותר, ולכן העיגול מלא.", do=show("r1")),
    P("הלוגריתם: $3-x>0$, כלומר $x<3$. כאן שלוש עצמו אסור, ולכן העיגול ריק.",
      say="הלוגריתם: שלוש פחות אִקְס גדול מאפס, כלומר אִקְס קטן משלוש. כאן שלוש עצמו אסור, ולכן העיגול ריק.",
      do=show("r2")),
    P("התחום הוא המקום שבו שני התנאים מתקיימים יחד: ממינוס אחת עד שלוש.", do=show("r3")),
    P("כולל מינוס אחת, ולא כולל שלוש.", do=show("b-1"), hold=0.3),
    P("המלכודת: לטפל בשניהם באותו אופן. בשורש אפס מותר, ובלוגריתם אפס אסור.", do=show("b-t"), hold=0.3),
], stage='<div class="iv-col" style="gap:30px">'
         + nrow("r1", "שורש: $x\\ge {-1}$", NL_ROOT)
         + nrow("r2", "לוגריתם: $x&lt;3$", NL_LN)
         + nrow("r3", "<b>התחום</b>", NL_D)
         + "</div>",
   panel=w.eqs("b", ["$f(x)=\\sqrt{x+1}\\,\\ln(3-x)$"], size=40, shown=0)
         + st.card("b-1", "rule", "🔑 $D=[{-1},\\,3)$")
         + st.card("b-t", "trap", "⚠️ בשורש $g\\ge 0$, אבל בלוגריתם $g&gt;0$"))

ex2b = Scene("ex2b", "דוגמה: החיתוכים", [
    P("עכשיו החיתוכים של אותה פונקציה. אפס נמצא בתחום, ולכן מציבים אותו.", do=show("g2-band", "g2-f", "g2-v3")),
    P("$f(0)=\\sqrt1\\cdot\\ln3=\\ln3$. החיתוך עם ציר $y$ הוא אפס, לָן שלוש.",
      say="אֶף של אפס שווה שורש של אחת, כפול לָן שלוש, כלומר לָן שלוש. החיתוך עם ציר וַואי הוא אפס, לָן שלוש.",
      do=show("c-1", "g2-py")),
    P("ציר $x$: מכפלה מתאפסת כשאחד הגורמים מתאפס."),
    P("השורש מתאפס ב-$x=-1$, וזו נקודה בתחום: הקצה הסגור שלו.",
      say="השורש מתאפס כשאִקְס שווה מינוס אחת, וזו נקודה בתחום: הקצה הסגור שלו.", do=show("c-2", "g2-p1")),
    P("והלוגריתם מתאפס כש-$3-x=1$, כי לָן של אחת הוא אפס. כלומר $x=2$, וגם הוא בתחום.",
      say="והלוגריתם מתאפס כששלוש פחות אִקְס שווה אחת, כי לָן של אחת הוא אפס. כלומר אִקְס שווה שתיים, וגם הוא בתחום.",
      do=show("c-3", "g2-p2")),
    P("יש לפונקציה שלוש נקודות חיתוך: שתיים על ציר $x$, ואחת על ציר $y$.", do=show("c-4"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=w.eqs("c0", ["$f(x)=\\sqrt{x+1}\\,\\ln(3-x)$"], size=40, shown=1)
         + st.card("c-1", "ex", "ציר $y$: $f(0)=\\ln 3$")
         + st.card("c-2", "ex", "$\\sqrt{x+1}=0$: $x=-1$ ✓")
         + st.card("c-3", "ex", "$\\ln(3-x)=0$: $3-x=1$, $x=2$ ✓")
         + st.card("c-4", "rule", "🔑 $({-1},0)$, $(2,0)$, $(0,\\ln 3)$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: חקרו את $\\frac{\\ln x-1}{\\ln x}$. נפתור את שני הסעיפים הראשונים.",
      say="ועכשיו שאלה ממבחן: חקרו את לָן אִקְס פחות אחת, חלקי לָן אִקְס. נפתור את שני הסעיפים הראשונים."),
    P("תחום ההגדרה. יש כאן לוגריתם, ולכן $x>0$.", do=show("n3-s0", "n3-s1", "n3-e0", "e-1")),
    P("ויש כאן מכנה: $\\ln x\\neq0$. הלוגריתם מתאפס כש-$x=1$.",
      say="ויש כאן מכנה: לָן אִקְס שונה מאפס. הלוגריתם מתאפס כשאִקְס שווה אחת.", do=show("n3-c1", "e-2")),
    P("ולכן התחום: $x>0$, וגם $x\\neq1$.", do=show("e-3")),
    P("המלכודת: לחפש איפה $x$ מתאפס. המכנה הוא $\\ln x$, והוא מתאפס באחת, לא באפס.",
      say="המלכודת: לחפש איפה אִקְס מתאפס. המכנה הוא לָן אִקְס, והוא מתאפס באחת, לא באפס.", do=show("e-t")),
    P("ציר $y$: אפס לא בתחום, ולכן **אין** חיתוך עם ציר $y$.", do=show("g3-f", "g3-v1", "e-4")),
    P("ציר $x$: שבר מתאפס כשהמונה מתאפס. $\\ln x=1$, כלומר $x=e$.",
      say="ציר אִקְס: שבר מתאפס כשהמונה מתאפס. לָן אִקְס שווה אחת, כלומר אִקְס שווה אִי.", do=show("e-5")),
    P("שם המכנה שווה אחת, לא אפס, ו-$e$ בתחום. נקודת החיתוך היחידה: $e$, אפס.",
      say="שם המכנה שווה אחת, לא אפס, ואִי נמצא בתחום. נקודת החיתוך היחידה: אִי, אפס.", do=show("g3-p")),
    P("וזו גם התשובה הרשמית: התחום חיובי בלי אחת, וחיתוך אחד בנקודה $e$, אפס.",
      say="וזו גם התשובה הרשמית: התחום חיובי בלי אחת, וחיתוך אחד בנקודה אִי, אפס.", hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}{n3.svg()}</div>',
   panel=STEM
         + st.card("e-1", "plain", "לוגריתם: $x&gt;0$")
         + st.card("e-2", "plain", "מכנה: $\\ln(x)\\neq 0$, כלומר $x\\neq 1$")
         + st.card("e-3", "rule", "🔑 $D=\\{x&gt;0,\\ x\\neq 1\\}$")
         + st.card("e-t", "trap", "⚠️ המכנה הוא $\\ln(x)$: מתאפס ב-$1$, לא ב-$0$")
         + st.card("e-4", "plain", "ציר $y$: $0$ לא בתחום, אין חיתוך")
         + st.card("e-5", "rule", "ציר $x$: $\\ln(x)=1$, הנקודה $(e,0)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חקירה מתחילה תמיד בתחום ההגדרה.", do=show("r-1")),
    P("מכנה שונה מאפס, שורש גדול או שווה לאפס, לוגריתם גדול ממש מאפס. וכל התנאים יחד.", do=show("r-2")),
    P("ציר $y$: מציבים אפס, רק אם אפס בתחום.", do=show("r-3")),
    P("ציר $x$: פותרים $f(x)=0$, וזורקים כל פתרון שמחוץ לתחום. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div style="display:flex;gap:70px;direction:rtl">'
         + "".join(f'<div class="iv-col" style="width:auto"><div class="iv-big">${t}$</div>'
                   f'<div class="iv-mid" style="color:var(--muted)">{n}</div></div>'
                   for t, n in (("g\\neq0", "מכנה"), ("g\\ge0", "שורש"), ("g&gt;0", "לוגריתם")))
         + "</div>",
   panel=st.card("r-1", "rule", "🔑 קודם תחום ההגדרה")
         + st.card("r-2", "rule", "🔑 כל התנאים <b>יחד</b>")
         + st.card("r-3", "rule", "🔑 ציר $y$: $x=0$, אם $0$ בתחום")
         + st.card("r-4", "trap", "⚠️ פתרון מחוץ לתחום אינו חיתוך"))

VIDEO = Video("I01", "investigation", "תחום הגדרה וחיתוכים", [title, idea, axes, ex1, ex2, ex2b, exam, recap],
              bank={"23A-B-Q1": None})
