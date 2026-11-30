# -*- coding: utf-8 -*-
"""M04 · שני קצוות חופשיים: a ו-b — video script (build: tools/video/vid.py M04).

Source: courses/mvt_ineq/C04.js (goal: Lagrange on a general [a,b]; decide which endpoint gives which bound).
Exam anchor: 18B-A-Q5a, 3e < (b·e^{b²} − a·e^{a²})/(b−a) < 9e⁴ for 1<a<b<2 (f = x·e^{x²}), an open question (bank key
None) that no guided quiz uses and that has no content twin in the C01–C09 questions.
Worked examples: e^t on [a,b] (f' increasing: e^a(b−a) < e^b−e^a < e^b(b−a)) and sin t on [a,b] ⊂ [0,π/2]
(f' decreasing: (b−a)cos b < sin b − sin a < (b−a)cos a).
Avoided on purpose: every C04 quiz item (ln t on [a,b] and its product form, arcsin' on (a,b), ln(3/2), the arcsin
difference, √b−√a) — including the plan's √b−√a example, which IS the C04-Q6 answer.
"""
import math
import random
import sympy as sp
from vid import P, Scene, Video, show, BANK
import stage as st
import w_investigation as w

x = w.X
t = sp.Symbol("t", positive=True)

# ---------------------------------------------------------------- ex1 / ex2: numeric spot checks of both chains
rnd = random.Random(4)
for _ in range(200):
    a, b = sorted(rnd.uniform(-3, 3) for _ in range(2))
    if b - a > 1e-3:
        assert math.exp(a) * (b - a) < math.exp(b) - math.exp(a) < math.exp(b) * (b - a)
    a, b = sorted(rnd.uniform(0, math.pi / 2) for _ in range(2))
    if b - a > 1e-3:
        assert (b - a) * math.cos(b) < math.sin(b) - math.sin(a) < (b - a) * math.cos(a)
assert sp.diff(sp.cos(t), t) == -sp.sin(t)                     # < 0 on (0, pi/2): cos decreasing there

# ---------------------------------------------------------------- exam 18B-A-Q5a
Q = BANK["18B-A-Q5a"]
assert Q.get("correctId") is None and "9e^4" in Q["question"]
F = x * sp.exp(x**2)
D = sp.diff(F, x)
assert sp.simplify(D - sp.exp(x**2) * (1 + 2 * x**2)) == 0
D2 = sp.diff(D, x)
assert sp.simplify(D2 - sp.exp(x**2) * (6 * x + 4 * x**3)) == 0    # > 0 for x > 0: f' increasing
assert D.subs(x, 1) == 3 * sp.E and sp.simplify(D.subs(x, 2) - 9 * sp.exp(4)) == 0
for _ in range(200):
    a, b = sorted(rnd.uniform(1, 2) for _ in range(2))
    if b - a > 1e-3:
        v = (b * math.exp(b * b) - a * math.exp(a * a)) / (b - a)
        assert 3 * math.e < v < 9 * math.exp(4)

# ---------------------------------------------------------------- figure: y = e^{t^2}(1+2t^2) on [1,2]
g = w.Graph("g", (0, 2.3), (0, 560), w=900, h=480, xticks=[(1, "1"), (1.3, "a"), (1.75, "b"), (2, "2")],
            yticks=[(3 * math.e, "3e"), (9 * math.exp(4), "9e⁴")])
g.fn("g-f", D, 0, 2.15, kind="d", hidden=False)
g.band("g-band", 1.3, 1.75)
g.band("g-band2", 1, 2)
g.hline("g-h1", 3 * math.e, None, kind="ok")
g.hline("g-h2", 9 * math.exp(4), None, kind="ok")
g.label("g-lb", 0.25, 300, "y = f′(t)", kind="d")

