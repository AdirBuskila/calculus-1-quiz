# -*- coding: utf-8 -*-
"""N02 · הצבה: פנימית ונגזרתה — video script (build: tools/video/vid.py N02).

Source: courses/integration/C02.js (lesson + goal). Exam anchor: 24B-B-Q5b, the integral of x·cos(x²) (t = x²,
answer ½ sin(x²)); open question, bank key None, no guided quiz uses it.
Avoided on purpose: every C02 quiz integral (x·e^{x²}, cos x/(1+sin²x), sin x/cos³x, x(x²+1)³, (ln x)²/x,
x²e^{x³}) and the C07/C08 quiz items; the lesson's own example x·e^{x²} is only named as a lesson idea, never solved.
Worked examples: x²√(x³+1) (t = x³+1, the 1/3 from dt) and e^{tan x}/cos²x (t = tan x). Every antiderivative and
every substituted integrand is asserted with sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = g.X
t = sp.Symbol("t", positive=True)

# ---------------------------------------------------------------- example 1: x^2 sqrt(x^3+1)
f1 = x**2 * sp.sqrt(x**3 + 1)
T1 = x**3 + 1
assert sp.diff(T1, x) == 3 * x**2
# x^2 dx = dt/3, so the integrand becomes sqrt(t)/3: check f1 = (sqrt(t)/3)·t'(x)
assert sp.simplify((sp.sqrt(t) / 3).subs(t, T1) * sp.diff(T1, x) - f1) == 0
assert sp.integrate(sp.sqrt(t) / 3, t) == sp.Rational(2, 9) * t**sp.Rational(3, 2)
F1 = sp.Rational(2, 9) * (x**3 + 1)**sp.Rational(3, 2)
assert g.is_anti(F1, f1)

# ---------------------------------------------------------------- example 2: e^{tan x}/cos^2 x
f2 = sp.exp(sp.tan(x)) / sp.cos(x)**2
assert sp.simplify(sp.diff(sp.tan(x), x) - 1 / sp.cos(x)**2) == 0
F2 = sp.exp(sp.tan(x))
assert g.is_anti(F2, f2)

# ---------------------------------------------------------------- exam 24B-B-Q5b
Q = BANK["24B-B-Q5b"]
assert Q.get("correctId") is None and "\\cos(x^2)" in Q["question"]
assert "\\frac{1}{2}\\sin(x^2)+C" in Q["solution"]
f3 = x * sp.cos(x**2)
assert sp.diff(x**2, x) == 2 * x
assert sp.simplify((sp.cos(t) / 2).subs(t, x**2) * 2 * x - f3) == 0
F3 = sp.sin(x**2) / 2
assert g.is_anti(F3, f3)
assert not g.is_anti(sp.sin(x**2), f3)                         # without the 1/2: twice the integrand
assert not g.is_anti(x**2 / 2 * sp.sin(x**2), f3)              # "integrating x separately" is wrong

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את השיטה הראשונה שמעבר לטבלה: הצבה."),
    P("נלמד לזהות פונקציה פנימית שהנגזרת שלה כבר מחכה באינטגרל, ולהחליף את הכול במשתנה חדש."),
    P("ובסוף נפתור אינטגרל ממבחן.", hold=0.4),
], stage='<div class="kicker">N02 · בחירת שיטת אינטגרציה</div><h1>הצבה: פנימית ונגזרתה</h1>'
         '<p>לזהות פונקציה פנימית שנגזרתה מופיעה באינטגרנד, ולבצע את ההצבה בלי להשאיר x.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("ברמה הקודמת הפנימית הייתה לינארית. מה עושים כשהיא לא?"),
    P("מחפשים במכפלה שני חלקים: פונקציה פנימית, ולידה הנגזרת שלה.", do=show("i-0")),
    P("אז מסמנים את הפנימית באות טִי.", do=show("s-0")),
    P("גוזרים: דִּי טִי שווה הנגזרת של הפנימית, כפול דִּי אִקְס.", do=show("s-1")),
    P("ומחליפים: הפנימית הופכת לטִי, והנגזרת יחד עם דִּי אִקְס הופכת לדִּי טִי.", do=show("i-1")),
    P("אם הכול הוחלף, נשאר אינטגרל פשוט בטִי, בדרך כלל שורה בטבלה.", do=show("i-r")),
    P("ובסוף מחזירים: במקום טִי כותבים שוב את הפנימית.", do=show("i-2")),
    P("הכלל החשוב: אחרי ההחלפה לא נשאר אף אִקְס. נשאר אִקְס? ההצבה לא נכונה, או שלא החלפתם את דִּי אִקְס.",
      do=show("i-t"), hold=0.4),
], stage=w.eqs("i", ["$\\int f\\left(u(x)\\right)\\cdot u'(x)\\,dx$",
                      "$=\\int f(t)\\,dt=F(t)+C$",
                      "$=F\\left(u(x)\\right)+C$"], size=46, gap=26)
         + g.subst("s", ["$t=u(x)$", "$dt=u'(x)\\,dx$"], size=42),
   panel=st.card("i-r", "rule", "🔑 פנימית + הנגזרת שלה ← הצבה")
         + st.card("i-t", "trap", "⚠️ אחרי ההצבה לא נשאר $x$"))

ex1 = Scene("ex1", "דוגמה: שורש", [
    P("דוגמה: $\\int x^2\\sqrt{x^3+1}\\,dx$.",
      say="דוגמה: האינטגרל של אִקְס בריבוע, כפול שורש של אִקְס בשלישית ועוד אחת, דִּי אִקְס.", do=show("a-0")),
    P("מי הפנימית? מה שבתוך השורש: אִקְס בשלישית ועוד אחת.", do=show("p-0")),
    P("הנגזרת שלה היא שלוש אִקְס בריבוע. ואִקְס בריבוע כבר יושב לנו באינטגרל.", do=show("p-1")),
    P("חסר רק המספר שלוש. מחלקים בשלוש: אִקְס בריבוע דִּי אִקְס שווה שליש דִּי טִי.", do=show("p-2")),
    P("מציבים: נשאר שליש, כפול האינטגרל של שורש טִי. אין שום אִקְס.",
      say="מציבים: נשאר שליש, כפול האינטגרל של שורש טִי. אין שום אִקְס.", do=show("a-1")),
    P("שורש טִי זה טִי בחזקת חצי. מעלים באחת ומחלקים: שני שלישים טִי בחזקת שלושה חצאים.", do=show("a-2")),
    P("כפול השליש שבחוץ: שתיים חלקי תשע. ומחזירים את הפנימית במקום טִי.", do=show("a-3")),
    P("בדיקה בגזירה: שלושה חצאים כפול שתיים חלקי תשע זה שליש, וכלל השרשרת מוסיף שלוש אִקְס בריבוע. חזרנו.",
      do=show("a-ok")),
    P("שימו לב: מספר שחסר מוציאים החוצה. אבל אִקְס שחסר אי אפשר להוציא, ואז ההצבה לא מתאימה.",
      do=show("a-t"), hold=0.4),
], stage=w.eqs("a", ["$\\int x^2\\sqrt{x^3+1}\\,dx$",
                      "$=\\dfrac13\\int\\sqrt{t}\\,dt$",
                      "$=\\dfrac13\\cdot\\dfrac23\\,t^{3/2}+C$",
                      "$=\\dfrac29\\left(x^3+1\\right)^{3/2}+C$"], size=42, gap=20)
         + g.tag("a-ok", "✓ הגזירה מחזירה את האינטגרנד"),
   panel=g.subst("p", ["$t=x^3+1$", "$dt=3x^2\\,dx$", "$x^2\\,dx=\\dfrac13\\,dt$"], size=38)
         + st.card("a-t", "trap", "⚠️ מוציאים החוצה מספר, לא $x$"))

ex2 = Scene("ex2", "דוגמה: טנגנס", [
    P("דוגמה שנייה: $\\int\\frac{e^{\\tan\,x}}{\\cos^2\,x}dx$.",
      say="דוגמה שנייה: האינטגרל של אִי בחזקת טנגנס אִקְס, חלקי קוסינוס בריבוע אִקְס.", do=show("b-0")),
    P("כאן הפנימית היא מה שבמעריך: טנגנס אִקְס.", do=show("q-0")),
    P("והנגזרת של טנגנס היא אחת חלקי קוסינוס בריבוע. היא בדיוק בשבר.", do=show("q-1")),
    P("מציבים, ונשאר האינטגרל של אִי בחזקת טִי. שורה בטבלה.", do=show("b-1")),
    P("התשובה: אִי בחזקת טנגנס אִקְס, ועוד סִי.", do=show("b-2")),
    P("הלקח: הנגזרת לא חייבת לעמוד ליד הפנימית. היא יכולה להסתתר במכנה.", do=show("b-r"), hold=0.4),
], stage=w.eqs("b", ["$\\int\\dfrac{e^{\\tan\,x}}{\\cos^2\,x}\\,dx$",
                      "$=\\int e^{t}\\,dt$",
                      "$=e^{\\tan\,x}+C$"], size=46, gap=24)
         + g.subst("q", ["$t=\\tan\,x$", "$dt=\\dfrac{dx}{\\cos^2\,x}$"], size=40),
   panel=st.card("b-r", "rule", "🔑 הנגזרת של הפנימית יכולה להיות גם במכנה"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: $\\int x\\cos(x^2)\\,dx$.",
      say="ועכשיו שאלה ממבחן: האינטגרל של אִקְס כפול קוסינוס של אִקְס בריבוע, דִּי אִקְס."),
    P("קודם, למה לא מהטבלה? כי הפנימית אִקְס בריבוע היא לא לינארית. כלל החלוקה במקדם לא חל כאן.", do=show("e-t1")),
    P("הפנימית היא אִקְס בריבוע, והנגזרת שלה היא שתיים אִקְס.", do=show("c-0")),
    P("ואִקְס כבר נמצא באינטגרל. חסרה רק השתיים: אִקְס דִּי אִקְס שווה חצי דִּי טִי.", do=show("c-1")),
    P("מציבים: חצי, כפול האינטגרל של קוסינוס טִי.", do=show("e-1")),
    P("קוסינוס בטבלה נותן סינוס. כלומר חצי סינוס טִי.", do=show("e-2")),
    P("ומחזירים את אִקְס בריבוע: חצי סינוס של אִקְס בריבוע, ועוד סִי. וזו גם התשובה הרשמית.", do=show("e-3")),
    P("בדיקה: הנגזרת היא חצי, כפול קוסינוס של אִקְס בריבוע, כפול שתיים אִקְס. החצי והשתיים מתבטלים.",
      do=show("e-4")),
    P("שתי מלכודות. הראשונה: לשכוח את החצי, ואז הנגזרת יוצאת כפולה.", do=show("e-t2")),
    P("השנייה: לעשות אינטגרל לאִקְס לחוד ולקוסינוס לחוד. אינטגרל של מכפלה הוא לא מכפלת האינטגרלים.",
      do=show("e-t3"), hold=0.5),
], stage=w.eqs("e", ["$\\int x\\cos\\left(x^2\\right)dx$",
                      "$=\\dfrac12\\int\\cos\,t\\,dt$",
                      "$=\\dfrac12\\sin\,t+C$",
                      "$=\\dfrac12\\sin\\left(x^2\\right)+C$",
                      "$\\left(\\dfrac12\\sin\,x^2\\right)'=\\dfrac12\\cos\\left(x^2\\right)\\cdot2x\\ \\checkmark$"],
                size=34, gap=6, shown=1)
         + g.subst("c", ["$t=x^2,\\quad dt=2x\\,dx$", "$x\\,dx=\\dfrac12\\,dt$"], size=32),
   panel=w.stem(Q["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int x\\cdot\\cos(x^2)\\,dx$</span>.")
         + st.card("e-t1", "plain", "$x^2$ אינה לינארית: לא שורה בטבלה")
         + st.card("e-t2", "trap", "⚠️ בלי ה-$\\frac12$ הנגזרת יוצאת כפולה")
         + st.card("e-t3", "trap", "⚠️ $\\int f\\cdot g\\neq\\int f\\cdot\\int g$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מחפשים פנימית שהנגזרת שלה נמצאת באינטגרל.", do=show("r-1")),
    P("מסמנים טִי, גוזרים, ומחליפים גם את דִּי אִקְס.", do=show("r-2")),
    P("מספר שחסר מוציאים החוצה. ואחרי ההצבה לא נשאר אף אִקְס.", do=show("r-3")),
    P("בסוף מחזירים את הפנימית, וגוזרים לבדיקה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=g.subst("rs", ["$t=u(x)$", "$dt=u'(x)\\,dx$", "$\\int f\\left(u(x)\\right)u'(x)\\,dx=\\int f(t)\\,dt$"],
                 hidden=False, size=46),
   panel=st.card("r-1", "rule", "🔑 פנימית + נגזרתה")
         + st.card("r-2", "rule", "🔑 מחליפים גם את $dx$")
         + st.card("r-3", "trap", "⚠️ חסר מספר: החוצה. לא נשאר $x$")
         + st.card("r-4", "rule", "🔑 מחזירים את הפנימית ובודקים"))

VIDEO = Video("N02", "integration", "הצבה: פנימית ונגזרתה", [title, idea, ex1, ex2, exam, recap],
              bank={"24B-B-Q5b": None})
