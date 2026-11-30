# -*- coding: utf-8 -*-
"""S01 · ממשיים, ערך מוחלט, sup ו-inf — video script (build: tools/video/vid.py S01).

Source: courses/ana_seq/C01.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}): the set
A = {x : |2x-3| < x}; solve it (the open interval (1,3)) and find sup, inf, max, min. The bank has no free
sup/inf or absolute-value question (every free sequences_limits item is a recursive sequence, owned by recursive_seq).
Worked examples: |x+2| >= 3 (outside a distance: two rays) and B = {3 + 2/n} (max 5, inf 3 not attained, with the
epsilon characterization: n > 2/eps). Avoided on purpose: every C01 quiz item (|x-3|<2, |2x+1|<=7, n/(n+1),
(-1)^n + 1/n, and the eps-characterization question is not posed as a choice).
"""
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

x = sp.Symbol("x", real=True)
n = sp.Symbol("n", positive=True, integer=True)
S = sp.solve_univariate_inequality

# ---------------------------------------------------------------- the abs-value rule on a sample
assert S(sp.Abs(x - 4) < 1, x, relational=False) == sp.Interval.open(3, 5)

# ---------------------------------------------------------------- example 1: |x+2| >= 3
E1 = S(sp.Abs(x + 2) >= 3, x, relational=False)
assert E1 == sp.Union(sp.Interval(-sp.oo, -5), sp.Interval(1, sp.oo))

# ---------------------------------------------------------------- example 2: B = {3 + 2/n}
b = 3 + 2 / n
B5 = [b.subs(n, k) for k in range(1, 6)]
assert B5 == [5, 4, sp.Rational(11, 3), sp.Rational(7, 2), sp.Rational(17, 5)]
assert all(B5[i] > B5[i + 1] for i in range(4))                     # decreasing: the first term is the max
assert sp.limit(b, n, sp.oo) == 3 and all(v > 3 for v in B5)         # every term above 3, none equal to 3
eps = sp.Rational(1, 10)                                             # eps = 0.1: n > 2/eps = 20, e.g. n = 21
assert b.subs(n, 21) < 3 + eps and b.subs(n, 20) == 3 + eps

# ---------------------------------------------------------------- exam (original): A = {x : |2x-3| < x}
A = S(sp.Abs(2 * x - 3) < x, x, relational=False)
assert A == sp.Interval.open(1, 3)
assert S(sp.Abs(2 * x - 3) < x, x, relational=False).intersect(sp.Interval(-sp.oo, 0)) == sp.S.EmptySet
assert sp.Interval.open(1, 3).sup == 3 and sp.Interval.open(1, 3).inf == 1
assert 3 not in A and 1 not in A


def nl(pfx, lo, hi, ticks, w_=860, h=120):
    return w.NumLine(pfx, lo, hi, ticks, w=w_, h=h)


# number line of example 1
n1 = nl("n1", -9, 5, [(-5, "-5"), (-2, "-2"), (1, "1")])
n1.tag("n1-c", -2, "מרכז")
n1.seg("n1-s0", None, -5)
n1.seg("n1-s1", 1, None)
n1.end("n1-e0", -5, True)
n1.end("n1-e1", 1, True)

# the set B on a line
n2 = nl("n2", 2.6, 5.4, [(3, "3"), (4, "4"), (5, "5")], h=130)
for k in range(1, 9):
    n2.end(f"n2-d{k}", float(b.subs(n, k)), True, kind="a")
n2.end("n2-inf", 3, False, kind="bad")
n2.seg("n2-eps", 3, 3.1, kind="b")

# the exam set A
n3 = nl("n3", -1, 5, [(0, "0"), (1, "1"), (1.5, "1.5"), (3, "3")])
n3.seg("n3-s", 1, 3)
n3.end("n3-e1", 1, False)
n3.end("n3-e3", 3, False)

title = Scene("title", "", [
    P("בסרטון הזה נכיר את שני הכלים שפותחים את הקורס מבוא לאנליזה."),
    P("ערך מוחלט, שאותו נקרא כמרחק על הציר, וסופרמום ואינפימום של קבוצה."),
    P("ובסוף נפתור שאלה בסגנון מבחן שמשלבת את שניהם.", hold=0.4),
], stage='<div class="kicker">S01 · מבוא לאנליזה: סדרות וגבולות</div><h1>ערך מוחלט, sup ו-inf</h1>'
         '<p>לפתור אי-שוויונות עם ערך מוחלט ולמצוא סופרמום ואינפימום של קבוצה.</p>',
   layout="title")