STEM = w.stem(Q["id"], "הוכיחו את אי-השוויון $3e&lt;\\dfrac{be^{b^2}-ae^{a^2}}{b-a}&lt;9e^4$ כאשר $1&lt;a&lt;b&lt;2$.")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו אחד הקצוות היה מספר קבוע, כמו אפס או אחת."),
    P("בסרטון הזה שני הקצוות חופשיים, אֵיי ובִּי, ונלמד להחליט איזה קצה נותן איזה חסם."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M04 · אי-שוויונות עם משפט לגרנז׳</div><h1>שני קצוות חופשיים: a ו-b</h1>'
         '<p>להפעיל לגרנז\' בקטע [a,b] כללי, ולהחליט איזה קצה נותן את החסם התחתון ואיזה את העליון.</p>',
   layout="title")

idea = Scene("idea", "איזה קצה?", [
    P("הדרך לא משתנה: לגרנז' בקטע מאֵיי עד בִּי נותן $c$ בתוך הקטע.",
      say="הדרך לא משתנה: לגרנז' בקטע מאֵיי עד בִּי נותן סִי בתוך הקטע.", do=show("i-0")),
    P("השאלה היחידה היא הסדר. אם $f'$ עולה, החסם התחתון הוא $f'(a)$ והעליון $f'(b)$.",
      say="השאלה היחידה היא הסדר. אם אֶף תָּג עולה, החסם התחתון הוא אֶף תָּג של אֵיי, והעליון אֶף תָּג של בִּי.",
      do=show("i-1")),
    P("ואם $f'$ יורדת, הפוך: התחתון $f'(b)$ והעליון $f'(a)$.",
      say="ואם אֶף תָּג יורדת, הפוך: התחתון הוא אֶף תָּג של בִּי, והעליון אֶף תָּג של אֵיי.", do=show("i-2")),
    P("ובסוף מכפילים ב-$b-a$, שהוא חיובי, ומקבלים חסמים על ההפרש $f(b)-f(a)$.",
      say="ובסוף מכפילים בבִּי פחות אֵיי, שהוא חיובי, ומקבלים חסמים על ההפרש אֶף של בִּי פחות אֶף של אֵיי.",
      do=show("i-3")),
    P("כשמציבים מספרים אחר כך, מציבים בכל חסם את הקצה הנכון. החלפה של הקצוות הופכת את האי-שוויון לשגוי.",
      do=show("i-t"), hold=0.3),
], stage='<div class="iv-col">'
         + w.eqs("i", ["$\\dfrac{f(b)-f(a)}{b-a}=f'(c),\\ \\ a&lt;c&lt;b$",
                       "$f'\\nearrow:\\ \\ f'(a)&lt;f'(c)&lt;f'(b)$", "$f'\\searrow:\\ \\ f'(b)&lt;f'(c)&lt;f'(a)$",
                       "$\\times(b-a)&gt;0$"], size=44, gap=26)
         + "</div>",
   panel=st.card("i-t", "trap", "⚠️ בכל חסם, הקצה הנכון"))

