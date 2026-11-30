# -*- coding: utf-8 -*-
"""I02 · נגזרת ראשונה: עלייה וירידה — video script (build: tools/video/vid.py I02).

Source: courses/investigation/C02.js (lesson + goal). Exam anchor: 17B-A-Q1, the increase/decrease part only
(f = ((x-2)/(x-1))², f' = 2(x-2)/(x-1)³), an open question (bank key None) that no guided quiz uses.
Avoided on purpose: every C02 quiz function (x³-3x, x·e^{-x}, x²/(x-1) and its f'(3), x²e^{-x}) and the quiz functions
of the other investigation levels; the extremum of 17B-A-Q1 is left to I03 (not said here); 21B-B-Q1 (its mirror
image) is not used by any video of this course.
Worked examples: x³-12x (two simple zeros) and (x²+3)/(x-1) (a point outside the domain inside the table: two
separate decreasing intervals). Every derivative, factorization and sign is computed with sympy and asserted;
the sign-table rows come from w.signs (each interval checked free of zeros and poles).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w

x = w.X

# ---------------------------------------------------------------- example 1: x^3 - 12x
F1 = x**3 - 12 * x
D1 = sp.diff(F1, x)
assert sp.expand(D1 - 3 * (x - 2) * (x + 2)) == 0
assert w.zeros(D1) == [-2, 2]
assert D1.subs(x, -3) == 15 and D1.subs(x, 0) == -12 and D1.subs(x, 3) == 15
R1 = {"a": w.signs(x + 2, [-2, 2]), "b": w.signs(x - 2, [-2, 2]), "d": w.signs(D1, [-2, 2])}
assert R1["d"] == ["+", "0", "-", "0", "+"]
T1 = w.SignTable("t1", ["$-2$", "$2$"], [
    ("$x+2$", R1["a"]), ("$x-2$", R1["b"]), ("$f'(x)$", R1["d"]),
    ("$f(x)$", ["up", "", "down", "", "up"])], size=34)
assert F1.subs(x, -2) == 16 and F1.subs(x, 2) == -16

# ---------------------------------------------------------------- example 2: (x^2+3)/(x-1)
F2 = (x**2 + 3) / (x - 1)
D2 = sp.factor(sp.diff(F2, x))
assert sp.simplify(D2 - (x - 3) * (x + 1) / (x - 1)**2) == 0
assert sp.expand((2 * x) * (x - 1) - (x**2 + 3)) == x**2 - 2 * x - 3
assert w.domain(F2) == sp.S.Reals - sp.FiniteSet(1)
assert w.zeros(D2) == [-1, 3]
P2 = [-1, 1, 3]
R2 = [w.signs(x + 1, P2), w.signs(x - 3, P2), w.signs((x - 1)**2, P2), w.signs(D2, P2)]
assert R2[2] == ["+", "", "+", "0", "+", "", "+"]          # the square never changes sign
R2[2][3] = "x"                                             # ... but x = 1 is outside the domain: drawn ‖ in the table
assert R2[3] == ["+", "0", "-", "x", "-", "0", "+"]
T2 = w.SignTable("t2", ["$-1$", "$1$", "$3$"], [
    ("$x+1$", R2[0]), ("$x-3$", R2[1]), ("$(x-1)^2$", R2[2]), ("$f'(x)$", R2[3]),
    ("$f(x)$", ["up", "", "down", "x", "down", "", "up"])], size=32)
assert F2.subs(x, 0) == -3 and F2.subs(x, 2) == 7          # f(0) < f(2): f is NOT decreasing on (-1,3) as a whole
assert F2.subs(x, -1) == -2 and F2.subs(x, 3) == 6

# ---------------------------------------------------------------- exam 17B-A-Q1 (increase / decrease)
Q = BANK["17B-A-Q1"]
assert Q.get("correctId") is None and "\\frac{x-2}{x-1}" in Q["question"]
sol = Q["solution"].replace(" ", "")
assert "2\\cdot\\frac{x-2}{(x-1)^3}" in sol
F3 = ((x - 2) / (x - 1))**2
D3 = sp.diff(F3, x)
assert sp.simplify(D3 - 2 * (x - 2) / (x - 1)**3) == 0
assert sp.simplify(sp.diff((x - 2) / (x - 1), x) - 1 / (x - 1)**2) == 0      # the inner derivative
assert w.domain(F3) == sp.S.Reals - sp.FiniteSet(1)
P3 = [1, 2]
R3 = [w.signs(x - 2, P3), w.signs((x - 1)**3, P3), w.signs(D3, P3)]
assert R3[1] == ["-", "0", "+", "", "+"]                    # an odd power keeps the sign of x-1
R3[1][1] = "x"
assert R3[2] == ["+", "x", "-", "0", "+"]
T3 = w.SignTable("t3", ["$1$", "$2$"], [
    ("$x-2$", R3[0]), ("$(x-1)^3$", R3[1]), ("$f'(x)$", R3[2]),
    ("$f(x)$", ["up", "x", "down", "", "up"])], size=34)
assert "x<1" in sol and "1<x<2" in sol and "x>2" in sol

# ---------------------------------------------------------------- figures
g1 = w.Graph("g1", (-5, 5), (-22, 22), w=900, h=300, xticks=[(-4, "-4"), (-2, "-2"), (2, "2"), (4, "4")],
             yticks=[(-16, "-16"), (16, "16")])
g1.fn("g1-f", F1, -5, 5)
g1.dot("g1-a", -2, 16, "(−2, 16)", dx=-14, dy=-18, anchor="end", kind="b")
g1.dot("g1-b", 2, -16, "(2, −16)", dx=16, dy=30, kind="b")

g2 = w.Graph("g2", (-5, 7), (-12, 16), w=900, h=300, xticks=[(-3, "-3"), (-1, "-1"), (1, "1"), (3, "3"), (5, "5")],
             yticks=[(-8, "-8"), (8, "8")])
g2.fn("g2-f", F2, -5, 7, n=1200)
g2.vline("g2-v", 1, "x = 1", kind="bad", ly=16)

g3 = w.Graph("g3", (-3, 6), (-0.6, 6), w=900, h=300, xticks=[(-2, "-2"), (1, "1"), (2, "2"), (4, "4")],
             yticks=[(1, "1"), (4, "4")])
g3.fn("g3-f", F3, -3, 6, n=1500)
g3.vline("g3-v", 1, "x = 1", kind="bad", ly=6)

STEM = w.stem(Q["id"], 'חקרו את <span class="nobr">$y=\\left(\\frac{x-2}{x-1}\\right)^2$</span>'
                       '<br>הסעיף: <b>תחומי עלייה וירידה</b>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקרוא מהנגזרת לאן הגרף הולך."),
    P("נבנה טבלת סימנים, ונמצא איפה הפונקציה עולה ואיפה היא יורדת."),
    P("ובסוף נפתור את סעיף העלייה והירידה של שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">I02 · חקירת פונקציה</div><h1>נגזרת ראשונה: עלייה וירידה</h1>'
         '<p>לגזור, לפרק לגורמים ולבנות טבלת סימנים כדי לקבוע באילו קטעים הפונקציה עולה ובאילו יורדת.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("הנגזרת היא השיפוע של הגרף. ולכן הסימן שלה אומר לאן הגרף הולך."),
    P("אם $f'(x)>0$ בכל הקטע, הפונקציה **עולה** בקטע.", do=show("i-1")),
    P("ואם $f'(x)<0$ בכל הקטע, הפונקציה **יורדת** בקטע.", do=show("i-2")),
    P("כדי לגזור נצטרך שלושה כללים: מכפלה, מנה, ואִי בחזקת משהו.", do=show("i-3")),
    P("ואחרי שגוזרים, תמיד מפרקים לגורמים. מגורמים קל לקרוא סימן.", do=show("i-r"), hold=0.3),
], stage='<div class="iv-col">'
         + st.card("i-1", "ex", "$f'(x)&gt;0$ בקטע: $f$ <b>עולה</b> ↗")
         + st.card("i-2", "ex", "$f'(x)&lt;0$ בקטע: $f$ <b>יורדת</b> ↘")
         + st.card("i-3", "plain", "$(uv)'=u'v+uv'$<br>$\\left(\\dfrac uv\\right)'=\\dfrac{u'v-uv'}{v^2}$<br>"
                                   "$\\left(e^{g}\\right)'=g'\\,e^{g}$")
         + "</div>",
   panel=st.card("i-r", "rule", "🔑 גוזרים, ואז <b>מפרקים לגורמים</b>"))

recipe = Scene("recipe", "טבלת סימנים", [
    P("המתכון נקרא טבלת סימנים. צעד ראשון: מוצאים את הנקודות החשודות.", do=show("m-1")),
    P("אלה נקודות שבהן הנגזרת מתאפסת, או שבהן היא לא מוגדרת."),
    P("גם נקודה שמחוץ לתחום נכנסת לטבלה. היא לא חשודה, אבל היא מפרידה בין קטעים.", do=show("m-2")),
    P("צעד שני: בכל קטע בין הנקודות קובעים את הסימן של כל גורם, ומכפילים.", do=show("m-3")),
    P("וקיצור חשוב: אִי בחזקת משהו תמיד חיובי, וריבוע אף פעם לא שלילי. הם לא משנים את הסימן.",
      do=show("m-t"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("m-1", "ex", "1. נקודות חשודות: $f'=0$ או $f'$ לא מוגדרת")
         + st.card("m-2", "ex", "נקודה מחוץ לתחום: לא חשודה, אבל <b>מפרידה</b> קטעים")
         + st.card("m-3", "ex", "2. בכל קטע: סימן של כל גורם, ואז מכפלה")
         + "</div>",
   panel=st.card("m-t", "rule", "🔑 $e^{g}&gt;0$ תמיד, $(x-a)^2\\ge 0$: לא משנים סימן"))

ex1 = Scene("ex1", "דוגמה: פולינום", [
    P("דוגמה ראשונה: $f(x)=x^3-12x$.", say="דוגמה ראשונה: אֶף של אִקְס שווה אִקְס בשלישית פחות שתים עשרה אִקְס.",
      do=show("a-0")),
    P("גוזרים: $f'(x)=3x^2-12$. ומפרקים: $f'(x)=3(x-2)(x+2)$.", say="גוזרים: שלוש אִקְס בריבוע פחות שתים עשרה. ומפרקים: שלוש כפול אִקְס פחות שתיים, כפול אִקְס ועוד שתיים.",
      do=show("a-1", "a-2")),
    P("הנגזרת מתאפסת במינוס שתיים ובשתיים. אלה הנקודות החשודות, והן מחלקות את הישר לשלושה קטעים.",
      do=show("t1-r0", "t1-r1")),
    P("משמאל למינוס שתיים שני הגורמים שליליים, והמכפלה חיובית. באמצע רק גורם אחד שלילי, ובצד ימין שניהם חיוביים.",
      do=show("t1-r2")),
    P("ולכן: הפונקציה עולה עד מינוס שתיים, יורדת בין מינוס שתיים לשתיים, ועולה שוב אחרי שתיים.",
      do=show("t1-r3", "a-3")),
    P("והגרף מראה בדיוק את זה: עלייה, ירידה, ועוד עלייה.", do=show("g1-f", "g1-a", "g1-b"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}{T1.html()}</div>',
   panel=w.eqs("a", ["$f(x)=x^3-12x$", "$f'(x)=3x^2-12$", "$f'(x)=3(x-2)(x+2)$"], size=40, gap=16)
         + st.card("a-3", "rule", "↗ $({-\\infty},{-2})$, $(2,\\infty)$<br>↘ $({-2},2)$"))

ex2 = Scene("ex2", "דוגמה: נקודה מחוץ לתחום", [
    P("דוגמה שנייה: $f(x)=\\frac{x^2+3}{x-1}$. כאן אחת לא בתחום.",
      say="דוגמה שנייה: אֶף של אִקְס שווה אִקְס בריבוע ועוד שלוש, חלקי אִקְס פחות אחת. כאן אחת לא בתחום.",
      do=show("b-0")),
    P("כלל המנה: $f'=\\frac{2x(x-1)-(x^2+3)}{(x-1)^2}$.", say="כלל המנה: במונה, שתיים אִקְס כפול אִקְס פחות אחת, פחות אִקְס בריבוע ועוד שלוש. ובמכנה, אִקְס פחות אחת בריבוע.",
      do=show("b-1")),
    P("פותחים סוגריים ומפרקים: במונה $(x-3)(x+1)$.", say="פותחים סוגריים ומפרקים: במונה אִקְס פחות שלוש, כפול אִקְס ועוד אחת.", do=show("b-2")),
    P("הנקודות בטבלה: מינוס אחת ושלוש, שבהן הנגזרת מתאפסת, ואחת, שמחוץ לתחום.",
      do=show("t2-r0", "t2-r1")),
    P("המכנה הוא ריבוע, ולכן הוא חיובי בכל מקום בתחום. הסימן נקבע רק מהמונה.", do=show("t2-r2", "t2-r3")),
    P("עולה עד מינוס אחת, ואחרי שלוש. ויורדת בין מינוס אחת לאחת, ובין אחת לשלוש.", do=show("t2-r4", "g2-f", "g2-v")),
    P("המלכודת: לכתוב שהיא יורדת בקטע ממינוס אחת עד שלוש. אחת לא בתחום, ולכן אלה שני קטעים נפרדים.",
      do=show("b-t")),
    P("ובאמת, $f(0)=-3$ ו-$f(2)=7$: הערך עלה, אף על פי ששתי הנקודות בקטעי ירידה.",
      say="ובאמת, אֶף של אפס הוא מינוס שלוש, ואֶף של שתיים הוא שבע: הערך עלה, אף על פי ששתי הנקודות בקטעי ירידה.",
      do=show("b-3"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}{T2.html()}</div>',
   panel=w.eqs("b", ["$f(x)=\\dfrac{x^2+3}{x-1}$", "$f'=\\dfrac{2x(x-1)-(x^2+3)}{(x-1)^2}$",
                     "$f'=\\dfrac{(x-3)(x+1)}{(x-1)^2}$"], size=36, gap=12)
         + st.card("b-t", "trap", "⚠️ ↘ ב-$({-1},1)$ וב-$(1,3)$, <b>בנפרד</b>")
         + st.card("b-3", "plain", "$f(0)=-3$, $f(2)=7$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: חקרו את הריבוע של $\\frac{x-2}{x-1}$. נפתור את סעיף העלייה והירידה.",
      say="ועכשיו שאלה ממבחן: חקרו את הריבוע של אִקְס פחות שתיים חלקי אִקְס פחות אחת. נפתור את סעיף העלייה והירידה."),
    P("התחום: המכנה לא מתאפס, כלומר $x\\neq1$.", do=show("e-0")),
    P("גוזרים בכלל השרשרת: שתיים כפול הבסיס, כפול הנגזרת של הבסיס.", do=show("e-1")),
    P("הנגזרת של הבסיס, לפי כלל המנה, היא $\\frac{1}{(x-1)^2}$.", say="הנגזרת של הבסיס, לפי כלל המנה, היא אחת חלקי אִקְס פחות אחת בריבוע.", do=show("e-2")),
    P("ביחד: $f'(x)=\\frac{2(x-2)}{(x-1)^3}$.", say="ביחד: שתיים כפול אִקְס פחות שתיים, חלקי אִקְס פחות אחת בשלישית.", do=show("e-3")),
    P("המלכודת: חזקה שלישית **כן** משנה סימן. היא שלילית משמאל ל-$1$ וחיובית מימין, כמו $x-1$ עצמו.", say="המלכודת: חזקה שלישית **כן** משנה סימן. היא שלילית משמאל לאחת וחיובית מימין, כמו אִקְס פחות אחת עצמו.",
      do=show("e-t", "t3-r0", "t3-r1")),
    P("משמאל לאחת: מונה שלילי ומכנה שלילי, הנגזרת חיובית. בין אחת לשתיים: שלילית. ואחרי שתיים: חיובית.",
      do=show("t3-r2")),
    P("התשובה: עולה כש-$x<1$, יורדת בקטע $(1,2)$, ועולה כש-$x>2$.",
      say="התשובה: עולה כשאִקְס קטן מאחת, יורדת בין אחת לשתיים, ועולה כשאִקְס גדול משתיים.",
      do=show("t3-r3", "e-4", "g3-f", "g3-v")),
    P("וזו גם התשובה בפתרון של השאלה.", hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}{T3.html()}</div>',
   panel=STEM
         + w.eqs("e", ["$x\\neq 1$",
                       "$f'=2\\cdot\\dfrac{x-2}{x-1}\\cdot\\left(\\dfrac{x-2}{x-1}\\right)'$",
                       "$\\left(\\dfrac{x-2}{x-1}\\right)'=\\dfrac{1}{(x-1)^2}$",
                       "$f'(x)=\\dfrac{2(x-2)}{(x-1)^3}$"], size=28, gap=2)
         + st.card("e-t", "trap", "⚠️ $(x-1)^3$ משנה סימן, $(x-1)^2$ לא")
         + st.card("e-4", "rule", "↗ $x&lt;1$, $x&gt;2$ · ↘ $(1,2)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: גוזרים, ומפרקים לגורמים.", do=show("r-1")),
    P("בטבלה שמים את אפסי הנגזרת, וגם נקודות שמחוץ לתחום.", do=show("r-2")),
    P("אִי בחזקת משהו וריבוע לא משנים סימן. חזקה אי-זוגית כן.", do=show("r-3")),
    P("וקטעים משני צדי נקודה שמחוץ לתחום כותבים בנפרד. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div style="display:flex;gap:90px;direction:rtl">'
         + "".join(f'<div class="iv-col" style="width:auto"><div class="iv-big">${t}$</div>'
                   f'<div class="iv-mid" style="color:var(--muted)">{n}</div></div>'
                   for t, n in (("f'&gt;0", "עולה ↗"), ("f'&lt;0", "יורדת ↘")))
         + "</div>",
   panel=st.card("r-1", "rule", "🔑 גוזרים ומפרקים לגורמים")
         + st.card("r-2", "rule", "🔑 בטבלה: אפסים + נקודות מחוץ לתחום")
         + st.card("r-3", "rule", "🔑 $e^{g}$ וריבוע לא משנים סימן")
         + st.card("r-4", "trap", "⚠️ מחוץ לתחום באמצע: שני קטעים"))

VIDEO = Video("I02", "investigation", "נגזרת ראשונה: עלייה וירידה",
              [title, idea, recipe, ex1, ex2, exam, recap], bank={"17B-A-Q1": None})
