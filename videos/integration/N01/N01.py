# -*- coding: utf-8 -*-
"""N01 · הטבלה ופנימית לינארית — video script (build: tools/video/vid.py N01).

Source: courses/integration/C01.js (lesson + goal). Exam anchor: 23B-B-Q5b, the integral of
(e^{-x}-e^x)/(e^{-x}+e^x): the numerator is minus the derivative of the denominator (open question, bank key None,
no guided quiz uses it). The official answer x - ln(1+e^{2x}) is shown to equal -ln(e^{-x}+e^x).
Avoided on purpose: every C01 quiz integral (cos 3x, e^{2x+1}, 1/(3x-2), 2x/(x²+5), 1/(4x+1), 1/(x²+9)); the table
row 1/(a²+x²) with a general a is NOT shown (plugging a=3 answers C01-Q6), only 1/(1+x²) = arctan x.
Worked examples: sin(4x-1) (linear inner function, divide by 4) and e^x/(e^x+2), e^x/(3e^x+2) (numerator = the
denominator's derivative, then up to a constant). Every antiderivative is asserted by differentiation.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = g.X
E = sp.exp

# ---------------------------------------------------------------- example 1: sin(4x-1)
F1 = -sp.cos(4 * x - 1) / 4
assert g.is_anti(F1, sp.sin(4 * x - 1))
assert not g.is_anti(-sp.cos(4 * x - 1), sp.sin(4 * x - 1))                     # without the 1/4: 4 times too big
assert sp.simplify(sp.diff(-sp.cos(4 * x - 1), x) - 4 * sp.sin(4 * x - 1)) == 0

# ---------------------------------------------------------------- example 2: e^x/(e^x+2), e^x/(3e^x+2)
D2 = E(x) + 2
assert sp.diff(D2, x) == E(x)
assert g.is_anti(sp.log(D2), E(x) / D2)
D3 = 3 * E(x) + 2
assert sp.diff(D3, x) == 3 * E(x)
assert g.is_anti(sp.log(D3) / 3, E(x) / D3)
assert not g.is_anti(sp.log(D3), E(x) / D3)

# ---------------------------------------------------------------- exam 23B-B-Q5b
Q = BANK["23B-B-Q5b"]
assert Q.get("correctId") is None and "e^{-x}-e^x" in Q["question"]
assert "x-\\ln\\left(1+e^{2x}\\right)+C" in Q["solution"].replace(" ", "")
N = E(-x) - E(x)
D = E(-x) + E(x)
assert sp.simplify(sp.diff(D, x) + N) == 0                    # the numerator is MINUS the denominator's derivative
F3 = -sp.log(D)
assert g.is_anti(F3, N / D)
OFF = x - sp.log(1 + E(2 * x))
assert g.is_anti(OFF, N / D)
assert all(abs(float((F3 - OFF).subs(x, v))) < 1e-12 for v in (-3, -0.7, 0, 1.3, 4))   # the same function, C = 0
assert not g.is_anti(sp.log(D), N / D)                        # the sign trap

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד את הכלי שכל שיטת אינטגרציה נגמרת בו: הטבלה."),
    P("נראה מה קורה כשבמקום אִקְס יש ביטוי לינארי, ומה עושים כשהמונה הוא נגזרת המכנה."),
    P("ובסוף נפתור אינטגרל אמיתי ממבחן.", hold=0.4),
], stage='<div class="kicker">N01 · בחירת שיטת אינטגרציה</div><h1>הטבלה ופנימית לינארית</h1>'
         '<p>לפתור אינטגרלים שהם שורה בטבלה, כולל פנימית לינארית ומונה שהוא נגזרת המכנה.</p>',
   layout="title")

TABLE = ["$\\int x^{\\alpha}dx=\\dfrac{x^{\\alpha+1}}{\\alpha+1}+C\\quad(\\alpha\\neq-1)$",
         "$\\int\\dfrac{dx}{x}=\\ln|x|+C$",
         "$\\int e^{x}dx=e^{x}+C$",
         "$\\int\\sin\,x\\,dx=-\\cos\,x+C$",
         "$\\int\\cos\,x\\,dx=\\sin\,x+C$",
         "$\\int\\dfrac{dx}{1+x^2}=\\arctan\,x+C$"]

table = Scene("table", "הטבלה", [
    P("כל אינטגרל בקורס הזה, בסוף, חוזר לשורה אחת בטבלה קצרה. אז קודם כול, הטבלה."),
    P("חזקה: מעלים את החזקה באחת ומחלקים בחזקה החדשה. זה עובד לכל חזקה חוץ ממינוס אחת.", do=show("t-0")),
    P("ובמינוס אחת, כלומר אחת חלקי אִקְס, התשובה היא לָן של הערך המוחלט של אִקְס.", do=show("t-1")),
    P("אִי בחזקת אִקְס נשאר כמו שהוא.", do=show("t-2")),
    P("האינטגרל של סינוס הוא **מינוס** קוסינוס, ושל קוסינוס הוא סינוס.", do=show("t-3", "t-4")),
    P("ואחת חלקי אחת ועוד אִקְס בריבוע נותן ארקטנגנס.", do=show("t-5")),
    P("איך בודקים תשובה? גוזרים אותה. אם חזר האינטגרנד, התשובה נכונה.", do=show("t-r")),
    P("ולא לשכוח את פלוס סִי: לפונקציה יש אינסוף פונקציות קדומות, שנבדלות בקבוע.", do=show("t-c"), hold=0.4),
], stage=w.eqs("t", TABLE, size=40, gap=18),
   panel=st.card("t-r", "rule", "🔑 בדיקה: גוזרים את התשובה ומקבלים בחזרה את האינטגרנד")
         + st.card("t-c", "trap", "⚠️ תמיד $+C$"))

lin = Scene("lin", "פנימית לינארית", [
    P("עכשיו נניח שבמקום אִקְס מופיע ביטוי לינארי: אֵיי אִקְס ועוד בִּי."),
    P("הכלל: לוקחים את אותה שורה מהטבלה, ומחלקים במקדם של אִקְס.", do=show("l-0")),
    P("למה? כי כשגוזרים את התשובה, כלל השרשרת מכפיל במקדם הזה.", do=show("l-1")),
    P("והחלוקה מבטלת את ההכפלה. זה כל הסוד.", do=show("l-2")),
    P("שימו לב: מחלקים במקדם של אִקְס, לא בכל הביטוי הפנימי.", do=show("l-t")),
    P("והכלל הזה עובד **רק** כשהפנימית לינארית. אִקְס בריבוע בפנים זה כבר סיפור אחר, של הצבה.",
      do=show("l-n"), hold=0.4),
], stage=w.eqs("l", ["$\\int g(ax+b)\\,dx=\\dfrac{1}{a}\\,G(ax+b)+C$",
                      "$\\left(G(ax+b)\\right)'=a\\cdot g(ax+b)$",
                      "$\\left(\\dfrac1a\\,G(ax+b)\\right)'=g(ax+b)\\ \\checkmark$"], size=44, gap=30),
   panel=st.card("l-t", "trap", "⚠️ מחלקים ב-$a$, לא ב-$ax+b$")
         + st.card("l-n", "plain", "רק לפנימית לינארית. פנימית כמו $x^2$: הצבה (רמה הבאה)."))

ex1 = Scene("ex1", "דוגמה: סינוס", [
    P("דוגמה: $\\int\\sin(4x-1)\\,dx$.",
      say="דוגמה: האינטגרל של סינוס של ארבע אִקְס פחות אחת, דִּי אִקְס.", do=show("a-0")),
    P("בטבלה, האינטגרל של סינוס הוא מינוס קוסינוס.", do=show("a-1")),
    P("הפנימית היא ארבע אִקְס פחות אחת. היא לינארית, והמקדם של אִקְס הוא ארבע.", do=show("a-2")),
    P("ולכן מחלקים בארבע: מינוס רבע, קוסינוס של ארבע אִקְס פחות אחת, ועוד סִי.", do=show("a-3")),
    P("בדיקה: גוזרים. הנגזרת של מינוס קוסינוס היא סינוס, והפנימית מוסיפה כפול ארבע.", do=show("a-4")),
    P("רבע כפול ארבע זה אחת, וחזרנו בדיוק לסינוס של ארבע אִקְס פחות אחת.", do=show("a-ok")),
    P("מי ששוכח את הרבע מקבל בגזירה פי ארבע מהאינטגרנד. הבדיקה תופסת את זה מיד.", do=show("a-t"), hold=0.4),
], stage=w.eqs("a", ["$\\int\\sin(4x-1)\\,dx$",
                      "$\\int\\sin\,u\\,du=-\\cos\,u$",
                      "$u=4x-1,\\quad a=4$",
                      "$=-\\dfrac14\\cos(4x-1)+C$",
                      "$\\left(-\\dfrac14\\cos(4x-1)\\right)'=\\dfrac14\\cdot4\\sin(4x-1)$"], size=42, gap=22)
         + g.tag("a-ok", "✓ חזר האינטגרנד"),
   panel=st.card("a-t", "trap", "⚠️ בלי ה-$\\frac14$: הנגזרת יוצאת $4\\sin(4x-1)$"))

ex2 = Scene("ex2", "מונה = נגזרת המכנה", [
    P("שורה נוספת, אולי החשובה ביותר: מונה שהוא בדיוק הנגזרת של המכנה.", do=show("f-0")),
    P("האינטגרל הוא לָן של הערך המוחלט של המכנה. בגזירה, כלל השרשרת מחזיר את המונה.", do=show("f-r")),
    P("דוגמה: $\\int\\frac{e^x}{e^x+2}dx$.",
      say="דוגמה: האינטגרל של אִי בחזקת אִקְס, חלקי אִי בחזקת אִקְס ועוד שתיים.", do=show("b-0")),
    P("הנגזרת של המכנה היא אִי בחזקת אִקְס, וזה בדיוק המונה.", do=show("b-1")),
    P("ולכן התשובה: לָן של אִי בחזקת אִקְס ועוד שתיים. בלי ערך מוחלט, כי המכנה תמיד חיובי.",
      do=show("b-2")),
    P("ומה אם המונה הוא נגזרת המכנה עד כדי קבוע? למשל שלוש אִי בחזקת אִקְס ועוד שתיים במכנה.",
      do=show("b-3")),
    P("הנגזרת של המכנה היא שלוש אִי בחזקת אִקְס, ובמונה חסרה השלוש.", do=show("b-4")),
    P("כופלים ומחלקים בשלוש. השליש יוצא החוצה, והתשובה היא שליש לָן של המכנה.", do=show("b-5")),
    P("אבל רק מספר אפשר להוציא החוצה. אם חסר אִקְס, הכלל הזה לא עובד.", do=show("f-t"), hold=0.4),
], stage=w.eqs("b", ["$\\int\\dfrac{e^x}{e^x+2}\\,dx$",
                      "$\\left(e^x+2\\right)'=e^x$",
                      "$=\\ln\\left(e^x+2\\right)+C$",
                      "$\\int\\dfrac{e^x}{3e^x+2}\\,dx$",
                      "$\\left(3e^x+2\\right)'=3e^x$",
                      "$=\\dfrac13\\int\\dfrac{3e^x}{3e^x+2}\\,dx=\\dfrac13\\ln\\left(3e^x+2\\right)+C$"], size=38, gap=16),
   panel=w.eqs("f", ["$\\int\\dfrac{f'(x)}{f(x)}\\,dx=\\ln|f(x)|+C$"], size=40)
         + st.card("f-r", "rule", "🔑 מונה = נגזרת המכנה ← לָן של המכנה")
         + st.card("f-t", "trap", "⚠️ מוציאים החוצה רק קבוע, לא $x$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן. חשבו את האינטגרל של השבר הזה.",
      say="ועכשיו שאלה ממבחן. חשבו את האינטגרל של השבר הזה."),
    P("לפני שמתחילים לחשב, מסתכלים על המכנה וגוזרים אותו."),
    P("הנגזרת של אִי בחזקת מינוס אִקְס היא **מינוס** אִי בחזקת מינוס אִקְס. ושל אִי בחזקת אִקְס, היא עצמה.",
      do=show("e-0")),
    P("עכשיו משווים למונה. המונה הוא בדיוק הנגזרת של המכנה, אבל עם סימן הפוך.", do=show("e-1")),
    P("ולכן האינטגרנד הוא מינוס נגזרת המכנה חלקי המכנה. זו השורה של הלָן, עם מינוס בחוץ.", do=show("e-2")),
    P("התשובה: מינוס לָן של אִי בחזקת מינוס אִקְס ועוד אִי בחזקת אִקְס, ועוד סִי.", do=show("e-3")),
    P("בלי ערך מוחלט: סכום של שתי חזקות של אִי הוא תמיד חיובי.", do=show("e-4")),
    P("המלכודת: לשכוח את המינוס ולכתוב לָן של המכנה. בגזירה יוצא האינטגרנד עם סימן הפוך.", do=show("e-t")),
    P("בפתרון הרשמי כתוב אִקְס פחות לָן של אחת ועוד אִי בחזקת שתיים אִקְס. זה נראה אחרת.", do=show("e-5")),
    P("אבל מוציאים מהמכנה את אִי בחזקת מינוס אִקְס, ומקבלים בדיוק את אותה פונקציה.", do=show("e-6")),
    P("כך שבשורה אחת מהטבלה, בלי שום הצבה, פתרנו שאלה של עשר נקודות.", do=show("e-ok"), hold=0.5),
], stage=w.eqs("e", ["$\\left(e^{-x}+e^{x}\\right)'=-e^{-x}+e^{x}$",
                      "$e^{-x}-e^{x}=-\\left(e^{-x}+e^{x}\\right)'$",
                      "$\\dfrac{e^{-x}-e^{x}}{e^{-x}+e^{x}}=-\\dfrac{\\left(e^{-x}+e^{x}\\right)'}{e^{-x}+e^{x}}$",
                      "$\\int\\dfrac{e^{-x}-e^{x}}{e^{-x}+e^{x}}\\,dx=-\\ln\\left(e^{-x}+e^{x}\\right)+C$",
                      "$e^{-x}+e^{x}&gt;0$",
                      "$x-\\ln\\left(1+e^{2x}\\right)+C$",
                      "$-\\ln\\left(e^{-x}\\left(1+e^{2x}\\right)\\right)=x-\\ln\\left(1+e^{2x}\\right)$"],
                size=34, gap=14)
         + g.tag("e-ok", "✓ אותה תשובה"),
   panel=w.stem(Q["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\dfrac{e^{-x}-e^x}{e^{-x}+e^x}\\,dx$</span>.")
         + st.card("e-t", "trap", "⚠️ המונה הוא <b>מינוס</b> נגזרת המכנה: התשובה $-\\ln(\\dots)$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל אינטגרל בקורס חוזר בסוף לשורה בטבלה.", do=show("r-1")),
    P("פנימית לינארית: אותה שורה, חלקי המקדם של אִקְס.", do=show("r-2")),
    P("מונה שהוא נגזרת המכנה: לָן של המכנה. וקבוע שחסר, מוציאים החוצה.", do=show("r-3")),
    P("ובסוף תמיד גוזרים ובודקים, ולא שוכחים פלוס סִי. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$\\int g(ax+b)\\,dx=\\dfrac1a\\,G(ax+b)+C$",
                       "$\\int\\dfrac{f'}{f}\\,dx=\\ln|f|+C$"], size=48, gap=50, shown=2),
   panel=st.card("r-1", "rule", "🔑 הכול חוזר לטבלה")
         + st.card("r-2", "rule", "🔑 פנימית לינארית: חלקי $a$")
         + st.card("r-3", "rule", "🔑 מונה = נגזרת המכנה: $\\ln$ של המכנה")
         + st.card("r-4", "trap", "⚠️ גוזרים לבדיקה, ו-$+C$"))

VIDEO = Video("N01", "integration", "הטבלה ופנימית לינארית", [title, table, lin, ex1, ex2, exam, recap],
              bank={"23B-B-Q5b": None})
