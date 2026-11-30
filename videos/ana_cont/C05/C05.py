# -*- coding: utf-8 -*-
"""C05 · משפט ערך הביניים — video script (build: tools/video/vid.py C05).

Source: courses/ana_cont/C05.js (lesson + goal). Exam anchor: 24B-A-Q6a (e^x - 1/x - 3 = 0 has exactly one solution
in (1, 1.5)), an open question (bank key None) that no guided quiz uses and that is not a twin of any quiz item.
Existence by the intermediate value theorem on [1, 1.5]; uniqueness WITHOUT a derivative (the official solution
uses g' > 0, a semester-B tool): e^x and -1/x are both increasing on (0, ∞), so g is strictly increasing.
Avoided on purpose: every C05 quiz item (x³-3x+1 and its intervals, 1/x on [-1,1], bisection of x²-2 on [1,2],
21B-B-Q3a, odd-degree polynomials / x³+x²+5), the lesson's x³+x-1, the C07 boss items (18B-A-Q3b), and the
uniqueness questions of mvt_ineq.
Worked examples: cos x = x on [0, π/2] (+ two bisection steps: [0, π/4], then [π/8, π/4]) and the trap
tan x on [π/4, 3π/4] (opposite signs, no root, not continuous at π/2). Every value and sign is asserted.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_ana_cont as ac

x = w.X
R = sp.Rational
pi = sp.pi

# ---------------------------------------------------------------- example 1: cos x = x
G1 = sp.cos(x) - x
assert G1.subs(x, 0) == 1 and G1.subs(x, pi / 2) == -pi / 2
m1 = float(G1.subs(x, pi / 4))
m2 = float(G1.subs(x, pi / 8))
assert m1 < 0 and m2 > 0                                     # root in [π/8, π/4]
assert abs(m1 - (math.sqrt(2) / 2 - math.pi / 4)) < 1e-12
root = float(sp.nsolve(G1, x, 0.7))
assert math.pi / 8 < root < math.pi / 4 and abs(root - 0.739085) < 1e-6

# ---------------------------------------------------------------- trap: tan x on [π/4, 3π/4]
assert sp.tan(pi / 4) == 1 and sp.tan(3 * pi / 4) == -1
assert sp.solveset(sp.tan(x), x, sp.Interval(pi / 4, 3 * pi / 4)) == sp.EmptySet
assert not sp.Interval(pi / 4, 3 * pi / 4).is_subset(sp.calculus.util.continuous_domain(sp.tan(x), x, sp.S.Reals))

# ---------------------------------------------------------------- exam 24B-A-Q6a
Q = BANK["24B-A-Q6a"]
assert Q.get("correctId") is None and "e^x-\\frac{1}{x}-3=0" in Q["question"] and "(1,1.5)" in Q["question"]
G = sp.exp(x) - 1 / x - 3
assert sp.Interval(1, R(3, 2)).is_subset(w.domain(G))
assert G.subs(x, 1) == sp.E - 4 and sp.E < 3
assert sp.simplify(G.subs(x, R(3, 2)) - (sp.exp(R(3, 2)) - R(11, 3))) == 0
assert R(16, 10)**2 < sp.E and sp.E * R(16, 10) > R(11, 3)              # e^{1.5} = e·√e > e·1.6 > 11/3
assert float(G.subs(x, R(3, 2))) > 0.8
xs = [1 + i / 200 for i in range(101)]
vals = [float(G.subs(x, v)) for v in xs]
assert all(b > a for a, b in zip(vals, vals[1:]))                        # (sanity: the sum of increasing functions)

# ---------------------------------------------------------------- figures
g0 = w.Graph("g0", (-0.5, 4.5), (-2.4, 2.4), w=900, h=400, xticks=[(0.5, "a"), (4, "b")], yticks=[], grid=False)
g0.fn("g0-f", lambda v: -1.6 + 0.9 * (v - 0.5) + 0.35 * math.sin(2.2 * v), 0.5, 4, kind="a")
z0 = float(sp.nsolve(-1.6 + 0.9 * (x - 0.5) + 0.35 * sp.sin(2.2 * x), x, 2.2))
g0.dot("g0-a", 0.5, -1.6 + 0.35 * math.sin(1.1), "f(a) < 0", dx=16, dy=30, kind="bad")
g0.dot("g0-b", 4, -1.6 + 0.9 * 3.5 + 0.35 * math.sin(8.8), "f(b) > 0", dx=-16, dy=-20, anchor="end", kind="ok")
g0.dot("g0-c", z0, 0, "c", dx=10, dy=-20, kind="b")
assert -1.6 + 0.35 * math.sin(1.1) < 0 < -1.6 + 0.9 * 3.5 + 0.35 * math.sin(8.8)

g1 = w.Graph("g1", (-0.2, 1.8), (-1.8, 1.4), w=900, h=380, xticks=[(math.pi / 8, "π/8"), (math.pi / 4, "π/4"),
             (math.pi / 2, "π/2")], yticks=[(1, "1"), (-1, "-1")])
g1.fn("g1-f", G1, 0, math.pi / 2, kind="a")
g1.dot("g1-0", 0, 1, "1", dx=16, dy=-12, kind="ok")
g1.dot("g1-1", math.pi / 2, -math.pi / 2, "−π/2", dx=-16, dy=8, anchor="end", kind="bad")
g1.dot("g1-m1", math.pi / 4, m1, dx=0, kind="b")
g1.dot("g1-m2", math.pi / 8, m2, dx=0, kind="b")
g1.band("g1-b1", 0, math.pi / 4, kind="ok")
g1.band("g1-b2", math.pi / 8, math.pi / 4, kind="ok")

g2 = w.Graph("g2", (0.4, 2.8), (-3, 3), w=900, h=380, xticks=[(math.pi / 4, "π/4"), (math.pi / 2, "π/2"),
             (3 * math.pi / 4, "3π/4")], yticks=[(1, "1"), (-1, "-1")])
g2.fn("g2-f", sp.tan(x), math.pi / 4, 3 * math.pi / 4, n=1200, kind="c")
g2.vline("g2-v", math.pi / 2, "x = π/2", kind="bad")
g2.dot("g2-a", math.pi / 4, 1, "1", dx=-14, dy=-14, anchor="end", kind="ok")
g2.dot("g2-b", 3 * math.pi / 4, -1, "−1", dx=14, dy=30, kind="bad")

g3 = w.Graph("g3", (0.9, 1.6), (-1.6, 1.2), w=900, h=230, xticks=[(1, "1"), (1.5, "1.5")], yticks=[(-1, "-1"), (1, "1")])
g3.fn("g3-f", G, 0.9, 1.6, kind="a")
g3.dot("g3-a", 1, math.e - 4, "e − 4", dx=16, dy=24, kind="bad")
g3.dot("g3-b", 1.5, float(G.subs(x, R(3, 2))), dx=-14, dy=-16, kind="ok")

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את משפט ערך הביניים, הכלי שמוכיח שלמשוואה יש פתרון."),
    P("נראה מה המשפט אומר, איך כותבים הוכחה מלאה, ומתי אסור להשתמש בו."),
    P("ובסוף נפתור שאלה אמיתית ממבחן, כולל יחידות.", hold=0.4),
], stage='<div class="kicker">C05 · מבוא לאנליזה: רציפות</div><h1>משפט ערך הביניים</h1>'
         '<p>להוכיח קיום של שורש בעזרת משפט ערך הביניים, ולהבין מתי אי אפשר להשתמש בו.</p>',
   layout="title")

idea = Scene("idea", "המשפט", [
    P("נניח ש-$f$ רציפה בקטע הסגור $[a,b]$, ובקצוות יש לה סימנים הפוכים.",
      say="נניח שאֶף רציפה בקטע הסגור מאֵיי עד בִּי, ובקצוות יש לה סימנים הפוכים.", do=show("i-1", "g0-a", "g0-b")),
    P("אז קיימת נקודה $c$ בתוך הקטע שבה $f(c)=0$.", say="אז קיימת נקודה סִי בתוך הקטע שבה אֶף של סִי שווה אפס.",
      do=show("i-2", "g0-f", "g0-c")),
    P("אינטואיטיבית: גרף רציף שמתחיל מתחת לציר ונגמר מעליו, חייב לחצות אותו בדרך."),
    P("ובאופן כללי, פונקציה רציפה בקטע סגור מקבלת כל ערך שבין $f(a)$ ל-$f(b)$.",
      say="ובאופן כללי, פונקציה רציפה בקטע סגור מקבלת כל ערך שבין אֶף של אֵיי לאֶף של בִּי.", do=show("i-3")),
    P("שימו לב מה המשפט לא אומר: הוא לא אומר כמה פתרונות יש, ולא איפה בדיוק. רק שיש לפחות אחד.",
      do=show("i-t")),
    P("הוכחה מלאה כוללת תמיד שלושה משפטים: הפונקציה רציפה בקטע, הסימנים בקצוות, והמסקנה.", do=show("i-r"),
      hold=0.4),
], stage=f'<div class="iv-col">{g0.svg()}</div>',
   panel=st.card("i-1", "ex", "$f$ רציפה ב-$[a,b]$, ‏$f(a)\\cdot f(b)&lt;0$")
         + st.card("i-2", "rule", "🔑 קיים $c\\in(a,b)$ עם $f(c)=0$")
         + st.card("i-3", "plain", "כל ערך בין $f(a)$ ל-$f(b)$ מתקבל")
         + st.card("i-t", "trap", "⚠️ קיום בלבד: לא יחידות, לא מיקום")
         + st.card("i-r", "rule", "🔑 רציפות · סימנים · מסקנה"))

ex1 = Scene("ex1", "דוגמה: קוסינוס", [
    P("דוגמה: הוכיחו שלמשוואה $\\cos\\,x=x$ יש פתרון.",
      say="דוגמה: הוכיחו שלמשוואה קוסינוס אִקְס שווה אִקְס יש פתרון.", do=show("a-0")),
    P("משפט ערך הביניים מדבר על אפס, ולכן מעבירים אגף: מגדירים $g(x)=\\cos\\,x-x$.",
      say="משפט ערך הביניים מדבר על אפס, ולכן מעבירים אגף: מגדירים גִ'י של אִקְס שווה קוסינוס אִקְס פחות אִקְס.",
      do=show("a-1")),
    P("$g$ הפרש של פונקציות רציפות, ולכן רציפה בכל מקום, ובפרט בקטע מאפס עד פאי חלקי שתיים.",
      say="גִ'י היא הפרש של פונקציות רציפות, ולכן רציפה בכל מקום, ובפרט בקטע מאפס עד פאי חלקי שתיים.",
      do=show("a-2", "g1-f")),
    P("בקצוות: $g(0)=1$, חיובי. ובפאי חלקי שתיים: קוסינוס הוא אפס, ונשאר מינוס פאי חלקי שתיים, שלילי.",
      say="בקצוות: גִ'י של אפס שווה אחת, חיובי. ובפאי חלקי שתיים: קוסינוס הוא אפס, ונשאר מינוס פאי חלקי שתיים, שלילי.",
      do=show("a-3", "g1-0", "g1-1")),
    P("לכן, לפי משפט ערך הביניים, יש נקודה בקטע שבה $g$ מתאפסת, כלומר $\\cos\\,c=c$.",
      say="לכן, לפי משפט ערך הביניים, יש נקודה בקטע שבה גִ'י מתאפסת, כלומר קוסינוס סִי שווה סִי.",
      do=show("a-4")),
    P("ואפשר גם להתקרב לפתרון, בשיטת החצייה. בודקים באמצע הקטע, בפאי חלקי ארבע.", do=show("a-5")),
    P("שם יוצא שורש שתיים חלקי שתיים פחות פאי חלקי ארבע, בערך מינוס שמונה מאיות. שלילי.", do=show("g1-m1")),
    P("החלפת הסימן היא עכשיו בין אפס לפאי חלקי ארבע. שומרים את החצי הזה.", do=show("g1-b1")),
    P("ועוד צעד: בפאי חלקי שמונה הערך חיובי, ולכן הפתרון בין פאי חלקי שמונה לפאי חלקי ארבע.",
      do=show("g1-m2", "g1-b2"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("a", ["$\\cos\\,x=x$",
                     "$g(x)=\\cos\\,x-x$",
                     "$g$ רציפה ב-$\\left[0,\\frac\\pi2\\right]$",
                     "$g(0)=1&gt;0,\\ \\ g\\left(\\frac\\pi2\\right)=-\\frac\\pi2&lt;0$",
                     "$\\exists\\,c:\\ g(c)=0$",
                     "חצייה: $g\\left(\\frac\\pi4\\right)=\\frac{\\sqrt2}{2}-\\frac\\pi4&lt;0$"], size=32, gap=10))

trap = Scene("trap", "בלי רציפות אין משפט", [
    P("ועכשיו מלכודת. $\\tan\\,x$ בקטע מפאי חלקי ארבע עד שלושה פאי חלקי ארבע.",
      say="ועכשיו מלכודת. טנגנס אִקְס, בקטע מפאי חלקי ארבע עד שלושה פאי חלקי ארבע.", do=show("g2-f")),
    P("בקצה השמאלי הערך אחת, ובקצה הימני מינוס אחת. סימנים הפוכים.", do=show("g2-a", "g2-b", "t-1")),
    P("ובכל זאת, אין לטנגנס שום אפס בקטע הזה. איך זה מסתדר עם המשפט?", do=show("t-2")),
    P("בפאי חלקי שתיים הטנגנס לא מוגדר. הפונקציה לא רציפה בכל הקטע, ולכן המשפט לא חל.", do=show("g2-v", "t-3")),
    P("המסקנה: לפני שמפעילים את המשפט, בודקים רציפות בכל הקטע הסגור, ובמיוחד מכנים שמתאפסים בפנים.",
      do=show("t-r"), hold=0.4),
], stage=f'<div class="iv-col">{g2.svg()}</div>',
   panel=st.card("t-1", "plain", "$\\tan\\frac\\pi4=1,\\ \\ \\tan\\frac{3\\pi}4=-1$")
         + st.card("t-2", "plain", "אבל אין שורש בקטע")
         + st.card("t-3", "trap", "⚠️ לא מוגדרת ב-$\\frac\\pi2$: אין רציפות")
         + st.card("t-r", "rule", "🔑 קודם רציפות בכל $[a,b]$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: הוכיחו שלמשוואה יש פתרון יחיד בקטע מאחת עד אחת וחצי."),
    P("מגדירים $g$ כאגף שמאל. היא רציפה בכל מקום חוץ מאפס, ובפרט בקטע הסגור מאחת עד אחת וחצי.",
      say="מגדירים גִ'י כאגף שמאל. היא רציפה בכל מקום חוץ מאפס, ובפרט בקטע הסגור מאחת עד אחת וחצי.",
      do=show("e-0", "g3-f")),
    P("באחת: אִי פחות ארבע. ואִי קטן משלוש, ולכן זה שלילי.", do=show("e-1", "g3-a")),
    P("באחת וחצי: אִי בחזקת אחת וחצי, פחות שלושה ושני שלישים. צריך להראות שזה חיובי.", do=show("e-2")),
    P("אִי בחזקת אחת וחצי הוא אִי כפול שורש אִי. ושורש אִי גדול מאחת נקודה שש, כי אחת נקודה שש בריבוע קטן מאִי.",
      do=show("e-3")),
    P("אז הביטוי גדול מאִי כפול אחת נקודה שש, יותר מארבע, ולכן יותר משלושה ושני שלישים. חיובי.",
      do=show("e-4", "g3-b")),
    P("רציפה, וסימנים הפוכים: לפי משפט ערך הביניים יש פתרון בקטע. זה הקיום.", do=show("e-5")),
    P("ויחידות? בפתרון הרשמי גוזרים. אבל אפשר גם בלי נגזרת: אִי בחזקת אִקְס עולה, וגם מינוס אחת חלקי אִקְס עולה.",
      do=show("e-6")),
    P("סכום של פונקציות עולות הוא פונקציה עולה ממש, והיא לא יכולה להתאפס פעמיים. לכן הפתרון יחיד.",
      do=show("e-7")),
    P("המלכודת: לעצור אחרי משפט ערך הביניים. הוא נותן רק קיום, והשאלה ביקשה גם יחידות.", do=show("e-t"),
      hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}</div>'
         + w.eqs("e", ["$g(x)=e^x-\\frac1x-3$ רציפה ב-$[1,1.5]$",
                       "$g(1)=e-4&lt;0$",
                       "$g(1.5)=e^{1.5}-\\frac{11}{3}$",
                       "$e^{1.5}=e\\sqrt e,\\quad 1.6^2&lt;e$",
                       "$e^{1.5}&gt;1.6e&gt;4&gt;\\frac{11}3$",
                       "<b>קיום</b>: ערך הביניים",
                       "$e^x\\nearrow,\\ \\ -\\frac1x\\nearrow$",
                       "<b>יחידות</b>: $g$ עולה ממש"], size=27, gap=0),
   panel=w.stem(Q["id"], 'הוכיחו כי למשוואה <span class="nobr">$e^x-\\frac{1}{x}-3=0$</span> '
                         'יש פתרון יחיד בקטע $(1,1.5)$.')
         + st.card("e-t", "trap", "⚠️ ערך הביניים = קיום בלבד. יחידות: מונוטוניות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי להוכיח שיש פתרון, מעבירים אגף ומגדירים פונקציה.", do=show("s-1")),
    P("מראים שהיא רציפה בקטע סגור, ושבקצוות יש סימנים הפוכים.", do=show("s-2")),
    P("בלי רציפות בכל הקטע, המשפט לא חל.", do=show("s-3")),
    P("והמשפט נותן קיום בלבד. ליחידות צריך עוד נימוק, למשל מונוטוניות. נתראה ברמה הבאה.", do=show("s-4"),
      hold=0.6),
], stage='<div class="iv-big">$f(a)\\cdot f(b)&lt;0\\ \\Rightarrow\\ \\exists\\,c:\\ f(c)=0$</div>',
   panel=st.card("s-1", "rule", "🔑 מעבירים אגף: $g=0$")
         + st.card("s-2", "rule", "🔑 רציפה ב-$[a,b]$ + סימנים הפוכים")
         + st.card("s-3", "trap", "⚠️ בלי רציפות: אין משפט")
         + st.card("s-4", "plain", "קיום בלבד. יחידות: מונוטוניות"))

VIDEO = Video("C05", "ana_cont", "משפט ערך הביניים", ac.bidi([title, idea, ex1, trap, exam, recap]), bank={"24B-A-Q6a": None})
