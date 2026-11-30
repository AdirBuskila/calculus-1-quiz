# -*- coding: utf-8 -*-
"""M09 · מבחן מסכם: הוכחות אי-שוויון מהמבחנים — boss video script (build: tools/video/vid.py M09).

Source: courses/mvt_ineq/C09.js (boss: prove inequalities from exams, choosing the method each time: Lagrange,
an auxiliary function, an extremum). Three ORIGINAL "בסגנון מבחן" parts (bank={}), one per method:
  A. Lagrange on cos over [a,b]: sin a < (cos a - cos b)/(b-a) < sin b for 0 < a < b < pi/2.
  B. Auxiliary function: sqrt(1+x) < 1 + x/2 for x > 0 (f(0) = 0, f' > 0).
  C. Extremum: x^2 e^{-x} <= 4 e^{-2} for x >= 0 (f' changes sign at 2: no monotonicity on the whole ray).
Exam anchors: none from the bank. The plan allows 21A-B-Q4a (used by nobody, since M01 dropped it) or 23A-B-Q4a
(used by M06), but 21A-B-Q4a is a C01 quiz-neighbour, and the arcsin items 22A-A-Q5a / 22B-B-Q3a are content twins
of the C09 quiz item 23B-B-Q4a, so originals were used.
Avoided on purpose: every C09 quiz item (x - ln(1+x), x - arctan x and arctan x vs x/(1+x^2), tan x > x,
a < arcsin a < a/sqrt(1-a^2)) and their shifts; sin x > x - x^3/6 and x^4-4x+3 (M06), (x+2)sqrt(4-x^2) (M06).
"""
import math
import random
import sympy as sp
from vid import P, Scene, Video, show
import stage as st
import w_investigation as w
import w_mvt_ineq as mv

x = w.X
xp = sp.Symbol("x", positive=True)
rnd = random.Random(9)

# ---------------------------------------------------------------- A: Lagrange on cos
FA = sp.cos(x)
assert sp.diff(FA, x) == -sp.sin(x)
assert sp.simplify(sp.diff(sp.sin(x), x) - sp.cos(x)) == 0           # sin' = cos > 0 on (0, pi/2): sin increases
for _ in range(400):
    a = rnd.uniform(0.001, math.pi / 2 - 0.02)
    b = rnd.uniform(a + 1e-3, math.pi / 2 - 1e-3)
    q = (math.cos(a) - math.cos(b)) / (b - a)
    assert math.sin(a) < q < math.sin(b)
a0, b0 = sp.Rational(2, 5), sp.Rational(6, 5)
q0 = float((sp.cos(a0) - sp.cos(b0)) / (b0 - a0))
c0 = math.asin(q0)                                                  # the Lagrange point of the picture
assert float(a0) < c0 < float(b0)

# ---------------------------------------------------------------- B: auxiliary function
FB = 1 + xp / 2 - sp.sqrt(1 + xp)
DB = sp.diff(FB, xp)
assert FB.subs(xp, 0) == 0
assert sp.simplify(DB - (sp.sqrt(1 + xp) - 1) / (2 * sp.sqrt(1 + xp))) == 0
assert sp.simplify(sp.diff(FB, xp, 2) - (1 / (4 * (1 + xp) ** sp.Rational(3, 2)))) == 0
for xv in (1e-6, 0.01, 0.5, 1, 3, 10, 1000):
    assert math.sqrt(1 + xv) < 1 + xv / 2
    assert float(DB.subs(xp, xv)) > 0

# ---------------------------------------------------------------- C: extremum
FC = x**2 * sp.exp(-x)
DC = sp.diff(FC, x)
assert sp.simplify(DC - x * (2 - x) * sp.exp(-x)) == 0
assert sp.solveset(DC, x, sp.Interval(0, sp.oo)) == sp.FiniteSet(0, 2)
assert DC.subs(x, 1) > 0 and DC.subs(x, 3) < 0
assert sp.simplify(FC.subs(x, 2) - 4 * sp.exp(-2)) == 0
assert sp.maximum(FC, x, sp.Interval(0, sp.oo)) == 4 * sp.exp(-2)
for xv in [rnd.uniform(0, 40) for _ in range(500)]:
    assert xv**2 * math.exp(-xv) <= 4 * math.exp(-2) + 1e-12
ymax = float(4 * sp.exp(-2))