absv = Scene("abs", "ערך מוחלט כמרחק", [
    P("הערך המוחלט של אִקְס פחות אֵיי הוא המרחק בין אִקְס לאֵיי על הציר.", do=show("m-0")),
    P("ולכן מרחק קטן מאָר פירושו: אִקְס נמצא בתוך קטע שמרכזו אֵיי ורדיוסו אָר.", do=show("m-1")),
    P("ומרחק גדול מאָר פירושו ההפך: מחוץ לקטע, כלומר שתי קרניים.", do=show("m-2")),
    P("למשל, אִקְס במרחק פחות מאחת מארבע: הקטע הפתוח משלוש עד חמש.", do=show("m-3")),
    P("וכלי נוסף שחוזר כל הזמן: אי-שוויון המשולש.", do=show("m-4")),
    P("הערך המוחלט של סכום קטן או שווה לסכום הערכים המוחלטים.", do=show("m-r"), hold=0.4),
], stage=w.eqs("m", ["$|x-a|$ = המרחק בין $x$ ל-$a$",
                      "$|x-a|&lt;r\\iff a-r&lt;x&lt;a+r$",
                      "$|x-a|&gt;r$: &nbsp;$x&lt;a-r$ או $x&gt;a+r$",
                      "$|x-4|&lt;1\\iff 3&lt;x&lt;5$",
                      "$|a+b|\\le|a|+|b|$"], size=42, gap=26),
   panel=st.card("m-r", "rule", "🔑 $|x-a|$ = המרחק בין $x$ ל-$a$"))

ex1 = Scene("ex1", "דוגמה: מחוץ לקטע", [
    P("דוגמה: $|x+2|\\ge3$.",
      say="דוגמה: הערך המוחלט של אִקְס ועוד שתיים, גדול או שווה לשלוש.", do=show("a-0")),
    P("קודם כותבים אותו כמרחק: אִקְס ועוד שתיים זה אִקְס פחות מינוס שתיים. המרכז הוא מינוס שתיים.",
      do=show("a-1", "n1-c")),
    P("המרחק של אִקְס ממינוס שתיים הוא לפחות שלוש. כלומר, אִקְס רחוק מהמרכז, לא קרוב אליו.", do=show("a-2")),
    P("שלוש צעדים שמאלה מהמרכז מגיעים למינוס חמש, ושלוש צעדים ימינה מגיעים לאחת.",
      do=show("n1-e0", "n1-e1")),
    P("ולכן הפתרון: אִקְס קטן או שווה למינוס חמש, או אִקְס גדול או שווה לאחת.",
      do=show("a-3", "n1-s0", "n1-s1")),
    P("הקצוות נכללים, כי אי-השוויון חלש: במינוס חמש ובאחת המרחק הוא בדיוק שלוש.", do=show("a-t")),
    P("והשגיאה הנפוצה: לכתוב קטע אחד באמצע. גדול מ-, זה תמיד שתי קרניים.", do=show("a-w"), hold=0.4),
], stage=w.eqs("a", ["$|x+2|\\ge3$",
                      "$|x-(-2)|\\ge3$",
                      "$x+2\\le-3$ או $x+2\\ge3$",
                      "$x\\in(-\\infty,-5]\\cup[1,\\infty)$"], size=40, gap=18)
         + f'<div class="iv-col">{n1.svg()}</div>',
   panel=st.card("a-t", "rule", "🔑 אי-שוויון חלש: הקצוות נכללים")
         + st.card("a-w", "trap", "⚠️ $|\\dots|\\ge r$ זה מחוץ לקטע: שתי קרניים"))

