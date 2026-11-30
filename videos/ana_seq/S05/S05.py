# -*- coding: utf-8 -*-
"""S05 · סדרות מונוטוניות וחסומות — video script (build: tools/video/vid.py S05).

Source: courses/ana_seq/C05.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}): prove that
a_n = 1/(n+1) + 1/(n+2) + ... + 1/(2n) converges (increasing: a_{n+1} - a_n = 1/(2n+1) - 1/(2n+2) > 0; bounded:
n terms, each <= 1/(n+1), so a_n < 1). Every free bank item on monotone + bounded is a recursive sequence, owned by
recursive_seq, so none is used here.
Worked examples: a_n = (2n+3)/(n+1) (difference: decreasing, bounded below by 2) and a_n = n^2/2^n (ratio: decreasing
from n = 3 on, positive, limit 0 from a_{n+1} = (n+1)^2/(2n^2) a_n). Avoided on purpose: every C05 quiz item
(n/(n+1), 3^n/n!, the 'converges to what' choice: the theorem is stated without naming the limit, the sums of 1/k^2
and 1/k) and the lesson's 2^n/n!.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True, integer=True)

# ---------------------------------------------------------------- example 1: (2n+3)/(n+1)
a = (2 * n + 3) / (n + 1)
d = sp.simplify(a.subs(n, n + 1) - a)
assert sp.simplify(d + 1 / ((n + 1) * (n + 2))) == 0                  # a_{n+1} - a_n = -1/((n+1)(n+2)) < 0
assert sp.simplify(a - 2 - 1 / (n + 1)) == 0                          # a_n = 2 + 1/(n+1) > 2
assert sp.limit(a, n, sp.oo) == 2

# ---------------------------------------------------------------- example 2: n^2/2^n
b = lambda k: sp.Rational(k**2, 2**k)
ratio = lambda k: b(k + 1) / b(k)
assert ratio(1) == 2 and ratio(2) == sp.Rational(9, 8) and ratio(3) == sp.Rational(16, 18)
assert all(ratio(k) < 1 for k in range(3, 200)) and all(ratio(k) > 1 for k in (1, 2))
assert sp.simplify(((n + 1)**2 / 2**(n + 1)) / (n**2 / 2**n) - (n + 1)**2 / (2 * n**2)) == 0
assert sp.limit((n + 1)**2 / (2 * n**2), n, sp.oo) == sp.Rational(1, 2)
assert sp.limit(n**2 / 2**n, n, sp.oo) == 0

# ---------------------------------------------------------------- exam (original): sum_{k=n+1}^{2n} 1/k
s = lambda m: sum(sp.Rational(1, k) for k in range(m + 1, 2 * m + 1))
for m in range(1, 60):
    diff = s(m + 1) - s(m)
    assert diff == sp.Rational(1, 2 * m + 1) + sp.Rational(1, 2 * m + 2) - sp.Rational(1, m + 1)
    assert diff == sp.Rational(1, 2 * m + 1) - sp.Rational(1, 2 * m + 2) and diff > 0
    assert s(m) <= sp.Rational(m, m + 1) < 1
assert sp.simplify(1 / (2 * n + 1) + 1 / (2 * n + 2) - 1 / (n + 1) - 1 / ((2 * n + 1) * (2 * n + 2))) == 0
assert s(1) == sp.Rational(1, 2) and s(2) == sp.Rational(7, 12) and s(3) == sp.Rational(37, 60)

title = Scene("title", "", [
    P("בסרטון הזה נלמד להוכיח שסדרה מתכנסת, גם כשאי אפשר לחשב את הגבול ישירות."),
    P("נבדוק מונוטוניות בעזרת הפרש או יחס, ונשתמש במשפט: מונוטונית וחסומה, מתכנסת."),
    P("ובסוף נפתור שאלה בסגנון מבחן על סדרה של סכומים.", hold=0.4),
], stage='<div class="kicker">S05 · מבוא לאנליזה: סדרות וגבולות</div><h1>סדרות מונוטוניות וחסומות</h1>'
         '<p>לבדוק מונוטוניות בעזרת הפרש או יחס, ולהשתמש במשפט \'מונוטונית וחסומה מתכנסת\'.</p>',
   layout="title")

idea = Scene("idea", "המשפט והכלים", [
    P("המשפט: סדרה מונוטונית וחסומה, מתכנסת.", do=show("i-0")),
    P("עולה וחסומה מלעיל, או יורדת וחסומה מלרע. האיברים מתקדמים בכיוון אחד, ויש קיר שעוצר אותם.",
      do=show("i-1")),
    P("צריך את שני התנאים. אֶן בריבוע עולה, אבל לא חסומה, והיא שואפת לאינסוף.", do=show("i-t")),
    P("איך בודקים מונוטוניות? דרך ראשונה: ההפרש בין איבר לקודם לו. חיובי פירושו עולה.", do=show("i-2")),
    P("דרך שנייה, לסדרה חיובית: היחס בין איבר לקודם לו. קטן מאחת פירושו יורדת.", do=show("i-3")),
    P("היחס נוח במיוחד כשיש חזקות או עצרות, כי הרבה מתבטל.", do=show("i-r"), hold=0.4),
], stage=w.eqs("i", ["מונוטונית + חסומה ⇐ מתכנסת",
                      "$a_n\\uparrow,\\ a_n\\le M\\qquad a_n\\downarrow,\\ a_n\\ge m$",
                      "$a_{n+1}-a_n&gt;0\\ \\Rightarrow\\ \\uparrow$",
                      "$a_n&gt;0:\\ \\dfrac{a_{n+1}}{a_n}&lt;1\\ \\Rightarrow\\ \\downarrow$"], size=40, gap=28),
   panel=st.card("i-t", "trap", "⚠️ שני התנאים: $n^2$ עולה ולא חסומה")
         + st.card("i-r", "rule", "🔑 חזקות ועצרות: בודקים את היחס"))

ex1 = Scene("ex1", "דוגמה: הפרש", [
    P("דוגמה: שתיים אֶן ועוד שלוש, חלקי אֶן ועוד אחת.", do=show("a-0")),
    P("נחשב את ההפרש בין האיבר הבא לנוכחי. האיבר הבא: מציבים אֶן ועוד אחת במקום אֶן.", do=show("a-1")),
    P("אחרי מכנה משותף, ההפרש יוצא מינוס אחת חלקי אֶן ועוד אחת, כפול אֶן ועוד שתיים.", do=show("a-2")),
    P("זה שלילי לכל אֶן, ולכן הסדרה יורדת.", do=show("a-3")),
    P("חסימה מלרע: נכתוב את האיבר כשתיים ועוד אחת חלקי אֶן ועוד אחת. הוא תמיד גדול משתיים.", do=show("a-4")),
    P("יורדת וחסומה מלרע: מתכנסת. וכאן גם רואים את הגבול, שתיים.", do=show("a-5", "a-ok"), hold=0.4),
], stage=w.eqs("a", ["$a_n=\\dfrac{2n+3}{n+1}$",
                      "$a_{n+1}=\\dfrac{2n+5}{n+2}$",
                      "$a_{n+1}-a_n=\\dfrac{(2n+5)(n+1)-(2n+3)(n+2)}{(n+1)(n+2)}=\\dfrac{-1}{(n+1)(n+2)}$",
                      "$&lt;0\\ \\Rightarrow\\ a_n\\downarrow$",
                      "$a_n=2+\\dfrac{1}{n+1}&gt;2$",
                      "$a_n\\to2$"], size=32, gap=12)
         + g.tag("a-ok", "✓ יורדת וחסומה: מתכנסת"))

ex2 = Scene("ex2", "דוגמה: יחס", [
    P("דוגמה שנייה: אֶן בריבוע חלקי שתיים בחזקת אֶן. יש חזקה, אז בודקים יחס.", do=show("b-0")),
    P("היחס בין האיבר הבא לנוכחי: אֶן ועוד אחת בריבוע, חלקי פעמיים אֶן בריבוע.", do=show("b-1")),
    P("מתי הוא קטן מאחת? באֶן שווה אחת, היחס שתיים. באֶן שווה שתיים, תשע חלקי שמונה. הסדרה עדיין עולה.",
      do=show("b-2")),
    P("ומאֶן שווה שלוש, היחס קטן מאחת: שש עשרה חלקי שמונה עשרה, והלאה רק קטן.", do=show("b-3")),
    P("כלומר הסדרה יורדת מאֶן שווה שלוש והלאה. זה מספיק: ההתחלה לא משנה התכנסות.", do=show("b-4")),
    P("והיא חיובית, כלומר חסומה מלרע באפס. ולכן מתכנסת.", do=show("b-5")),
    P("ואת הגבול מוצאים מהיחס: האיבר הבא שווה ליחס כפול הנוכחי. בגבול, אֶל שווה חצי אֶל, כלומר אֶל שווה אפס.",
      do=show("b-6")),
    P("שימו לב: המעבר לגבול מותר רק אחרי שהוכחנו שהגבול קיים.", do=show("b-t"), hold=0.4),
], stage=w.eqs("b", ["$b_n=\\dfrac{n^2}{2^n}$",
                      "$\\dfrac{b_{n+1}}{b_n}=\\dfrac{(n+1)^2}{2^{n+1}}\\cdot\\dfrac{2^n}{n^2}=\\dfrac{(n+1)^2}{2n^2}$",
                      "$n=1:\\ 2,\\qquad n=2:\\ \\dfrac98$",
                      "$n=3:\\ \\dfrac{16}{18}&lt;1$",
                      "$n\\ge3:\\ b_{n+1}&lt;b_n$",
                      "$b_n&gt;0$",
                      "$L=\\dfrac12L\\ \\Rightarrow\\ L=0$"], size=32, gap=8),
   panel=st.card("b-t", "trap", "⚠️ מציבים $L$ רק אחרי שהוכחנו שהגבול קיים"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: הוכיחו שהסדרה הזאת מתכנסת."),
    P("אֵיי אֶן הוא סכום של אֶן מחוברים: מאחת חלקי אֶן ועוד אחת, ועד אחת חלקי שתיים אֶן.", do=show("e-0")),
    P("כדי להבין אותה, נכתוב את האיבר הבא. שימו לב מה משתנה בשני הקצוות.", do=show("e-1")),
    P("בהתחלה, האיבר אחת חלקי אֶן ועוד אחת יוצא. ובסוף, נכנסים שני איברים חדשים.", do=show("e-t")),
    P("ולכן ההפרש: שני האיברים החדשים, פחות האיבר שיצא.", do=show("e-2")),
    P("ואחת חלקי אֶן ועוד אחת זה שתיים חלקי שתיים אֶן ועוד שתיים. נשאר הפרש של שני שברים.", do=show("e-3")),
    P("המכנה של הראשון קטן יותר, ולכן ההפרש חיובי. הסדרה עולה.", do=show("e-4")),
    P("חסימה מלעיל: יש אֶן מחוברים, וכל אחד קטן או שווה לאחת חלקי אֶן ועוד אחת.", do=show("e-5")),
    P("ולכן הסכום קטן או שווה לאֶן חלקי אֶן ועוד אחת, שקטן מאחת.", do=show("e-6")),
    P("עולה וחסומה מלעיל: הסדרה מתכנסת. השאלה לא ביקשה את הגבול עצמו, רק את ההתכנסות.", do=show("e-ok"),
      hold=0.5),
], stage=w.eqs("e", ["$a_n=\\dfrac{1}{n+1}+\\dfrac{1}{n+2}+\\dots+\\dfrac{1}{2n}$",
                      "$a_{n+1}=\\dfrac{1}{n+2}+\\dots+\\dfrac{1}{2n}+\\dfrac{1}{2n+1}+\\dfrac{1}{2n+2}$",
                      "$a_{n+1}-a_n=\\dfrac{1}{2n+1}+\\dfrac{1}{2n+2}-\\dfrac{1}{n+1}$",
                      "$=\\dfrac{1}{2n+1}-\\dfrac{1}{2n+2}$",
                      "$&gt;0\\ \\Rightarrow\\ a_n\\uparrow$",
                      "$a_n\\le n\\cdot\\dfrac{1}{n+1}$",
                      "$=\\dfrac{n}{n+1}&lt;1$"], size=30, gap=6)
         + g.tag("e-ok", "✓ עולה וחסומה: מתכנסת"),
   panel=w.stem("בסגנון מבחן", "הוכיחו שהסדרה <span class=\"nobr\">$a_n=\\sum\\limits_{k=n+1}^{2n}\\dfrac1k$</span> מתכנסת.")
         + st.card("e-t", "trap", "⚠️ ב-$a_{n+1}$ משתנים <b>שני</b> הקצוות: יוצא $\\frac{1}{n+1}$, נכנסים שניים"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מונוטונית וחסומה, מתכנסת. וצריך את שני התנאים.", do=show("r-1")),
    P("מונוטוניות: הפרש בין איברים עוקבים, או יחס לסדרה חיובית, במיוחד עם חזקות ועצרות.", do=show("r-2")),
    P("מספיק שהסדרה מונוטונית מאֶן מסוים והלאה.", do=show("r-3")),
    P("ובסדרה של סכומים, כותבים את האיבר הבא בזהירות: שני הקצוות זזים. נתראה ברמה הבאה.", do=show("r-4"),
      hold=0.6),
], stage=w.eqs("rs", ["$a_{n+1}-a_n$",
                       "$\\dfrac{a_{n+1}}{a_n}$"], size=48, gap=50, shown=2),
   panel=st.card("r-1", "rule", "🔑 מונוטונית + חסומה ⇐ מתכנסת")
         + st.card("r-2", "rule", "🔑 הפרש, או יחס עם חזקות ועצרות")
         + st.card("r-3", "rule", "🔑 מספיק מ-$N$ מסוים")
         + st.card("r-4", "trap", "⚠️ בסכום: שני הקצוות זזים"))

VIDEO = Video("S05", "ana_seq", "סדרות מונוטוניות וחסומות", [title, idea, ex1, ex2, exam, recap], bank={})
