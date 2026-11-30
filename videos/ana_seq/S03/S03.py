# -*- coding: utf-8 -*-
"""S03 · אריתמטיקה של גבולות — video script (build: tools/video/vid.py S03).

Source: courses/ana_seq/C03.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}):
lim [(n^2+3)/(n+1) - (n^2-1)/(n+2)] = 1, an infinity-minus-infinity of two rational sequences (common denominator,
then divide by n^2). The bank's free computation items do not fit this level (22B-A-Q1b needs sin u/u, it is the
S08 boss anchor; 24B-B-Q3a and 22A-A-Q2a are quiz/boss ids).
Worked examples: (5n^2-3n)/(2n^2+n+4) -> 5/2, (2n+sqrt(n^2+1))/(3n-1) -> 1 (divide by the leading power, also
inside a root), n(sqrt(n^2+1)-n) -> 1/2 (conjugate). Avoided on purpose: every C03 quiz item ((4n^3-n)/(2n^3+7n^2),
(n^2+1)/(n^3-2), 2n^3/(n^2+1), sqrt(n^2+4n)-n, 24B-B-Q3a, the infinity-minus-infinity choice question), and the
degree-comparison rule card (its plug-in answers C03-Q2/Q3).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True)
lim = lambda e: sp.limit(e, n, sp.oo)

# ---------------------------------------------------------------- example 1
A1 = (5 * n**2 - 3 * n) / (2 * n**2 + n + 4)
A1d = (5 - 3 / n) / (2 + 1 / n + 4 / n**2)
assert sp.simplify(A1 - A1d) == 0 and lim(A1) == sp.Rational(5, 2)
A2 = (2 * n + sp.sqrt(n**2 + 1)) / (3 * n - 1)
A2d = (2 + sp.sqrt(1 + 1 / n**2)) / (3 - 1 / n)
assert sp.simplify(A2 - A2d) == 0 and lim(A2) == 1

# ---------------------------------------------------------------- example 2: conjugate
B = n * (sp.sqrt(n**2 + 1) - n)
Bc = n / (sp.sqrt(n**2 + 1) + n)
Bd = 1 / (sp.sqrt(1 + 1 / n**2) + 1)
assert sp.simplify(B - Bc) == 0 and sp.simplify(Bc - Bd) == 0 and lim(B) == sp.Rational(1, 2)

# ---------------------------------------------------------------- exam (original)
U, V = (n**2 + 3) / (n + 1), (n**2 - 1) / (n + 2)
assert lim(U) == sp.oo and lim(V) == sp.oo                          # infinity minus infinity
num = sp.expand((n**2 + 3) * (n + 2) - (n**2 - 1) * (n + 1))
assert num == n**2 + 4 * n + 7
assert sp.expand((n + 1) * (n + 2)) == n**2 + 3 * n + 2
assert sp.simplify(U - V - num / ((n + 1) * (n + 2))) == 0
assert lim(U - V) == 1

title = Scene("title", "", [
    P("בסרטון הזה נחשב גבולות של סדרות בלי ההגדרה, בעזרת אריתמטיקה של גבולות."),
    P("נראה איך מחלקים בחזקה המובילה, ואיך כפל בצמוד מטפל בהפרש של שורשים."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם אינסוף פחות אינסוף.", hold=0.4),
], stage='<div class="kicker">S03 · מבוא לאנליזה: סדרות וגבולות</div><h1>אריתמטיקה של גבולות</h1>'
         '<p>לחשב גבולות של מנות פולינומים והפרשי שורשים בעזרת חלוקה בחזקה המובילה וכפל בצמוד.</p>',
   layout="title")

idea = Scene("idea", "הכלים", [
    P("הכלל הבסיסי: אם שתי סדרות מתכנסות, הגבול של הסכום הוא סכום הגבולות.", do=show("i-0")),
    P("וכך גם למכפלה ולמנה, בתנאי שגבול המכנה אינו אפס.", do=show("i-1")),
    P("ועוד עובדה שנשתמש בה כל הזמן: אחת חלקי אֶן בחזקת קֵיי שואף לאפס, לכל קֵיי חיובי.", do=show("i-2")),
    P("אבל הכללים האלה עובדים רק לגבולות סופיים. אינסוף חלקי אינסוף, או אינסוף פחות אינסוף, אינם מספרים.",
      do=show("i-t")),
    P("במקרים כאלה קודם מפשטים, ורק אחר כך מפעילים את הכללים.", do=show("i-r"), hold=0.4),
], stage=w.eqs("i", ["$\\lim(a_n\\pm b_n)=\\lim a_n\\pm\\lim b_n$",
                      "$\\lim\\dfrac{a_n}{b_n}=\\dfrac{\\lim a_n}{\\lim b_n}\\quad(\\lim b_n\\ne0)$",
                      "$\\dfrac{1}{n^k}\\to0\\quad(k&gt;0)$"], size=42, gap=30),
   panel=st.card("i-t", "trap", "⚠️ $\\frac\\infty\\infty$ ו-$\\infty-\\infty$ אינם מספרים")
         + st.card("i-r", "rule", "🔑 קודם מפשטים, אחר כך מחשבים"))

ex1 = Scene("ex1", "חלוקה בחזקה המובילה", [
    P("דוגמה ראשונה: חמש אֶן בריבוע פחות שלוש אֶן, חלקי שתיים אֶן בריבוע ועוד אֶן ועוד ארבע.", do=show("a-0")),
    P("מונה ומכנה שואפים לאינסוף. החזקה הגבוהה במכנה היא אֶן בריבוע, אז מחלקים בה את המונה ואת המכנה.",
      do=show("a-1")),
    P("כל שבר עם אֶן במכנה שואף לאפס. נשאר חמש חלקי שתיים.", do=show("a-2")),
    P("דוגמה שנייה, עם שורש: שתיים אֶן ועוד שורש של אֶן בריבוע ועוד אחת, חלקי שלוש אֶן פחות אחת.",
      do=show("a2-0")),
    P("החזקה המובילה כאן היא אֶן, כי השורש של אֶן בריבוע הוא אֶן. מחלקים באֶן.", do=show("a2-1")),
    P("ובתוך השורש, אֶן נכנס כאֶן בריבוע: נשאר שורש של אחת ועוד אחת חלקי אֶן בריבוע.", do=show("a2-2")),
    P("בגבול: שתיים ועוד אחת, חלקי שלוש. כלומר אחת.", do=show("a2-3")),
    P("הטעות הנפוצה: לחלק באֶן מחוץ לשורש, ולשכוח שבתוך השורש זה אֶן בריבוע.", do=show("a-t"), hold=0.4),
], stage=w.eqs("a", ["$\\dfrac{5n^2-3n}{2n^2+n+4}$",
                      "$=\\dfrac{5-\\frac3n}{2+\\frac1n+\\frac{4}{n^2}}$",
                      "$\\to\\dfrac{5-0}{2+0+0}=\\dfrac52$"], size=32, gap=8),
   panel=w.eqs("a2", ["$\\dfrac{2n+\\sqrt{n^2+1}}{3n-1}$",
                       "$=\\dfrac{2+\\frac1n\\sqrt{n^2+1}}{3-\\frac1n}$",
                       "$=\\dfrac{2+\\sqrt{1+\\frac{1}{n^2}}}{3-\\frac1n}$",
                       "$\\to\\dfrac{2+1}{3}=1$"], size=30, gap=6)
         + st.card("a-t", "trap", "⚠️ $\\frac1n\\sqrt{n^2+1}=\\sqrt{\\frac{n^2+1}{n^2}}$: בפנים מחלקים ב-$n^2$"))

ex2 = Scene("ex2", "כפל בצמוד", [
    P("דוגמה: אֶן כפול, שורש של אֶן בריבוע ועוד אחת, פחות אֶן.", do=show("b-0")),
    P("בתוך הסוגריים יש אינסוף פחות אינסוף, ובחוץ עוד אֶן. אי אפשר לנחש."),
    P("הכלי: כפל בצמוד. כופלים ומחלקים בשורש ועוד אֶן.", do=show("b-1")),
    P("במונה מתקבל הפרש ריבועים: אֶן בריבוע ועוד אחת, פחות אֶן בריבוע. נשארת אחת.", do=show("b-2")),
    P("עכשיו יש מנה רגילה. מחלקים מונה ומכנה באֶן.", do=show("b-3")),
    P("ובגבול: אחת חלקי, אחת ועוד אחת. כלומר חצי.", do=show("b-4")),
    P("שימו לב: מי שהיה כותב אינסוף כפול אפס, היה נתקע. הצמוד הפך את זה למנה.", do=show("b-r"), hold=0.4),
], stage=w.eqs("b", ["$n\\left(\\sqrt{n^2+1}-n\\right)$",
                      "$=n\\cdot\\dfrac{\\left(\\sqrt{n^2+1}-n\\right)\\left(\\sqrt{n^2+1}+n\\right)}{\\sqrt{n^2+1}+n}$",
                      "$=\\dfrac{n\\left(n^2+1-n^2\\right)}{\\sqrt{n^2+1}+n}=\\dfrac{n}{\\sqrt{n^2+1}+n}$",
                      "$=\\dfrac{1}{\\sqrt{1+\\frac{1}{n^2}}+1}$",
                      "$\\to\\dfrac{1}{1+1}=\\dfrac12$"], size=34, gap=10),
   panel=st.card("b-r", "rule", "🔑 הפרש שורשים: כופלים ומחלקים בצמוד"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: חשבו את הגבול של ההפרש בין שני השברים."),
    P("כל שבר לבדו שואף לאינסוף: במונה מעלה שתיים, ובמכנה מעלה אחת.", do=show("e-0")),
    P("אז זה אינסוף פחות אינסוף, וזה לא אפס. זה פשוט עוד לא תשובה.", do=show("e-t")),
    P("מפשטים: מכנה משותף, אֶן ועוד אחת כפול אֶן ועוד שתיים.", do=show("e-1")),
    P("נפתח את המונה. המכפלה הראשונה: אֶן בשלישית ועוד שתיים אֶן בריבוע ועוד שלוש אֶן ועוד שש.", do=show("e-2")),
    P("השנייה: אֶן בשלישית ועוד אֶן בריבוע פחות אֶן פחות אחת.", do=show("e-3")),
    P("בהפרש, האֶן בשלישית מתבטל. נשאר אֶן בריבוע ועוד ארבע אֶן ועוד שבע.", do=show("e-4")),
    P("עכשיו יש מנה של שני פולינומים ממעלה שתיים. מחלקים באֶן בריבוע.", do=show("e-5")),
    P("והגבול הוא אחת חלקי אחת, כלומר אחת.", do=show("e-6", "e-ok")),
    P("כלומר, אינסוף פחות אינסוף יצא כאן אחת. מי שכתב אפס בלי לפשט, טעה.", hold=0.5),
], stage=w.eqs("e", ["$\\dfrac{n^2+3}{n+1}\\to\\infty,\\quad\\dfrac{n^2-1}{n+2}\\to\\infty$",
                      "$=\\dfrac{(n^2+3)(n+2)-(n^2-1)(n+1)}{(n+1)(n+2)}$",
                      "$(n^2+3)(n+2)=n^3+2n^2+3n+6$",
                      "$(n^2-1)(n+1)=n^3+n^2-n-1$",
                      "$=\\dfrac{n^2+4n+7}{n^2+3n+2}$",
                      "$=\\dfrac{1+\\frac4n+\\frac{7}{n^2}}{1+\\frac3n+\\frac{2}{n^2}}$",
                      "$\\to\\dfrac{1}{1}=1$"], size=30, gap=6)
         + g.tag("e-ok", "✓ הגבול 1"),
   panel=w.stem("בסגנון מבחן", "חשבו את הגבול <span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\left(\\dfrac{n^2+3}{n+1}-\\dfrac{n^2-1}{n+2}\\right)$</span>.")
         + st.card("e-t", "trap", "⚠️ $\\infty-\\infty$ אינו $0$: קודם מכנה משותף"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כללי האריתמטיקה עובדים לגבולות סופיים, ומכנה שגבולו אינו אפס.", do=show("r-1")),
    P("במנה של פולינומים או שורשים, מחלקים בחזקה המובילה של המכנה. בתוך שורש, בריבוע שלה.", do=show("r-2")),
    P("הפרש של שורשים: כופלים ומחלקים בצמוד.", do=show("r-3")),
    P("ואינסוף פחות אינסוף אינו מספר: קודם מפשטים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$\\dfrac{1}{n^k}\\to0$",
                       "$\\sqrt{A}-\\sqrt{B}=\\dfrac{A-B}{\\sqrt{A}+\\sqrt{B}}$"], size=44, gap=50, shown=2),
   panel=st.card("r-1", "rule", "🔑 אריתמטיקה: רק לגבולות סופיים")
         + st.card("r-2", "rule", "🔑 מחלקים בחזקה המובילה")
         + st.card("r-3", "rule", "🔑 הפרש שורשים: צמוד")
         + st.card("r-4", "trap", "⚠️ $\\infty-\\infty$: קודם מפשטים"))

VIDEO = Video("S03", "ana_seq", "אריתמטיקה של גבולות", [title, idea, ex1, ex2, exam, recap], bank={})
