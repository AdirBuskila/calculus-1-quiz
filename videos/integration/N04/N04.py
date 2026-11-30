# -*- coding: utf-8 -*-
"""N04 · בחלקים: ln ו-arctan — video script (build: tools/video/vid.py N04).

Source: courses/integration/C04.js (lesson + goal). Exam anchor: 21A-B-Q3b, the integral of (x+1)·arctan x
(open question, bank key None, no guided quiz uses it). 25B-B-Q2b ((4x+6)arctan x) is the same pattern: not used.
Avoided on purpose: every C04 quiz integral (x ln x, ln x, arctan x, x arctan x) and its closed forms (the lesson's
formulas for ∫ln x and ∫arctan x are not shown), the boss item ln²x (20B-C-Q4a), the C08 quiz x·arctan(x²).
Worked examples: x² ln x (one round, ln disappears) and ln(x²+1) (dv = dx, then a fraction of equal degrees).
Every antiderivative is asserted by differentiation.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = sp.Symbol("x", positive=True)     # ln x needs x > 0
L, A = sp.log, sp.atan

# ---------------------------------------------------------------- example 1: x^2 ln x
f1 = x**2 * L(x)
assert sp.simplify(x**3 / 3 * (1 / x) - x**2 / 3) == 0          # v·du has no ln left
F1 = x**3 / 3 * L(x) - x**3 / 9
assert g.is_anti(F1, f1, x)

# ---------------------------------------------------------------- example 2: ln(x^2+1)
f2 = L(x**2 + 1)
assert sp.simplify(x * sp.diff(L(x**2 + 1), x) - 2 * x**2 / (x**2 + 1)) == 0
assert sp.simplify(2 * x**2 / (x**2 + 1) - (2 - 2 / (x**2 + 1))) == 0
F2 = x * L(x**2 + 1) - 2 * x + 2 * A(x)
assert g.is_anti(F2, f2, x)

# ---------------------------------------------------------------- exam 21A-B-Q3b
Q = BANK["21A-B-Q3b"]
assert Q.get("correctId") is None and "(x+1)\\arctan x" in Q["question"]
sol = Q["solution"].replace(" ", "")
assert "\\left(\\frac{x^2}{2}+x+\\frac{1}{2}\\right)\\arctanx-\\frac{x}{2}-\\frac{\\ln\\left(x^2+1\\right)}{2}+c" in sol
f3 = (x + 1) * A(x)
V3 = x**2 / 2 + x
assert sp.diff(V3, x) == x + 1
assert sp.simplify(V3 / (1 + x**2) - sp.Rational(1, 2) * (x**2 + 2 * x) / (x**2 + 1)) == 0
assert sp.simplify((x**2 + 2 * x) / (x**2 + 1) - (1 + (2 * x - 1) / (x**2 + 1))) == 0
F3 = (x**2 / 2 + x + sp.Rational(1, 2)) * A(x) - x / 2 - L(x**2 + 1) / 2
assert g.is_anti(F3, f3, x)
# the reversed choice u = x+1, dv = arctan x dx needs ∫arctan x first: harder, not easier

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמשיך עם אינטגרציה בחלקים, אבל עכשיו עם לָן וארקטנגנס."),
    P("נבין למה הם תמיד יוּ, גם כשהם לבד, וגם כשהם כפולים בפולינום."),
    P("ובסוף נפתור אינטגרל ממבחן.", hold=0.4),
], stage='<div class="kicker">N04 · בחירת שיטת אינטגרציה</div><h1>בחלקים: ln ו-arctan</h1>'
         '<p>לזהות ש-ln ו-arctan הם תמיד u, ולפתור אינטגרלים שבהם הם לבדם או כפולים בפולינום.</p>',
   layout="title")

idea = Scene("idea", "למה הם u", [
    P("ברמה הקודמת הפולינום היה יוּ. כאן זה הפוך."),
    P("ללָן ולארקטנגנס אין שורה בטבלה, ולכן אי אפשר לבחור אותם כדִּי וִי.", do=show("i-0")),
    P("אבל הנגזרות שלהם פשוטות מאוד: אחת חלקי אִקְס, ואחת חלקי אחת ועוד אִקְס בריבוע.", do=show("i-1", "i-2")),
    P("ולכן הם תמיד יוּ. אחרי הגזירה הם נעלמים, ונשאר אינטגרל רציונלי.", do=show("i-r")),
    P("וכשהם לבד, בלי שום כפל? בוחרים דִּי וִי שווה דִּי אִקְס, כלומר וִי שווה אִקְס.", do=show("i-3")),
    P("סימן ההצלחה: באינטגרל שנשאר כבר אין לָן ואין ארקטנגנס. אם הם נשארו, הבחירה הייתה הפוכה.",
      do=show("i-t"), hold=0.4),
], stage=w.eqs("i", ["$\\ln\,x,\\ \\arctan\,x$: ?",
                      "$(\\ln\,x)'=\\dfrac1x$",
                      "$(\\arctan\,x)'=\\dfrac{1}{1+x^2}$",
                      "$dv=dx,\\quad v=x$"], size=44, gap=26),
   panel=st.card("i-r", "rule", "🔑 $\\ln$ ו-$\\arctan$ הם תמיד $u$")
         + st.card("i-t", "trap", "⚠️ באינטגרל שנשאר לא אמור להיות $\\ln$ או $\\arctan$"))

ex1 = Scene("ex1", "לָן כפול פולינום", [
    P("דוגמה: $\\int x^2\\ln\,x\\,dx$.", say="דוגמה: האינטגרל של אִקְס בריבוע כפול לָן אִקְס.", do=show("a-0")),
    P("יוּ הוא לָן אִקְס, ודִּי יוּ הוא אחת חלקי אִקְס, דִּי אִקְס.", do=show("p-u", "p-du")),
    P("דִּי וִי הוא אִקְס בריבוע, ולכן וִי הוא אִקְס בשלישית חלקי שלוש.", do=show("p-dv", "p-v")),
    P("בנוסחה: יוּ וִי, פחות האינטגרל של אִקְס בשלישית חלקי שלוש, כפול אחת חלקי אִקְס.", do=show("a-1")),
    P("אִקְס אחד מצטמצם, ונשאר האינטגרל של אִקְס בריבוע חלקי שלוש. הלָן נעלם. זה סימן ההצלחה.",
      do=show("a-2")),
    P("והתשובה: אִקְס בשלישית חלקי שלוש כפול לָן אִקְס, פחות אִקְס בשלישית חלקי תשע.", do=show("a-3", "a-ok"),
      hold=0.4),
], stage=g.parts("p", "$\\ln\,x$", "$x^2dx$", "$\\dfrac{dx}{x}$", "$\\dfrac{x^3}{3}$", size=34)
         + w.eqs("a", ["$\\int x^2\\ln\,x\\,dx$",
                        "$=\\dfrac{x^3}{3}\\ln\,x-\\int\\dfrac{x^3}{3}\\cdot\\dfrac1x\\,dx$",
                        "$=\\dfrac{x^3}{3}\\ln\,x-\\int\\dfrac{x^2}{3}\\,dx$",
                        "$=\\dfrac{x^3}{3}\\ln\,x-\\dfrac{x^3}{9}+C$"], size=38, gap=12)
         + g.tag("a-ok", "✓ נבדק בגזירה"))

ex2 = Scene("ex2", "לָן לבד", [
    P("דוגמה שנייה, בלי שום פולינום בחוץ: $\\int\\ln(x^2+1)\\,dx$.",
      say="דוגמה שנייה, בלי שום פולינום בחוץ: האינטגרל של לָן של אִקְס בריבוע ועוד אחת.", do=show("b-0")),
    P("יוּ הוא הלָן כולו. דִּי וִי הוא דִּי אִקְס, ווִי הוא אִקְס.", do=show("q-u", "q-dv", "q-v")),
    P("הנגזרת של הלָן, בכלל השרשרת: שתיים אִקְס חלקי אִקְס בריבוע ועוד אחת.", do=show("q-du")),
    P("נשאר האינטגרל של שתיים אִקְס בריבוע, חלקי אִקְס בריבוע ועוד אחת. הלָן נעלם.", do=show("b-1")),
    P("המונה והמכנה מאותה דרגה, ולכן קודם מחלקים: שתיים, פחות שתיים חלקי אִקְס בריבוע ועוד אחת.",
      do=show("b-2")),
    P("עכשיו זו טבלה: שתיים אִקְס, פחות שתיים ארקטנגנס.", do=show("b-3")),
    P("התשובה: אִקְס לָן של אִקְס בריבוע ועוד אחת, פחות שתיים אִקְס, ועוד שתיים ארקטנגנס אִקְס.",
      do=show("b-4")),
    P("המלכודת: לנסות להציב את השבר ישר בטבלה. מונה מאותה דרגה כמו המכנה, קודם מחלקים.",
      do=show("b-t"), hold=0.4),
], stage=g.parts("q", "$\\ln\\left(x^2+1\\right)$", "$dx$", "$\\dfrac{2x}{x^2+1}dx$", "$x$", size=32)
         + w.eqs("b", ["$\\int\\ln\\left(x^2+1\\right)dx$",
                        "$=x\\ln\\left(x^2+1\\right)-\\int\\dfrac{2x^2}{x^2+1}\\,dx$",
                        "$\\dfrac{2x^2}{x^2+1}=2-\\dfrac{2}{x^2+1}$",
                        "$\\int\\dfrac{2x^2}{x^2+1}dx=2x-2\\arctan\,x$",
                        "$=x\\ln\\left(x^2+1\\right)-2x+2\\arctan\,x+C$"], size=34, gap=10),
   panel=st.card("b-t", "trap", "⚠️ מונה מאותה דרגה כמו המכנה: קודם מחלקים"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: $\\int(x+1)\\arctan\,x\\,dx$.",
      say="ועכשיו שאלה ממבחן: האינטגרל של אִקְס ועוד אחת, כפול ארקטנגנס אִקְס."),
    P("ארקטנגנס הוא יוּ, והנגזרת שלו היא אחת חלקי אחת ועוד אִקְס בריבוע.", do=show("c-u", "c-du")),
    P("דִּי וִי הוא אִקְס ועוד אחת, ולכן וִי הוא אִקְס בריבוע חלקי שתיים, ועוד אִקְס.", do=show("c-dv", "c-v")),
    P("בנוסחה: יוּ וִי, פחות חצי, כפול האינטגרל של אִקְס בריבוע ועוד שתיים אִקְס, חלקי אִקְס בריבוע ועוד אחת.",
      do=show("e-0")),
    P("שוב אותה דרגה. מחלקים: אחת, ועוד שתיים אִקְס פחות אחת, חלקי אִקְס בריבוע ועוד אחת.", do=show("e-1")),
    P("ומפצלים לשלושה: אחת נותן אִקְס. שתיים אִקְס חלקי המכנה הוא נגזרת המכנה, ונותן לָן.", do=show("e-2")),
    P("ומינוס אחת חלקי המכנה נותן מינוס ארקטנגנס.", do=show("e-3")),
    P("מכנסים את הארקטנגנסים: אִקְס בריבוע חלקי שתיים, ועוד אִקְס, ועוד חצי, כפול ארקטנגנס אִקְס.",
      do=show("e-4")),
    P("ופחות אִקְס חלקי שתיים, פחות חצי לָן של אִקְס בריבוע ועוד אחת. בדיוק התשובה הרשמית.", do=show("e-ok")),
    P("המלכודת: לבחור את אִקְס ועוד אחת בתור יוּ. אז צריך אינטגרל של ארקטנגנס, והבעיה רק מסתבכת.",
      do=show("e-t"), hold=0.5),
], stage=g.parts("c", "$\\arctan\,x$", "$(x+1)\\,dx$", "$\\dfrac{dx}{1+x^2}$", "$\\dfrac{x^2}{2}+x$", size=32)
         + w.eqs("e", ["$-\\dfrac12\\int\\dfrac{x^2+2x}{x^2+1}\\,dx$",
                        "$\\dfrac{x^2+2x}{x^2+1}=1+\\dfrac{2x-1}{x^2+1}$",
                        "$\\int\\!\\left(1+\\dfrac{2x}{x^2+1}\\right)dx=x+\\ln\\left(x^2+1\\right)$",
                        "$\\int\\dfrac{-1}{x^2+1}\\,dx=-\\arctan\,x$",
                        "$=\\left(\\dfrac{x^2}{2}+x+\\dfrac12\\right)\\arctan\,x-\\dfrac x2-\\dfrac{\\ln\\left(x^2+1\\right)}{2}+C$"],
                size=28, gap=4),
   panel=w.stem(Q["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int(x+1)\\arctan\,x\\,dx$</span>.")
         + g.tag("e-ok", "✓ כמו בפתרון הרשמי")
         + st.card("e-t", "trap", "⚠️ $u=x+1$ דורש $\\int\\arctan\,x$: רק מסבך"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לָן וארקטנגנס הם תמיד יוּ.", do=show("r-1")),
    P("כשהם לבד, דִּי וִי הוא דִּי אִקְס.", do=show("r-2")),
    P("אחרי הבחירה הנכונה הם נעלמים, ונשאר שבר רציונלי.", do=show("r-3")),
    P("ואם המונה מאותה דרגה כמו המכנה, קודם מחלקים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$u=\\ln(\\dots),\\\\arctan(\\dots)$", "$\\int u\\,dv=uv-\\int v\\,du$"],
               size=50, gap=40, shown=2),
   panel=st.card("r-1", "rule", "🔑 $\\ln$, $\\arctan$ ← תמיד $u$")
         + st.card("r-2", "rule", "🔑 לבד: $dv=dx$")
         + st.card("r-3", "rule", "🔑 הם נעלמים מהאינטגרל שנשאר")
         + st.card("r-4", "trap", "⚠️ אותה דרגה: קודם מחלקים"))

VIDEO = Video("N04", "integration", "בחלקים: ln ו-arctan", [title, idea, ex1, ex2, exam, recap],
              bank={"21A-B-Q3b": None})