supd = Scene("sup", "סופרמום ואינפימום", [
    P("עכשיו קבוצות. מספר אֶם הוא חסם מלעיל של קבוצה, אם כל איבר בקבוצה קטן או שווה לו.", do=show("s-0")),
    P("לקבוצה חסומה יש הרבה חסמים כאלה. הסופרמום הוא החסם מלעיל הקטן ביותר.", do=show("s-1")),
    P("ואיך בודקים שחסם הוא הקטן ביותר? מראים שכל מספר קטן ממנו כבר אינו חסם.", do=show("s-2")),
    P("כלומר, לכל אפסילון חיובי יש איבר בקבוצה שגדול מאֶם פחות אפסילון.", do=show("s-3")),
    P("האינפימום מוגדר באותו אופן מלמטה: החסם מלרע הגדול ביותר.", do=show("s-4")),
    P("ואם הסופרמום שייך לקבוצה, הוא גם המקסימום שלה. אבל זה לא חייב לקרות.", do=show("s-t"), hold=0.4),
], stage=w.eqs("s", ["$a\\le M\\quad\\forall a\\in A$",
                      "$\\sup\\,A$ = החסם מלעיל הקטן ביותר",
                      "$M-\\varepsilon$ כבר אינו חסם",
                      "$\\forall\\varepsilon&gt;0\\ \\exists a\\in A:\\ a&gt;M-\\varepsilon$",
                      "$\\inf\\,A$ = החסם מלרע הגדול ביותר"], size=40, gap=22),
   panel=st.card("s-t", "trap", "⚠️ $\\sup\\,A\\in A$ רק אם יש מקסימום"))