ex1 = Scene("ex1", "דוגמה: נגזרת עולה", [
    P("דוגמה: $f(t)=e^t$ בקטע מאֵיי עד בִּי, לכל $a<b$.",
      say="דוגמה: אֶף של טִי שווה אִי בחזקת טִי, בקטע מאֵיי עד בִּי, לכל אֵיי קטן מבִּי.", do=show("a-0")),
    P("היא רציפה וגזירה בכל הישר. לפי לגרנז', המנה שווה ל-$e^c$ עם $c$ בין $a$ ל-$b$.",
      say="היא רציפה וגזירה בכל הישר. לפי לגרנז', המנה שווה לאִי בחזקת סִי, עם סִי בין אֵיי לבִּי.", do=show("a-1")),
    P("הנגזרת, $e^t$, עולה. לכן התחתון מאֵיי והעליון מבִּי.",
      say="הנגזרת, אִי בחזקת טִי, עולה. לכן החסם התחתון מאֵיי, והעליון מבִּי.", do=show("a-2")),
    P("מכפילים ב-$b-a$: ההפרש נמצא בין $e^a$ כפול האורך, לבין $e^b$ כפול האורך.",
      say="מכפילים בבִּי פחות אֵיי: ההפרש נמצא בין אִי בחזקת אֵיי כפול האורך, לבין אִי בחזקת בִּי כפול האורך.",
      do=show("a-3"), hold=0.3),
], stage='<div class="iv-col">'
         + w.eqs("a", ["$f(t)=e^t,\\ \\ [a,b]$", "$\\dfrac{e^b-e^a}{b-a}=e^c,\\ \\ a&lt;c&lt;b$",
                       "$e^a&lt;e^c&lt;e^b$", "$e^a(b-a)&lt;e^b-e^a&lt;e^b(b-a)$"], size=44, gap=26)
         + "</div>",
   panel=st.card("a-r", "rule", "🔑 עולה: $a$ לתחתון, $b$ לעליון"))
ex1.phrases[2].do += show("a-r")

