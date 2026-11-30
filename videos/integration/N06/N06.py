# -*- coding: utf-8 -*-
"""N06 · מכנה ריבועי, גורם כפול והשלמה לריבוע — video script (build: tools/video/vid.py N06).

Source: courses/integration/C06.js (lesson + goal). Exam anchor: 22B-B-Q6a, the integral of 1/((x+1)(x²+4x+5))
(open question, bank key None, no guided quiz uses it).
Avoided on purpose: every C06 quiz item (1/(x²+2x+5), 1/(x²+4x+3), (x+3)/(x²+1), 1/(x(x²+1)), the form of
x/((x-1)²(x²+4))) and the boss item x/((x+1)(x²+1)). The general formula ∫du/(u²+a²) = (1/a)arctan(u/a) is NOT shown
(plugging in answers C06-Q1): the arctan is reached by factoring out the constant and the linear-inner rule of N01.
Worked examples: 1/(x²+6x+13) (completing the square, Δ < 0) and 1/((x-1)²(x+1)) (a double factor, three constants).
Every decomposition and antiderivative is asserted with sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = g.X
R = sp.Rational
L = lambda e: sp.log(sp.Abs(e))
A_ = sp.atan

# ---------------------------------------------------------------- example 1: 1/(x^2+6x+13)
Q1 = x**2 + 6 * x + 13
assert sp.discriminant(Q1, x) == -16
assert sp.expand((x + 3)**2 + 4 - Q1) == 0
assert sp.simplify(4 * (((x + 3) / 2)**2 + 1) - Q1) == 0
F1 = A_((x + 3) / 2) / 2
assert g.is_anti(F1, 1 / Q1)

# ---------------------------------------------------------------- example 2: 1/((x-1)^2 (x+1))
f2 = 1 / ((x - 1)**2 * (x + 1))
a2, b2, c2 = R(-1, 4), R(1, 2), R(1, 4)
assert sp.simplify(a2 / (x - 1) + b2 / (x - 1)**2 + c2 / (x + 1) - f2) == 0
assert sp.apart(f2, x) == a2 / (x - 1) + b2 / (x - 1)**2 + c2 / (x + 1)
F2 = a2 * L(x - 1) - b2 / (x - 1) + c2 * L(x + 1)
assert g.is_anti(F2, f2)
# without the A/(x-1) term no constants fit: B/(x-1)^2 + C/(x+1) cannot equal f2
B_, C_ = sp.symbols("B C")
assert sp.solve(sp.Poly(sp.numer(sp.together(B_ / (x - 1)**2 + C_ / (x + 1) - f2)), x).coeffs(), [B_, C_]) == []

# ---------------------------------------------------------------- exam 22B-B-Q6a
Q = BANK["22B-B-Q6a"]
assert Q.get("correctId") is None and "(x+1)\\left(x^2+4x+5\\right)" in Q["question"]
sol = Q["solution"].replace(" ", "")
assert "\\frac{1}{2}\\ln|x+1|-\\frac{1}{4}\\ln\\left(x^2+4x+5\\right)-\\frac{1}{2}\\arctan(x+2)+C" in sol
Q3 = x**2 + 4 * x + 5
assert sp.discriminant(Q3, x) == -4
f3 = 1 / ((x + 1) * Q3)
A3, B3, C3 = R(1, 2), R(-1, 2), R(-3, 2)
assert sp.simplify(A3 / (x + 1) + (B3 * x + C3) / Q3 - f3) == 0
assert Q3.subs(x, -1) == 2                                       # x = -1: 1 = 2A
assert sp.expand((x + 3) - (R(1, 2) * (2 * x + 4) + 1)) == 0      # numerator = half the derivative + 1
assert sp.expand((x + 2)**2 + 1 - Q3) == 0
F3 = R(1, 2) * L(x + 1) - R(1, 4) * sp.log(Q3) - R(1, 2) * A_(x + 2)
assert g.is_anti(F3, f3)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נטפל בשברים שהמכנה שלהם לא מתפרק יפה לגורמים לינאריים שונים."),
    P("נשלים לריבוע כשהדיסקרימיננטה שלילית, ונכתוב נכון את הפירוק כשיש גורם כפול."),
    P("ובסוף נפתור שאלה ממבחן שמשלבת את הכול.", hold=0.4),
], stage='<div class="kicker">N06 · בחירת שיטת אינטגרציה</div><h1>מכנה ריבועי, גורם כפול והשלמה לריבוע</h1>'
         '<p>להשלים לריבוע כש-Δ שלילית, לפרק מונה מעל ריבועי, ולכתוב צורת פירוק נכונה לגורם כפול.</p>',
   layout="title")

idea = Scene("idea", "שלושה מקרים", [
    P("ברמה הקודמת המכנה התפרק לגורמים לינאריים שונים. עכשיו שלושה מקרים חדשים."),
    P("ראשון: גורם ריבועי שהדיסקרימיננטה שלו שלילית. הוא לא מתפרק, ומשלימים אותו לריבוע.", do=show("c-1")),
    P("מקבלים משהו בריבוע ועוד מספר חיובי, וזה מוביל לארקטנגנס.", do=show("i-0")),
    P("שני: מעל גורם ריבועי כזה, המונה בפירוק הוא לינארי: בִּי אִקְס ועוד סִי, ולא רק קבוע.", do=show("c-2", "i-1")),
    P("ומונה כזה מפצלים: חלק שהוא נגזרת המכנה ונותן לָן, וקבוע שנותן ארקטנגנס.", do=show("c-2b")),
    P("שלישי: גורם כפול, כמו אִקְס פחות אחת בריבוע. הוא מקבל **שני** שברים: אחד בחזקה ראשונה, ואחד בריבוע.",
      do=show("c-3", "i-2")),
    P("המלכודת: לכתוב רק את השבר עם הריבוע. אז אין קבועים שמתאימים, והפירוק נכשל.", do=show("c-t"), hold=0.4),
], stage=w.eqs("i", ["$x^2+px+q=(x+m)^2+k,\\quad k&gt;0$",
                      "$\\dfrac{Bx+C}{x^2+px+q}$",
                      "$\\dfrac{1}{(x-a)^2}\\ \\to\\ \\dfrac{A}{x-a}+\\dfrac{B}{(x-a)^2}$"], size=42, gap=40),
   panel=st.card("c-1", "ex", "1. $\\Delta&lt;0$: משלימים לריבוע ← $\\arctan$")
         + st.card("c-2", "ex", "2. מעל ריבועי: מונה $Bx+C$")
         + st.card("c-2b", "plain", "מפצלים: נגזרת המכנה ← $\\ln$, קבוע ← $\\arctan$")
         + st.card("c-3", "ex", "3. גורם כפול: שני שברים")
         + st.card("c-t", "trap", "⚠️ גורם כפול עם שבר אחד בלבד: הפירוק נכשל"))

ex1 = Scene("ex1", "השלמה לריבוע", [
    P("דוגמה: $\\int\\frac{dx}{x^2+6x+13}$.",
      say="דוגמה: האינטגרל של אחת, חלקי אִקְס בריבוע ועוד שש אִקְס ועוד שלוש עשרה.", do=show("a-0")),
    P("הדיסקרימיננטה: שלושים ושש פחות חמישים ושתיים, מינוס שש עשרה. שלילית, ולכן אין פירוק.", do=show("a-1")),
    P("משלימים לריבוע: חצי מהשש הוא שלוש. אִקְס ועוד שלוש בריבוע, ועוד ארבע.", do=show("a-2")),
    P("מוציאים את הארבע החוצה, ובפנים נשאר משהו בריבוע ועוד אחת.", do=show("a-3")),
    P("אחת חלקי משהו בריבוע ועוד אחת זה ארקטנגנס. והמשהו הוא אִקְס ועוד שלוש חלקי שתיים: פנימית לינארית.",
      do=show("a-4")),
    P("לכן מחלקים במקדם, חצי, כלומר כופלים בשתיים. רבע כפול שתיים נותן חצי.", do=show("a-5")),
    P("התשובה: חצי ארקטנגנס של אִקְס ועוד שלוש, חלקי שתיים. בגזירה חוזרים בדיוק לשבר.", do=show("a-ok"),
      hold=0.4),
], stage=w.eqs("a", ["$\\int\\dfrac{dx}{x^2+6x+13}$",
                      "$\\Delta=36-52=-16&lt;0$",
                      "$x^2+6x+13=(x+3)^2+4$",
                      "$=4\\left(\\left(\\dfrac{x+3}{2}\\right)^2+1\\right)$",
                      "$\\int\\dfrac{dx}{x^2+6x+13}=\\dfrac14\\int\\dfrac{dx}{\\left(\\frac{x+3}{2}\\right)^2+1}$",
                      "$=\\dfrac14\\cdot2\\arctan\\dfrac{x+3}{2}=\\dfrac12\\arctan\\dfrac{x+3}{2}+C$"], size=34, gap=10)
         + g.tag("a-ok", "✓ נבדק בגזירה"))

ex2 = Scene("ex2", "גורם כפול", [
    P("דוגמה שנייה: $\\int\\frac{dx}{(x-1)^2(x+1)}$.",
      say="דוגמה שנייה: האינטגרל של אחת, חלקי אִקְס פחות אחת בריבוע, כפול אִקְס ועוד אחת.", do=show("b-0")),
    P("לגורם הכפול שני שברים, ולגורם אִקְס ועוד אחת שבר אחד. שלושה קבועים.", do=show("b-1")),
    P("מכפילים במכנה ומקבלים שוויון של פולינומים.", do=show("b-2")),
    P("אִקְס שווה אחת: אחת שווה שתיים בִּי, בִּי חצי. אִקְס שווה מינוס אחת: אחת שווה ארבע סִי, סִי רבע.",
      do=show("b-3")),
    P("ואת אֵיי לא מקבלים מהצבה של שורש. משווים מקדמים של אִקְס בריבוע: אֵיי ועוד סִי שווה אפס. אֵיי מינוס רבע.",
      do=show("b-4")),
    P("עכשיו כל שבר בנפרד. השבר עם הריבוע הוא חזקה, לא לָן: אִקְס פחות אחת בחזקת מינוס שתיים.", do=show("b-5")),
    P("והתשובה: מינוס רבע לָן, פחות אחת חלקי שתיים כפול אִקְס פחות אחת, ועוד רבע לָן.", do=show("b-6")),
    P("שתי מלכודות: לשכוח את האיבר אֵיי, ולעשות לָן גם לשבר עם הריבוע.", do=show("b-t"), hold=0.4),
], stage=w.eqs("b", ["$\\int\\dfrac{dx}{(x-1)^2(x+1)}$",
                      "$\\dfrac{1}{(x-1)^2(x+1)}=\\dfrac{A}{x-1}+\\dfrac{B}{(x-1)^2}+\\dfrac{C}{x+1}$",
                      "$1=A(x-1)(x+1)+B(x+1)+C(x-1)^2$",
                      "$B=\\dfrac12,\\qquad C=\\dfrac14$",
                      "$x^2:\\ A+C=0,\\qquad A=-\\dfrac14$",
                      "$\\int\\dfrac{dx}{(x-1)^2}=-\\dfrac{1}{x-1}$",
                      "$=-\\dfrac14\\ln|x-1|-\\dfrac{1}{2(x-1)}+\\dfrac14\\ln|x+1|+C$"], size=32, gap=8),
   panel=st.card("b-t", "trap", "⚠️ חסר $\\frac{A}{x-1}$? הפירוק נכשל. ו-$\\frac{1}{(x-1)^2}$ הוא חזקה, לא $\\ln$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן: $\\int\\frac{dx}{(x+1)(x^2+4x+5)}$.",
      say="ועכשיו שאלה ממבחן: האינטגרל של אחת, חלקי אִקְס ועוד אחת, כפול אִקְס בריבוע ועוד ארבע אִקְס ועוד חמש."),
    P("לגורם הריבועי דיסקרימיננטה מינוס ארבע: לא מתפרק. ולכן מעליו בִּי אִקְס ועוד סִי.", do=show("e-0")),
    P("אִקְס שווה מינוס אחת מאפס את הסוגר השני: אחת שווה שתיים אֵיי, אֵיי חצי.", do=show("e-1")),
    P("ומשוואת מקדמים: אִקְס בריבוע נותן בִּי מינוס חצי, ואִקְס נותן סִי מינוס שלושה חצאים.", do=show("e-2")),
    P("השבר הריבועי: מינוס חצי, כפול אִקְס ועוד שלוש, חלקי המכנה. ומפצלים את המונה.", do=show("e-3")),
    P("אִקְס ועוד שלוש שווה חצי מהנגזרת של המכנה, שתיים אִקְס ועוד ארבע, ועוד אחת.", do=show("e-4")),
    P("חלק הנגזרת נותן מינוס רבע לָן של המכנה. בלי ערך מוחלט, כי המכנה חיובי.", do=show("e-5")),
    P("והקבוע: משלימים לריבוע, אִקְס ועוד שתיים בריבוע ועוד אחת, ומקבלים מינוס חצי ארקטנגנס של אִקְס ועוד שתיים.",
      do=show("e-6")),
    P("ועם השבר הלינארי: חצי לָן של ערך מוחלט של אִקְס ועוד אחת. בדיוק התשובה הרשמית.", do=show("e-7", "e-ok")),
    P("המלכודת: לשים רק קבוע מעל הגורם הריבועי. אז החלק עם הלָן פשוט נעלם.", do=show("e-t"), hold=0.5),
], stage=w.eqs("e", ["$\\dfrac{1}{(x+1)(x^2+4x+5)}=\\dfrac{A}{x+1}+\\dfrac{Bx+C}{x^2+4x+5}$",
                      "$A=\\dfrac12$",
                      "$B=-\\dfrac12,\\qquad C=-\\dfrac32$",
                      "$-\\dfrac12\\int\\dfrac{x+3}{x^2+4x+5}\\,dx$",
                      "$x+3=\\dfrac12(2x+4)+1$",
                      "$-\\dfrac14\\ln\\left(x^2+4x+5\\right)$",
                      "$-\\dfrac12\\int\\dfrac{dx}{(x+2)^2+1}=-\\dfrac12\\arctan(x+2)$",
                      "$=\\dfrac12\\ln|x+1|-\\dfrac14\\ln\\left(x^2+4x+5\\right)-\\dfrac12\\arctan(x+2)+C$"],
                size=30, gap=6)
         + g.tag("e-ok", "✓ כמו בפתרון הרשמי"),
   panel=w.stem(Q["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\dfrac{dx}{(x+1)\\left(x^2+4x+5\\right)}$</span>.")
         + st.card("e-t", "trap", "⚠️ מעל גורם ריבועי: $Bx+C$, לא רק קבוע"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: גורם ריבועי עם דיסקרימיננטה שלילית לא מתפרק. משלימים לריבוע ומגיעים לארקטנגנס.", do=show("r-1")),
    P("מעליו כותבים מונה לינארי, ומפצלים אותו לנגזרת המכנה ולקבוע.", do=show("r-2")),
    P("גורם כפול מקבל שני שברים, והשבר עם הריבוע הוא חזקה ולא לָן.", do=show("r-3")),
    P("ומה שלא יוצא מהצבת שורשים, יוצא מהשוואת מקדמים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$(x+m)^2+k\\ \\to\\ \\arctan$", "$\\dfrac{A}{x-a}+\\dfrac{B}{(x-a)^2}$"],
               size=48, gap=40, shown=2),
   panel=st.card("r-1", "rule", "🔑 $\\Delta&lt;0$: השלמה לריבוע ← $\\arctan$")
         + st.card("r-2", "rule", "🔑 מעל ריבועי: $Bx+C$ ← $\\ln$ + $\\arctan$")
         + st.card("r-3", "rule", "🔑 גורם כפול: שני שברים")
         + st.card("r-4", "rule", "🔑 חסר קבוע? משווים מקדמים"))

VIDEO = Video("N06", "integration", "מכנה ריבועי, גורם כפול והשלמה לריבוע", [title, idea, ex1, ex2, exam, recap],
              bank={"22B-B-Q6a": None})