# ---------------------------------------------------------------- figures
gA = w.Graph("gA", (-0.1, 1.75), (-0.1, 1.15), w=900, h=440, xticks=[(float(a0), "a"), (float(b0), "b")],
             yticks=[(1, "1")])
gA.fn("gA-f", FA, 0, 1.65, kind="d")
mv.secant(gA, "gA-s", FA, a0, b0, ext=0.25, kind="b")
mv.tangent(gA, "gA-t", FA, sp.Float(c0, 15), half=0.45, kind="c")
gA.dot("gA-c", c0, math.cos(c0), "c", dx=10, dy=-16, kind="ok")

gC = w.Graph("gC", (-0.4, 7), (-0.1, 0.8), w=900, h=440, xticks=[(2, "2"), (4, "4"), (6, "6")],
             yticks=[(ymax, "4e⁻²")])
gC.fn("gC-f", FC, 0, 7, kind="d")
gC.hline("gC-h", ymax, None, kind="ok")
gC.dot("gC-m", 2, ymax, "max", dx=14, dy=-16, kind="ok")

STEM_A = w.stem("בסגנון מבחן", "הוכיחו שלכל $0<a<b<\\frac{\\pi}{2}$: $\\sin a<\\dfrac{\\cos a-\\cos b}{b-a}<\\sin b$.")
STEM_B = w.stem("בסגנון מבחן", "הוכיחו ש-$\\sqrt{1+x}<1+\\frac{x}{2}$ לכל $x>0$.")
STEM_C = w.stem("בסגנון מבחן", "הוכיחו שלכל $x\\ge0$ מתקיים $x^2e^{-x}\\le4e^{-2}$.")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של הקורס. שלוש הוכחות של אי-שוויון, ובכל אחת צריך לבחור שיטה."),
    P("לפני שמתחילים, נחליט איך בוחרים. ואז נפתור שלוש שאלות בסגנון מבחן, צעד אחר צעד.", hold=0.4),
], stage='<div class="kicker">M09 · אי-שוויונות עם משפט לגרנז׳</div><h1>מבחן מסכם: הוכחות אי-שוויון</h1>'
         '<p>להוכיח אי-שוויון, ולבחור בכל פעם שיטה מתאימה.</p>', layout="title")

idea = Scene("idea", "איך בוחרים שיטה", [
    P("שאלה ראשונה: האם באמצע יש מנה של הפרש ערכים, חלקי הפרש נקודות? אז לגרנז'.", do=show("i-1")),
    P("שאלה שנייה: האם אפשר להעביר אגפים, ולהגדיר פונקציית עזר שמתאפסת בקצה? אז בודקים את סימן הנגזרת.",
      do=show("i-2")),
    P("שאלה שלישית: האם הנגזרת משנה סימן? אז אין מונוטוניות, ומחפשים קיצון.", do=show("i-3")),
    P("ובכל שיטה, כותבים את התנאים ואת הסימנים. בלי זה, ההוכחה לא שלמה.", do=show("i-t"), hold=0.3),
], stage='<div class="iv-col">'
         + st.card("i-1", "ex", "① מנה של הפרשים באמצע ⇐ לגרנז'")
         + st.card("i-2", "ex", "② אפשר $f(0)=0$ ו-$f'&gt;0$ ⇐ פונקציית עזר")
         + st.card("i-3", "ex", "③ $f'$ משנה סימן ⇐ קיצון")
         + "</div>",
   panel=st.card("i-t", "trap", "⚠️ כותבים תנאים וסימנים"))

