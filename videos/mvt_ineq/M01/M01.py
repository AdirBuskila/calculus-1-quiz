# -*- coding: utf-8 -*-
"""M01 · משפט לגרנז' ותנאיו — video script (build: tools/video/vid.py M01).

Source: courses/mvt_ineq/C01.js (goal: state Lagrange and Rolle, check when they apply, find c in simple cases).
Exam scene: an ORIGINAL "בסגנון מבחן" question (bank={}): for f(x)=1/x on [a,b], 0<a<b, the Lagrange point is
c=√(ab). The plan's anchor 21A-B-Q4a (for a quadratic, c is the midpoint) was dropped on purpose: the midpoint
formula answers the C01-Q4 quiz item (x²-4x+3 on [1,3], c=2) by plug-in. Worked examples: e^x on [0,1]
(c=ln(e-1)), Rolle for sin on [0,π] (c=π/2), ∛x on [-1,1] (a failed condition: no promise, though points exist).
Avoided: every C01 quiz function (1/(x-2), |x-1|, √x, ln x on [0,4]; x³ on [0,2]; ln x on [1,e]; x²-4x+3; |x|),
the lesson's x² on [1,3] and x³ on [-1,1]. The illustration x³-3x on [-2,2.5] shows two c's (numbers not discussed).
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_mvt_ineq as mv

x = w.X

# ---------------------------------------------------------------- illustration: x^3-3x on [-2, 2.5]
F0 = x**3 - 3 * x
A0, B0 = -2, sp.Rational(5, 2)
m0 = mv.slope(F0, A0, B0)
assert m0 == sp.Rational(9, 4)
C0 = sorted(sp.solve(sp.Eq(sp.diff(F0, x), m0), x), key=float)
assert len(C0) == 2 and all(A0 < c < B0 for c in C0)          # two points: "at least one", not "exactly one"

# ---------------------------------------------------------------- ex1: e^x on [0,1]
F1 = sp.exp(x)
m1 = mv.slope(F1, 0, 1)
assert sp.simplify(m1 - (sp.E - 1)) == 0
C1 = sp.log(sp.E - 1)
assert sp.simplify(sp.exp(C1) - m1) == 0
assert 1 < sp.E - 1 < sp.E and 0 < C1 < 1                    # e^0 < e-1 < e^1, so 0 < c < 1
assert abs(float(C1) - 0.5413) < 1e-4

# ---------------------------------------------------------------- Rolle: sin on [0, pi]
assert sp.sin(0) == 0 and sp.sin(sp.pi) == 0
assert sp.solveset(sp.cos(x), x, sp.Interval.open(0, sp.pi)) == sp.FiniteSet(sp.pi / 2)

# ---------------------------------------------------------------- ex2: cube root on [-1,1]
h = sp.Symbol("h", positive=True)
assert sp.limit(sp.cbrt(h) / h, h, 0, "+") == sp.oo           # the difference quotient at 0 blows up: no f'(0)
D2 = 1 / (3 * sp.cbrt(h)**2)                                    # f'(t) = 1/(3 t^(2/3)) for t != 0 (even in t)
assert sp.simplify(sp.diff(sp.cbrt(h), h) - D2) == 0
m2 = sp.Rational(1 - (-1), 2)
assert m2 == 1
c2 = sp.solve(sp.Eq(D2, 1), h)
assert c2 == [sp.sqrt(3) / 9] and 0 < c2[0] < 1                 # c = ±1/(3√3) ≈ ±0.19, both inside (-1,1)


def cbrt_num(t):
    return math.copysign(abs(t) ** (1 / 3), t)


# ---------------------------------------------------------------- exam (original): 1/x on [a,b]
a, b, c = sp.symbols("a b c", positive=True)
q = sp.simplify((1 / b - 1 / a) / (b - a))
assert sp.simplify(q + 1 / (a * b)) == 0
assert sp.solve(sp.Eq(-1 / c**2, q), c) == [sp.sqrt(a * b)]     # c>0; the root -√(ab) is not in [a,b]
for A, B in ((1, 4), (2, 3), (sp.Rational(1, 2), 8)):           # a < √(ab) < b  (a² < ab < b²)
    assert A < sp.sqrt(A * B) < B
F3 = 1 / x
assert mv.slope(F3, 1, 4) == -sp.Rational(1, 4) and sp.diff(F3, x).subs(x, 2) == -sp.Rational(1, 4)

# ---------------------------------------------------------------- figures
g0 = w.Graph("g0", (-2.6, 3), (-3, 9), w=900, h=560, xticks=[(-2, "a"), (2.5, "b")], yticks=[])
g0.fn("g0-f", F0, -2.6, 3, kind="a", hidden=False)
g0.dot("g0-a", -2, float(F0.subs(x, -2)), "", hidden=False, kind="ink")
g0.dot("g0-b", 2.5, float(F0.subs(x, 2.5)), "", hidden=False, kind="ink")
mv.secant(g0, "g0-s", F0, A0, B0, ext=0.3)
mv.tangent(g0, "g0-t1", F0, C0[1], half=1.0)
mv.tangent(g0, "g0-t2", F0, C0[0], half=1.0)
g0.dot("g0-c1", float(C0[1]), float(F0.subs(x, C0[1])), "c₁", dx=14, dy=30, kind="c")
g0.dot("g0-c2", float(C0[0]), float(F0.subs(x, C0[0])), "c₂", dx=-14, dy=-18, anchor="end", kind="c")

g1 = w.Graph("g1", (-0.4, 1.4), (-0.2, 3.2), w=900, h=560, xticks=[(1, "1"), (float(C1), "c")],
             yticks=[(1, "1"), (math.e, "e")])
g1.fn("g1-f", F1, -0.4, 1.3, kind="a", hidden=False)
g1.dot("g1-a", 0, 1, "(0, 1)", dx=-14, dy=-18, anchor="end", kind="ink")
g1.dot("g1-b", 1, math.e, "(1, e)", dx=14, dy=-12, kind="ink")
mv.secant(g1, "g1-s", F1, 0, 1, ext=0.25)
mv.tangent(g1, "g1-t", F1, C1, half=0.45)
g1.dot("g1-c", float(C1), float(m1), "", kind="c")

g2 = w.Graph("g2", (-1.4, 1.4), (-1.4, 1.4), w=760, h=560, xticks=[(-1, "-1"), (1, "1")], yticks=[(-1, "-1"), (1, "1")])
g2.fn("g2-f", cbrt_num, -1.35, 1.35, n=1200, kind="a", hidden=False)
g2.vline("g2-v", 0.0, None, kind="bad")
mv.secant(g2, "g2-s", x, -1, 1, ext=0.15)   # the chord from (-1,-1) to (1,1) is y = x
g2.dot("g2-c1", float(c2[0]), cbrt_num(float(c2[0])), "", kind="c")
g2.dot("g2-c2", -float(c2[0]), cbrt_num(-float(c2[0])), "", kind="c")

g3 = w.Graph("g3", (0, 5), (0, 2.4), w=900, h=480, xticks=[(1, "a"), (2, "c"), (4, "b")], yticks=[(1, "1")])
g3.fn("g3-f", F3, 0.42, 5, kind="a", hidden=False)
mv.secant(g3, "g3-s", F3, 1, 4, ext=0.4)
mv.tangent(g3, "g3-t", F3, 2, half=1.3)
g3.dot("g3-c", 2, 0.5, "", kind="c")

STEM = w.stem("בסגנון מבחן", 'תהי $f(x)=\\dfrac1x$ ויהיו $0&lt;a&lt;b$. הוכיחו שהנקודה $c$ שמבטיח משפט לגרנז\' '
                            'בקטע $[a,b]$ היא $c=\\sqrt{ab}$.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את הכלי שמאחורי כמעט כל אי-שוויון במבחן: משפט לגרנז'."),
    P("נלמד מה הוא אומר, מתי מותר להשתמש בו, ואיך מוצאים את הנקודה $c$."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">M01 · אי-שוויונות עם משפט לגרנז׳</div><h1>משפט לגרנז\' ותנאיו</h1>'
         '<p>לנסח את משפט לגרנז\' ורול, לבדוק מתי הם חלים, ולמצוא את הנקודה c במקרים פשוטים.</p>',
   layout="title")

idea = Scene("idea", "המשפט", [
    P("ניקח גרף חלק ושתי נקודות עליו, בקצוות של קטע מאֵיי עד בִּי."),
    P("נמתח ביניהן קו ישר. הקו הזה נקרא מיתר, והשיפוע שלו הוא השינוי הממוצע של הפונקציה.", do=show("g0-s", "d-0")),
    P("משפט לגרנז' אומר: יש בתוך הקטע נקודה $c$ שבה המשיק מקביל למיתר.", do=show("g0-t1", "g0-c1")),
    P("כלומר, הנגזרת בנקודה $c$ שווה בדיוק לשיפוע המיתר.",
      do=show("d-1")),
    P("ושימו לב: המשפט מבטיח **לפחות** נקודה אחת. כאן, למשל, יש שתיים.", do=show("g0-t2", "g0-c2")),
    P("אבל המשפט לא נותן נוסחה למיקום של $c$. הוא רק מבטיח שהיא קיימת.", do=show("d-r"), hold=0.3),
], stage=f'<div class="iv-col">{g0.svg()}</div>',
   panel=w.eqs("d", ["$\\dfrac{f(b)-f(a)}{b-a}$", "$=f'(c)$"], size=46, gap=18)
         + st.card("d-r", "rule", "🔑 קיימת <b>לפחות</b> נקודה אחת $c$, ו-$a&lt;c&lt;b$"))

cond = Scene("cond", "התנאים, ורול", [
    P("אבל המשפט חל רק כשמתקיימים שני תנאים. את שניהם בודקים בכל פעם.", do=show("k-0")),
    P("ראשון: הפונקציה רציפה בקטע **הסגור**, כולל שני הקצוות.", do=show("k-1")),
    P("שני: הפונקציה גזירה בקטע **הפתוח**. בקצוות עצמם לא צריך גזירות.", do=show("k-2")),
    P("והמסקנה: קיימת $c$ בתוך הקטע הפתוח, כלומר $a<c<b$ באי-שוויונות חזקים.",
      say="והמסקנה: קיימת סִי בתוך הקטע הפתוח, כלומר אֵיי קטן מסִי, וסִי קטן מבִּי, באי-שוויונות חזקים.", do=show("k-3")),
    P("משפט רול הוא המקרה הפרטי שבו ערכי הקצוות שווים. אז השיפוע אפס, ויש $c$ שבה הנגזרת מתאפסת.",
      say="משפט רול הוא המקרה הפרטי שבו ערכי הקצוות שווים. אז השיפוע אפס, ויש סִי שבה הנגזרת מתאפסת.",
      do=show("k-4")),
    P("למשל סינוס בקטע מאפס עד פאי: הוא רציף וגזיר בכל מקום, ובשני הקצוות ערכו אפס.", do=show("k-5")),
    P("לכן לפי רול יש $c$ עם $\\cos c=0$, והיא $c=\\frac{\\pi}{2}$, באמצע הקטע.",
      say="לכן לפי רול יש סִי שבה קוסינוס סִי שווה אפס, והיא סִי שווה פאי חלקי שתיים, באמצע הקטע.",
      do=show("k-6"), hold=0.3),
], stage='<div class="iv-col">'
         + st.card("k-1", "ex", "① $f$ רציפה ב-$[a,b]$ (הקטע הסגור)")
         + st.card("k-2", "ex", "② $f$ גזירה ב-$(a,b)$ (הקטע הפתוח)")
         + st.card("k-3", "rule", "⇐ קיימת $c\\in(a,b)$ עם $f'(c)=\\dfrac{f(b)-f(a)}{b-a}$")
         + st.card("k-4", "plain", "<b>רול:</b> אם $f(a)=f(b)$, קיימת $c\\in(a,b)$ עם $f'(c)=0$")
         + "</div>",
   panel=st.card("k-0", "trap", "⚠️ קודם תנאים, אחר כך המשפט")
         + st.card("k-5", "ex", "$\\sin 0=\\sin\\pi=0$")
         + st.card("k-6", "ex", "$\\cos c=0$, ‏$c=\\frac{\\pi}{2}\\in(0,\\pi)$ ✓"))

ex1 = Scene("ex1", "דוגמה: למצוא את c", [
    P("דוגמה: $f(x)=e^x$ בקטע מאפס עד אחת. נמצא את הנקודה $c$.",
      say="דוגמה: אֶף של אִקְס שווה אִי בחזקת אִקְס, בקטע מאפס עד אחת. נמצא את הנקודה סִי.", do=show("a-0")),
    P("קודם התנאים: אִי בחזקת אִקְס רציפה וגזירה בכל הישר, ולכן גם בקטע הזה.", do=show("a-1")),
    P("שיפוע המיתר: $\\frac{e^1-e^0}{1-0}=e-1$.",
      say="שיפוע המיתר: אִי בחזקת אחת פחות אִי בחזקת אפס, חלקי אחת פחות אפס. כלומר אִי פחות אחת.",
      do=show("a-2", "g1-a", "g1-b", "g1-s")),
    P("הנגזרת היא שוב $e^x$, ולכן צריך לפתור $e^c=e-1$.",
      say="הנגזרת היא שוב אִי בחזקת אִקְס, ולכן צריך לפתור: אִי בחזקת סִי שווה אִי פחות אחת.", do=show("a-3")),
    P("מוציאים לָן משני האגפים: $c=\\ln(e-1)$, בערך $0.54$.",
      say="מוציאים לָן משני האגפים: סִי שווה לָן של אִי פחות אחת, בערך אפס נקודה חמש ארבע.",
      do=show("a-4", "g1-t", "g1-c")),
    P("ובודקים שהיא בתוך הקטע: $e-1$ בין אחת לבין $e$, ולכן הלָן שלו בין אפס לאחת.",
      say="ובודקים שהיא בתוך הקטע: אִי פחות אחת נמצא בין אחת לבין אִי, ולכן הלָן שלו בין אפס לאחת.", do=show("a-5")),
    P("בגרף רואים את זה: בנקודה הזו המשיק מקביל למיתר.", hold=0.3),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$f(x)=e^x,\\ \\ [0,1]$", "$f'(x)=e^x$",
                     "$\\dfrac{e-1}{1-0}=e-1$", "$e^c=e-1$", "$c=\\ln(e-1)\\approx0.54$",
                     "$1&lt;e-1&lt;e\\ \\Rightarrow\\ 0&lt;c&lt;1$"], size=38, gap=16))

ex2 = Scene("ex2", "כשתנאי נכשל", [
    P("ומה קורה כשתנאי נכשל? ניקח שורש שלישי של $x$, בקטע ממינוס אחת עד אחת.",
      say="ומה קורה כשתנאי נכשל? ניקח שורש שלישי של אִקְס, בקטע ממינוס אחת עד אחת.", do=show("b-0")),
    P("הפונקציה רציפה בכל הקטע. אבל באפס המשיק אנכי: מנת ההפרשים שואפת לאינסוף.",
      do=show("g2-v", "b-1")),
    P("ואפס נמצא בתוך הקטע הפתוח. לכן תנאי הגזירות נכשל, והמשפט **לא** חל.", do=show("b-2")),
    P("זה לא אומר שאין נקודה כזו. זה רק אומר שהמשפט לא מבטיח אותה.", do=show("b-t")),
    P("וכאן, דווקא, יש: שיפוע המיתר הוא אחת, ויש שתי נקודות שבהן הנגזרת שווה אחת.",
      do=show("g2-s", "g2-c1", "g2-c2", "b-3")),
    P("בפונקציות אחרות אין אף נקודה כזו. ולכן במבחן תמיד מראים שהתנאים מתקיימים, לפני שמשתמשים במשפט.",
      hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=w.eqs("b", ["$f(x)=\\sqrt[3]{x},\\ \\ [-1,1]$"], size=40)
         + st.card("b-1", "plain", "רציפה ב-$[-1,1]$ ✓")
         + st.card("b-2", "plain", "לא גזירה ב-$0\\in(-1,1)$ ✗")
         + st.card("b-t", "trap", "⚠️ תנאי נכשל ⇐ אין <b>הבטחה</b>, לא «אין נקודה»")
         + st.card("b-3", "ex", "$f'(c)=1$ ב-$c=\\pm\\frac{1}{3\\sqrt3}$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: תהי $f(x)=\\frac1x$ בקטע מאֵיי עד בִּי, ששניהם חיוביים.",
      say="ועכשיו שאלה בסגנון מבחן: תהי אֶף של אִקְס שווה אחת חלקי אִקְס, בקטע מאֵיי עד בִּי, ששניהם חיוביים."),
    P("צריך להוכיח שהנקודה של לגרנז' היא שורש של $ab$.", say="צריך להוכיח שהנקודה של לגרנז' היא השורש של אֵיי כפול בִּי."),
    P("קודם התנאים: אחת חלקי אִקְס לא מוגדרת רק באפס, ואפס **לא** בקטע, כי $a>0$.",
      say="קודם התנאים: אחת חלקי אִקְס לא מוגדרת רק באפס, ואפס לא בקטע, כי אֵיי חיובי.", do=show("e-1")),
    P("לכן היא רציפה בקטע הסגור וגזירה בפתוח, והנגזרת היא $-\\frac{1}{x^2}$.",
      say="לכן היא רציפה בקטע הסגור וגזירה בפתוח, והנגזרת היא מינוס אחת חלקי אִקְס בריבוע.", do=show("ee-0")),
    P("שיפוע המיתר: מחסרים את השברים ומקבלים $\\frac{a-b}{ab}$, ומחלקים ב-$b-a$.",
      say="שיפוע המיתר: מחסרים את השברים ומקבלים אֵיי פחות בִּי חלקי אֵיי בִּי, ומחלקים בבִּי פחות אֵיי.",
      do=show("ee-1", "g3-s")),
    P("המונה הוא מינוס המכנה, ולכן השיפוע הוא $-\\frac{1}{ab}$.",
      say="המונה הוא מינוס המכנה, ולכן השיפוע הוא מינוס אחת חלקי אֵיי בִּי.", do=show("ee-2")),
    P("משווים לנגזרת ב-$c$: $c^2=ab$.", say="משווים לנגזרת בסִי, ומקבלים: סִי בריבוע שווה אֵיי בִּי.",
      do=show("ee-3")),
    P("יש שני פתרונות, אבל $c$ בקטע, ולכן חיובית. נשאר $c=\\sqrt{ab}$.",
      say="יש שני פתרונות, אבל סִי בקטע, ולכן חיובית. נשאר: סִי שווה שורש של אֵיי בִּי.",
      do=show("ee-4", "g3-t", "g3-c")),
    P("ועוד בדיקה אחת: האם היא באמת בתוך הקטע? כן, כי $a^2<ab<b^2$.",
      say="ועוד בדיקה אחת: האם היא באמת בתוך הקטע? כן, כי אֵיי בריבוע קטן מאֵיי בִּי, שקטן מבִּי בריבוע.",
      do=show("ee-5")),
    P("למשל באחת וארבע: הנקודה היא שתיים, ושם השיפוע של המשיק הוא מינוס רבע, בדיוק כמו המיתר.",
      say="למשל, בקטע מאחת עד ארבע: הנקודה היא שתיים, ושם השיפוע של המשיק הוא מינוס רבע, בדיוק כמו המיתר.",
      hold=0.3),
    P("המלכודת: לשכוח לבדוק שהקטע לא כולל את אפס, ושה-$c$ שמצאנו באמת בתוכו.",
      say="המלכודת: לשכוח לבדוק שהקטע לא כולל את אפס, ושהסִי שמצאנו באמת בתוכו.", do=show("e-t"), hold=0.4),
], stage=f'<div class="iv-col">{g3.svg()}</div>',
   panel=STEM + '<div style="display:flex;flex-direction:column;gap:6px;font-size:28px">'
         + st.card("e-1", "plain", "$0\\notin[a,b]$, ולכן התנאים מתקיימים")
         + w.eqs("ee", ["$f'(x)=-\\frac{1}{x^2}$", "$\\frac{\\frac1b-\\frac1a}{b-a}=\\frac{a-b}{ab(b-a)}$",
                       "$=-\\frac{1}{ab}$", "$c^2=ab$", "$c=\\sqrt{ab}$", "$a^2&lt;ab&lt;b^2\\Rightarrow a&lt;c&lt;b$"],
                 size=28, gap=4)
         + st.card("e-t", "trap", "⚠️ בודקים: $0\\notin[a,b]$, ו-$c$ בתוך הקטע") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: משפט לגרנז' אומר שבתוך הקטע יש נקודה שבה הנגזרת שווה לשיפוע המיתר.", do=show("r-1")),
    P("הוא חל רק כשהפונקציה רציפה בקטע הסגור וגזירה בקטע הפתוח.", do=show("r-2")),
    P("רול הוא המקרה שבו ערכי הקצוות שווים, ואז הנגזרת מתאפסת.", do=show("r-3")),
    P("וכשמחפשים את $c$: פותרים את המשוואה, ובודקים שהפתרון בתוך הקטע. נתראה ברמה הבאה.",
      say="וכשמחפשים את סִי: פותרים את המשוואה, ובודקים שהפתרון בתוך הקטע. נתראה ברמה הבאה.",
      do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$\\dfrac{f(b)-f(a)}{b-a}=f\'(c)$</div>'
         '<div class="iv-mid" style="color:var(--muted)">$a&lt;c&lt;b$</div></div>',
   panel=st.card("r-1", "rule", "🔑 משיק מקביל למיתר, <b>לפחות</b> פעם אחת")
         + st.card("r-2", "rule", "🔑 רציפה ב-$[a,b]$, גזירה ב-$(a,b)$")
         + st.card("r-3", "rule", "🔑 רול: $f(a)=f(b)\\Rightarrow f'(c)=0$")
         + st.card("r-4", "trap", "⚠️ פתרון מחוץ לקטע נזרק"))

VIDEO = Video("M01", "mvt_ineq", "משפט לגרנז' ותנאיו", [title, idea, cond, ex1, ex2, exam, recap], bank={})
