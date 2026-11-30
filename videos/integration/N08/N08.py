# -*- coding: utf-8 -*-
"""N08 · הצבות מיוחדות: eˣ, √x, טריגונומטריה — video script (build: tools/video/vid.py N08).

Source: courses/integration/C08.js (lesson + goal). Exam anchor: 20A-A-Q5b, the integral of
1/(⁴√(x³)(√x+2⁴√x)) (x = t⁴, then partial fractions; open question, bank key None, no guided quiz uses it).
Not used: 22B-B-Q2b (tan(x/2)): its dx = 2dt/(1+t²) answers C08-Q5 (the coefficient c = 2), so the universal
substitution is only named here, without its formulas; 23B-B-Q2a and 22A-A-Q2b are twins of C08 quiz items.
Avoided on purpose: every C08 quiz integral (1/(e^x+1), e^{√x}, sin x/(1+cos²x), 1/(2+cos x), x·arctan(x²)) and
x/(x+1) (C05 quiz): the planned examples 1/(1+√x) and e^{2x}/(e^x+1) both reduce to t/(t+1), so they were replaced.
Worked examples: √x/(x+1) (t = √x, ends in arctan) and e^{2x}/(e^x+3) (t = e^x, ends in t/(t+3)).
Every substitution and antiderivative is asserted with sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = sp.Symbol("x", positive=True)
t = sp.Symbol("t", positive=True)
R = sp.Rational

# ---------------------------------------------------------------- example 1: sqrt(x)/(x+1), t = sqrt(x)
f1 = sp.sqrt(x) / (x + 1)
# x = t^2, dx = 2t dt: the integrand becomes 2t^2/(t^2+1)
assert sp.simplify(f1.subs(x, t**2) * sp.diff(t**2, t) - 2 * t**2 / (t**2 + 1)) == 0
assert sp.simplify(2 * t**2 / (t**2 + 1) - (2 - 2 / (t**2 + 1))) == 0
F1 = 2 * sp.sqrt(x) - 2 * sp.atan(sp.sqrt(x))
assert g.is_anti(F1, f1, x)

# ---------------------------------------------------------------- example 2: e^{2x}/(e^x+3), t = e^x
f2 = sp.exp(2 * x) / (sp.exp(x) + 3)
# x = ln t, dx = dt/t: the integrand becomes t/(t+3)
assert sp.simplify(f2.subs(x, sp.log(t)) * sp.diff(sp.log(t), t) - t / (t + 3)) == 0
assert sp.simplify(t / (t + 3) - (1 - 3 / (t + 3))) == 0
F2 = sp.exp(x) - 3 * sp.log(sp.exp(x) + 3)
assert g.is_anti(F2, f2, x)

# ---------------------------------------------------------------- exam 20A-A-Q5b
Q = BANK["20A-A-Q5b"]
assert Q.get("correctId") is None and "\\sqrt[4]{x^3}" in Q["question"]
assert "\\frac12\\lnx-2\\ln\\left(\\sqrt[4]{x}+2\\right)+C" in Q["solution"].replace(" ", "")
f3 = 1 / (x**R(3, 4) * (sp.sqrt(x) + 2 * x**R(1, 4)))
sub = f3.subs(x, t**4) * sp.diff(t**4, t)
assert sp.simplify(sub - 4 / (t * (t + 2))) == 0
assert sp.apart(4 / (t * (t + 2)), t) == 2 / t - 2 / (t + 2)
F3 = sp.log(x) / 2 - 2 * sp.log(x**R(1, 4) + 2)
assert g.is_anti(F3, f3, x)
assert sp.simplify(2 * sp.log(x**R(1, 4)) - sp.log(x) / 2) == 0

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד הצבות מיוחדות: הצבות שהופכות אינטגרל מסובך לשבר של פולינומים."),
    P("נחליף שורש, ונחליף אִי בחזקת אִקְס, ונמשיך עד הסוף בשיטות שכבר מכירים."),
    P("ובסוף נפתור אינטגרל ממבחן עם שורש רביעי.", hold=0.4),
], stage='<div class="kicker">N08 · בחירת שיטת אינטגרציה</div><h1>הצבות מיוחדות: eˣ, √x, טריגונומטריה</h1>'
         '<p>להחליף $e^x$, שורש או $\\tan(x/2)$ כך שהאינטגרל יהפוך לרציונלי, ולהמשיך עד הסוף.</p>',
   layout="title")

idea = Scene("idea", "הרעיון", [
    P("ברמה של ההצבה הרגילה חיפשנו פנימית שהנגזרת שלה כבר נמצאת. כאן היא לא נמצאת."),
    P("המטרה אחרת: לבחור טִי כך שכל האינטגרל, כולל דִּי אִקְס, יהפוך לשבר של פולינומים בטִי.", do=show("i-r")),
    P("שורש של אִקְס: טִי שווה שורש אִקְס. אז אִקְס שווה טִי בריבוע, ודִּי אִקְס שווה שתיים טִי דִּי טִי.",
      do=show("s-0")),
    P("אִי בחזקת אִקְס: טִי שווה אִי בחזקת אִקְס. אז דִּי אִקְס שווה דִּי טִי חלקי טִי.", do=show("s-1")),
    P("ויש גם הצבה אוניברסלית לסינוס וקוסינוס: טִי שווה טנגנס של חצי אִקְס. היא תמיד עובדת, אבל מסורבלת.",
      do=show("s-2")),
    P("ולכן משתמשים בה רק כשאין הצבה פשוטה יותר.", do=show("i-t")),
    P("וכמו תמיד: אחרי ההצבה לא נשאר אף אִקְס. גם לא בתוך דִּי אִקְס.", hold=0.4),
], stage=g.subst("s", ["$\\sqrt{x}=t:\\quad x=t^2,\\quad dx=2t\\,dt$",
                       "$e^x=t:\\quad x=\\ln\,t,\\quad dx=\\dfrac{dt}{t}$",
                       "$\\sin\,x,\\ \\cos\,x:\\quad t=\\tan\\dfrac x2$"], size=40),
   panel=st.card("i-r", "rule", "🔑 בוחרים $t$ כך שהכול יהפוך לרציונלי ב-$t$")
         + st.card("i-t", "trap", "⚠️ $\\tan\\frac x2$ רק כשאין הצבה פשוטה יותר"))

ex1 = Scene("ex1", "הצבת שורש", [
    P("דוגמה: $\\int\\frac{\\sqrt x}{x+1}dx$.",
      say="דוגמה: האינטגרל של שורש אִקְס, חלקי אִקְס ועוד אחת.", do=show("a-0")),
    P("השורש מפריע. מציבים טִי שווה שורש אִקְס, כלומר אִקְס שווה טִי בריבוע.", do=show("p-0")),
    P("ודִּי אִקְס הוא שתיים טִי דִּי טִי. את זה אסור לשכוח.", do=show("p-1", "a-t")),
    P("מציבים הכול: טִי, חלקי טִי בריבוע ועוד אחת, כפול שתיים טִי. כלומר שתיים טִי בריבוע חלקי טִי בריבוע ועוד אחת.",
      do=show("a-1")),
    P("מונה ומכנה מאותה דרגה, ולכן מחלקים: שתיים, פחות שתיים חלקי טִי בריבוע ועוד אחת.", do=show("a-2")),
    P("עכשיו טבלה: שתיים טִי פחות שתיים ארקטנגנס טִי.", do=show("a-3")),
    P("ומחזירים את שורש אִקְס: שתיים שורש אִקְס, פחות שתיים ארקטנגנס של שורש אִקְס.", do=show("a-4"), hold=0.4),
], stage=g.subst("p", ["$t=\\sqrt{x},\\quad x=t^2$", "$dx=2t\\,dt$"], size=36)
         + w.eqs("a", ["$\\int\\dfrac{\\sqrt x}{x+1}\\,dx$",
                        "$=\\int\\dfrac{t}{t^2+1}\\cdot2t\\,dt=\\int\\dfrac{2t^2}{t^2+1}\\,dt$",
                        "$\\dfrac{2t^2}{t^2+1}=2-\\dfrac{2}{t^2+1}$",
                        "$=2t-2\\arctan\,t$",
                        "$=2\\sqrt{x}-2\\arctan\\sqrt{x}+C$"], size=36, gap=10),
   panel=st.card("a-t", "trap", "⚠️ $dx=2t\\,dt$, לא $dt$"))

ex2 = Scene("ex2", "הצבת eˣ", [
    P("דוגמה שנייה: $\\int\\frac{e^{2x}}{e^x+3}dx$.",
      say="דוגמה שנייה: האינטגרל של אִי בחזקת שתיים אִקְס, חלקי אִי בחזקת אִקְס ועוד שלוש.", do=show("b-0")),
    P("מציבים טִי שווה אִי בחזקת אִקְס. אז אִי בחזקת שתיים אִקְס הוא טִי בריבוע.", do=show("q-0")),
    P("ודִּי אִקְס הוא דִּי טִי חלקי טִי.", do=show("q-1")),
    P("מציבים: טִי בריבוע חלקי טִי ועוד שלוש, כפול אחת חלקי טִי. טִי אחד מצטמצם.", do=show("b-1")),
    P("נשאר טִי חלקי טִי ועוד שלוש. אותה דרגה, מחלקים: אחת פחות שלוש חלקי טִי ועוד שלוש.", do=show("b-2")),
    P("האינטגרל: טִי פחות שלוש לָן של טִי ועוד שלוש. ומחזירים: אִי בחזקת אִקְס פחות שלוש לָן של אִי בחזקת אִקְס ועוד שלוש.",
      do=show("b-3")),
    P("המלכודת: להחליף את אִי בחזקת אִקְס בטִי, ולהשאיר דִּי אִקְס. אז האינטגרל עדיין מעורבב.", do=show("b-t"),
      hold=0.4),
], stage=g.subst("q", ["$t=e^x,\\quad e^{2x}=t^2$", "$dx=\\dfrac{dt}{t}$"], size=36)
         + w.eqs("b", ["$\\int\\dfrac{e^{2x}}{e^x+3}\\,dx$",
                        "$=\\int\\dfrac{t^2}{t+3}\\cdot\\dfrac{dt}{t}=\\int\\dfrac{t}{t+3}\\,dt$",
                        "$\\dfrac{t}{t+3}=1-\\dfrac{3}{t+3}$",
                        "$=e^x-3\\ln\\left(e^x+3\\right)+C$"], size=36, gap=10),
   panel=st.card("b-t", "trap", "⚠️ מחליפים גם את $dx$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("ועכשיו שאלה ממבחן, עם שלושה שורשים שונים: שורש רביעי של אִקְס בשלישית, שורש של אִקְס, ושורש רביעי של אִקְס."),
    P("איזו הצבה תעלים את כולם? כל השורשים הם חזקות של שורש רביעי של אִקְס.", do=show("e-q")),
    P("ולכן טִי שווה שורש רביעי של אִקְס. אז אִקְס שווה טִי ברביעית, ודִּי אִקְס שווה ארבע טִי בשלישית דִּי טִי.",
      do=show("c-0", "c-1")),
    P("השורש הרביעי של אִקְס בשלישית הוא טִי בשלישית, ושורש אִקְס הוא טִי בריבוע.", do=show("c-2")),
    P("מציבים: ארבע טִי בשלישית במונה, וטִי בשלישית כפול טִי בריבוע ועוד שתיים טִי במכנה.", do=show("e-0")),
    P("טִי בשלישית מצטמצם, ומוציאים טִי מהסוגר: ארבע, חלקי טִי כפול טִי ועוד שתיים.", do=show("e-1")),
    P("שברים חלקיים: שתיים חלקי טִי, פחות שתיים חלקי טִי ועוד שתיים.", do=show("e-2")),
    P("האינטגרל: שתיים לָן טִי פחות שתיים לָן של טִי ועוד שתיים. בלי ערך מוחלט, כי טִי חיובי.", do=show("e-3")),
    P("מחזירים: שתיים לָן של שורש רביעי של אִקְס זה חצי לָן אִקְס. וזו התשובה הרשמית.", do=show("e-4", "e-ok")),
    P("המלכודת: להציב טִי שווה שורש אִקְס. אז השורש הרביעי נשאר, ולא קיבלנו שבר של פולינומים.", do=show("e-t"),
      hold=0.5),
], stage=g.subst("c", ["$t=\\sqrt[4]{x},\\quad x=t^4$", "$dx=4t^3\\,dt$", "$\\sqrt[4]{x^3}=t^3,\\quad \\sqrt{x}=t^2$"],
                 size=32)
         + w.eqs("e", ["$\\int\\dfrac{4t^3\\,dt}{t^3\\left(t^2+2t\\right)}$",
                        "$=4\\int\\dfrac{dt}{t(t+2)}$",
                        "$\\dfrac{4}{t(t+2)}=\\dfrac2t-\\dfrac{2}{t+2}$",
                        "$=2\\ln\,t-2\\ln(t+2)$",
                        "$=\\dfrac12\\ln\,x-2\\ln\\left(\\sqrt[4]{x}+2\\right)+C$"], size=32, gap=6)
         + g.tag("e-ok", "✓ כמו בפתרון הרשמי"),
   panel=w.stem(Q["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\dfrac{dx}{\\sqrt[4]{x^3}\\left(\\sqrt{x}+2\\sqrt[4]{x}\\right)}$</span>.")
         + g.tag("e-q", "כל השורשים = חזקות של $\\sqrt[4]{x}$", "sub")
         + st.card("e-t", "trap", "⚠️ $t=\\sqrt{x}$ משאיר את $\\sqrt[4]{x}$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בהצבה מיוחדת בוחרים טִי כך שהכול יהפוך לשבר של פולינומים.", do=show("r-1")),
    P("שורש: טִי הוא השורש, ובכמה שורשים בוחרים את השורש הקטן ביותר.", do=show("r-2")),
    P("אִי בחזקת אִקְס: טִי הוא אִי בחזקת אִקְס, ודִּי אִקְס הוא דִּי טִי חלקי טִי.", do=show("r-3")),
    P("וטנגנס של חצי אִקְס שומרים למקרה שאין ברירה. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=g.subst("rs", ["$\\sqrt{x}=t:\\ dx=2t\\,dt$", "$e^x=t:\\ dx=\\dfrac{dt}{t}$"], hidden=False, size=46),
   panel=st.card("r-1", "rule", "🔑 המטרה: שבר של פולינומים ב-$t$")
         + st.card("r-2", "rule", "🔑 כמה שורשים: $t$ = השורש הקטן ביותר")
         + st.card("r-3", "rule", "🔑 $e^x=t$, ‏$dx=\\frac{dt}{t}$")
         + st.card("r-4", "trap", "⚠️ $\\tan\\frac x2$ רק כשאין ברירה"))

VIDEO = Video("N08", "integration", "הצבות מיוחדות: eˣ, √x, טריגונומטריה", [title, idea, ex1, ex2, exam, recap],
              bank={"20A-A-Q5b": None})