ex2 = Scene("ex2", "דוגמה: sup ו-inf", [
    P("דוגמה: הקבוצה של כל המספרים שלוש ועוד שתיים חלקי אֶן, עבור אֶן טבעי.", do=show("b-0")),
    P("נכתוב כמה איברים: חמש, ארבע, שלוש ושליש, שלוש וחצי...",
      do=show("b-1", "n2-d1", "n2-d2", "n2-d3", "n2-d4")),
    P("ככל שאֶן גדל, שתיים חלקי אֶן קטן. האיברים יורדים ומצטופפים ליד שלוש.",
      do=show("n2-d5", "n2-d6", "n2-d7", "n2-d8")),
    P("האיבר הגדול ביותר הוא הראשון, חמש. הוא שייך לקבוצה, ולכן הסופרמום הוא חמש והוא גם המקסימום.",
      do=show("b-2")),
    P("למטה: כל איבר גדול משלוש, כי שתיים חלקי אֶן חיובי. אז שלוש הוא חסם מלרע.", do=show("b-3", "n2-inf")),
    P("האם יש חסם מלרע גדול יותר? ניקח אפסילון חיובי, ונחפש איבר מתחת לשלוש ועוד אפסילון.",
      do=show("b-4", "n2-eps")),
    P("צריך ששתיים חלקי אֶן יהיה קטן מאפסילון, כלומר אֶן גדול משתיים חלקי אפסילון. ואֶן כזה תמיד קיים.",
      do=show("b-5")),
    P("למשל עבור אפסילון אחת עשירית, אֶן עשרים ואחת מתאים.", do=show("b-6")),
    P("ולכן האינפימום הוא שלוש. אבל אף איבר אינו שווה לשלוש, כך שאין מינימום.", do=show("b-ok"), hold=0.4),
], stage=f'<div class="iv-col">{n2.svg()}</div>'
         + w.eqs("b", ["$B=\\left\\{3+\\dfrac2n:\\ n\\in\\mathbb{N}\\right\\}$",
                        "$5,\\ 4,\\ 3\\tfrac13,\\ 3\\tfrac12,\\ \\dots$",
                        "$\\sup\\,B=\\max\\,B=5$",
                        "$3+\\dfrac2n&gt;3\\quad\\forall n$",
                        "$3+\\dfrac2n&lt;3+\\varepsilon$",
                        "$\\iff n&gt;\\dfrac2\\varepsilon$",
                        "$\\varepsilon=0.1:\\ n=21,\\ 3+\\dfrac{2}{21}&lt;3.1$"], size=34, gap=10),
   panel=st.card("b-ok", "rule", "🔑 $\\inf\\,B=3$, ואין מינימום: $3\\notin B$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן. מצאו את הסופרמום, האינפימום, המקסימום והמינימום של הקבוצה הזאת.",
      say="ועכשיו שאלה בסגנון מבחן. מצאו את הסופרמום, האינפימום, המקסימום והמינימום של הקבוצה הזאת."),
    P("קודם כול צריך לדעת מה הקבוצה. כלומר, לפתור את אי-השוויון."),
    P("שימו לב: בצד ימין יש אִקְס, לא מספר. ערך מוחלט אף פעם אינו שלילי.", do=show("e-0")),
    P("לכן אם אִקְס קטן או שווה לאפס, אין פתרון. נשארים רק אִקְסים חיוביים.", do=show("e-1")),
    P("ועבור אִקְס חיובי פותחים כרגיל: שתיים אִקְס פחות שלוש בין מינוס אִקְס לאִקְס.", do=show("e-2")),
    P("השמאלי נותן שלוש אִקְס גדול משלוש, כלומר אִקְס גדול מאחת.", do=show("e-3")),
    P("והימני נותן אִקְס קטן משלוש. ולכן הקבוצה היא הקטע הפתוח מאחת עד שלוש.", do=show("e-4", "n3-s", "n3-e1", "n3-e3")),
    P("בדיקה בנקודה אחת: באחת וחצי, הערך המוחלט הוא אפס, וזה אכן קטן מאחת וחצי.", do=show("e-5")),
    P("עכשיו התשובה: הסופרמום שלוש והאינפימום אחת. שניהם לא שייכים לקבוצה.", do=show("e-6")),
    P("ולכן אין מקסימום ואין מינימום. הקצוות לא נכללים, כי אי-השוויון חזק.", do=show("e-ok")),
    P("המלכודת: לשכוח שבצד ימין יש משתנה, או לכתוב סופרמום בלי להגיד שאין מקסימום.", do=show("e-t"),
      hold=0.5),
], stage=w.eqs("e", ["$|2x-3|\\ge0$",
                      "$x\\le0$: אין פתרון",
                      "$-x&lt;2x-3&lt;x$",
                      "$3x&gt;3\\ \\Rightarrow\\ x&gt;1$",
                      "$x&lt;3\\ \\Rightarrow\\ A=(1,3)$",
                      "$x=1.5:\\ |0|=0&lt;1.5\\ \\checkmark$",
                      "$\\sup\\,A=3,\\quad \\inf\\,A=1$"], size=34, gap=10)
         + f'<div class="iv-col">{n3.svg()}</div>'
         + g.tag("e-ok", "✓ אין max ואין min"),
   panel=w.stem("בסגנון מבחן", "נתונה הקבוצה <span class=\"nobr\">$A=\\{x\\in\\mathbb{R}:\\ |2x-3|&lt;x\\}$</span>. "
                "מצאו את $\\sup\\,A$, $\\inf\\,A$, ובדקו אם יש לה מקסימום ומינימום.")
         + st.card("e-t", "trap", "⚠️ משתנה בצד ימין: קודם לבדוק את הסימן שלו"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ערך מוחלט של הפרש הוא מרחק. קטן מ-, זה קטע. גדול מ-, אלה שתי קרניים.", do=show("r-1")),
    P("הסופרמום הוא החסם מלעיל הקטן ביותר, והאינפימום הוא החסם מלרע הגדול ביותר.", do=show("r-2")),
    P("ומראים שאין חסם טוב יותר בעזרת אפסילון: יש איבר קרוב כרצוננו.", do=show("r-3")),
    P("ותמיד בודקים אם הוא שייך לקבוצה: רק אז הוא מקסימום או מינימום. נתראה ברמה הבאה.", do=show("r-4"),
      hold=0.6),
], stage=w.eqs("rs", ["$|x-a|&lt;r\\iff a-r&lt;x&lt;a+r$",
                       "$\\forall\\varepsilon&gt;0\\ \\exists a\\in A:\\ a&gt;\\sup\\,A-\\varepsilon$"], size=40, gap=50, shown=2),
   panel=st.card("r-1", "rule", "🔑 ערך מוחלט = מרחק")
         + st.card("r-2", "rule", "🔑 sup: החסם מלעיל הקטן ביותר")
         + st.card("r-3", "rule", "🔑 אפסילון: אין חסם קטן יותר")
         + st.card("r-4", "trap", "⚠️ sup הוא max רק אם הוא שייך לקבוצה"))

VIDEO = Video("S01", "ana_seq", "ערך מוחלט, sup ו-inf", [title, absv, ex1, supd, ex2, exam, recap], bank={})
