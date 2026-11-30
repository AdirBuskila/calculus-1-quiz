# -*- coding: utf-8 -*-
"""N07 · איזו שיטה? בחירה בין הצבה, חלקים ושברים — video script (build: tools/video/vid.py N07).

Source: courses/integration/C07.js (lesson + goal). Exam anchor: 19B-A-Q3b, the integral of arcsin x (parts with
dv = dx, then the remaining integral by substitution; open question, bank key None, no guided quiz uses it).
The planned second anchor 20B-A-Q4b (sin x cos x/(1+sin²x), t = sin x) was dropped ON PURPOSE: it shows t = sin x on
the denominator 1+sin²x, which answers the C02 quiz item "which substitution for cos x/(1+sin²x)" (near twin).
Avoided on purpose: every C07 quiz integral (x e^{x²}, x e^x, (x+3)/((x-1)(x+1)), arctan x, 1/(x²+2x+5),
(x³+2)/(x²-1), x ln x) and all C01-C06 quiz items.
Worked examples (one per method, with why the other two fail): cos x·e^{sin x} (substitution), x·sin 3x (parts),
1/(x²-4) (partial fractions). Every antiderivative is asserted by differentiation.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = g.X
R = sp.Rational
L = lambda e: sp.log(sp.Abs(e))

# ---------------------------------------------------------------- three short integrals
fa = sp.cos(x) * sp.exp(sp.sin(x))
assert sp.diff(sp.sin(x), x) == sp.cos(x)
assert g.is_anti(sp.exp(sp.sin(x)), fa)

fb = x * sp.sin(3 * x)
Fb = -x * sp.cos(3 * x) / 3 + sp.sin(3 * x) / 9
assert g.is_anti(Fb, fb)

fc = 1 / (x**2 - 4)
assert sp.apart(fc, x) == R(1, 4) / (x - 2) - R(1, 4) / (x + 2)
Fc = R(1, 4) * L(x - 2) - R(1, 4) * L(x + 2)
assert g.is_anti(Fc, fc)
assert sp.diff(x**2 - 4, x) == 2 * x               # t = x^2-4 would need an x in the numerator: there is none

# ---------------------------------------------------------------- exam 19B-A-Q3b
Q = BANK["19B-A-Q3b"]
assert Q.get("correctId") is None and "\\arcsin x" in Q["question"]
assert "x\\arcsinx+\\sqrt{1-x^2}+C" in Q["solution"].replace(" ", "")
assert sp.simplify(sp.diff(sp.asin(x), x) - 1 / sp.sqrt(1 - x**2)) == 0
t = sp.Symbol("t", positive=True)
# ∫ x/sqrt(1-x^2) dx with t = 1-x^2, dt = -2x dx  ->  -1/2 ∫ t^{-1/2} dt = -sqrt(t)
assert sp.integrate(-t**R(-1, 2) / 2, t) == -sp.sqrt(t)
assert g.is_anti(-sp.sqrt(1 - x**2), x / sp.sqrt(1 - x**2))
F = x * sp.asin(x) + sp.sqrt(1 - x**2)
for v in (R(-9, 10), R(-1, 3), R(1, 5), R(7, 10)):          # domain (-1, 1): check F' = arcsin numerically
    assert abs(sp.N((sp.diff(F, x) - sp.asin(x)).subs(x, v))) < 1e-12

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו כל רמה אמרה לכם מראש באיזו שיטה להשתמש. במבחן אף אחד לא אומר."),
    P("בסרטון הזה נלמד להסתכל על אינטגרל ולבחור שיטה אחת נכונה, ולדעת למה האחרות נכשלות."),
    P("ובסוף נפתור אינטגרל ממבחן שדורש שתי שיטות, אחת אחרי השנייה.", hold=0.4),
], stage='<div class="kicker">N07 · בחירת שיטת אינטגרציה</div><h1>איזו שיטה?</h1>'
         '<p>להסתכל על אינטגרל ולבחור שיטה אחת נכונה, ולדעת למה האחרות נכשלות.</p>',
   layout="title")

idea = Scene("idea", "שלוש שאלות", [
    P("לפני שכותבים שורה אחת, שואלים שלוש שאלות, לפי הסדר."),
    P("ראשונה: יש פנימית שהנגזרת שלה נמצאת באינטגרנד, עד כדי מספר? אם כן, הצבה.", do=show("q-1")),
    P("שנייה: יש מכפלה של שני סוגים שונים, כמו פולינום וסינוס, או לָן? אם כן, בחלקים.", do=show("q-2")),
    P("שלישית: זה שבר של שני פולינומים? אם כן, חלוקה ושברים חלקיים.", do=show("q-3")),
    P("המלכודת: לנסות שיטה לפי תחושה. בודקים בשנייה אם הנגזרת של הפנימית באמת שם. אם לא, לא מציבים.",
      do=show("q-t"), hold=0.4),
], stage='<div class="iv-col" style="gap:22px">'
         + g.tag("t-1", "הצבה", "sub", hidden=False) + g.tag("t-2", "בחלקים", "parts", hidden=False)
         + g.tag("t-3", "שברים", "frac", hidden=False) + "</div>",
   panel=st.card("q-1", "ex", "1. פנימית + הנגזרת שלה? ← <b>הצבה</b>")
         + st.card("q-2", "ex", "2. מכפלה של סוגים שונים, או $\\ln$, $\\arctan$? ← <b>בחלקים</b>")
         + st.card("q-3", "ex", "3. פולינום חלקי פולינום? ← <b>שברים</b>")
         + st.card("q-t", "trap", "⚠️ לא מציבים בלי שהנגזרת של הפנימית נמצאת"))

ROWS = [("$\\int\\cos\,x\\,e^{\\sin\,x}dx$", "הצבה", "$(\\sin\,x)'=\\cos\,x$ נמצא. בחלקים: ל-$e^{\\sin\,x}$ אין אינטגרל"),
        ("$\\int x\\sin\,3x\\,dx$", "בחלקים", "אין פנימית שנגזרתה כאן. $u=x$ נגזר לאחת"),
        ("$\\int\\dfrac{dx}{x^2-4}$", "שברים", "הצבה $t=x^2-4$ דורשת $x$ במונה, ואין")]

three = Scene("three", "שלוש דוגמאות", [
    P("שלוש דוגמאות קצרות, אחת לכל שיטה.", do=show("m-r0", "m-r1", "m-r2")),
    P("ראשונה: קוסינוס אִקְס, כפול אִי בחזקת סינוס אִקְס. הפנימית היא סינוס, והנגזרת שלה, קוסינוס, יושבת לידה.",
      do=show("m-m0")),
    P("ולמה לא בחלקים? כי לאִי בחזקת סינוס אִקְס אין אינטגרל בטבלה, אז הוא לא יכול להיות דִּי וִי.", do=show("m-w0")),
    P("עם טִי שווה סינוס אִקְס נשאר אינטגרל של אִי בחזקת טִי. התשובה: אִי בחזקת סינוס אִקְס.", do=show("s-0")),
    P("שנייה: אִקְס כפול סינוס של שלוש אִקְס. פולינום כפול סינוס, ואין פנימית שהנגזרת שלה אִקְס.",
      do=show("m-m1", "m-w1")),
    P("בחלקים, עם יוּ שווה אִקְס: מינוס אִקְס קוסינוס שלוש אִקְס חלקי שלוש, ועוד סינוס שלוש אִקְס חלקי תשע.",
      do=show("s-1")),
    P("שלישית: אחת חלקי אִקְס בריבוע פחות ארבע. הצבה של המכנה נכשלת, כי במונה אין את הנגזרת שתיים אִקְס.",
      do=show("m-m2", "m-w2")),
    P("זה שבר של פולינומים: המכנה מתפרק לאִקְס פחות שתיים כפול אִקְס ועוד שתיים, וכל שבר נותן לָן.",
      do=show("s-2")),
    P("שימו לב לשלישית: היא נראית כמו אחת חלקי אִקְס בריבוע ועוד ארבע, שנותן ארקטנגנס. אבל הסימן משנה הכול.",
      do=show("m-t"), hold=0.4),
], stage=g.methods("m", ROWS, size=32)
         + w.eqs("s", ["$e^{\\sin\,x}+C$",
                        "$-\\dfrac{x\\cos\,3x}{3}+\\dfrac{\\sin\,3x}{9}+C$",
                        "$\\dfrac14\\ln|x-2|-\\dfrac14\\ln|x+2|+C$"], size=34, gap=8),
   panel=st.card("m-t", "trap", "⚠️ $x^2-4$ מתפרק ← $\\ln$. ‏$x^2+4$ לא מתפרק ← $\\arctan$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: $\\int\\arcsin\,x\\,dx$.", say="ועכשיו שאלה ממבחן: האינטגרל של ארקסינוס אִקְס."),
    P("נעבור על השאלות. הצבה? אין כאן שום נגזרת של פנימית. שבר? גם לא.", do=show("e-q")),
    P("אבל ארקסינוס הוא כמו ארקטנגנס: אין לו שורה בטבלה, ויש לו נגזרת פשוטה. לכן בחלקים, והוא יוּ.",
      do=show("e-m")),
    P("יוּ הוא ארקסינוס, והנגזרת שלו היא אחת חלקי שורש של אחת פחות אִקְס בריבוע.", do=show("c-u", "c-du")),
    P("וכשהוא לבד, דִּי וִי הוא דִּי אִקְס, ווִי הוא אִקְס.", do=show("c-dv", "c-v")),
    P("בנוסחה: אִקְס ארקסינוס אִקְס, פחות האינטגרל של אִקְס חלקי שורש של אחת פחות אִקְס בריבוע.", do=show("e-0")),
    P("ועכשיו שאלה חדשה על האינטגרל שנשאר. יש בו פנימית, אחת פחות אִקְס בריבוע, והנגזרת שלה היא מינוס שתיים אִקְס.",
      do=show("e-1")),
    P("ואִקְס נמצא במונה. אז עכשיו זו הצבה: אִקְס דִּי אִקְס שווה מינוס חצי דִּי טִי.", do=show("d-0", "d-1")),
    P("נשאר מינוס חצי כפול האינטגרל של טִי בחזקת מינוס חצי, שזה מינוס שורש טִי.", do=show("e-2")),
    P("והמינוס שלפני האינטגרל הופך אותו לפלוס: אִקְס ארקסינוס אִקְס, ועוד שורש של אחת פחות אִקְס בריבוע. כמו בפתרון הרשמי.",
      do=show("e-3", "e-ok")),
    P("הלקח: שאלת השיטה נשאלת מחדש על כל אינטגרל שנשאר באמצע הדרך.", do=show("e-r"), hold=0.5),
], stage=g.parts("c", "$\\arcsin\,x$", "$dx$", "$\\dfrac{dx}{\\sqrt{1-x^2}}$", "$x$", size=32)
         + w.eqs("e", ["$=x\\arcsin\,x-\\int\\dfrac{x\\,dx}{\\sqrt{1-x^2}}$",
                        "$\\left(1-x^2\\right)'=-2x$",
                        "$\\int\\dfrac{x\\,dx}{\\sqrt{1-x^2}}=-\\dfrac12\\int t^{-1/2}dt=-\\sqrt{t}$",
                        "$=x\\arcsin\,x+\\sqrt{1-x^2}+C$"], size=34, gap=8)
         + g.tag("e-ok", "✓ כמו בפתרון הרשמי"),
   panel=w.stem(Q["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\arcsin\,x\\,dx$</span>.")
         + g.subst("d", ["$t=1-x^2$", "$x\\,dx=-\\dfrac12\\,dt$"], size=30)
         + g.tag("e-q", "הצבה ✗ · שברים ✗", "bad")
         + g.tag("e-m", "בחלקים: $u=\\arcsin\,x$", "parts")
         + st.card("e-r", "rule", "🔑 על כל אינטגרל שנשאר, בוחרים שיטה מחדש"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: פנימית והנגזרת שלה? הצבה.", do=show("r-1")),
    P("מכפלה של סוגים שונים, או לָן, ארקטנגנס וארקסינוס? בחלקים.", do=show("r-2")),
    P("פולינום חלקי פולינום? חלוקה ושברים חלקיים.", do=show("r-3")),
    P("ועל כל אינטגרל שנשאר באמצע, שואלים שוב. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col" style="gap:22px">'
         + g.tag("rt-1", "הצבה", "sub", hidden=False) + g.tag("rt-2", "בחלקים", "parts", hidden=False)
         + g.tag("rt-3", "שברים", "frac", hidden=False) + "</div>",
   panel=st.card("r-1", "rule", "🔑 פנימית + נגזרתה ← הצבה")
         + st.card("r-2", "rule", "🔑 מכפלה, $\\ln$, $\\arctan$, $\\arcsin$ ← בחלקים")
         + st.card("r-3", "rule", "🔑 פולינום חלקי פולינום ← שברים")
         + st.card("r-4", "trap", "⚠️ שואלים מחדש על כל אינטגרל שנשאר"))

VIDEO = Video("N07", "integration", "איזו שיטה? בחירה בין הצבה, חלקים ושברים", [title, idea, three, exam, recap],
              bank={"19B-A-Q3b": None})
