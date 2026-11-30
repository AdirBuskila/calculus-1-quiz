# -*- coding: utf-8 -*-
"""C04 · מציאת כל נקודות אי-הרציפות — video script (build: tools/video/vid.py C04).

Source: courses/ana_cont/C04.js (lesson + goal). Exam part: an ORIGINAL question "בסגנון מבחן" (bank={}): every
"find and classify all discontinuities" question in the bank is already a quiz/boss item (21A-B-Q2b, 22A-A-Q3a,
22A-B-Q4a, 24B-B-Q5a), so none is solved here. The original: sin x·|x+1|/(x³-x): removable at 0 (limit -1),
second kind at 1, a jump at -1 (limits sin1/2 and -sin1/2).
Avoided on purpose: every C04 quiz item ((x²-4)/(x²-2x), |x-1|/(x-1), the four bank items above), the lesson's
(x²-1)/(x²-x), and every other level's quiz functions.
Worked example: |x-2|/(x²-4) (jump at 2 with limits ±1/4, second kind at -2). Every limit is computed with sympy
and asserted.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_ana_cont as ac

x = w.X
R = sp.Rational
lim = lambda e, a, d="+-": sp.limit(e, x, a, d)


def kind(f, a, val=None):
    lm, lp = lim(f, a, "-"), lim(f, a, "+")
    fin = lambda v: v.is_finite and v.is_real
    if not (fin(lm) and fin(lp)):
        return "second"
    if sp.simplify(lm - lp) != 0:
        return "jump"
    return "cont" if (val is not None and sp.simplify(val - lm) == 0) else "removable"


# ---------------------------------------------------------------- example: |x-2|/(x^2-4)
F1 = sp.Abs(x - 2) / (x**2 - 4)
assert sp.solve(x**2 - 4, x) == [-2, 2]
assert lim(F1, 2, "+") == R(1, 4) and lim(F1, 2, "-") == -R(1, 4) and kind(F1, 2) == "jump"
assert lim(F1, -2, "-") == sp.oo and lim(F1, -2, "+") == -sp.oo and kind(F1, -2) == "second"
assert F1.subs(x, -2 + sp.Rational(1, 10**6)) < 0                                  # right of -2: (4)/(negative)

# ---------------------------------------------------------------- original exam-style question
F = sp.sin(x) * sp.Abs(x + 1) / (x**3 - x)
assert sp.factor(x**3 - x) == x * (x - 1) * (x + 1)
assert sorted(sp.solve(x**3 - x, x)) == [-1, 0, 1]
assert lim(F, 0) == -1 and kind(F, 0) == "removable"
assert lim(F, 1, "+") == sp.oo and lim(F, 1, "-") == -sp.oo and kind(F, 1) == "second"
assert sp.simplify(lim(F, -1, "+") + sp.sin(1) / 2) == 0 and sp.simplify(lim(F, -1, "-") - sp.sin(1) / 2) == 0
assert kind(F, -1) == "jump"
assert sp.sin(-1) / -1 == sp.sin(1)                                                # sin x / x at -1
S1 = float(sp.sin(1) / 2)

# ---------------------------------------------------------------- figures
g1 = w.Graph("g1", (-4, 4), (-2.5, 2.5), w=900, h=440, xticks=[(-2, "-2"), (2, "2")], yticks=[(-1, "-1"), (1, "1")])
g1.fn("g1-f", F1, -4, 4, n=1600)
g1.vline("g1-v", -2, "x = −2", kind="bad")
g1.dot("g1-h1", 2, 0.25, hollow=True)
g1.dot("g1-h2", 2, -0.25, hollow=True)

g = w.Graph("g", (-3, 3), (-3, 3), w=900, h=260, xticks=[(-1, "-1"), (1, "1"), (2, "2")], yticks=[(-1, "-1"), (1, "1")])
g.fn("g-f", F, -3, 3, n=2400)
g.vline("g-v1", 1, "x = 1", kind="bad")
g.dot("g-h0", 0, -1, hollow=True)
g.dot("g-hl", -1, S1, hollow=True)
g.dot("g-hr", -1, -S1, hollow=True)

STEM = w.stem("בסגנון מבחן", 'מצאו את כל נקודות אי-הרציפות של <span class="nobr">'
                             '$f(x)=\\dfrac{\\sin\\,x\\,|x+1|}{x^3-x}$</span> ומיינו אותן.')

EL = ["$x^3-x=x(x-1)(x+1)$",
                       "<span class=\"nobr\">חשודות: $x=0,\\ 1,\\ -1$</span>",
                       "$f(x)=\\frac{\\sin\\,x}{x}\\cdot\\frac{|x+1|}{(x-1)(x+1)}$",
                       "$x\\to0:\\ \\ 1\\cdot\\frac{1}{-1}=-1$",
                       "$x=0$: <b>סליקה</b>",
                       "$x\\to1:\\ \\ \\frac{2\\sin\\,1}{0}$ ← <b>סוג שני</b>",
                       "$x\\to-1:\\ \\ \\sin\\,1\\cdot\\frac{|x+1|}{x+1}\\cdot\\frac{1}{x-1}$",
                       "$\\frac{|x+1|}{x+1}=\\pm1,\\quad \\frac{1}{x-1}\\to-\\frac12$",
                       "$\\mp\\frac{\\sin\\,1}{2}$ ← <b>קפיצה</b>"]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמצא את כל נקודות אי-הרציפות של פונקציה, ונמיין כל אחת מהן."),
    P("נבנה רשימת חשודות, ונעבור עליה נקודה אחרי נקודה."),
    P("ובסוף נפתור שאלה בסגנון מבחן, שבה מופיעים כל שלושת הסוגים.", hold=0.4),
], stage='<div class="kicker">C04 · מבוא לאנליזה: רציפות</div><h1>כל נקודות אי-הרציפות</h1>'
         '<p>למצוא את כל הנקודות החשודות בפונקציה ולמיין כל אחת מהן.</p>',
   layout="title")

sus = Scene("sus", "רשימת חשודות", [
    P("פונקציה אלמנטרית רציפה בכל תחום ההגדרה שלה. לכן מחפשים רק בנקודות מיוחדות. אילו?"),
    P("ראשונות: אפסים של מכנה. שם הפונקציה לא מוגדרת, ולכן היא לא רציפה.", do=show("u-1")),
    P("שניות: נקודות תפר של פונקציה מפוצלת.", do=show("u-2")),
    P("שלישיות: נקודות שבהן ביטוי בתוך ערך מוחלט מחליף סימן. משני הצדדים יש נוסחה אחרת.", do=show("u-3")),
    P("ורביעיות: קצוות של תחום ההגדרה, למשל ליד לוגריתם או ארקסינוס.", do=show("u-4")),
    P("בכל חשודה: גבול משמאל, גבול מימין, ערך. ואז ממיינים כמו ברמה הקודמת.", do=show("u-r")),
    P("ושימו לב: נקודה סליקה שבה הפונקציה לא מוגדרת היא עדיין נקודת אי-רציפות. אסור להשמיט אותה מהתשובה.",
      do=show("u-t"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("u-1", "ex", "1. אפסים של מכנים")
         + st.card("u-2", "ex", "2. נקודות תפר")
         + st.card("u-3", "ex", "3. ערך מוחלט מחליף סימן: $|x-c|$ ב-$x=c$")
         + st.card("u-4", "ex", "4. קצוות של תחום ההגדרה")
         + "</div>",
   panel=st.card("u-r", "rule", "🔑 בכל חשודה: שמאל, ימין, ערך ← מיון")
         + st.card("u-t", "trap", "⚠️ סליקה עם ערך חסר: עדיין אי-רציפות"))

ex1 = Scene("ex1", "דוגמה", [
    P("דוגמה: $\\frac{|x-2|}{x^2-4}$. המכנה מתאפס בשתיים ובמינוס שתיים. ובשתיים גם הערך המוחלט מחליף סימן.",
      say="דוגמה: הערך המוחלט של אִקְס פחות שתיים, חלקי אִקְס בריבוע פחות ארבע. המכנה מתאפס בשתיים ובמינוס שתיים. "
          "ובשתיים גם הערך המוחלט מחליף סימן.", do=show("a-0")),
    P("מפרקים את המכנה: $(x-2)(x+2)$.", say="מפרקים את המכנה: אִקְס פחות שתיים, כפול אִקְס ועוד שתיים.",
      do=show("a-1")),
    P("בשתיים, מימין: הערך המוחלט הוא אִקְס פחות שתיים, מצטמצם, ונשאר אחת חלקי אִקְס ועוד שתיים. הגבול: רבע.",
      do=show("a-2", "g1-f", "g1-h1")),
    P("ומשמאל הערך המוחלט הופך סימן, ולכן הגבול: מינוס רבע.", do=show("a-3", "g1-h2")),
    P("רבע ומינוס רבע: סופיים ושונים. בשתיים יש קפיצה.", do=show("a-4")),
    P("במינוס שתיים: המונה שואף לארבע, והמכנה לאפס. מונה שאינו אפס חלקי אפס נותן אינסוף.", do=show("a-5", "g1-v")),
    P("משמאל פלוס אינסוף, ומימין מינוס אינסוף. במינוס שתיים זה סוג שני.", do=show("a-6"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$f(x)=\\dfrac{|x-2|}{x^2-4}$",
                     "$=\\dfrac{|x-2|}{(x-2)(x+2)}$",
                     "$x\\to2^+:\\ \\dfrac{1}{x+2}\\to\\frac14$",
                     "$x\\to2^-:\\ -\\dfrac{1}{x+2}\\to-\\frac14$",
                     "$x=2$: <b>קפיצה</b>",
                     "$x\\to-2:\\ \\dfrac{4}{0}$",
                     "$x=-2$: <b>סוג שני</b>"], size=34, gap=8))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן. קודם רשימת החשודות.", do=show("e-0")),
    P("המכנה: אִקְס בשלישית פחות אִקְס, שהוא אִקְס כפול אִקְס פחות אחת, כפול אִקְס ועוד אחת. שלוש חשודות.",
      do=show("e-1")),
    P("והערך המוחלט מחליף סימן במינוס אחת, שכבר ברשימה. מסדרים את הפונקציה כמכפלה של שני שברים.", do=show("e-2")),
    P("באפס: סינוס אִקְס חלקי אִקְס שואף לאחת. והשבר השני שואף לאחת חלקי מינוס אחת, כלומר מינוס אחת.",
      do=show("e-3", "g-f", "g-h0")),
    P("הגבול באפס הוא מינוס אחת, והפונקציה לא מוגדרת שם. זו סליקה.", do=show("e-4")),
    P("באחת: המונה שואף לשתיים סינוס אחת, שאינו אפס, והמכנה לאפס. גבולות אינסופיים: סוג שני.",
      do=show("e-5", "g-v1")),
    P("במינוס אחת: סינוס אִקְס חלקי אִקְס שווה שם סינוס אחת. נשאר הערך המוחלט חלקי אִקְס ועוד אחת.",
      do=show("e-6")),
    P("מימין זה אחת, ומשמאל מינוס אחת. ונשאר גם אחת חלקי אִקְס פחות אחת, ששואף למינוס חצי.", do=show("e-7")),
    P("לכן מימין: מינוס סינוס אחת חלקי שתיים, ומשמאל: פלוס. סופיים ושונים, כי סינוס אחת אינו אפס. קפיצה.",
      do=show("e-8", "g-hl", "g-hr")),
    P("המלכודת: לשכוח את האפס בתשובה, כי שם השבר מצטמצם. גם סליקה היא נקודת אי-רציפות.", do=show("e-t"), hold=0.5),
], stage=f'<div class="iv-col">{g.svg()}</div>'
         + '<div style="display:flex;gap:40px;direction:ltr;justify-content:center;width:100%">'
         + "".join(f'<div class="iv-eqs" style="font-size:27px;gap:4px;width:auto">'
                   + "".join(f'<div id="e-{k}" class="iv-eq h">{EL[k]}</div>' for k in ks) + "</div>"
                   for ks in (range(0, 5), range(5, 9)))
         + "</div>",
   panel=STEM
         + st.card("e-t", "trap", "⚠️ גם $x=0$ (סליקה) בתשובה"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קודם רשימת חשודות. מכנים, תפרים, ערכים מוחלטים וקצוות.", do=show("s-1")),
    P("בכל חשודה, שני גבולות חד-צדדיים וערך.", do=show("s-2")),
    P("ערך מוחלט נותן נוסחה אחרת בכל צד, ולכן הוא מקור קבוע לקפיצות.", do=show("s-3")),
    P("ונקודה סליקה, גם כשהשבר מצטמצם, נכנסת לתשובה. נתראה ברמה הבאה.", do=show("s-4"), hold=0.6),
], stage='<div class="iv-col">'
         + "".join(f'<div class="iv-mid">{t}</div>' for t in
                   ("מכנים · תפרים · $|\\ |$ · קצוות", "$\\lim\\limits_{x\\to a^-}\\ \\ \\lim\\limits_{x\\to a^+}\\ \\ f(a)$"))
         + "</div>",
   panel=st.card("s-1", "rule", "🔑 רשימת חשודות")
         + st.card("s-2", "plain", "שמאל · ימין · ערך")
         + st.card("s-3", "plain", "ערך מוחלט: נוסחה אחרת בכל צד")
         + st.card("s-4", "trap", "⚠️ סליקה נכנסת לתשובה"))

VIDEO = Video("C04", "ana_cont", "כל נקודות אי-הרציפות", ac.bidi([title, sus, ex1, exam, recap]), bank={})
