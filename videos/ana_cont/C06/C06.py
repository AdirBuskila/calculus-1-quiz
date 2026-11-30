# -*- coding: utf-8 -*-
"""C06 · פונקציה רציפה בקטע סגור — video script (build: tools/video/vid.py C06).

Source: courses/ana_cont/C06.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}): the bank
has no free Weierstrass question of this course. The original: f continuous on [0, ∞), f(0) = 1, f -> 0 at ∞;
prove that f attains a maximum (the classic cut at M with ε = 1/2, then Weierstrass on [0, M]).
The illustration (1+2x)/(1+x²) satisfies the hypotheses (asserted); its maximum is drawn, never used in the proof.
Avoided on purpose: every C06 quiz item (1/x on (0,1], x² on [-1,2], x on (0,1), tan x on [0,π/2), x²-2x on [0,3],
f(0)=2 / f(1)=5 and 2+3x+10x(1-x)), the lesson's x² on [-1,2], and the investigation quiz x³-3x.
Worked examples: cos x on [-π/3, π] (max 1 inside at 0, min -1 at the end π, image [-1, 1]) and three broken
hypotheses: ln x on (0,1] (not closed, unbounded below), x² on (-1,1) (bounded, no max), x | 0 at 1 on [0,1]
(closed, not continuous, no max). Every value is asserted with sympy.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_ana_cont as ac

x = w.X
R = sp.Rational
pi = sp.pi

# ---------------------------------------------------------------- example 1: cos x on [-π/3, π]
I1 = sp.Interval(-pi / 3, pi)
assert sp.maximum(sp.cos(x), x, I1) == 1 and sp.minimum(sp.cos(x), x, I1) == -1
assert sp.cos(0) == 1 and sp.cos(pi) == -1 and sp.cos(-pi / 3) == R(1, 2)
assert sp.solveset(sp.cos(x) - 1, x, I1) == sp.FiniteSet(0)                       # the max is inside, at 0 only

# ---------------------------------------------------------------- broken hypotheses
assert sp.limit(sp.log(x), x, 0, "+") == -sp.oo                                  # (0,1]: unbounded below
assert sp.maximum(x**2, x, sp.Interval.open(-1, 1)) == 1                          # sup = 1 ...
assert sp.solveset(x**2 - 1, x, sp.Interval.open(-1, 1)) == sp.EmptySet           # ... never attained
assert sp.minimum(x**2, x, sp.Interval.open(-1, 1)) == 0                          # (the min is attained, at 0)
# x for 0 <= x < 1 and 0 at 1: sup 1 not attained, not continuous at 1 (limit 1 != 0)

# ---------------------------------------------------------------- exam-style original + illustration
FE = (1 + 2 * x) / (1 + x**2)
assert FE.subs(x, 0) == 1 and sp.limit(FE, x, sp.oo) == 0
assert sp.Interval(0, sp.oo).is_subset(w.domain(FE))
xm = (sp.sqrt(5) - 1) / 2
assert sp.simplify(sp.diff(FE, x).subs(x, xm)) == 0
assert abs(float(sp.maximum(FE, x, sp.Interval(0, sp.oo))) - float(FE.subs(x, xm))) < 1e-12
Mcut = 4.5                                                                        # f < 1/2 beyond the cut (illustration)
assert sp.solveset(FE - R(1, 2), x, sp.Interval(0, sp.oo)) == sp.FiniteSet(2 + sp.sqrt(5)) and 2 + sp.sqrt(5) < Mcut
assert float(FE.subs(x, Mcut)) < 0.5

# ---------------------------------------------------------------- figures
g1 = w.Graph("g1", (-1.4, 3.6), (-1.5, 1.5), w=900, h=380,
             xticks=[(-math.pi / 3, "−π/3"), (math.pi / 2, "π/2"), (math.pi, "π")], yticks=[(1, "1"), (-1, "-1")])
g1.band("g1-b", -math.pi / 3, math.pi)
g1.fn("g1-f", sp.cos(x), -math.pi / 3, math.pi, kind="a")
g1.dot("g1-M", 0, 1, "max (0, 1)", dx=16, dy=-18, kind="ok")
g1.dot("g1-m", math.pi, -1, "min (π, −1)", dx=-14, dy=36, anchor="end", kind="bad")
g1.dot("g1-a", -math.pi / 3, 0.5, "1/2", dx=-14, dy=-14, anchor="end", kind="ink")


def small(pfx, xr, yr):
    return w.Graph(pfx, xr, yr, w=300, h=260, xticks=[], yticks=[], pad=30, grid=False)


ga = small("ga", (-0.3, 1.3), (-3.5, 1))
ga.fn("ga-f", lambda v: math.log(v) if v > 0 else None, 0.0005, 1, hidden=False, kind="c")
ga.dot("ga-e", 1, 0, hidden=False, kind="c")
gb = small("gb", (-1.4, 1.4), (-0.3, 1.3))
gb.fn("gb-f", lambda v: v * v, -0.999, 0.999, hidden=False, kind="c")
gb.dot("gb-1", -1, 1, hollow=True, hidden=False)
gb.dot("gb-2", 1, 1, hollow=True, hidden=False)
gc = small("gc", (-0.3, 1.4), (-0.3, 1.3))
gc.fn("gc-f", lambda v: v, 0, 0.999, hidden=False, kind="c")
gc.dot("gc-0", 0, 0, hidden=False, kind="c")
gc.dot("gc-h", 1, 1, hollow=True, hidden=False)
gc.dot("gc-v", 1, 0, hidden=False, kind="b")


def fig(id_, g, cap):
    return (f'<div id="{id_}" class="h" style="display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'{g.svg(scale=0.8)}<div style="font-size:28px;direction:rtl">{cap}</div></div>')


g3 = w.Graph("g3", (-0.3, 8), (-0.3, 1.9), w=900, h=360, xticks=[(Mcut, "M")], yticks=[(0.5, "1/2"), (1, "1")])
g3.band("g3-b", 0, Mcut)
g3.fn("g3-f", FE, 0, 8, kind="a")
g3.hline("g3-h", 0.5, kind="d")
g3.dot("g3-0", 0, 1, "f(0) = 1", dx=16, dy=30, kind="ink")
g3.dot("g3-M", float(xm), float(FE.subs(x, xm)), "max", dx=14, dy=-16, kind="ok")
g3.vline("g3-v", Mcut, kind="b")

STEM = w.stem("בסגנון מבחן", "$f$ רציפה ב-$[0,\\infty)$, ‏$f(0)=1$ ו-$\\lim\\limits_{x\\to\\infty}f(x)=0$. "
                             "הוכיחו ש-$f$ מקבלת מקסימום ב-$[0,\\infty)$.")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה מה מקבלים בחינם מפונקציה רציפה בקטע סגור."),
    P("נלמד את שני משפטי ויירשטראס, ונראה למה כל תנאי בהם הכרחי."),
    P("ובסוף נפתור שאלת הוכחה בסגנון מבחן, על קטע שבכלל לא סגור.", hold=0.4),
], stage='<div class="kicker">C06 · מבוא לאנליזה: רציפות</div><h1>רציפה בקטע סגור</h1>'
         '<p>להשתמש במשפטי ויירשטראס ובערך הביניים לפונקציה רציפה בקטע סגור.</p>',
   layout="title")

idea = Scene("idea", "משפטי ויירשטראס", [
    P("נניח ש-$f$ רציפה בקטע סגור וחסום $[a,b]$. כלומר כולל שני הקצוות, ושני הקצוות מספרים.",
      say="נניח שאֶף רציפה בקטע סגור וחסום, מאֵיי עד בִּי. כלומר כולל שני הקצוות, ושני הקצוות מספרים.",
      do=show("w-0")),
    P("ויירשטראס הראשון: $f$ חסומה בקטע. יש מספר שהיא לא עוברת, למעלה ולמטה.",
      say="ויירשטראס הראשון: אֶף חסומה בקטע. יש מספר שהיא לא עוברת, למעלה ולמטה.", do=show("w-1")),
    P("ויירשטראס השני: היא גם מגיעה לקצה. יש נקודה שבה היא מקבלת מקסימום, ונקודה שבה היא מקבלת מינימום.",
      do=show("w-2")),
    P("ויחד עם משפט ערך הביניים, היא מקבלת כל ערך שבין המינימום למקסימום.", do=show("w-3")),
    P("כלומר התמונה של קטע סגור היא קטע סגור: מהמינימום עד המקסימום.", do=show("w-r")),
    P("שני המשפטים נותנים קיום. הם לא אומרים איפה המקסימום, ולא כמה הוא.", do=show("w-t"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("w-0", "plain", "$f$ רציפה ב-$[a,b]$ (סגור וחסום)")
         + st.card("w-1", "ex", "1. $f$ חסומה ב-$[a,b]$")
         + st.card("w-2", "ex", "2. $f$ מקבלת מקסימום $M$ ומינימום $m$")
         + st.card("w-3", "ex", "+ ערך הביניים: כל ערך בין $m$ ל-$M$")
         + "</div>",
   panel=st.card("w-r", "rule", "🔑 $f\\left([a,b]\\right)=[m,M]$")
         + st.card("w-t", "trap", "⚠️ קיום בלבד: לא איפה ולא כמה"))

ex1 = Scene("ex1", "דוגמה: קוסינוס", [
    P("דוגמה: $\\cos\\,x$ בקטע ממינוס פאי חלקי שלוש עד פאי. היא רציפה, והקטע סגור.",
      say="דוגמה: קוסינוס אִקְס, בקטע ממינוס פאי חלקי שלוש עד פאי. היא רציפה, והקטע סגור.",
      do=show("g1-b", "g1-f")),
    P("ויירשטראס מבטיח מקסימום ומינימום. נמצא אותם.", do=show("a-0")),
    P("קוסינוס לא עובר את אחת, ומגיע לאחת באפס. אפס נמצא בתוך הקטע, ולכן המקסימום אחת, בנקודה אפס.",
      do=show("a-1", "g1-M")),
    P("ולמטה, קוסינוס לא יורד מתחת למינוס אחת, ומגיע אליו בפאי, הקצה הימני. המינימום מינוס אחת.",
      do=show("a-2", "g1-m")),
    P("והתמונה: כל הערכים ממינוס אחת עד אחת.", do=show("a-3")),
    P("שימו לב לקצה השמאלי: שם הערך רק חצי. מי שבודק רק את הקצוות מפספס את המקסימום, שנמצא בפנים.",
      do=show("g1-a", "a-t"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$\\cos\\,x,\\ \\ x\\in\\left[-\\frac\\pi3,\\pi\\right]$",
                     "$\\max=\\cos\\,0=1$",
                     "$\\min=\\cos\\,\\pi=-1$",
                     "$f\\left(\\left[-\\frac\\pi3,\\pi\\right]\\right)=[-1,1]$"], size=36, gap=14)
         + st.card("a-t", "trap", "⚠️ הקצוות לבד לא מספיקים: המקסימום בפנים"))

need = Scene("need", "כל תנאי הכרחי", [
    P("למה המשפט דורש קטע סגור וגם רציפות? כי בלי כל אחד מהם הוא נשבר. שלוש דוגמאות."),
    P("$\\ln\\,x$ בקטע מאפס, לא כולל, עד אחת. רציפה, אבל הקטע לא סגור. ליד אפס היא צוללת למינוס אינסוף.",
      say="לָן אִקְס בקטע מאפס, לא כולל, עד אחת. רציפה, אבל הקטע לא סגור. ליד אפס היא צוללת למינוס אינסוף.",
      do=show("na", "n-1")),
    P("היא לא חסומה מלמטה, ואין לה מינימום."),
    P("$x^2$ בקטע הפתוח ממינוס אחת עד אחת. היא חסומה, אבל מתקרבת לאחת ולא מגיעה. אין מקסימום.",
      say="אִקְס בריבוע, בקטע הפתוח ממינוס אחת עד אחת. היא חסומה, אבל מתקרבת לאחת ולא מגיעה. אין מקסימום.",
      do=show("nb", "n-2")),
    P("ובקטע סגור, מאפס עד אחת: $x$, אבל באחת הגדירו את הערך להיות אפס. הקטע סגור, והרציפות נשברה.",
      say="ובקטע סגור, מאפס עד אחת: אִקְס, אבל באחת הגדירו את הערך להיות אפס. הקטע סגור, והרציפות נשברה.",
      do=show("nc", "n-3")),
    P("הערכים מתקרבים לאחת, אבל אף פעם לא מגיעים. גם כאן אין מקסימום.", do=show("n-t"), hold=0.4),
], stage='<div style="display:flex;gap:26px;justify-content:center;direction:ltr">'
         + fig("na", ga, "$\\ln\\,x$ ב-$(0,1]$") + fig("nb", gb, "$x^2$ ב-$(-1,1)$")
         + fig("nc", gc, "קפיצה ב-$x=1$") + "</div>",
   panel=st.card("n-1", "plain", "לא סגור ← לא חסומה")
         + st.card("n-2", "plain", "לא סגור ← חסומה, בלי מקסימום")
         + st.card("n-3", "plain", "לא רציפה ← בלי מקסימום")
         + st.card("n-t", "trap", "⚠️ רציפות <b>וגם</b> קטע סגור"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן. הקטע כאן לא חסום, ולכן ויירשטראס לא חל ישירות. נחתוך אותו."),
    P("למשל, אחת ועוד שתיים אִקְס, חלקי אחת ועוד אִקְס בריבוע, מקיימת את כל הנתונים. אבל ההוכחה כללית.",
      do=show("g3-f", "g3-0")),
    P("הגבול באינסוף הוא אפס. לפי הגדרת הגבול, עם אפסילון חצי, יש מספר אֶם כך שמעבר לו הפונקציה קטנה מחצי.",
      do=show("e-0", "g3-h", "g3-v")),
    P("עכשיו הקטע מאפס עד אֶם סגור וחסום, והפונקציה רציפה בו. לפי ויירשטראס יש בו נקודת מקסימום.",
      do=show("e-1", "g3-b", "g3-M")),
    P("אפס שייך לקטע, ולכן המקסימום הזה גדול או שווה לערך באפס, כלומר לאחת.", do=show("e-2")),
    P("ומעבר לאֶם, כל הערכים קטנים מחצי, ולכן קטנים מאחת, ולכן קטנים מהמקסימום שמצאנו.", do=show("e-3")),
    P("אז אותה נקודה נותנת מקסימום בכל הקטע מאפס עד אינסוף. זה מה שנדרש.", do=show("e-ok")),
    P("המלכודת: להפעיל את ויירשטראס ישר על קטע אינסופי. צריך קודם לחתוך לקטע סגור וחסום.", do=show("e-t"),
      hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>'
         + w.eqs("e", ["$\\varepsilon=\\frac12:\\ \\ x&gt;M\\ \\Rightarrow\\ f(x)&lt;\\frac12$",
                       "$[0,M]$: ויירשטראס, מקסימום ב-$x_0$",
                       "$f(x_0)\\ge f(0)=1$",
                       "$x&gt;M:\\ \\ f(x)&lt;\\frac12&lt;1\\le f(x_0)$"], size=30, gap=6),
   panel=STEM
         + st.card("e-ok", "rule", "🔑 $f(x_0)$ הוא מקסימום בכל $[0,\\infty)$")
         + st.card("e-t", "trap", "⚠️ קטע אינסופי: קודם חותכים ל-$[0,M]$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פונקציה רציפה בקטע סגור וחסום היא חסומה.", do=show("s-1")),
    P("והיא מקבלת מקסימום ומינימום, לפעמים בקצה ולפעמים בפנים.", do=show("s-2")),
    P("בלי קטע סגור, או בלי רציפות, אין שום הבטחה.", do=show("s-3")),
    P("וכשהקטע אינסופי, חותכים אותו לקטע סגור בעזרת הגבול באינסוף. נתראה ברמה הבאה.", do=show("s-4"), hold=0.6),
], stage='<div class="iv-big">$f\\left([a,b]\\right)=[m,M]$</div>',
   panel=st.card("s-1", "rule", "🔑 ויירשטראס 1: חסומה")
         + st.card("s-2", "rule", "🔑 ויירשטראס 2: מקסימום ומינימום")
         + st.card("s-3", "trap", "⚠️ סגור <b>וגם</b> רציפה")
         + st.card("s-4", "plain", "קטע אינסופי: חותכים ב-$M$"))

VIDEO = Video("C06", "ana_cont", "רציפה בקטע סגור", ac.bidi([title, idea, ex1, need, exam, recap]), bank={})
