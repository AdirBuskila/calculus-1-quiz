# -*- coding: utf-8 -*-
"""N09 · מבחן מסכם: אינטגרלים ממבחנים — boss walkthrough (build: tools/video/vid.py N09).

Source: courses/integration/C09.js (boss: 24B-A-Q2a, 24B-A-Q5a, 24A-A-Q3b, 24A-B-Q5a, 20B-C-Q4a, none solved here).
Three exam integrals, one method each, none in app_config.quiz_ids():
  18B-A-Q5b  sin³x/cos⁴x            substitution t = cos x with sin²x = 1-t²
  17B-A-Q6b  ln(x+1)/√(x+1)         parts, u = ln(x+1)
  24B-B-Q2a  (x²+8)/(x⁴+4x²)        partial fractions with a double factor x² and a quadratic x²+4
The planned anchors 17A-A-Q5b and 23A-B-Q3b were dropped ON PURPOSE: both end in ∫dt/(t²+2t+5) (resp. a multiple of
∫dx/(x²+2x+5)), the C06 quiz integral itself (content twins). Also avoided: 19B-A-Q5b (= the boss's x/((x+1)(x²+1))),
the C02 quiz sin x/cos³x (its answer is not shown), every other quiz item of C01-C09. The general formula
∫du/(u²+a²) is not shown (C01-Q6); the arctan comes from factoring out 4 and the linear-inner rule.
Every antiderivative is asserted by differentiation; every official answer is matched in the bank's solution text.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

x = g.X
t = sp.Symbol("t", real=True)
R = sp.Rational

# ---------------------------------------------------------------- 18B-A-Q5b
Q1 = BANK["18B-A-Q5b"]
assert Q1.get("correctId") is None and "\\sin^3x}{\\cos^4x" in Q1["question"]
assert "\\frac{1}{3\\cos^3x}-\\frac{1}{\\cos x}+C" in Q1["solution"]
f1 = sp.sin(x)**3 / sp.cos(x)**4
# t = cos x, dt = -sin x dx, sin^2 = 1 - t^2:  integrand -> -(1-t^2)/t^4
assert sp.simplify((-(1 - t**2) / t**4).subs(t, sp.cos(x)) * (-sp.sin(x)) - f1) == 0
assert sp.expand(-(1 - t**2) / t**4) == -t**-4 + t**-2
assert sp.simplify(sp.integrate(-t**-4 + t**-2, t) - (1 / (3 * t**3) - 1 / t)) == 0
F1 = 1 / (3 * sp.cos(x)**3) - 1 / sp.cos(x)
assert g.is_anti(F1, f1)

# ---------------------------------------------------------------- 17B-A-Q6b
Q2 = BANK["17B-A-Q6b"]
assert Q2.get("correctId") is None and "\\ln(x+1)}{\\sqrt{x+1}" in Q2["question"]
assert "2\\sqrt{x+1}\\ln(x+1)-4\\sqrt{x+1}+C" in Q2["solution"].replace(" ", "")
xp = sp.Symbol("x", positive=True)
f2 = sp.log(xp + 1) / sp.sqrt(xp + 1)
V2 = 2 * sp.sqrt(xp + 1)
assert sp.simplify(sp.diff(V2, xp) - 1 / sp.sqrt(xp + 1)) == 0
assert sp.simplify(V2 / (xp + 1) - 2 / sp.sqrt(xp + 1)) == 0
F2 = 2 * sp.sqrt(xp + 1) * sp.log(xp + 1) - 4 * sp.sqrt(xp + 1)
assert g.is_anti(F2, f2, xp)

# ---------------------------------------------------------------- 24B-B-Q2a
Q3 = BANK["24B-B-Q2a"]
assert Q3.get("correctId") is None and "x^2+8" in Q3["question"]
sol3 = Q3["solution"].replace(" ", "")
assert "A=C=0" in sol3 and "B=2" in sol3 and "D=-1" in sol3
assert "-\\frac{2}{x}-\\frac{1}{2}\\arctan\\frac{x}{2}+c" in sol3
f3 = (x**2 + 8) / (x**4 + 4 * x**2)
assert sp.factor(x**4 + 4 * x**2) == x**2 * (x**2 + 4)
assert sp.apart(f3, x) == 2 / x**2 - 1 / (x**2 + 4)
assert f3.subs(x, -x) == f3                                # even: no odd terms A/x, Cx/(x^2+4)
assert sp.simplify(4 * ((x / 2)**2 + 1) - (x**2 + 4)) == 0
F3 = -2 / x - sp.atan(x / 2) / 2
assert g.is_anti(F3, f3)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של הקורס: אינטגרלים אמיתיים מהמבחנים."),
    P("נפתור שלושה, וכל אחד בשיטה אחרת: הצבה, בחלקים ושברים חלקיים."),
    P("בכל אחד נתחיל מאותה שאלה: איזו שיטה, ולמה.", hold=0.4),
], stage='<div class="kicker">N09 · בחירת שיטת אינטגרציה</div><h1>מבחן מסכם: אינטגרלים ממבחנים</h1>'
         '<p>לבחור שיטה ולהשלים אינטגרלים אמיתיים מהמבחנים, כל אחד בשיטה אחרת.</p>',
   layout="title")

q1 = Scene("q1", "שאלה 1: הצבה", [
    P("שאלה ראשונה: סינוס בשלישית אִקְס, חלקי קוסינוס ברביעית אִקְס."),
    P("איזו שיטה? הנגזרת של קוסינוס היא מינוס סינוס, וסינוס נמצא במונה. לכן הצבה: טִי שווה קוסינוס אִקְס.",
      do=show("a-m", "c-0")),
    P("אבל במונה יש סינוס בשלישית, ורק סינוס אחד הולך לדִּי טִי. מפרקים: סינוס בריבוע כפול סינוס.", do=show("a-0")),
    P("ואת סינוס בריבוע כותבים כאחת פחות קוסינוס בריבוע, כלומר אחת פחות טִי בריבוע. עכשיו לא נשאר אִקְס.",
      do=show("c-1", "c-2")),
    P("עם המינוס של דִּי טִי, נשאר מינוס האינטגרל של אחת פחות טִי בריבוע, חלקי טִי ברביעית.", do=show("a-1")),
    P("מפצלים לשתי חזקות: מינוס טִי בחזקת מינוס ארבע, ועוד טִי בחזקת מינוס שתיים.", do=show("a-2")),
    P("וכלל החזקה: אחת חלקי שלוש טִי בשלישית, פחות אחת חלקי טִי.", do=show("a-3")),
    P("מחזירים קוסינוס: אחת חלקי שלוש קוסינוס בשלישית, פחות אחת חלקי קוסינוס. כמו בפתרון הרשמי.",
      do=show("a-4", "a-ok")),
    P("המלכודת: לשכוח את המינוס של דִּי טִי. אז כל התשובה יוצאת עם סימן הפוך.", do=show("a-t"), hold=0.5),
], stage=g.subst("c", ["$t=\\cos\,x,\\quad dt=-\\sin\,x\\,dx$", "$\\sin^2\,x=1-\\cos^2\,x$", "$=1-t^2$"], size=32)
         + w.eqs("a", ["$\\int\\dfrac{\\sin^2\,x\\cdot\\sin\,x}{\\cos^4\,x}\\,dx$",
                        "$=-\\int\\dfrac{1-t^2}{t^4}\\,dt$",
                        "$=\\int\\left(-t^{-4}+t^{-2}\\right)dt$",
                        "$=\\dfrac{1}{3t^3}-\\dfrac1t$",
                        "$=\\dfrac{1}{3\\cos^3\,x}-\\dfrac{1}{\\cos\,x}+C$"], size=34, gap=8)
         + g.tag("a-ok", "✓ כמו בפתרון הרשמי"),
   panel=w.stem(Q1["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\dfrac{\\sin^3\,x}{\\cos^4\,x}\\,dx$</span>.")
         + g.tag("a-m", "הצבה: $t=\\cos\,x$", "sub")
         + st.card("a-t", "trap", "⚠️ $dt=-\\sin\,x\\,dx$: לא לאבד את המינוס"))

q2 = Scene("q2", "שאלה 2: בחלקים", [
    P("שאלה שנייה: לָן של אִקְס ועוד אחת, חלקי שורש של אִקְס ועוד אחת."),
    P("יש כאן לָן. ולָן, כמו שלמדנו, הוא תמיד יוּ. לכן בחלקים.", do=show("b-m", "p-u")),
    P("הנגזרת של יוּ: אחת חלקי אִקְס ועוד אחת.", do=show("p-du")),
    P("ודִּי וִי הוא אחת חלקי שורש של אִקְס ועוד אחת: אִקְס ועוד אחת בחזקת מינוס חצי.", do=show("p-dv")),
    P("מעלים את החזקה באחת, לחצי, ומחלקים בחצי: וִי הוא שתיים שורש של אִקְס ועוד אחת.", do=show("p-v")),
    P("בנוסחה: יוּ וִי, פחות האינטגרל של שתיים שורש של אִקְס ועוד אחת, חלקי אִקְס ועוד אחת.", do=show("b-0")),
    P("והשבר מצטמצם: שורש חלקי המספר עצמו זה אחת חלקי שורש. הלָן נעלם, כמו שצריך.", do=show("b-1")),
    P("ואת האינטגרל הזה כבר עשינו, זה וִי: פעמיים שתיים שורש, כלומר ארבע שורש של אִקְס ועוד אחת.", do=show("b-2")),
    P("התשובה: שתיים שורש של אִקְס ועוד אחת כפול הלָן, פחות ארבע שורש של אִקְס ועוד אחת. כמו בפתרון הרשמי.",
      do=show("b-3", "b-ok")),
    P("המלכודת: לבחור את השורש בתור יוּ. אז צריך אינטגרל של לָן, והבעיה רק מסתבכת.", do=show("b-t"), hold=0.5),
], stage=g.parts("p", "$\\ln(x+1)$", "$\\dfrac{dx}{\\sqrt{x+1}}$", "$\\dfrac{dx}{x+1}$", "$2\\sqrt{x+1}$", size=32)
         + w.eqs("b", ["$=2\\sqrt{x+1}\\,\\ln(x+1)-\\int\\dfrac{2\\sqrt{x+1}}{x+1}\\,dx$",
                        "$\\dfrac{2\\sqrt{x+1}}{x+1}=\\dfrac{2}{\\sqrt{x+1}}$",
                        "$\\int\\dfrac{2\\,dx}{\\sqrt{x+1}}=4\\sqrt{x+1}$",
                        "$=2\\sqrt{x+1}\\,\\ln(x+1)-4\\sqrt{x+1}+C$"], size=34, gap=10)
         + g.tag("b-ok", "✓ כמו בפתרון הרשמי"),
   panel=w.stem(Q2["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\dfrac{\\ln(x+1)}{\\sqrt{x+1}}\\,dx$</span>.")
         + g.tag("b-m", "בחלקים: $u=\\ln(x+1)$", "parts")
         + st.card("b-t", "trap", "⚠️ $\\ln$ הוא תמיד $u$"))

q3 = Scene("q3", "שאלה 3: שברים", [
    P("שאלה שלישית: אִקְס בריבוע ועוד שמונה, חלקי אִקְס ברביעית ועוד ארבע אִקְס בריבוע."),
    P("פולינום חלקי פולינום, ובמונה דרגה שתיים מול ארבע במכנה. בלי חלוקה, ישר לשברים חלקיים.", do=show("e-m")),
    P("מפרקים את המכנה: אִקְס בריבוע, כפול אִקְס בריבוע ועוד ארבע.", do=show("e-0")),
    P("אִקְס בריבוע הוא גורם כפול: שני שברים. ואִקְס בריבוע ועוד ארבע לא מתפרק: מעליו מונה לינארי.", do=show("e-1")),
    P("קיצור דרך: הפונקציה זוגית, ולכן האיברים האי זוגיים, אֵיי וסִי, יוצאים אפס.", do=show("e-2")),
    P("ומה שנשאר: שתיים חלקי אִקְס בריבוע, פחות אחת חלקי אִקְס בריבוע ועוד ארבע.", do=show("e-3")),
    P("שתיים חלקי אִקְס בריבוע היא חזקה: מינוס שתיים חלקי אִקְס.", do=show("e-4")),
    P("ובאחת חלקי אִקְס בריבוע ועוד ארבע מוציאים ארבע, ונשארת פנימית לינארית, אִקְס חלקי שתיים.", do=show("e-5")),
    P("רבע, כפול שתיים, כפול ארקטנגנס: חצי ארקטנגנס של אִקְס חלקי שתיים.", do=show("e-6")),
    P("התשובה: מינוס שתיים חלקי אִקְס, פחות חצי ארקטנגנס של אִקְס חלקי שתיים. כמו בפתרון הרשמי.",
      do=show("e-7", "e-ok")),
    P("המלכודת: לעשות לָן לשתיים חלקי אִקְס בריבוע. זה חזקה, לא לָן.", do=show("e-t"), hold=0.5),
], stage=w.eqs("e", ["$x^4+4x^2=x^2\\left(x^2+4\\right)$",
                      "$\\dfrac{x^2+8}{x^2(x^2+4)}=\\dfrac{A}{x}+\\dfrac{B}{x^2}+\\dfrac{Cx+D}{x^2+4}$",
                      "$A=C=0$",
                      "$=\\dfrac{2}{x^2}-\\dfrac{1}{x^2+4}$",
                      "$\\int\\dfrac{2}{x^2}\\,dx=-\\dfrac2x$",
                      "$\\dfrac{1}{x^2+4}=\\dfrac14\\cdot\\dfrac{1}{\\left(\\frac x2\\right)^2+1}$",
                      "$\\int\\dfrac{dx}{x^2+4}=\\dfrac14\\cdot2\\arctan\\dfrac x2$",
                      "$=-\\dfrac2x-\\dfrac12\\arctan\\dfrac x2+C$"], size=32, gap=6)
         + g.tag("e-ok", "✓ כמו בפתרון הרשמי"),
   panel=w.stem(Q3["id"], "חשבו את האינטגרל <span class=\"nobr\">$\\int\\dfrac{x^2+8}{x^4+4x^2}\\,dx$</span>.")
         + g.tag("e-m", "שברים חלקיים", "frac")
         + st.card("e-t", "trap", "⚠️ $\\int\\frac{2}{x^2}dx$ הוא חזקה, לא $\\ln$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שלושה אינטגרלים, שלוש שיטות.", do=show("r-1")),
    P("פנימית ונגזרתה: הצבה. ואם יש חזקה עודפת, משתמשים בזהות סינוס בריבוע ועוד קוסינוס בריבוע.", do=show("r-2")),
    P("לָן או ארקטנגנס: בחלקים, והם תמיד יוּ.", do=show("r-3")),
    P("שבר של פולינומים: דרגות, פירוק וקבועים. ובסוף תמיד גוזרים ובודקים. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col" style="gap:22px">'
         + g.tag("rt-1", "הצבה", "sub", hidden=False) + g.tag("rt-2", "בחלקים", "parts", hidden=False)
         + g.tag("rt-3", "שברים", "frac", hidden=False) + "</div>",
   panel=st.card("r-1", "rule", "🔑 קודם בוחרים שיטה, ורק אז מחשבים")
         + st.card("r-2", "rule", "🔑 הצבה: $\\sin^2\,x=1-\\cos^2\,x$ כשצריך")
         + st.card("r-3", "rule", "🔑 $\\ln$, $\\arctan$ ← $u$")
         + st.card("r-4", "trap", "⚠️ בסוף גוזרים ובודקים, ו-$+C$"))

VIDEO = Video("N09", "integration", "מבחן מסכם: אינטגרלים ממבחנים", [title, q1, q2, q3, recap],
              bank={"18B-A-Q5b": None, "17B-A-Q6b": None, "24B-B-Q2a": None})
