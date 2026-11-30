# -*- coding: utf-8 -*-
"""S07 · גבולות מיוחדים וסדר גדילה — video script (build: tools/video/vid.py S07).

Source: courses/ana_seq/C07.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}):
lim (2^{2n} + 3^n)/(4^{n+1} + n^4) = 1/4 (the hidden dominant base: 2^{2n} = 4^n, and 4^{n+1} = 4*4^n). The bank's
only growth-order item, 20B-C-Q2a, is a quiz id (C07-Q6), so it is not used.
Worked examples: the n-th root of 5n^3 -> 1 and (-2/3)^n -> 0; (n*4^n + n!)/(n! + 5^n) -> 1 (divide by n!; the two
small quotients -> 0 by the ratio test). Avoided on purpose: every C07 quiz item (n^5/1.1^n, (2^n+5^n)/(5^n+n^2),
(3^{n+1}+2^n)/(3^n+1), n!/n^n, the 'fastest to infinity' choice); the growth chain on screen stops at a^n (n! and
n^n are not ranked on a card), and the lesson's (2^n+n^3)/(3^n+n).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True, integer=True)
lim = lambda e: sp.limit(e, n, sp.oo)

# ---------------------------------------------------------------- example 1
assert lim(5**(1 / n)) == 1 and lim(n**(1 / n)) == 1
assert sp.simplify((5 * n**3)**(1 / n) - 5**(1 / n) * (n**(1 / n))**3) == 0
assert lim((5 * n**3)**(1 / n)) == 1
assert lim(sp.Rational(-2, 3)**n) == 0

# ---------------------------------------------------------------- example 2: (n 4^n + n!)/(n! + 5^n)
c = lambda k: sp.Rational(k * 4**k, sp.factorial(k))
assert all(sp.simplify(c(k + 1) / c(k) - sp.Rational(4, k)) == 0 for k in range(1, 40))
assert all(c(k + 1) <= c(k) / 2 for k in range(8, 80))                 # from n = 8 on the ratio 4/n <= 1/2
d = lambda k: sp.Rational(5**k, sp.factorial(k))
assert all(d(k + 1) / d(k) == sp.Rational(5, k + 1) for k in range(1, 40))
assert lim(n * 4**n / sp.factorial(n)) == 0 and lim(5**n / sp.factorial(n)) == 0
assert abs(float((300 * 4**300 + sp.factorial(300)) / (sp.factorial(300) + 5**300)) - 1) < 1e-12

# ---------------------------------------------------------------- exam (original)
E = (2**(2 * n) + 3**n) / (4**(n + 1) + n**4)
Ed = (1 + sp.Rational(3, 4)**n) / (4 + n**4 / 4**n)
assert all(sp.simplify(E.subs(n, k) - Ed.subs(n, k)) == 0 for k in range(1, 15))
assert lim(n**4 / 4**n) == 0 and lim(sp.Rational(3, 4)**n) == 0
assert abs(float(E.subs(n, 200)) - 0.25) < 1e-12

title = Scene("title", "", [
    P("בסרטון הזה נכיר כמה גבולות שחוזרים כל הזמן, ואת סדר הגדילה של סדרות."),
    P("נראה איך משתמשים בהם כדי לפרק מנות עם חזקות ועצרות."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם בסיס שמתחפש.", hold=0.4),
], stage='<div class="kicker">S07 · מבוא לאנליזה: סדרות וגבולות</div><h1>גבולות מיוחדים וסדר גדילה</h1>'
         '<p>להכיר את הגבולות המיוחדים ואת סדר הגדילה, ולהשתמש בהם במנות.</p>',
   layout="title")

idea = Scene("idea", "הגבולות המיוחדים", [
    P("ראשון: מספר שהערך המוחלט שלו קטן מאחת, בחזקת אֶן, שואף לאפס.", do=show("i-0")),
    P("שני: השורש מסדר אֶן של מספר חיובי קבוע שואף לאחת. וגם השורש מסדר אֶן של אֶן עצמו.", do=show("i-1")),
    P("ושלישי, סדר הגדילה: לָן של אֶן קטן מאוד לעומת חזקה של אֶן, וחזקה של אֶן לעומת אֵיי בחזקת אֶן.",
      do=show("i-2")),
    P("כלומר, כל פולינום חלקי מעריכית עם בסיס גדול מאחת שואף לאפס.", do=show("i-3")),
    P("ואיך משתמשים בזה במנה? מחלקים במהיר ביותר שבמכנה.", do=show("i-r"), hold=0.4),
], stage=w.eqs("i", ["$|q|&lt;1\\ \\Rightarrow\\ q^n\\to0$",
                      "$\\sqrt[n]{a}\\to1\\ (a&gt;0),\\qquad\\sqrt[n]{n}\\to1$",
                      "$\\ln n\\ll n^k\\ll a^n\\quad(a&gt;1)$",
                      "$\\dfrac{n^k}{a^n}\\to0$"], size=42, gap=28),
   panel=st.card("i-r", "rule", "🔑 במנה: מחלקים במהיר ביותר שבמכנה"))

ex1 = Scene("ex1", "דוגמה: שורשים וחזקות", [
    P("דוגמה: השורש מסדר אֶן של חמש אֶן בשלישית.", do=show("a-0")),
    P("מפרקים את השורש למכפלה: השורש מסדר אֶן של חמש, כפול השורש מסדר אֶן של אֶן, בשלישית.", do=show("a-1")),
    P("הראשון שואף לאחת, וגם השני, ולכן גם השלישית שלו. הגבול אחת כפול אחת, כלומר אחת.", do=show("a-2")),
    P("ודוגמה קצרה: מינוס שני שלישים בחזקת אֶן. הערך המוחלט שני שלישים, קטן מאחת.", do=show("a-3")),
    P("האיברים מחליפים סימן, אבל מתכווצים לאפס. הגבול אפס.", do=show("a-4")),
    P("זהירות: חזקה של אֶן מתחת לשורש מסדר אֶן לא משנה את הגבול. זה עדיין אחת.", do=show("a-r"), hold=0.4),
], stage=w.eqs("a", ["$\\sqrt[n]{5n^3}$",
                      "$=\\sqrt[n]{5}\\cdot\\left(\\sqrt[n]{n}\\right)^3$",
                      "$\\to1\\cdot1^3=1$",
                      "$\\left(-\\dfrac23\\right)^n,\\quad\\left|-\\dfrac23\\right|&lt;1$",
                      "$\\to0$"], size=40, gap=20),
   panel=st.card("a-r", "rule", "🔑 $\\sqrt[n]{5n^3}\\to1$: חזקה של $n$ לא משנה"))

ex2 = Scene("ex2", "דוגמה: עצרת", [
    P("דוגמה עם עצרת: אֶן כפול ארבע בחזקת אֶן ועוד אֶן עצרת, חלקי אֶן עצרת ועוד חמש בחזקת אֶן.", do=show("b-0")),
    P("מי המהיר ביותר במכנה? נבדוק בעזרת יחס בין איברים עוקבים.", do=show("b-1")),
    P("היחס בסדרה אֶן כפול ארבע בחזקת אֶן, חלקי אֶן עצרת: אחרי צמצום נשאר ארבע חלקי אֶן.", do=show("b-2")),
    P("מאֶן שווה שמונה, היחס הוא לכל היותר חצי. כל איבר לכל היותר חצי מהקודם, ולכן הסדרה שואפת לאפס.",
      do=show("b-3")),
    P("ובאותו אופן, חמש בחזקת אֶן חלקי אֶן עצרת: היחס חמש חלקי אֶן ועוד אחת, והסדרה שואפת לאפס.",
      do=show("b-4")),
    P("כלומר העצרת היא המהירה כאן. מחלקים בה את המונה ואת המכנה.", do=show("b-5")),
    P("ומקבלים אפס ועוד אחת, חלקי אחת ועוד אפס. הגבול אחת.", do=show("b-6", "b-ok"), hold=0.4),
], stage=w.eqs("b", ["$\\dfrac{n\\cdot4^n+n!}{n!+5^n}$",
                      "$c_n=\\dfrac{n\\cdot4^n}{n!}$",
                      "$\\dfrac{c_{n+1}}{c_n}=\\dfrac{(n+1)4^{n+1}}{(n+1)!}\\cdot\\dfrac{n!}{n\\cdot4^n}=\\dfrac4n$",
                      "$n\\ge8:\\ c_{n+1}\\le\\tfrac12c_n\\ \\Rightarrow\\ c_n\\to0$",
                      "$\\dfrac{5^n}{n!}$: היחס $\\dfrac{5}{n+1}$, ולכן $\\dfrac{5^n}{n!}\\to0$",
                      "$=\\dfrac{\\frac{n\\cdot4^n}{n!}+1}{1+\\frac{5^n}{n!}}$",
                      "$\\to\\dfrac{0+1}{1+0}=1$"], size=30, gap=6)
         + g.tag("b-ok", "✓ הגבול 1"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: חשבו את הגבול של המנה הזאת."),
    P("במבט ראשון, בסיסים שתיים ושלוש במונה, וארבע במכנה. אבל רגע.", do=show("e-t")),
    P("שתיים בחזקת שתיים אֶן הוא בעצם ארבע בחזקת אֶן. זה הבסיס הגדול במונה.", do=show("e-0")),
    P("ובמכנה, ארבע בחזקת אֶן ועוד אחת הוא ארבע כפול ארבע בחזקת אֶן.", do=show("e-1")),
    P("הגורם המהיר ביותר הוא ארבע בחזקת אֶן. מחלקים בו את המונה ואת המכנה.", do=show("e-2")),
    P("במונה: אחת, ועוד שלושה רבעים בחזקת אֶן, ששואף לאפס.", do=show("e-3")),
    P("במכנה: ארבע, ועוד אֶן ברביעית חלקי ארבע בחזקת אֶן, ששואף לאפס לפי סדר הגדילה.", do=show("e-4")),
    P("והגבול: אחת חלקי ארבע, כלומר רבע.", do=show("e-5", "e-ok")),
    P("מי שלא זיהה ששתיים בחזקת שתיים אֶן הוא ארבע בחזקת אֶן, חילק במונה בבסיס הלא נכון, וקיבל אפס.",
      hold=0.5),
], stage=w.eqs("e", ["$2^{2n}=\\left(2^2\\right)^n=4^n$",
                      "$4^{n+1}=4\\cdot4^n$",
                      "$=\\dfrac{4^n+3^n}{4\\cdot4^n+n^4}$",
                      "$=\\dfrac{1+\\left(\\frac34\\right)^n}{4+\\frac{n^4}{4^n}}$",
                      "$\\left(\\tfrac34\\right)^n\\to0,\\qquad\\dfrac{n^4}{4^n}\\to0$",
                      "$\\to\\dfrac{1+0}{4+0}=\\dfrac14$"], size=34, gap=12)
         + g.tag("e-ok", "✓ הגבול ¼"),
   panel=w.stem("בסגנון מבחן", "חשבו את הגבול <span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\dfrac{2^{2n}+3^n}{4^{n+1}+n^4}$</span>.")
         + st.card("e-t", "trap", "⚠️ בסיס מוסווה: $2^{2n}=4^n$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חזקה של מספר קטן מאחת בערכו המוחלט שואפת לאפס. שורש מסדר אֶן של קבוע או של אֶן, לאחת.",
      do=show("r-1")),
    P("סדר הגדילה: לָן, אחר כך חזקות של אֶן, אחר כך מעריכיות.", do=show("r-2")),
    P("וכשלא בטוחים מי מהיר יותר, למשל מול עצרת, בודקים יחס בין איברים עוקבים.", do=show("r-3")),
    P("ובמנה מחלקים במהיר ביותר, אחרי שחושפים בסיסים מוסווים. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$\\ln n\\ll n^k\\ll a^n$"], size=48, shown=1),
   panel=st.card("r-1", "rule", "🔑 $q^n\\to0$, ‏$\\sqrt[n]{a}\\to1$, ‏$\\sqrt[n]{n}\\to1$")
         + st.card("r-2", "rule", "🔑 $\\ln n\\ll n^k\\ll a^n$")
         + st.card("r-3", "rule", "🔑 לא בטוחים? יחס בין איברים עוקבים")
         + st.card("r-4", "trap", "⚠️ חושפים בסיסים מוסווים"))

VIDEO = Video("S07", "ana_seq", "גבולות מיוחדים וסדר גדילה", [title, idea, ex1, ex2, exam, recap], bank={})
