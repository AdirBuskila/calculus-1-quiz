# -*- coding: utf-8 -*-
"""S06 · המספר e וצורת 1 בחזקת אינסוף — video script (build: tools/video/vid.py S06).

Source: courses/ana_seq/C06.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}):
lim ((n^2-n+1)/(n^2+2n))^{2n} = e^{-6} (base 1 + t_n with t_n = (1-3n)/(n^2+2n), t_n * 2n -> -6). The bank's only
1^infinity item, 24A-B-Q3a, is a boss id (C08), so it is not used; this question differs from it (another base, the
exponent 2n, a negative t_n).
Worked examples: ((n-1)/(n+4))^{2n} -> e^{-10} and ((2n+1)/(n+3))^n -> infinity (the base tends to 2: not 1^infinity,
the e-rule does not apply). Avoided on purpose: every C06 quiz item ((1+3/n)^n, (1-1/n)^n, (1+1/n)^{2n},
((n+2)/(n-1))^n, (1+1/n^2)^n, ((2n+1)/(2n-1))^n) and the card (1+a/n)^n = e^a (its plug-in answers C06-Q1/Q2).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True)
lim = lambda e: sp.limit(e, n, sp.oo)

# ---------------------------------------------------------------- e itself
assert lim((1 + 1 / n)**n) == sp.E
vals = [(1 + sp.Rational(1, k))**k for k in (1, 2, 10, 100)]
assert vals[0] == 2 and vals[1] == sp.Rational(9, 4)
assert abs(float(vals[2]) - 2.5937) < 1e-4 and abs(float(vals[3]) - 2.7048) < 1e-4

# ---------------------------------------------------------------- example 1: ((n-1)/(n+4))^{2n}
t1 = (n - 1) / (n + 4) - 1
assert sp.simplify(t1 + 5 / (n + 4)) == 0
assert lim(t1 * 2 * n) == -10
assert lim(((n - 1) / (n + 4))**(2 * n)) == sp.exp(-10)

# ---------------------------------------------------------------- example 2: ((2n+1)/(n+3))^n -> oo
base2 = (2 * n + 1) / (n + 3)
assert lim(base2) == 2
assert all(sp.Rational(2 * k + 1, k + 3) >= sp.Rational(3, 2) for k in range(7, 300))
assert sp.Rational(2 * 6 + 1, 6 + 3) < sp.Rational(3, 2)                 # from n = 7 on, not before
assert lim(base2**n) == sp.oo

# ---------------------------------------------------------------- exam (original)
base = (n**2 - n + 1) / (n**2 + 2 * n)
t = sp.simplify(base - 1)
assert sp.simplify(t - (1 - 3 * n) / (n**2 + 2 * n)) == 0
assert sp.simplify(t * 2 * n - 2 * (1 - 3 * n) / (n + 2)) == 0
assert lim(t * 2 * n) == -6 and lim(base) == 1
assert lim(base**(2 * n)) == sp.exp(-6)

title = Scene("title", "", [
    P("בסרטון הזה נכיר את המספר אִי, ואת הצורה המפורסמת אחת בחזקת אינסוף."),
    P("נראה למה אחת בחזקת אינסוף אינו אחת, ונלמד נוסחה אחת שפותרת את כל המקרים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">S06 · מבוא לאנליזה: סדרות וגבולות</div><h1>המספר e וצורת $1^\\infty$</h1>'
         '<p>לזהות צורת 1 בחזקת אינסוף ולחשב את הגבול בעזרת המספר e.</p>',
   layout="title")

idea = Scene("idea", "המספר e", [
    P("נתחיל מהסדרה אחת ועוד אחת חלקי אֶן, בחזקת אֶן.", do=show("i-0")),
    P("הבסיס שואף לאחת, והמעריך לאינסוף. אז מה הגבול? בואו נחשב כמה איברים.", do=show("i-1")),
    P("באֶן שווה אחת: שתיים. בשתיים: שתיים ורבע. בעשר: בערך שתיים נקודה חמש תשע.", do=show("i-2")),
    P("ובמאה: בערך שתיים נקודה שבע. הסדרה מתכנסת למספר מיוחד, אִי, שהוא בערך שתיים נקודה שבע אחת שמונה.",
      do=show("i-3")),
    P("כלומר, אחת בחזקת אינסוף לא יצא אחת. הבסיס מתקרב לאחת, אבל המעריך גדל באותו זמן.", do=show("i-t")),
    P("והתוצאה תלויה במאבק בין השניים.", hold=0.4),
], stage=w.eqs("i", ["$\\left(1+\\dfrac1n\\right)^n$",
                      "$1+\\dfrac1n\\to1,\\qquad n\\to\\infty$",
                      "$n=1:\\ 2,\\quad n=2:\\ 2.25,\\quad n=10:\\ \\approx2.594$",
                      "$n=100:\\ \\approx2.705\\quad\\to\\quad e\\approx2.718$"], size=38, gap=24),
   panel=st.card("i-t", "trap", "⚠️ $1^\\infty$ אינו $1$"))

rule = Scene("rule", "הנוסחה", [
    P("הנוסחה הכללית: בסיס אחת ועוד טִי אֶן, כשטִי אֶן שואף לאפס, בחזקת בִּי אֶן ששואף לאינסוף.", do=show("k-0")),
    P("הגבול הוא אִי בחזקת הגבול של המכפלה טִי אֶן כפול בִּי אֶן.", do=show("k-1")),
    P("למה? כותבים את החזקה כך: בפנים, אחת ועוד טִי אֶן בחזקת אחת חלקי טִי אֶן. זה שואף לאִי.", do=show("k-2")),
    P("ובחוץ נשאר המעריך טִי אֶן כפול בִּי אֶן. זו המכפלה שקובעת את התשובה.", do=show("k-3")),
    P("אז העבודה תמיד באותם שלושה צעדים: מוצאים את טִי אֶן, כופלים במעריך, ומחשבים גבול.", do=show("k-r"),
      hold=0.4),
], stage=w.eqs("k", ["$(1+t_n)^{b_n},\\quad t_n\\to0,\\ b_n\\to\\infty$",
                      "$\\to e^{\\lim t_nb_n}$",
                      "$(1+t_n)^{b_n}=\\left[(1+t_n)^{\\frac{1}{t_n}}\\right]^{t_nb_n}$",
                      "$(1+t_n)^{\\frac{1}{t_n}}\\to e$"], size=42, gap=28),
   panel=st.card("k-r", "rule", "🔑 $t_n$ = הבסיס פחות $1$, ואז $e^{\\lim t_nb_n}$"))

ex1 = Scene("ex1", "דוגמה", [
    P("דוגמה: אֶן פחות אחת חלקי אֶן ועוד ארבע, בחזקת שתיים אֶן.", do=show("a-0")),
    P("צעד ראשון: הבסיס שואף לאחת, והמעריך לאינסוף. זו באמת צורת אחת בחזקת אינסוף.", do=show("a-1")),
    P("צעד שני: טִי אֶן הוא הבסיס פחות אחת. מכנה משותף: מינוס חמש חלקי אֶן ועוד ארבע.", do=show("a-2")),
    P("צעד שלישי: כופלים במעריך. מינוס עשר אֶן, חלקי אֶן ועוד ארבע, ששואף למינוס עשר.", do=show("a-3")),
    P("והגבול: אִי בחזקת מינוס עשר.", do=show("a-4", "a-ok")),
    P("שימו לב לסימן: הבסיס קטן מאחת, ולכן טִי אֶן שלילי. זה בסדר גמור, הנוסחה עובדת.", hold=0.4),
], stage=w.eqs("a", ["$\\left(\\dfrac{n-1}{n+4}\\right)^{2n}$",
                      "$\\dfrac{n-1}{n+4}\\to1,\\quad 2n\\to\\infty$",
                      "$t_n=\\dfrac{n-1}{n+4}-1=\\dfrac{-5}{n+4}$",
                      "$t_n\\cdot2n=\\dfrac{-10n}{n+4}\\to-10$",
                      "$\\to e^{-10}$"], size=38, gap=16)
         + g.tag("a-ok", "✓ $e^{-10}$"))

ex2 = Scene("ex2", "לא כל חזקה היא 1 בחזקת אינסוף", [
    P("ומה עם שתיים אֶן ועוד אחת, חלקי אֶן ועוד שלוש, בחזקת אֶן?", do=show("b-0")),
    P("לפני כל נוסחה, בודקים לאן שואף הבסיס. כאן הוא שואף לשתיים, לא לאחת.", do=show("b-1")),
    P("אז זו לא צורת אחת בחזקת אינסוף, והנוסחה של אִי לא רלוונטית.", do=show("b-t")),
    P("מאֶן שווה שבע והלאה, הבסיס גדול או שווה לשלושה חצאים.", do=show("b-2")),
    P("ולכן הסדרה גדולה או שווה לשלושה חצאים בחזקת אֶן, ששואף לאינסוף. גם הסדרה שלנו שואפת לאינסוף.",
      do=show("b-3"), hold=0.4),
], stage=w.eqs("b", ["$\\left(\\dfrac{2n+1}{n+3}\\right)^n$",
                      "$\\dfrac{2n+1}{n+3}\\to2\\ne1$",
                      "$n\\ge7:\\ \\dfrac{2n+1}{n+3}\\ge\\dfrac32$",
                      "$\\left(\\dfrac{2n+1}{n+3}\\right)^n\\ge\\left(\\dfrac32\\right)^n\\to\\infty$"], size=38, gap=22),
   panel=st.card("b-t", "trap", "⚠️ קודם בודקים את גבול הבסיס: רק בסיס $\\to1$ הוא $1^\\infty$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: חשבו את הגבול של השבר הזה, בחזקת שתיים אֶן."),
    P("הבסיס: מנה של פולינומים ממעלה שתיים, עם אותו מקדם מוביל. הוא שואף לאחת. והמעריך לאינסוף.", do=show("e-0")),
    P("אז זו צורת אחת בחזקת אינסוף. מוצאים את טִי אֶן: הבסיס פחות אחת.", do=show("e-1")),
    P("במונה: אֶן בריבוע פחות אֶן ועוד אחת, פחות אֶן בריבוע ועוד שתיים אֶן. נשאר אחת פחות שלוש אֶן.",
      do=show("e-2")),
    P("עכשיו כופלים במעריך, שתיים אֶן. אֶן אחד מתבטל עם המכנה.", do=show("e-3")),
    P("ובגבול: מינוס שש אֶן חלקי אֶן, כלומר מינוס שש.", do=show("e-4")),
    P("ולכן הגבול הוא אִי בחזקת מינוס שש.", do=show("e-5", "e-ok")),
    P("המלכודת הראשונה: לכתוב שאחת בחזקת אינסוף שווה אחת.", do=show("e-t")),
    P("והשנייה: לשכוח לכפול במעריך שתיים אֶן, ולקבל אִי בחזקת מינוס שלוש.", hold=0.5),
], stage=w.eqs("e", ["$\\dfrac{n^2-n+1}{n^2+2n}\\to1,\\quad 2n\\to\\infty$",
                      "$t_n=\\dfrac{n^2-n+1}{n^2+2n}-1$",
                      "$=\\dfrac{1-3n}{n^2+2n}$",
                      "$t_n\\cdot2n=\\dfrac{2n(1-3n)}{n(n+2)}=\\dfrac{2-6n}{n+2}$",
                      "$\\to-6$",
                      "$\\to e^{-6}$"], size=34, gap=12)
         + g.tag("e-ok", "✓ $e^{-6}$"),
   panel=w.stem("בסגנון מבחן", "חשבו את הגבול <span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\left(\\dfrac{n^2-n+1}{n^2+2n}\\right)^{2n}$</span>.")
         + st.card("e-t", "trap", "⚠️ $1^\\infty\\ne1$, ולא לשכוח את המעריך $2n$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: המספר אִי הוא הגבול של אחת ועוד אחת חלקי אֶן, בחזקת אֶן.", do=show("r-1")),
    P("צורת אחת בחזקת אינסוף: הגבול הוא אִי בחזקת הגבול של טִי אֶן כפול המעריך.", do=show("r-2")),
    P("טִי אֶן הוא הבסיס פחות אחת, ולפעמים הוא שלילי.", do=show("r-3")),
    P("ולפני הכול בודקים שהבסיס באמת שואף לאחת. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$(1+t_n)^{b_n}\\to e^{\\lim t_nb_n}$"], size=48, shown=1),
   panel=st.card("r-1", "rule", "🔑 $\\left(1+\\frac1n\\right)^n\\to e$")
         + st.card("r-2", "rule", "🔑 $e^{\\lim t_nb_n}$")
         + st.card("r-3", "rule", "🔑 $t_n$ = הבסיס פחות $1$")
         + st.card("r-4", "trap", "⚠️ בסיס שלא שואף ל-$1$: לא $1^\\infty$"))

VIDEO = Video("S06", "ana_seq", "המספר e וצורת 1 בחזקת אינסוף", [title, idea, rule, ex1, ex2, exam, recap], bank={})