ex2 = Scene("ex2", "דוגמה: נגזרת יורדת", [
    P("ועכשיו $f(t)=\\sin t$, כשאֵיי ובִּי בין אפס לפאי חלקי שתיים.",
      say="ועכשיו אֶף של טִי שווה סינוס טִי, כשאֵיי ובִּי בין אפס לפאי חלקי שתיים.", do=show("b-0")),
    P("רציפה וגזירה, ולכן יש $c$ בין $a$ ל-$b$ שבה המנה שווה ל-$\\cos c$.",
      say="רציפה וגזירה, ולכן יש סִי בין אֵיי לבִּי, שבה המנה שווה לקוסינוס סִי.", do=show("b-1")),
    P("אבל קוסינוס **יורד** בקטע הזה: הנגזרת שלו, מינוס סינוס, שלילית שם.", do=show("b-2")),
    P("לכן הסדר מתהפך: החסם התחתון הוא קוסינוס בִּי, והעליון קוסינוס אֵיי.", do=show("b-3", "b-r")),
    P("מכפילים ב-$b-a$, ומקבלים חסמים על $\\sin b-\\sin a$.",
      say="מכפילים בבִּי פחות אֵיי, ומקבלים חסמים על סינוס בִּי פחות סינוס אֵיי.", do=show("b-4")),
    P("מי שהיה מציב כאן את אֵיי בחסם התחתון, כמו בדוגמה הקודמת, היה מקבל אי-שוויון הפוך ושגוי.", hold=0.3),
], stage='<div class="iv-col">'
         + w.eqs("b", ["$f(t)=\\sin t,\\ \\ 0\\le a&lt;b\\le\\frac{\\pi}{2}$", "$\\dfrac{\\sin b-\\sin a}{b-a}=\\cos c$",
                       "$(\\cos t)'=-\\sin t&lt;0$", "$\\cos b&lt;\\cos c&lt;\\cos a$",
                       "$(b-a)\\cos b&lt;\\sin b-\\sin a&lt;(b-a)\\cos a$"], size=42, gap=24)
         + "</div>",
   panel=st.card("b-r", "rule", "🔑 יורדת: $b$ לתחתון, $a$ לעליון"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: צריך להוכיח שהמנה הזו בין שלוש אִי לבין תשע אִי בחזקת ארבע, כשאֵיי ובִּי בין אחת לשתיים."),
    P("המונה הוא הפרש של $te^{t^2}$ בשני הקצוות. אז $f(t)=te^{t^2}$ בקטע מאֵיי עד בִּי.",
      say="המונה הוא הפרש של טִי כפול אִי בחזקת טִי בריבוע, בשני הקצוות. אז זו הפונקציה, בקטע מאֵיי עד בִּי.",
      do=show("e-0")),
    P("היא מכפלה והרכבה של פונקציות גזירות, ולכן רציפה וגזירה בכל מקום. התנאים מתקיימים.", do=show("e-1")),
    P("הנגזרת לפי כלל המכפלה: $e^{t^2}(1+2t^2)$.",
      say="הנגזרת לפי כלל המכפלה: אִי בחזקת טִי בריבוע, כפול אחת ועוד שתיים טִי בריבוע, בסוגריים.", do=show("e-2")),
    P("לפי לגרנז' המנה שווה לנגזרת בנקודה $c$, בין $a$ ל-$b$.",
      say="לפי לגרנז' המנה שווה לנגזרת בנקודה סִי, בין אֵיי לבִּי.", do=show("e-3", "g-band")),
    P("הנגזרת עולה כש-$t$ חיובי: זו מכפלה של שתי פונקציות חיוביות ועולות.",
      say="הנגזרת עולה כשטִי חיובי: זו מכפלה של שתי פונקציות חיוביות ועולות.", do=show("e-4")),
    P("עכשיו החלק החשוב: החסמים בשאלה הם לא באֵיי ובבִּי, אלא באחת ובשתיים."),
    P("ו-$c$ גם בין אחת לשתיים, כי $1<a<c<b<2$. לכן הנגזרת ב-$c$ גדולה מהנגזרת באחת,",
      say="וסִי גם בין אחת לשתיים, כי אחת קטן מאֵיי, אֵיי קטן מסִי, סִי קטן מבִּי, ובִּי קטן משתיים. לכן הנגזרת בסִי גדולה מהנגזרת באחת,",
      do=show("g-band2", "g-h1")),
    P("שהיא שלוש אִי, וקטנה מהנגזרת בשתיים, שהיא תשע אִי בחזקת ארבע.", do=show("g-h2", "e-5")),
    P("המלכודת: להציב את אֵיי ובִּי ולהיתקע. מרחיבים את השרשרת עד למספרים שבשאלה.", do=show("e-t"), hold=0.4),
], stage=f'<div class="iv-col">{g.svg()}</div>',
   panel=STEM
         + w.eqs("e", ["$f(t)=te^{t^2},\\ \\ [a,b]$", "רציפה וגזירה ✓",
                       "$f'(t)=e^{t^2}(1+2t^2)$", "$=f'(c),\\ \\ a&lt;c&lt;b$", "$f'\\nearrow$ עבור $t&gt;0$",
                       "$3e=f'(1)&lt;f'(c)&lt;f'(2)=9e^4$"], size=32, gap=8)
         + st.card("e-t", "trap", "⚠️ $1&lt;a&lt;c&lt;b&lt;2$: חוסמים ב-$1$ וב-$2$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בקטע כללי מאֵיי עד בִּי, הסדר תלוי רק בשאלה אם הנגזרת עולה או יורדת.", do=show("r-1")),
    P("עולה: אֵיי נותן את החסם התחתון. יורדת: בִּי נותן אותו.", do=show("r-2")),
    P("וכשהשאלה נותנת מספרים מחוץ לאֵיי ובִּי, מרחיבים את השרשרת עד אליהם. נתראה ברמה הבאה.", do=show("r-3"),
      hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$f\'\\nearrow:\\ f\'(a)&lt;f\'(c)&lt;f\'(b)$</div>'
         '<div class="iv-big">$f\'\\searrow:\\ f\'(b)&lt;f\'(c)&lt;f\'(a)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 עולה או יורדת? זה כל ההבדל")
         + st.card("r-2", "rule", "🔑 עולה: $a$ תחתון. יורדת: $b$ תחתון")
         + st.card("r-3", "rule", "🔑 מרחיבים את השרשרת עד המספרים שבשאלה"))

VIDEO = Video("M04", "mvt_ineq", "שני קצוות חופשיים: a ו-b", [title, idea, ex1, ex2, exam, recap],
              bank={"18B-A-Q5a": None})
