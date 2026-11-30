# -*- coding: utf-8 -*-
"""C03 · סוגי אי-רציפות — video script (build: tools/video/vid.py C03).

Source: courses/ana_cont/C03.js (lesson + goal). Exam anchor: 18B-A-Q4a ((sin x)^{tan x} on (0, π/2), e from π/2 on:
is f continuous at π/2?), an open question (bank key None) that no guided quiz uses and that is not a twin of any quiz
item. The official solution takes ln and uses L'Hôpital; the video uses the 1^∞ rule of the course
(lim f^g = e^{lim (f-1)g}) and the identity sin²x - 1 = -cos²x instead. Verdict: a jump (first kind).
Avoided on purpose: every C03 quiz function (tan x/x, arctan(1/x), e^{1/x}, sin(1/x), 24B-A-Q3b/c), their mirror
images (e^{-1/x}, cos(1/x)), the lesson's sin x/x, |x|/x, 1/x, and every other level's quiz functions.
Worked examples: the three types drawn from generic curves (no formula), (1-cos x)/x with f(0) = 1 (removable, fix
f(0) = 0), (x²-2x)/|x-2| at 2 (jump from -2 to 2), 1/x² at 0 (equal one-sided limits that are infinite: second kind).
Every limit is computed with sympy and asserted.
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

# ---------------------------------------------------------------- examples
E1 = (1 - sp.cos(x)) / x
assert lim(E1, 0) == 0 and lim((1 - sp.cos(x)) / x**2, 0) == R(1, 2)               # removable, f(0)=1 is wrong
E2 = (x**2 - 2 * x) / sp.Abs(x - 2)
assert lim(E2, 2, "+") == 2 and lim(E2, 2, "-") == -2                              # jump
E3 = 1 / x**2
assert lim(E3, 0, "+") == sp.oo and lim(E3, 0, "-") == sp.oo                        # second kind


def kind(f, a, val=None):
    lm, lp = lim(f, a, "-"), lim(f, a, "+")
    fin = lambda v: v.is_finite and v.is_real
    if not (fin(lm) and fin(lp)):
        return "second"
    if sp.simplify(lm - lp) != 0:
        return "jump"
    return "cont" if (val is not None and sp.simplify(val - lm) == 0) else "removable"


assert kind(E1, 0, 1) == "removable" and kind(E2, 2) == "jump" and kind(E3, 0) == "second"

# ---------------------------------------------------------------- exam 18B-A-Q4a
Q = BANK["18B-A-Q4a"]
assert Q.get("correctId") is None and "(\\sin x)^{\\tan x}" in Q["question"]
assert "קפיצה" in Q["solution"] and "1\\ne e" in Q["solution"]
H = sp.pi / 2
assert lim((sp.sin(x) - 1) * sp.tan(x), H, "-") == 0
assert sp.simplify((sp.sin(x) - 1) * sp.tan(x) + sp.sin(x) * sp.cos(x) / (1 + sp.sin(x))) == 0
assert lim(sp.sin(x)**sp.tan(x), H, "-") == 1
assert sp.E != 1                                                                   # right limit = value = e
LL, RR = lim(sp.sin(x)**sp.tan(x), H, "-"), sp.E                                  # right side = value = e
assert LL.is_finite and RR.is_finite and LL != RR                                 # jump (first kind)


# ---------------------------------------------------------------- figures
def small(pfx):
    return w.Graph(pfx, (-2, 2), (-2.4, 2.4), w=300, h=260, xticks=[], yticks=[], pad=30, grid=False)


gr = small("gr")
gr.fn("gr-f", lambda v: 0.25 * v * v + 0.5, -2, 2, hidden=False)
gr.dot("gr-h", 0, 0.5, hollow=True, hidden=False)
gr.dot("gr-v", 0, 1.6, kind="b", hidden=False)

gj = small("gj")
gj.fn("gj-l", lambda v: 0.4 * v + 1 if v < 0 else None, -2, -0.001, hidden=False)
gj.fn("gj-r", lambda v: 0.3 * v * v - 1 if v > 0 else None, 0.001, 2, hidden=False)
gj.dot("gj-h", 0, 1, hollow=True, hidden=False)
gj.dot("gj-v", 0, -1, hidden=False)

gs = small("gs")
gs.fn("gs-f", lambda v: 0.5 / v if v != 0 else None, -2, 2, n=1200, hidden=False)


def fig(id_, g, cap):
    return (f'<div id="{id_}" class="h" style="display:flex;flex-direction:column;align-items:center;gap:6px">'
            f'{g.svg(scale=0.8)}<div style="font-size:28px;direction:rtl">{cap}</div></div>')


g2 = w.Graph("g2", (0, 4), (-3, 3), w=900, h=420, xticks=[(1, "1"), (2, "2"), (3, "3")], yticks=[(-2, "-2"), (2, "2")])
g2.fn("g2-l", lambda v: -v if v < 2 else None, 0, 1.9995, kind="a")
g2.fn("g2-r", lambda v: v if v > 2 else None, 2.0005, 4, kind="a")
g2.dot("g2-h1", 2, -2, hollow=True)
g2.dot("g2-h2", 2, 2, hollow=True)

g3 = w.Graph("g3", (0.3, 2.6), (-0.4, 3.4), w=900, h=230, xticks=[(1, "1"), (H.evalf(), "π/2"), (2, "2")],
             yticks=[(1, "1"), (math.e, "e")])
g3.fn("g3-l", lambda v: math.sin(v)**math.tan(v) if v < math.pi / 2 else None, 0.3, math.pi / 2 - 1e-4, kind="a")
g3.fn("g3-r", lambda v: math.e, math.pi / 2, 2.6, kind="b")
g3.dot("g3-h", math.pi / 2, 1, hollow=True)
g3.dot("g3-v", math.pi / 2, math.e, kind="b")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נמיין נקודות אי-רציפות."),
    P("נראה שלושה סוגים, סליקה, קפיצה וסוג שני, ונבנה שיטה קבועה להבדיל ביניהם."),
    P("ובסוף נפתור שאלה אמיתית ממבחן, עם גבול מסוג אחת בחזקת אינסוף.", hold=0.4),
], stage='<div class="kicker">C03 · מבוא לאנליזה: רציפות</div><h1>סוגי אי-רציפות</h1>'
         '<p>למיין נקודת אי-רציפות: סליקה, קפיצה (סוג ראשון) או סוג שני.</p>',
   layout="title")

types = Scene("types", "שלושה סוגים", [
    P("כשפונקציה לא רציפה בנקודה, מסתכלים על שני הגבולות החד-צדדיים. הם קובעים את הסוג."),
    P("סליקה: הגבול קיים וסופי, אבל הערך בנקודה שונה ממנו, או בכלל לא מוגדר.", do=show("tr", "t-1")),
    P("קוראים לה סליקה כי אפשר לסלק אותה: מגדירים מחדש את הערך להיות הגבול, והפונקציה נעשית רציפה."),
    P("קפיצה, או סוג ראשון: שני הגבולות החד-צדדיים סופיים, אבל שונים.", do=show("tj", "t-2")),
    P("כאן אין ערך אחד שיתקן, כי משני הצדדים מתקרבים לגבהים שונים."),
    P("וסוג שני: לפחות אחד הגבולות החד-צדדיים אינסופי, או לא קיים בכלל.", do=show("ts", "t-3")),
    P("מספיק צד אחד בעייתי. גם אם הצד השני מתנהג יפה, זה סוג שני.", do=show("t-t"), hold=0.4),
], stage='<div style="display:flex;gap:26px;justify-content:center;direction:ltr">'
         + fig("tr", gr, "סליקה") + fig("tj", gj, "קפיצה") + fig("ts", gs, "סוג שני") + "</div>",
   panel=st.card("t-1", "ex", "<b>סליקה</b>: גבול קיים, $\\neq f(a)$ או חסר")
         + st.card("t-2", "ex", "<b>קפיצה</b>: חד-צדדיים סופיים ושונים")
         + st.card("t-3", "ex", "<b>סוג שני</b>: חד-צדדי אינסופי או לא קיים")
         + st.card("t-t", "trap", "⚠️ צד אחד בעייתי מספיק לסוג שני"))

tree = Scene("tree", "השיטה", [
    P("השיטה תמיד זהה. שלב ראשון: מחשבים את הגבול משמאל ואת הגבול מימין.", do=show("q-1")),
    P("שלב שני: האם שניהם סופיים? אם לא, זה סוג שני, וסיימנו.", do=show("q-2")),
    P("שלב שלישי: אם שניהם סופיים, האם הם שווים? אם לא, זו קפיצה.", do=show("q-3")),
    P("ואם הם שווים, הגבול קיים. אם הוא שונה מהערך, או שאין ערך, זו סליקה.", do=show("q-4")),
    P("הסדר חשוב: קודם בודקים סופיות, ורק אחר כך שוויון.", do=show("q-r"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("q-1", "plain", "1. מחשבים $\\lim\\limits_{x\\to a^-}f$ ו-$\\lim\\limits_{x\\to a^+}f$")
         + st.card("q-2", "ex", "2. אחד אינסופי או לא קיים ← <b>סוג שני</b>")
         + st.card("q-3", "ex", "3. סופיים ושונים ← <b>קפיצה</b>")
         + st.card("q-4", "ex", "4. שווים, אבל $\\neq f(a)$ ← <b>סליקה</b>")
         + "</div>",
   panel=st.card("q-r", "rule", "🔑 קודם סופיות, אחר כך שוויון"))

ex1 = Scene("ex1", "דוגמה: סליקה", [
    P("דוגמה ראשונה: $\\frac{1-\\cos\\,x}{x}$ כש-$x\\neq0$, ובאפס הגדירו את הערך להיות אחת.",
      say="דוגמה ראשונה: אחת פחות קוסינוס אִקְס, חלקי אִקְס, כשאִקְס שונה מאפס. ובאפס הגדירו את הערך להיות אחת.",
      do=show("a-0")),
    P("כותבים את השבר כאִקְס, כפול אחת פחות קוסינוס אִקְס חלקי אִקְס בריבוע.", do=show("a-1")),
    P("הגבול המוכר: אחת פחות קוסינוס, חלקי אִקְס בריבוע, שואף לחצי. ולכן הכל שואף לאפס כפול חצי, כלומר אפס.",
      do=show("a-2")),
    P("אותו גבול משני הצדדים, והוא סופי. אבל הערך הוא אחת, לא אפס.", do=show("a-3")),
    P("זו סליקה. והתיקון: להגדיר את הערך באפס להיות אפס.", do=show("a-r"), hold=0.4),
], stage=w.eqs("a", ["$f(x)=\\dfrac{1-\\cos\\,x}{x}\\ \\ (x\\neq0),\\quad f(0)=1$",
                     "$\\dfrac{1-\\cos\\,x}{x}=x\\cdot\\dfrac{1-\\cos\\,x}{x^2}$",
                     "$\\to0\\cdot\\frac12=0$",
                     "$\\lim\\limits_{x\\to0}f(x)=0\\neq1=f(0)$"], size=40, gap=24),
   panel=st.card("a-r", "rule", "🔑 סליקה. מתקנים: $f(0)=0$"))

ex2 = Scene("ex2", "דוגמה: קפיצה וסוג שני", [
    P("דוגמה שנייה: $\\frac{x^2-2x}{|x-2|}$ בנקודה שתיים. במונה מוציאים אִקְס: $x(x-2)$.",
      say="דוגמה שנייה: אִקְס בריבוע פחות שתיים אִקְס, חלקי הערך המוחלט של אִקְס פחות שתיים, בנקודה שתיים. "
          "במונה מוציאים אִקְס: אִקְס כפול אִקְס פחות שתיים.", do=show("b-0")),
    P("מימין לשתיים, אִקְס פחות שתיים חיובי, והערך המוחלט פשוט נעלם. נשאר אִקְס, והגבול שתיים.",
      do=show("b-1", "g2-r", "g2-h2")),
    P("משמאל, אִקְס פחות שתיים שלילי, והערך המוחלט הופך סימן. נשאר מינוס אִקְס, והגבול מינוס שתיים.",
      do=show("b-2", "g2-l", "g2-h1")),
    P("שני גבולות סופיים ושונים: קפיצה.", do=show("b-3")),
    P("ודוגמה אחרונה: $\\frac{1}{x^2}$ באפס. משני הצדדים הגבול הוא פלוס אינסוף.",
      say="ודוגמה אחרונה: אחת חלקי אִקְס בריבוע, באפס. משני הצדדים הגבול הוא פלוס אינסוף.", do=show("b-4")),
    P("הגבולות שווים, אבל הם לא סופיים. לכן זו לא סליקה, אלא סוג שני.", do=show("b-t"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=w.eqs("b", ["$\\dfrac{x(x-2)}{|x-2|}$",
                     "$x\\to2^+:\\ \\ x\\to2$",
                     "$x\\to2^-:\\ \\ -x\\to-2$",
                     "<b>קפיצה</b>",
                     "$\\dfrac{1}{x^2}\\to+\\infty$ משני הצדדים"], size=36, gap=14)
         + st.card("b-t", "trap", "⚠️ שווים אבל אינסופיים ← <b>סוג שני</b>"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: סינוס אִקְס בחזקת טנגנס אִקְס עד פאי חלקי שתיים, ומשם והלאה הקבוע אִי. האם רציפה?"),
    P("מימין ובנקודה עצמה, הפונקציה היא הקבוע אִי. הגבול מימין אִי, והערך אִי.", do=show("e-0", "g3-r", "g3-v")),
    P("משמאל: סינוס שואף לאחת, וטנגנס לאינסוף. זו צורה של אחת בחזקת אינסוף, ולא מציבים בה.", do=show("e-1")),
    P("הכלל לצורה הזו: הגבול הוא אִי בחזקת הגבול של הבסיס פחות אחת, כפול המעריך.", do=show("e-2")),
    P("מחשבים: סינוס פחות אחת, כפול סינוס חלקי קוסינוס. מכפילים ומחלקים בסינוס ועוד אחת.", do=show("e-3")),
    P("סינוס בריבוע פחות אחת הוא מינוס קוסינוס בריבוע. קוסינוס אחד מצטמצם עם המכנה.", do=show("e-4")),
    P("נשאר מינוס סינוס כפול קוסינוס, חלקי אחת ועוד סינוס. בפאי חלקי שתיים זה אפס.", do=show("e-5")),
    P("ולכן הגבול משמאל הוא אִי בחזקת אפס, כלומר אחת.", do=show("e-6", "g3-l", "g3-h")),
    P("משמאל אחת, מימין אִי. שני גבולות סופיים ושונים: הפונקציה לא רציפה, וזו קפיצה, אי-רציפות מסוג ראשון.",
      do=show("e-ok")),
    P("המלכודת: להגיד שאחת בחזקת אינסוף זה אחת בלי לחשב. כאן במקרה יצא אחת, אבל רק החישוב מראה את זה.",
      do=show("e-t"), hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>'
         + w.eqs("e", ["$\\lim\\limits_{x\\to\\frac\\pi2^+}f(x)=f\\left(\\tfrac\\pi2\\right)=e$",
                       "$\\left(\\sin\\,x\\right)^{\\tan\\,x}:\\ \\ 1^{\\infty}$",
                       "$\\lim\\,f^{\\,g}=e^{\\lim\\,(f-1)g}$",
                       "$(\\sin\\,x-1)\\frac{\\sin\\,x}{\\cos\\,x}\\cdot\\frac{\\sin\\,x+1}{\\sin\\,x+1}$",
                       "$\\sin^2x-1=-\\cos^2x$",
                       "$=-\\frac{\\sin\\,x\\cos\\,x}{1+\\sin\\,x}\\to0$",
                       "$\\lim\\limits_{x\\to\\frac\\pi2^-}f(x)=e^0=1$"], size=27, gap=0),
   panel=w.stem(Q["id"], 'בדקו האם <span class="nobr">$f(x)=\\begin{cases}(\\sin\\,x)^{\\tan\\,x}, &amp; 0&lt;x&lt;\\frac\\pi2\\\\ '
                         'e, &amp; x\\ge\\frac\\pi2\\end{cases}$</span> רציפה ב-$x=\\frac\\pi2$.')
         + st.card("e-ok", "rule", "🔑 $1\\neq e$: <b>קפיצה</b> (סוג ראשון)")
         + st.card("e-t", "trap", "⚠️ $1^\\infty$ אינו $1$ אוטומטית: מחשבים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ממיינים לפי שני הגבולות החד-צדדיים.", do=show("s-1")),
    P("אחד מהם אינסופי או לא קיים: סוג שני. גם אם השני בסדר.", do=show("s-2")),
    P("שניהם סופיים ושונים: קפיצה, סוג ראשון.", do=show("s-3")),
    P("שניהם סופיים ושווים, אבל הערך שונה או חסר: סליקה, ואותה אפשר לתקן. נתראה ברמה הבאה.",
      do=show("s-4"), hold=0.6),
], stage='<div style="display:flex;gap:70px;direction:rtl">'
         + "".join(f'<div class="iv-col" style="width:auto"><div class="iv-big">{t}</div>'
                   f'<div class="iv-mid" style="color:var(--muted)">{n}</div></div>'
                   for t, n in (("סליקה", "שווים, $\\neq f(a)$"), ("קפיצה", "סופיים, שונים"), ("סוג שני", "$\\infty$ / לא קיים")))
         + "</div>",
   panel=st.card("s-1", "rule", "🔑 שני גבולות חד-צדדיים")
         + st.card("s-2", "plain", "אינסופי / לא קיים ← סוג שני")
         + st.card("s-3", "plain", "סופיים ושונים ← קפיצה")
         + st.card("s-4", "plain", "שווים, ערך שונה ← סליקה"))

VIDEO = Video("C03", "ana_cont", "סוגי אי-רציפות", ac.bidi([title, types, tree, ex1, ex2, exam, recap]),
              bank={"18B-A-Q4a": None})
