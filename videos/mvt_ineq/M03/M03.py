# -*- coding: utf-8 -*-
"""M03 · בחירת הפונקציה והקטע — video script (build: tools/video/vid.py M03).

Source: courses/mvt_ineq/C03.js (goal: choose f and [a,b] so the Lagrange quotient is the middle expression, and the
conditions hold). Exam anchor: 19A-A-Q2b, 1 ≤ (b ln b − a ln a)/(b−a) ≤ 2 for 1 ≤ a < b ≤ e (f = x ln x), an open
question (bank key None) that no guided quiz uses and that has no content twin in the C01–C09 questions.
Worked examples: (e^{x²}−1)/x² → e^t on [0, x²] (the denominator is the interval length), and (eˣ−e)/(x−1) →
e^t on [1, x] (the subtracted value names the endpoint), shown as a choice between candidate f/intervals.
Avoided on purpose: every C03 quiz choice (ln(1+t) on [0,x], arcsin on [0,a], tan on [0,x], ln on [1,x],
e^{sin²t}, arcsin'(3/5)), and the plan's arctan on [0,x] (it would prove the boss item 22B-A-Q2a).
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, BANK
import stage as st
import w_investigation as w
import w_mvt_ineq as mv

x = w.X
t = sp.Symbol("t", positive=True)
xp = sp.Symbol("x", positive=True)

# ---------------------------------------------------------------- ex1: e^t on [0, x^2]
q1 = (sp.exp(xp**2) - sp.exp(0)) / (xp**2 - 0)
assert sp.simplify(q1 - (sp.exp(xp**2) - 1) / xp**2) == 0
wrong1 = (sp.exp(xp**2) - 1) / xp                                  # e^{t^2} on [0,x]: the denominator is x
assert sp.simplify(wrong1 - q1) != 0
for xv in (0.5, 1.0, 1.7):
    v = (math.exp(xv**2) - 1) / xv**2
    assert 1 < v < math.exp(xv**2)

# ---------------------------------------------------------------- ex2: (e^x - e)/(x - 1) on [1, x]
target = (sp.exp(xp) - sp.E) / (xp - 1)
cands = {"ok": (sp.exp(t), 1), "z": (sp.exp(t), 0), "te": (t * sp.exp(t), 1)}
quot = {k: sp.simplify((f.subs(t, xp) - f.subs(t, a0)) / (xp - a0)) for k, (f, a0) in cands.items()}
assert sp.simplify(quot["ok"] - target) == 0
assert sp.simplify(quot["z"] - target) != 0 and sp.simplify(quot["te"] - target) != 0
for xv in (1.5, 2.0, 3.0):
    v = (math.exp(xv) - math.e) / (xv - 1)
    assert math.e < v < math.exp(xv)

# ---------------------------------------------------------------- exam 19A-A-Q2b
Q = BANK["19A-A-Q2b"]
assert Q.get("correctId") is None and "b\\ln b-a\\ln a" in Q["question"]
assert "x\\ln x" in Q["solution"] and "\\ln x+1" in Q["solution"]
F = xp * sp.log(xp)
assert sp.diff(F, xp) == sp.log(xp) + 1
assert sp.diff(sp.log(xp) + 1, xp) == 1 / xp                        # > 0: f' increasing
assert sp.log(1) + 1 == 1 and sp.log(sp.E) + 1 == 2
assert sp.limit(F, xp, 0, "+") == 0 and not sp.S(0).is_positive     # x ln x is not defined at 0 itself
for A, B in ((1, 2), (1.2, 2.5), (2, math.e)):
    v = (B * math.log(B) - A * math.log(A)) / (B - A)
    assert 1 <= v <= 2

# ---------------------------------------------------------------- figure: y = ln t + 1 on [1, e]
g = w.Graph("g", (0, 3.1), (0, 2.4), w=900, h=470, xticks=[(1, "1"), (math.e, "e")], yticks=[(1, "1"), (2, "2")])
g.fn("g-f", sp.log(x) + 1, 0.2, 3.05, kind="d", hidden=False)
g.band("g-band", 1, math.e)
g.hline("g-h1", 1, "ln 1 + 1 = 1", kind="ok", lx=1.05)
g.hline("g-h2", 2, "ln e + 1 = 2", kind="ok", lx=0.1)
g.label("g-lb", 2.2, 1.45, "y = ln t + 1", kind="d")

STEM = w.stem(Q["id"], "הוכיחו את אי-השוויון $1\\le\\dfrac{b\\ln b-a\\ln a}{b-a}\\le2$ כאשר $1\\le a&lt;b\\le e$.")

OPTS = st.options("o", [("z", "$f(t)=e^t$ בקטע $[0,x]$"), ("te", "$f(t)=te^t$ בקטע $[1,x]$"),
                        ("ok", "$f(t)=e^t$ בקטע $[1,x]$")],
                  notes={"z": "$\\frac{e^x-1}{x}$", "te": "$\\frac{xe^x-e}{x-1}$", "ok": "$\\frac{e^x-e}{x-1}$ ✓"})

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("החלק הקשה בשאלות האלה הוא לא החישוב. הוא ההחלטה: איזו פונקציה, ובאיזה קטע."),
    P("בסרטון הזה נלמד לקרוא את התשובה מתוך הביטוי שבאמצע האי-שוויון."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M03 · אי-שוויונות עם משפט לגרנז׳</div><h1>בחירת הפונקציה והקטע</h1>'
         '<p>לבחור פונקציה וקטע כך שהמנה של לגרנז\' תהיה הביטוי שבאמצע האי-שוויון, ושהתנאים יתקיימו.</p>',
   layout="title")

idea = Scene("idea", "לקרוא את הביטוי", [
    P("המנה של לגרנז' בנויה תמיד אותו דבר: הפרש של ערכי פונקציה, חלקי אורך הקטע.", do=show("i-0")),
    P("לכן מסתכלים על הביטוי שבאמצע, ושואלים שלוש שאלות."),
    P("ראשונה: מה מופיע במונה? זו הפונקציה, בשני הקצוות.", do=show("i-1")),
    P("שנייה: מה במכנה? זה אורך הקטע, $b-a$. הוא קובע את הקצוות.",
      say="שנייה: מה במכנה? זה אורך הקטע, בִּי פחות אֵיי. הוא קובע את הקצוות.", do=show("i-2")),
    P("ומספר שמחסרים, כמו אחת או אִי, הוא בדרך כלל ערך הפונקציה בקצה פשוט, כמו אפס או אחת.", do=show("i-3")),
    P("שלישית: האם הפונקציה מוגדרת, רציפה וגזירה בכל הקטע שבחרנו? אם לא, בוחרים אחרת.", do=show("i-t"), hold=0.3),
], stage='<div class="iv-col">'
         + mv.chain("i-0", "$\\dfrac{f(b)-f(a)}{b-a}$", size=60)
         + st.card("i-1", "ex", "① המונה: איזו $f$?")
         + st.card("i-2", "ex", "② המכנה $b-a$: איזה קטע?")
         + st.card("i-3", "plain", "$e^0=1,\\ \\ e^1=e$: הקצה שבו הערך פשוט")
         + "</div>",
   panel=st.card("i-t", "trap", "⚠️ ③ רציפה ב-$[a,b]$ וגזירה ב-$(a,b)$? אחרת, קטע אחר"))

ex1 = Scene("ex1", "דוגמה: המכנה קובע", [
    P("דוגמה: נוכיח שלכל $x\\neq0$ מתקיים $1<\\frac{e^{x^2}-1}{x^2}<e^{x^2}$.",
      say="דוגמה: נוכיח שלכל אִקְס שונה מאפס, אִי בחזקת אִקְס בריבוע, פחות אחת, חלקי אִקְס בריבוע, נמצא בין אחת לבין אִי בחזקת אִקְס בריבוע.",
      do=show("a-0")),
    P("במונה: אִי בחזקת משהו, פחות אחת. ואחת זה אִי בחזקת אפס.", do=show("a-1")),
    P("במכנה: $x^2$. לכן הקטע הוא מאפס עד $x^2$, והפונקציה היא פשוט $e^t$.",
      say="במכנה: אִקְס בריבוע. לכן הקטע הוא מאפס עד אִקְס בריבוע, והפונקציה היא פשוט אִי בחזקת טִי.",
      do=show("a-2")),
    P("המלכודת: לקחת $e^{t^2}$ בקטע מאפס עד $x$. אז המכנה הוא $x$, לא $x^2$.",
      say="המלכודת: לקחת אִי בחזקת טִי בריבוע, בקטע מאפס עד אִקְס. אז המכנה הוא אִקְס, ולא אִקְס בריבוע.",
      do=show("a-t")),
    P("$e^t$ רציפה וגזירה בכל מקום. לפי לגרנז' המנה שווה ל-$e^c$, עם $c$ בין אפס ל-$x^2$.",
      say="אִי בחזקת טִי רציפה וגזירה בכל מקום. לפי לגרנז' המנה שווה לאִי בחזקת סִי, עם סִי בין אפס לאִקְס בריבוע.",
      do=show("a-3")),
    P("והיא עולה, ולכן $e^c$ בין אחת לבין $e^{x^2}$. זה בדיוק האי-שוויון.",
      say="והיא עולה, ולכן אִי בחזקת סִי נמצא בין אחת לבין אִי בחזקת אִקְס בריבוע. זה בדיוק האי-שוויון.",
      do=show("a-4"), hold=0.3),
], stage='<div class="iv-col">'
         + w.eqs("a", ["$1&lt;\\dfrac{e^{x^2}-1}{x^2}&lt;e^{x^2}$", "$e^{x^2}-e^{0}$",
                       "$f(t)=e^t,\\ \\ [0,\\,x^2]$", "$\\dfrac{e^{x^2}-1}{x^2}=e^c,\\ \\ 0&lt;c&lt;x^2$",
                       "$1=e^0&lt;e^c&lt;e^{x^2}$"], size=44, gap=22)
         + "</div>",
   panel=st.card("a-t", "trap", "⚠️ $e^{t^2}$ ב-$[0,x]$ נותנת $\\frac{e^{x^2}-1}{x}$: מכנה אחר"))

ex2 = Scene("ex2", "דוגמה: איזו פונקציה?", [
    P("עוד דוגמה: עבור $x>1$, איזו פונקציה ואיזה קטע נותנים את המנה $\\frac{e^x-e}{x-1}$?",
      say="עוד דוגמה: עבור אִקְס גדול מאחת, איזו פונקציה ואיזה קטע נותנים את המנה: אִי בחזקת אִקְס פחות אִי, חלקי אִקְס פחות אחת?"),
    P("אִי בחזקת טִי מאפס עד $x$ נותנת מונה עם אחת, ומכנה $x$. לא מתאים.",
      say="אִי בחזקת טִי, מאפס עד אִקְס, נותנת מונה עם אחת, ומכנה אִקְס. לא מתאים.", do=show("o-n-z", "o-x-z")),
    P("טִי כפול אִי בחזקת טִי, מאחת עד $x$, נותנת $x$ כפול $e^x$ במונה. גם לא.",
      say="טִי כפול אִי בחזקת טִי, מאחת עד אִקְס, נותנת אִקְס כפול אִי בחזקת אִקְס במונה. גם לא.",
      do=show("o-n-te", "o-x-te")),
    P("ואִי בחזקת טִי מאחת עד $x$: במונה $e^x-e$, ובמכנה $x-1$. בדיוק.",
      say="ואִי בחזקת טִי, מאחת עד אִקְס: במונה אִי בחזקת אִקְס פחות אִי, ובמכנה אִקְס פחות אחת. בדיוק.",
      do=show("o-n-ok", "o-ok-ok")),
    P("המספר שמחסרים, אִי, הוא אִי בחזקת אחת. לכן הקצה הוא אחת, ולא אפס.", do=show("c-1")),
    P("ומכאן, כמו קודם: המנה היא $e^c$ עם $c$ בין אחת ל-$x$, ולכן היא בין $e$ ל-$e^x$.",
      say="ומכאן, כמו קודם: המנה היא אִי בחזקת סִי, עם סִי בין אחת לאִקְס, ולכן היא בין אִי לבין אִי בחזקת אִקְס.",
      do=show("c-2"), hold=0.3),
], stage=f'<div class="iv-col">{OPTS}</div>',
   panel=st.card("c-1", "rule", "🔑 מחסרים $e=e^1$ ⇐ הקצה הוא $1$")
         + st.card("c-2", "ex", "$e&lt;\\dfrac{e^x-e}{x-1}&lt;e^x$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן. צריך להוכיח שהמנה הזו נמצאת בין אחת לשתיים, כשאֵיי ובִּי בין אחת לאִי."),
    P("במונה: בִּי לָן בִּי, פחות אֵיי לָן אֵיי. זו הפונקציה $x\\ln x$, בשני הקצוות. ובמכנה: $b-a$.",
      say="במונה: בִּי לָן בִּי, פחות אֵיי לָן אֵיי. זו הפונקציה אִקְס לָן אִקְס, בשני הקצוות. ובמכנה: בִּי פחות אֵיי.",
      do=show("e-0")),
    P("התנאים: $x\\ln x$ לא מוגדרת באפס, אבל הקטע שלנו מתחיל באחת לפחות. שם היא רציפה וגזירה.",
      say="התנאים: אִקְס לָן אִקְס לא מוגדרת באפס, אבל הקטע שלנו מתחיל באחת לפחות. שם היא רציפה וגזירה.",
      do=show("e-1")),
    P("הנגזרת, לפי כלל המכפלה: $\\ln x+1$. לכן קיימת $c$ בין $a$ ל-$b$, שבה המנה שווה ל-$\\ln c+1$.",
      say="הנגזרת, לפי כלל המכפלה: לָן אִקְס ועוד אחת. לכן קיימת סִי בין אֵיי לבִּי, שבה המנה שווה ללָן סִי ועוד אחת.",
      do=show("e-2")),
    P("המלכודת: לגזור רק את הלָן ולקבל אחת חלקי $x$. יש כאן מכפלה.",
      say="המלכודת: לגזור רק את הלָן ולקבל אחת חלקי אִקְס. יש כאן מכפלה.", do=show("e-t")),
    P("הנגזרת $\\ln t+1$ עולה, כי הנגזרת שלה היא אחת חלקי טִי, חיובית.",
      say="הנגזרת, לָן טִי ועוד אחת, עולה, כי הנגזרת שלה היא אחת חלקי טִי, חיובית.", do=show("g-band", "e-3")),
    P("ו-$c$ בין אחת לבין $e$. לכן $\\ln c+1$ גדול מהערך באחת, שהוא אחת,",
      say="וסִי בין אחת לבין אִי. לכן לָן סִי ועוד אחת גדול מהערך באחת, שהוא אחת,", do=show("g-h1")),
    P("וקטן מהערך ב-$e$, שהוא שתיים. וזה בדיוק מה שהיה צריך להוכיח.",
      say="וקטן מהערך באִי, שהוא שתיים. וזה בדיוק מה שהיה צריך להוכיח.", do=show("g-h2", "e-4")),
    P("וזו גם הדרך בפתרון הרשמי: אִקְס לָן אִקְס, לגרנז', ונגזרת עולה.", hold=0.4),
], stage=f'<div class="iv-col">{g.svg()}</div>',
   panel=STEM
         + w.eqs("e", ["$f(x)=x\\ln x,\\ \\ [a,b]\\subset[1,e]$", "$0\\notin[a,b]$", "$f'(x)=\\ln x+1$", "$(\\ln t+1)'=\\frac1t&gt;0$",
                       "$1\\le\\ln a+1&lt;\\ln c+1&lt;\\ln b+1\\le2$"], size=32, gap=10)
         + st.card("e-t", "trap", "⚠️ $(x\\ln x)'=\\ln x+1$, לא $\\frac1x$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: את הפונקציה קוראים מהמונה, ואת הקטע מהמכנה.", do=show("r-1")),
    P("מספר שמחסרים הוא בדרך כלל ערך בקצה פשוט, אפס או אחת.", do=show("r-2")),
    P("ולפני הכול בודקים שהפונקציה רציפה וגזירה בכל הקטע שבחרנו. נתראה ברמה הבאה.", do=show("r-3"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$\\dfrac{f(b)-f(a)}{b-a}$</div>'
         '<div class="iv-mid" style="color:var(--muted)">מונה ⇐ $f$ · מכנה ⇐ הקטע</div></div>',
   panel=st.card("r-1", "rule", "🔑 מונה: $f$. מכנה: $b-a$")
         + st.card("r-2", "rule", "🔑 $e^0=1$, ‏$\\ln1=0$: הקצה הפשוט")
         + st.card("r-3", "trap", "⚠️ הפונקציה מוגדרת בכל הקטע?"))

VIDEO = Video("M03", "mvt_ineq", "בחירת הפונקציה והקטע", [title, idea, ex1, ex2, exam, recap], bank={"19A-A-Q2b": None})
