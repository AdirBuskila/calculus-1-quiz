# -*- coding: utf-8 -*-
"""N03 · בחלקים: פולינום כפול eˣ, sin, cos — video script (build: tools/video/vid.py N03).

Source: courses/integration/C03.js (lesson + goal). Exam part: an ORIGINAL "בסגנון מבחן" integral, (3x-1)·cos 2x
(bank={}): the bank's only polynomial × trig integral, 24B-A-Q5a, is a boss-quiz item.
Avoided on purpose: every C03 quiz integral (x e^x, x cos x, x e^{2x}, x² e^x, x sin x, also as the second round
of a two-round example), the boss item (x²+2x)cos 2x, and the lesson's example x e^x.
Worked examples: (x+2)e^{3x} (one round) and x² e^{-x} (two rounds; the second round is x e^{-x}, no quiz item).
Every antiderivative is asserted by differentiation.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

x = g.X
E = sp.exp

# ---------------------------------------------------------------- example 1: (x+2) e^{3x}
f1 = (x + 2) * E(3 * x)
F1 = (x + 2) * E(3 * x) / 3 - E(3 * x) / 9
assert g.is_anti(F1, f1)
assert sp.simplify(F1 - (3 * x + 5) * E(3 * x) / 9) == 0
# the reversed choice u = e^{3x}, dv = (x+2)dx makes the polynomial grow: v = (x+2)^2/2
assert sp.integrate(x + 2, x).as_poly(x).degree() == 2

# ---------------------------------------------------------------- example 2: x^2 e^{-x}, two rounds
f2 = x**2 * E(-x)
assert sp.integrate(E(-x), x) == -E(-x)
R1 = 2 * x * E(-x)                                   # after round 1: -x^2 e^{-x} + ∫ 2x e^{-x}
assert g.is_anti(-x**2 * E(-x) + sp.integrate(R1, x), f2)
F2 = -(x**2 + 2 * x + 2) * E(-x)
assert g.is_anti(F2, f2)
assert g.is_anti(-x * E(-x) - E(-x), x * E(-x))      # the second round
assert not g.is_anti((x**2 + 2 * x + 2) * E(-x), f2)  # the sign trap of v = -e^{-x}

# ---------------------------------------------------------------- exam-style: (3x-1) cos 2x
f3 = (3 * x - 1) * sp.cos(2 * x)
V3 = sp.sin(2 * x) / 2
assert sp.diff(V3, x) == sp.cos(2 * x)
F3 = (3 * x - 1) * sp.sin(2 * x) / 2 + sp.Rational(3, 4) * sp.cos(2 * x)
assert g.is_anti(F3, f3)
assert g.is_anti(-sp.Rational(3, 4) * sp.cos(2 * x), sp.Rational(3, 2) * sp.sin(2 * x))
assert not g.is_anti((3 * x - 1) * sp.sin(2 * x) / 2 - sp.Rational(3, 4) * sp.cos(2 * x), f3)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד אינטגרציה בחלקים, לאינטגרל של מכפלה."),
    P("נבחר נכון מי יהיה יוּ, ונראה מה עושים כשצריך סיבוב אחד, ומה כשצריך שניים."),
    P("ובסוף נפתור אינטגרל בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">N03 · בחירת שיטת אינטגרציה</div><h1>בחלקים: פולינום כפול eˣ, sin, cos</h1>'
         '<p>לבחור u כפולינום ולפתור אינטגרל מכפלה בסיבוב אחד או בשניים.</p>',
   layout="title")

idea = Scene("idea", "הנוסחה", [
    P("כשיש מכפלה של שתי פונקציות, ואף אחת מהן איננה הנגזרת של פנימית, הצבה לא תעזור."),
    P("הנוסחה של אינטגרציה בחלקים: האינטגרל של יוּ דִּי וִי שווה יוּ וִי, פחות האינטגרל של וִי דִּי יוּ.",
      do=show("i-0")),
    P("מחלקים את האינטגרנד לשני תפקידים. את יוּ נגזור, ואת דִּי וִי נעשה לו אינטגרל.", do=show("tb")),
    P("ומה הבחירה הנכונה? הפולינום הוא יוּ. כל גזירה מורידה לו את הדרגה באחת.", do=show("i-r")),
    P("ואִי בחזקת משהו, סינוס או קוסינוס, הם דִּי וִי. האינטגרל שלהם לא נהיה מסובך יותר.", do=show("i-r2")),
    P("בבחירה ההפוכה הפולינום עולה בדרגה, והאינטגרל החדש גרוע מהמקורי.", do=show("i-t"), hold=0.4),
], stage=w.eqs("i", ["$\\int u\\,dv=u\\,v-\\int v\\,du$"], size=50)
         + '<div id="tb" class="h">' + g.parts("tbx", "גוזרים ↓",
                                                "עושים אינטגרל ↓", "$du$", "$v$", hidden=False) + "</div>",
   panel=st.card("i-r", "rule", "🔑 $u$ = הפולינום")
         + st.card("i-r2", "rule", "🔑 $dv$ = $e^{ax}$, $\\sin$, $\\cos$")
         + st.card("i-t", "trap", "⚠️ הפוך: הפולינום עולה בדרגה"))

ex1 = Scene("ex1", "סיבוב אחד", [
    P("דוגמה: $\\int(x+2)e^{3x}dx$.",
      say="דוגמה: האינטגרל של אִקְס ועוד שתיים, כפול אִי בחזקת שלוש אִקְס.", do=show("a-0")),
    P("הפולינום אִקְס ועוד שתיים הוא יוּ. הנגזרת שלו פשוט אחת.", do=show("p-u", "p-du")),
    P("ודִּי וִי הוא אִי בחזקת שלוש אִקְס. פנימית לינארית, ולכן וִי הוא שליש אִי בחזקת שלוש אִקְס.",
      do=show("p-dv", "p-v")),
    P("מציבים בנוסחה: יוּ כפול וִי, פחות האינטגרל של וִי כפול דִּי יוּ.", do=show("a-1")),
    P("האינטגרל שנשאר הוא בלי אִקְס בחוץ: שליש אִי בחזקת שלוש אִקְס. הפולינום נעלם.", do=show("a-2", "a-r")),
    P("עוד אינטגרל אחד של פנימית לינארית: תשיעית אִי בחזקת שלוש אִקְס, עם מינוס.", do=show("a-3")),
    P("ואפשר לסדר: שלוש אִקְס ועוד חמש, חלקי תשע, כפול אִי בחזקת שלוש אִקְס. הגזירה מאשרת.",
      do=show("a-4", "a-ok"), hold=0.4),
], stage=g.parts("p", "$x+2$", "$e^{3x}dx$", "$dx$", "$\\dfrac13e^{3x}$")
         + w.eqs("a", ["$\\int(x+2)e^{3x}dx$",
                        "$=\\dfrac{(x+2)e^{3x}}{3}-\\int\\dfrac13e^{3x}dx$",
                        "$\\int\\dfrac13e^{3x}dx=\\dfrac19e^{3x}$",
                        "$=\\dfrac{(x+2)e^{3x}}{3}-\\dfrac{e^{3x}}{9}+C$",
                        "$=\\dfrac{(3x+5)\\,e^{3x}}{9}+C$"], size=32, gap=6),
   panel=st.card("a-r", "plain", "סיבוב אחד מספיק: הפולינום ממעלה ראשונה, וגזירה אחת מעלימה אותו.") + g.tag("a-ok", "✓ נבדק בגזירה"))

ex2 = Scene("ex2", "שני סיבובים", [
    P("ומה כשהפולינום ממעלה שנייה? דוגמה: $\\int x^2e^{-x}dx$.",
      say="ומה כשהפולינום ממעלה שנייה? דוגמה: האינטגרל של אִקְס בריבוע כפול אִי בחזקת מינוס אִקְס.",
      do=show("b-0")),
    P("יוּ הוא אִקְס בריבוע, ודִּי יוּ הוא שתיים אִקְס.", do=show("q-u", "q-du")),
    P("ודִּי וִי הוא אִי בחזקת מינוס אִקְס. המקדם של אִקְס הוא מינוס אחת, ולכן וִי הוא **מינוס** אִי בחזקת מינוס אִקְס.",
      do=show("q-dv", "q-v")),
    P("אחרי סיבוב אחד נשאר אינטגרל של שתיים אִקְס, כפול אִי בחזקת מינוס אִקְס. הדרגה ירדה משתיים לאחת.",
      do=show("b-1")),
    P("עושים סיבוב שני, באותה בחירה: הפולינום שוב יוּ.", do=show("b-2")),
    P("והסיבוב השני נותן מינוס אִקְס אִי בחזקת מינוס אִקְס, פחות אִי בחזקת מינוס אִקְס.", do=show("b-3")),
    P("מכנסים הכול: מינוס, אִקְס בריבוע ועוד שתיים אִקְס ועוד שתיים, כפול אִי בחזקת מינוס אִקְס.",
      do=show("b-4")),
    P("הכלל: פולינום ממעלה אֶן דורש אֶן סיבובים. בכל סיבוב הדרגה יורדת באחת.", do=show("b-r")),
    P("והמלכודת: המינוס של וִי. מי ששוכח אותו מקבל סימן הפוך בכל התשובה.", do=show("b-t"), hold=0.4),
], stage=g.parts("q", "$x^2$", "$e^{-x}dx$", "$2x\\,dx$", "$-e^{-x}$", size=34)
         + w.eqs("b", ["$\\int x^2e^{-x}dx$",
                        "$=-x^2e^{-x}+\\int 2x\\,e^{-x}dx$",
                        "$u=2x,\\quad dv=e^{-x}dx$",
                        "$\\int 2x\\,e^{-x}dx=-2xe^{-x}-2e^{-x}$",
                        "$=-\\left(x^2+2x+2\\right)e^{-x}+C$"], size=36, gap=10),
   panel=st.card("b-r", "rule", "🔑 מעלה $n$ ← $n$ סיבובים, באותה בחירה")
         + st.card("b-t", "trap", "⚠️ $\\int e^{-x}dx=-e^{-x}$: לא לאבד את המינוס"))

exam = Scene("exam", "בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: $\\int(3x-1)\\cos\,2x\\,dx$.",
      say="ועכשיו שאלה בסגנון מבחן: האינטגרל של שלוש אִקְס פחות אחת, כפול קוסינוס של שתיים אִקְס."),
    P("מכפלה של פולינום וקוסינוס, והפולינום לא נגזרת של שום פנימית. לכן בחלקים.", do=show("e-m")),
    P("יוּ הוא שלוש אִקְס פחות אחת, ודִּי יוּ הוא שלוש דִּי אִקְס.", do=show("c-u", "c-du")),
    P("דִּי וִי הוא קוסינוס של שתיים אִקְס. לכן וִי הוא חצי סינוס של שתיים אִקְס.", do=show("c-dv", "c-v")),
    P("לפי הנוסחה: יוּ וִי, פחות האינטגרל של שלושה חצאים סינוס של שתיים אִקְס.", do=show("e-0")),
    P("והאינטגרל של סינוס הוא **מינוס** קוסינוס. מינוס כפול מינוס נותן פלוס.", do=show("e-1")),
    P("שלושה חצאים כפול חצי זה שלושה רבעים. ולכן ועוד שלושה רבעים קוסינוס של שתיים אִקְס.", do=show("e-2")),
    P("בדיקה: גוזרים. האיברים עם הסינוס מתבטלים, ונשאר בדיוק האינטגרנד.", do=show("e-ok")),
    P("שתי מלכודות: החצי בוִי, בגלל השתיים שבפנים, והסימן של האינטגרל של סינוס.", do=show("e-t"), hold=0.5),
], stage=g.parts("c", "$3x-1$", "$\\cos\,2x\\,dx$", "$3\\,dx$", "$\\dfrac12\\sin\,2x$", size=34)
         + w.eqs("e", ["$=\\dfrac{(3x-1)\\sin\,2x}{2}-\\int\\dfrac32\\sin\,2x\\,dx$",
                        "$\\int\\sin\,2x\\,dx=-\\dfrac12\\cos\,2x$",
                        "$=\\dfrac{(3x-1)\\sin\,2x}{2}+\\dfrac34\\cos\,2x+C$"], size=38, gap=14)
         + g.tag("e-ok", "✓ הגזירה מחזירה את האינטגרנד"),
   panel=w.stem("בסגנון מבחן", "חשבו את האינטגרל <span class=\"nobr\">$\\int(3x-1)\\cos\,2x\\,dx$</span>.")
         + g.tag("e-m", "בחלקים: $u$ = הפולינום", "parts")
         + st.card("e-t", "trap", "⚠️ $v=\\frac12\\sin\,2x$, ו-$\\int\\sin=-\\cos$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: במכפלה של פולינום עם אקספוננט, סינוס או קוסינוס, עובדים בחלקים.", do=show("r-1")),
    P("הפולינום הוא יוּ, כי הגזירה מורידה לו את הדרגה.", do=show("r-2")),
    P("פולינום ממעלה שנייה צריך שני סיבובים, באותה בחירה.", do=show("r-3")),
    P("ושומרים על הסימנים ועל המקדמים של וִי, ובודקים בגזירה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$\\int u\\,dv=u\\,v-\\int v\\,du$"], size=56, shown=1),
   panel=st.card("r-1", "rule", "🔑 פולינום × $e^{ax}$, $\\sin$, $\\cos$ ← בחלקים")
         + st.card("r-2", "rule", "🔑 $u$ = הפולינום")
         + st.card("r-3", "rule", "🔑 מעלה $n$ ← $n$ סיבובים")
         + st.card("r-4", "trap", "⚠️ סימנים ומקדמים של $v$"))

VIDEO = Video("N03", "integration", "בחלקים: פולינום כפול eˣ, sin, cos", [title, idea, ex1, ex2, exam, recap], bank={})