# ---- Part A
partA = Scene("A", "חלק א׳: לגרנז'", [
    P("שאלה ראשונה. באמצע יש מנה של הפרשים: קוסינוס של אֵיי פחות קוסינוס של בִּי, חלקי בִּי פחות אֵיי.",
      say="שאלה ראשונה. באמצע יש מנה של הפרשים: קוסינוס של אֵיי פחות קוסינוס של בִּי, חלקי בִּי פחות אֵיי."),
    P("לכן ננסה לגרנז' על הקוסינוס, בקטע בין אֵיי לבִּי.", say="לכן ננסה לגרנז' על הקוסינוס, בקטע בין אֵיי לבִּי.",
      do=show("A-0", "gA-f")),
    P("הקוסינוס רציף בקטע הסגור וגזיר בקטע הפתוח. אז קיימת נקודה סִי בפנים.",
      say="הקוסינוס רציף בקטע הסגור וגזיר בקטע הפתוח. אז קיימת נקודה סִי בפנים.", do=show("A-1", "gA-s", "gA-t", "gA-c")),
    P("הנגזרת של הקוסינוס היא מינוס סינוס. לכן ההפרש חלקי הקטע שווה למינוס סינוס סִי.",
      say="הנגזרת של הקוסינוס היא מינוס סינוס. לכן ההפרש חלקי הקטע שווה למינוס סינוס סִי.", do=show("A-2")),
    P("המלכודת: בשאלה כתוב קוסינוס אֵיי פחות קוסינוס בִּי. זה ההפך, ולכן יוצא סינוס סִי, בלי מינוס.",
      say="המלכודת: בשאלה כתוב קוסינוס אֵיי פחות קוסינוס בִּי. זה ההפך, ולכן יוצא סינוס סִי, בלי מינוס.",
      do=show("A-3", "A-t")),
    P("בין אפס לפאי חלקי שתיים, הסינוס עולה ממש, כי הנגזרת שלו קוסינוס חיובית.",
      say="בין אפס לפאי חלקי שתיים, הסינוס עולה ממש, כי הנגזרת שלו קוסינוס חיובית.", do=show("A-4")),
    P("וסִי בין אֵיי לבִּי, אז סינוס אֵיי קטן מסינוס סִי, שקטן מסינוס בִּי. זה האי-שוויון.",
      say="וסִי בין אֵיי לבִּי, אז סינוס אֵיי קטן מסינוס סִי, שקטן מסינוס בִּי. זה האי-שוויון.", do=show("A-5"),
      hold=0.4),
], stage=f'<div class="iv-col">{gA.svg()}</div>',
   panel=STEM_A
         + w.eqs("A", ["$f=\\cos$ ‏על $[a,b]$", "$\\exists c\\in(a,b)$", "$\\dfrac{\\cos b-\\cos a}{b-a}=-\\sin c$",
                       "$\\dfrac{\\cos a-\\cos b}{b-a}=\\sin c$", "$\\sin'=\\cos&gt;0$ ⇐ $\\sin\\nearrow$",
                       "$\\sin a&lt;\\sin c&lt;\\sin b$"], size=30, gap=8)
         + st.card("A-t", "trap", "⚠️ הכיוון של ההפרש קובע את הסימן"))

# ---- Part B
partB = Scene("B", "חלק ב׳: פונקציית עזר", [
    P("שאלה שנייה: שורש של אחת ועוד אִקְס קטן מאחת ועוד חצי אִקְס, לכל אִקְס חיובי.",
      say="שאלה שנייה: שורש של אחת ועוד אִקְס קטן מאחת ועוד חצי אִקְס, לכל אִקְס חיובי."),
    P("אין מנה של הפרשים, אבל באפס שני האגפים שווים. לכן פונקציית עזר: האגף הגדול פחות הקטן.",
      do=show("B-0", "B-1")),
    P("באפס היא מתאפסת. הנגזרת: חצי, פחות אחד חלקי שתיים שורש של אחת ועוד אִקְס.",
      say="באפס היא מתאפסת. הנגזרת: חצי, פחות אחד חלקי שתיים שורש של אחת ועוד אִקְס.", do=show("B-2")),
    P("מכנה משותף: שורש של אחת ועוד אִקְס פחות אחת, חלקי שתיים שורש של אחת ועוד אִקְס.",
      say="מכנה משותף: שורש של אחת ועוד אִקְס פחות אחת, חלקי שתיים שורש של אחת ועוד אִקְס.", do=show("B-3")),
    P("לכל אִקְס חיובי, אחת ועוד אִקְס גדול מאחת, ולכן גם השורש גדול מאחת. הנגזרת חיובית.",
      say="לכל אִקְס חיובי, אחת ועוד אִקְס גדול מאחת, ולכן גם השורש גדול מאחת. הנגזרת חיובית.", do=show("B-4")),
    P("אז הפונקציה עולה ממש, ומתחילה באפס. לכן היא חיובית, וזה האי-שוויון.", do=show("B-5")),
    P("המלכודת: הפונקציה צריכה להיות רציפה גם באפס, כדי שהעלייה תתחיל משם. כאן זה נכון.", do=show("B-t"),
      hold=0.4),
], stage='<div class="iv-col">' + w.eqs("B", [
    "$f(x)=1+\\frac{x}{2}-\\sqrt{1+x}$", "$f(0)=0$", "$f'(x)=\\frac12-\\dfrac{1}{2\\sqrt{1+x}}$",
    "$f'(x)=\\dfrac{\\sqrt{1+x}-1}{2\\sqrt{1+x}}$", "$x&gt;0\\Rightarrow\\sqrt{1+x}&gt;1\\Rightarrow f'&gt;0$",
    "$f\\nearrow\\Rightarrow f(x)&gt;f(0)=0$"], size=38, gap=14) + "</div>",
   panel=STEM_B + st.card("B-t", "trap", "⚠️ רציפות ב-$0$, כדי שהעלייה תתחיל משם"))

