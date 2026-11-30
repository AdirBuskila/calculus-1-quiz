# -*- coding: utf-8 -*-
"""I05 · אסימפטוטות אנכיות ואופקיות — video script (build: tools/video/vid.py I05).

Source: courses/investigation/C05.js (lesson + goal). Exam anchor: 19A-A-Q1, the vertical and horizontal asymptotes
(f = e^{-x}/(1-x): x = 1 with -∞ on the right and +∞ on the left; y = 0 at +∞ only; f → +∞ at -∞), an open question
(bank key None) that no guided quiz uses. The slant check at -∞ of the official solution is left to I06.
Avoided on purpose: every C05 quiz function ((x²-1)/(x-1), e^{1/x}, (3x²+1)/(x²+5), x²e^x, ln(x)/x, lim x·e^x at -∞)
and the plan's second example x·e^{-x}: its limit at +∞ is the C05-Q6 limit (x·e^x at -∞) mirrored, so it was replaced
by 3eˣ/(eˣ+2) (two different horizontal asymptotes: y = 3 on the right, y = 0 on the left).
Every limit is computed with sympy and asserted.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w

x = w.X
oo = sp.oo

# ---------------------------------------------------------------- example 1: (x+1)/(x-2)
F1 = (x + 1) / (x - 2)
assert w.domain(F1) == sp.S.Reals - sp.FiniteSet(2)
assert sp.limit(F1, x, 2, "+") == oo and sp.limit(F1, x, 2, "-") == -oo
assert sp.limit(F1, x, oo) == 1 and sp.limit(F1, x, -oo) == 1

# ---------------------------------------------------------------- example 2: 3e^x/(e^x+2)
F2 = 3 * sp.exp(x) / (sp.exp(x) + 2)
assert w.domain(F2) == sp.S.Reals
assert sp.limit(F2, x, oo) == 3 and sp.limit(F2, x, -oo) == 0
assert sp.simplify(F2 - 3 / (1 + 2 * sp.exp(-x))) == 0

# ---------------------------------------------------------------- exam 19A-A-Q1 (asymptotes)
Q = BANK["19A-A-Q1"]
assert Q.get("correctId") is None and "\\frac{e^{-x}}{1-x}" in Q["question"]
sol = Q["solution"]
assert "x=1" in sol and "$y=0$" in sol
F3 = sp.exp(-x) / (1 - x)
assert w.domain(F3) == sp.S.Reals - sp.FiniteSet(1)
assert sp.limit(F3, x, 1, "+") == -oo and sp.limit(F3, x, 1, "-") == oo
assert sp.limit(F3, x, oo) == 0
assert sp.limit(F3, x, -oo) == oo
assert sp.diff(sp.exp(-x), x) == -sp.exp(-x) and sp.diff(1 - x, x) == -1
assert sp.limit(-sp.exp(-x) / -1, x, -oo) == oo                                  # after L'Hôpital: e^{-x} → ∞

# ---------------------------------------------------------------- figures
g1 = w.Graph("g1", (-4, 8), (-6, 8), w=900, h=440, xticks=[(-2, "-2"), (2, "2"), (4, "4"), (6, "6")],
             yticks=[(-4, "-4"), (1, "1"), (4, "4")])
g1.fn("g1-f", F1, -4, 8, n=1500)
g1.vline("g1-v", 2, "x = 2", kind="bad", ly=8)
g1.hline("g1-h", 1, "y = 1", kind="d", lx=5.6)

g2 = w.Graph("g2", (-6, 6), (-0.4, 3.6), w=900, h=440, xticks=[(-4, "-4"), (-2, "-2"), (2, "2"), (4, "4")],
             yticks=[(1, "1"), (2, "2"), (3, "3")])
g2.fn("g2-f", F2, -6, 6)
g2.hline("g2-h3", 3, "y = 3", kind="d", lx=2.6)
g2.hline("g2-h0", 0, "y = 0", kind="ok", lx=-5.8)

g3 = w.Graph("g3", (-3, 4), (-6, 8), w=900, h=420, xticks=[(-2, "-2"), (-1, "-1"), (1, "1"), (2, "2"), (3, "3")],
             yticks=[(-4, "-4"), (4, "4")])
g3.fn("g3-f", F3, -3, 4, n=1500)
g3.vline("g3-v", 1, "x = 1", kind="bad", ly=8)
g3.hline("g3-h", 0, "y = 0", kind="ok", lx=2.5)

STEM = w.stem(Q["id"], 'חקרו את <span class="nobr">$y=\\frac{e^{-x}}{1-x}$</span><br>הסעיף: <b>אסימפטוטות</b>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמצא את הקווים שהגרף מתקרב אליהם: אסימפטוטות אנכיות ואופקיות."),
    P("נחשב גבולות חד-צדדיים, ונבדוק כל צד בנפרד."),
    P("ובסוף נפתור את סעיף האסימפטוטות של שאלה ממבחן.", hold=0.4),
], stage='<div class="kicker">I05 · חקירת פונקציה</div><h1>אסימפטוטות אנכיות ואופקיות</h1>'
         '<p>לחשב גבולות חד-צדדיים ולקבוע איפה יש אסימפטוטה אנכית ואיפה אופקית, בכל צד בנפרד.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("אסימפטוטה אנכית: הישר $x=x_0$, אם לפחות גבול חד-צדדי **אחד** שם הוא $\\infty$ או $-\\infty$.", say="אסימפטוטה אנכית: הישר אִקְס שווה אִקְס אפס, אם לפחות גבול חד-צדדי **אחד** שם הוא אינסוף או מינוס אינסוף.",
      do=show("i-1")),
    P("את המועמדים מוצאים בתחום: נקודות שנפסלו, וקצוות של התחום."),
    P("אבל מכנה שמתאפס הוא רק סיבה לבדוק. אם הגבול סופי, זה חור בגרף, ולא אסימפטוטה.", do=show("i-t")),
    P("אסימפטוטה אופקית: הישר $y=L$, אם הגבול ב-$\\infty$, או ב-$-\\infty$, שווה $L$.", say="אסימפטוטה אופקית: הישר וַואי שווה אֶל, אם הגבול באינסוף, או במינוס אינסוף, שווה אֶל.", do=show("i-2")),
    P("ואת שני הצדדים בודקים **בנפרד**. ייתכן שיש אסימפטוטה רק בצד אחד, או שתיים שונות.", do=show("i-r"),
      hold=0.3),
], stage='<div class="iv-col">'
         + st.card("i-1", "ex", "אנכית $x=x_0$: $\\lim\\limits_{x\\to x_0^{+}}f=\\pm\\infty$ או "
                                "$\\lim\\limits_{x\\to x_0^{-}}f=\\pm\\infty$")
         + st.card("i-2", "ex", "אופקית $y=L$: $\\lim\\limits_{x\\to+\\infty}f=L$ או $\\lim\\limits_{x\\to-\\infty}f=L$")
         + "</div>",
   panel=st.card("i-t", "trap", "⚠️ גבול סופי ב-$x_0$: חור, לא אסימפטוטה")
         + st.card("i-r", "rule", "🔑 כל צד <b>בנפרד</b>: $x_0^{+}$, $x_0^{-}$, $+\\infty$, $-\\infty$"))

ex1 = Scene("ex1", "דוגמה: שבר", [
    P("דוגמה ראשונה: $f(x)=\\frac{x+1}{x-2}$. המועמד לאנכית: שתיים, שם המכנה מתאפס.",
      say="דוגמה ראשונה: אֶף של אִקְס שווה אִקְס ועוד אחת, חלקי אִקְס פחות שתיים. המועמד לאנכית: שתיים, שם המכנה מתאפס.",
      do=show("a-0")),
    P("מימין לשתיים: המונה שואף לשלוש, והמכנה לאפס חיובי. ולכן הגבול אינסוף.", do=show("a-1")),
    P("משמאל לשתיים: המכנה שואף לאפס שלילי, והגבול מינוס אינסוף.", do=show("a-2")),
    P("גבול אינסופי, ולכן הישר $x=2$ הוא אסימפטוטה אנכית.", say="גבול אינסופי, ולכן הישר אִקְס שווה שתיים הוא אסימפטוטה אנכית.", do=show("g1-f", "g1-v")),
    P("ובאינסוף מחלקים מונה ומכנה ב-$x$: $\\frac{1+1/x}{1-2/x}$. זה שואף ל-$1$.", say="ובאינסוף מחלקים מונה ומכנה באִקְס: אחת ועוד אחת חלקי אִקְס, חלקי אחת פחות שתיים חלקי אִקְס. זה שואף לאחת.",
      do=show("a-3")),
    P("אותו דבר ב-$-\\infty$. ולכן $y=1$ אסימפטוטה אופקית, בשני הצדדים.", say="אותו דבר במינוס אינסוף. ולכן וַואי שווה אחת אסימפטוטה אופקית, בשני הצדדים.", do=show("g1-h", "a-4"),
      hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$f(x)=\\dfrac{x+1}{x-2}$",
                     "$\\lim\\limits_{x\\to2^{+}}f=\\left[\\dfrac{3}{0^{+}}\\right]=+\\infty$",
                     "$\\lim\\limits_{x\\to2^{-}}f=\\left[\\dfrac{3}{0^{-}}\\right]=-\\infty$",
                     "$\\lim\\limits_{x\\to\\pm\\infty}\\dfrac{1+\\frac1x}{1-\\frac2x}=1$"], size=34, gap=10)
         + st.card("a-4", "rule", "🔑 אנכית $x=2$, אופקית $y=1$"))

ex2 = Scene("ex2", "דוגמה: שני צדדים שונים", [
    P("דוגמה שנייה: $f(x)=\\frac{3e^x}{e^x+2}$.",
      say="דוגמה שנייה: אֶף של אִקְס שווה שלוש אִי בחזקת אִקְס, חלקי אִי בחזקת אִקְס ועוד שתיים.", do=show("b-0")),
    P("המכנה תמיד גדול משתיים, ולכן הפונקציה מוגדרת בכל מקום. אין מועמד לאסימפטוטה אנכית.", do=show("b-1")),
    P("באינסוף מחלקים ב-$e^x$: $\\frac{3}{1+2e^{-x}}$. זה שואף ל-$3$.", say="באינסוף מחלקים באִי בחזקת אִקְס: שלוש, חלקי אחת ועוד שתיים אִי בחזקת מינוס אִקְס. זה שואף לשלוש.",
      do=show("b-2", "g2-f", "g2-h3")),
    P("במינוס אינסוף האקספוננט שואף לאפס. המונה שואף לאפס, והמכנה לשתיים. הגבול אפס.", do=show("b-3", "g2-h0")),
    P("ולכן יש כאן שתי אסימפטוטות אופקיות **שונות**: $y=3$ מימין, ו-$y=0$ משמאל.", say="ולכן יש כאן שתי אסימפטוטות אופקיות **שונות**: וַואי שווה שלוש מימין, ווַואי שווה אפס משמאל.",
      do=show("b-4")),
    P("מי שחישב רק באינסוף, היה מפסיד את הצד השמאלי.", do=show("b-t"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=w.eqs("b", ["$f(x)=\\dfrac{3e^x}{e^x+2}$", "$e^x+2&gt;2$: אין אנכית",
                     "$x\\to+\\infty$: $\\dfrac{3}{1+2e^{-x}}\\to3$", "$x\\to-\\infty$: $\\dfrac{0}{0+2}=0$"],
               size=34, gap=10)
         + st.card("b-4", "rule", "🔑 $y=3$ ב-$+\\infty$, $y=0$ ב-$-\\infty$")
         + st.card("b-t", "trap", "⚠️ שני הצדדים בנפרד"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: חקרו את $\\frac{e^{-x}}{1-x}$. נמצא את האסימפטוטות האנכיות והאופקיות.",
      say="ועכשיו שאלה ממבחן: חקרו את אִי בחזקת מינוס אִקְס, חלקי אחת פחות אִקְס. נמצא את האסימפטוטות האנכיות והאופקיות."),
    P("התחום: $x\\neq1$. בודקים את שני הצדדים של $1$.", say="התחום: אִקְס שונה מאחת. בודקים את שני הצדדים של אחת.", do=show("e-0")),
    P("מימין ל-$1$: המונה חיובי, והמכנה $1-x$ שואף לאפס **שלילי**. הגבול $-\\infty$.", say="מימין לאחת: המונה חיובי, והמכנה, אחת פחות אִקְס, שואף לאפס **שלילי**. הגבול מינוס אינסוף.", do=show("e-1")),
    P("משמאל ל-$1$: המכנה שואף לאפס חיובי, והגבול $\\infty$. ולכן $x=1$ אסימפטוטה אנכית.", say="משמאל לאחת: המכנה שואף לאפס חיובי, והגבול אינסוף. ולכן אִקְס שווה אחת אסימפטוטה אנכית.",
      do=show("e-2", "g3-f", "g3-v")),
    P("ב-$\\infty$: המונה שואף ל-$0$, והמכנה ל-$-\\infty$. הגבול $0$, ו-$y=0$ אופקית מימין.", say="באינסוף: המונה שואף לאפס, והמכנה למינוס אינסוף. הגבול אפס, ווַואי שווה אפס אסימפטוטה אופקית מימין.",
      do=show("e-3", "g3-h")),
    P("וב-$-\\infty$? עכשיו $e^{-x}$ **גדל**, והמכנה גם. זה $\\frac{\\infty}{\\infty}$.", say="ובמינוס אינסוף? עכשיו אִי בחזקת מינוס אִקְס **גדל**, והמכנה גם. זה אינסוף חלקי אינסוף.", do=show("e-t")),
    P("לופיטל: $\\frac{-e^{-x}}{-1}=e^{-x}$, ששואף ל-$\\infty$.", say="לופיטל: הנגזרת של המונה היא מינוס אִי בחזקת מינוס אִקְס, ושל המכנה מינוס אחת. נשאר אִי בחזקת מינוס אִקְס, ששואף לאינסוף.",
      do=show("e-4")),
    P("ולכן אין אופקית משמאל. התשובה: אנכית $x=1$, ואופקית $y=0$, רק ב-$+\\infty$.", say="ולכן אין אסימפטוטה אופקית משמאל. התשובה: אנכית אִקְס שווה אחת, ואופקית וַואי שווה אפס, רק באינסוף.",
      do=show("e-5")),
    P("וזו גם התשובה בפתרון הרשמי.", hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>',
   panel=STEM
         + w.eqs("e", ["$x\\neq 1$",
                       "$x\\to1^{+}$: $\\left[\\dfrac{e^{-1}}{0^{-}}\\right]=-\\infty$",
                       "$x\\to1^{-}$: $\\left[\\dfrac{e^{-1}}{0^{+}}\\right]=+\\infty$",
                       "$x\\to+\\infty$: $\\left[\\dfrac{0}{-\\infty}\\right]=0$",
                       "$x\\to-\\infty$: $\\dfrac{-e^{-x}}{-1}=e^{-x}\\to\\infty$"], size=26, gap=2)
         + st.card("e-t", "trap", "⚠️ ב-$-\\infty$ האקספוננט $e^{-x}$ גדל")
         + st.card("e-5", "rule", "🔑 $x=1$ · $y=0$ רק ב-$+\\infty$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: אנכית צריכה גבול חד-צדדי אינסופי אחד לפחות.", do=show("r-1")),
    P("מכנה שמתאפס הוא רק מועמד. גבול סופי פירושו חור.", do=show("r-2")),
    P("אופקית: גבול סופי באינסוף, או במינוס אינסוף.", do=show("r-3")),
    P("וכל צד בודקים בנפרד. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div style="display:flex;gap:90px;direction:rtl">'
         + "".join(f'<div class="iv-col" style="width:auto"><div class="iv-big">${t}$</div>'
                   f'<div class="iv-mid" style="color:var(--muted)">{n}</div></div>'
                   for t, n in (("x=x_0", "אנכית"), ("y=L", "אופקית")))
         + "</div>",
   panel=st.card("r-1", "rule", "🔑 אנכית: $\\pm\\infty$ בצד אחד לפחות")
         + st.card("r-2", "trap", "⚠️ גבול סופי: חור, לא אסימפטוטה")
         + st.card("r-3", "rule", "🔑 אופקית: $\\lim\\limits_{x\\to\\pm\\infty}f=L$")
         + st.card("r-4", "rule", "🔑 כל צד בנפרד"))

VIDEO = Video("I05", "investigation", "אסימפטוטות אנכיות ואופקיות", [title, idea, ex1, ex2, exam, recap],
              bank={"19A-A-Q1": None})