# ---- Part C
partC = Scene("C", "חלק ג׳: קיצון", [
    P("שאלה שלישית: אִקְס בריבוע כפול אִי בחזקת מינוס אִקְס, לא עולה על ארבע חלקי אִי בריבוע, לכל אִקְס אי-שלילי.",
      say="שאלה שלישית: אִקְס בריבוע כפול אִי בחזקת מינוס אִקְס, לא עולה על ארבע חלקי אִי בריבוע, לכל אִקְס אי-שלילי."),
    P("הפונקציה לא עולה בכל הקרן, כי הנגזרת משנה סימן. לכן מחפשים קיצון.",
      do=show("C-0", "gC-f")),
    P("הנגזרת: אִקְס כפול שתיים פחות אִקְס, כפול אִי בחזקת מינוס אִקְס.",
      say="הנגזרת: אִקְס כפול, שתיים פחות אִקְס, כפול אִי בחזקת מינוס אִקְס.", do=show("C-1")),
    P("הגורם האקספוננציאלי חיובי תמיד. לכן הסימן נקבע לפי אִקְס ולפי שתיים פחות אִקְס.",
      say="הגורם האקספוננציאלי חיובי תמיד. לכן הסימן נקבע לפי אִקְס ולפי שתיים פחות אִקְס.", do=show("C-2")),
    P("בין אפס לשתיים הנגזרת חיובית, ואחרי שתיים היא שלילית.", do=show("C-3")),
    P("אז הפונקציה עולה עד שתיים, ויורדת אחרי שתיים. הערך בשתיים הוא המקסימום המוחלט.",
      do=show("C-4", "gC-m", "gC-h")),
    P("ערכו: ארבע חלקי אִי בריבוע. כל ערך אחר קטן או שווה לו, וזה האי-שוויון.",
      say="ערכו: ארבע חלקי אִי בריבוע. כל ערך אחר קטן או שווה לו, וזה האי-שוויון.", do=show("C-5")),
    P("המלכודת: אי אפשר לטעון שהפונקציה עולה בכל הקרן. מכסים את שני הצדדים של שתיים, כל צד בנפרד.",
      do=show("C-t"), hold=0.4),
], stage=f'<div class="iv-col">{gC.svg()}</div>',
   panel=STEM_C
         + w.eqs("C", ["$f(x)=x^2e^{-x}$", "$f'(x)=x(2-x)e^{-x}$", "$e^{-x}&gt;0$", "$f'&gt;0$ ב-$(0,2)$, ‏$f'&lt;0$ ב-$(2,\\infty)$",
                       "$f\\nearrow$ עד $2$, ‏$f\\searrow$ אחרי", "$f(x)\\le f(2)=4e^{-2}$"], size=28, gap=8)
         + st.card("C-t", "trap", "⚠️ כל צד של $2$ בנפרד"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מנה של הפרשים באמצע אי-שוויון? לגרנז', ובודקים את הכיוון של ההפרש.", do=show("r-1")),
    P("אפשר להעביר אגפים ולהתחיל מאפס? פונקציית עזר, וסימן של נגזרת.", do=show("r-2")),
    P("הנגזרת משנה סימן? קיצון. וכל הוכחה מתחילה בתנאים. הצלחה במבחן!", do=show("r-3"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">לגרנז׳</div><div class="iv-big">פונקציית עזר</div>'
         '<div class="iv-big">קיצון</div></div>',
   panel=st.card("r-1", "rule", "🔑 מנה של הפרשים ⇐ לגרנז'")
         + st.card("r-2", "rule", "🔑 $f(0)=0$ ו-$f'&gt;0$ ⇐ $f&gt;0$")
         + st.card("r-3", "trap", "⚠️ $f'$ משנה סימן ⇐ קיצון"))

VIDEO = Video("M09", "mvt_ineq", "מבחן מסכם: הוכחות אי-שוויון", [title, idea, partA, partB, partC, recap], bank={})
