# -*- coding: utf-8 -*-
"""S08 · מבחן מסכם: גבולות של סדרות מהמבחנים — boss walkthrough (build: tools/video/vid.py S08).

Source: courses/ana_seq/C08.js (boss: true). The boss quiz uses 19A-A-Q2a, 24A-B-Q3a, 22A-A-Q2a, 22B-B-Q2a, so none
of them is solved here. Three exam questions, each with another tool:
  1. 22B-A-Q1b (bank, open question, key None): factorials over factorials times sin((C+1)/(n+1)^2). Factor out
     (n+1)! and n!, then sin u_n = u_n * (sin u_n / u_n) with u_n -> 0: the limit (A+2)(C+1). It is a free id (not
     in app_config.quiz_ids()) and no quiz item of any course has factorials with a sine.
  2. original בסגנון מבחן: lim ((n+1)/(n-1))^{n^2/(n+2)} = e^2 (1^infinity, t_n = 2/(n-1)).
  3. original בסגנון מבחן: sup, inf, max, min of A = {(-1)^n (n^2-1)/(n^2+1)}: split by parity, monotone pieces
     with limits 1 and -1: sup 1, inf -1, no max or min.
Avoided on purpose: every C01–C08 quiz item (and the boss ids above); Q2 differs from C06-Q4 ((n+2)/(n-1))^n and
from 24A-B-Q3a; Q3 differs from C01-Q4/Q5 ((-1)^n + 1/n).
"""
import mpmath as mp
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True, integer=True)
A_, C_ = sp.symbols("A C", nonnegative=True)
lim = lambda e: sp.limit(e, n, sp.oo)

# ---------------------------------------------------------------- Q1: 22B-A-Q1b
Q = BANK["22B-A-Q1b"]
assert Q.get("correctId") is None and "\\sin\\frac{C+1}{(n+1)^2}" in Q["question"]
assert "(A+2)(C+1)" in Q["solution"].replace(" ", "")
frac = (sp.factorial(n + 2) + (A_ + 1) * n * sp.factorial(n + 1)) / (sp.factorial(n + 1) - n * sp.factorial(n))
assert sp.simplify(sp.combsimp(frac) - (n + 1) * ((A_ + 2) * n + 2)) == 0
assert sp.simplify(sp.combsimp(sp.factorial(n + 1) - n * sp.factorial(n)) - sp.factorial(n)) == 0
assert sp.simplify((n + 1) * ((A_ + 2) * n + 2) - sp.factorial(n + 1) / sp.factorial(n) * ((n + 2) + (A_ + 1) * n)) == 0
assert sp.limit(((A_ + 2) * n + 2) / (n + 1), n, sp.oo) == A_ + 2
mp.mp.dps = 40
for a in range(10):
    for c in range(10):
        N = mp.mpf(10)**8
        val = (N + 1) * ((a + 2) * N + 2) * mp.sin((c + 1) / (N + 1)**2)
        assert abs(val - (a + 2) * (c + 1)) < 1e-6
assert (3 + 2) * (5 + 1) == 30                                             # the sample digits A = 3, C = 5

# ---------------------------------------------------------------- Q2 (original): ((n+1)/(n-1))^{n^2/(n+2)}
t = (n + 1) / (n - 1) - 1
assert sp.simplify(t - 2 / (n - 1)) == 0
prod = 2 / (n - 1) * n**2 / (n + 2)
assert lim(prod) == 2
assert lim(((n + 1) / (n - 1))**(n**2 / (n + 2))) == sp.exp(2)

# ---------------------------------------------------------------- Q3 (original): A = {(-1)^n (n^2-1)/(n^2+1)}
f = (n**2 - 1) / (n**2 + 1)
assert sp.simplify(f - (1 - 2 / (n**2 + 1))) == 0                      # increasing in n, below 1
el = lambda k: (-1)**k * sp.Rational(k**2 - 1, k**2 + 1)
ev, od = [el(k) for k in range(2, 60, 2)], [el(k) for k in range(1, 60, 2)]
assert el(1) == 0 and el(2) == sp.Rational(3, 5) and el(3) == sp.Rational(-4, 5)
assert all(ev[i] < ev[i + 1] < 1 for i in range(len(ev) - 1))
assert all(od[i] > od[i + 1] > -1 for i in range(len(od) - 1))
assert lim(f) == 1

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של הקורס: שלוש שאלות מבחן על גבולות של סדרות, כל אחת עם כלי אחר."),
    P("עצרות וסינוס, אחת בחזקת אינסוף, וסופרמום של קבוצה שמוגדרת בעזרת סדרה."),
    P("לפני כל פתרון, עצרו את הסרטון ונסו לבד.", hold=0.4),
], stage='<div class="kicker">S08 · מבוא לאנליזה: סדרות וגבולות</div><h1>מבחן מסכם: גבולות של סדרות</h1>'
         '<p>לפתור עד הסוף שאלות מבחן על גבולות של סדרות, כל אחת בכלי אחר.</p>',
   layout="title")

q1 = Scene("q1", "שאלה 1: עצרות וסינוס", [
    P("שאלה ראשונה, ממבחן. יש בה פרמטרים, אֵיי וסִי, ספרות מתעודת הזהות. נפתור באופן כללי.",
      say="שאלה ראשונה, ממבחן. יש בה פרמטרים, אֵיי וסִי, ספרות מתעודת הזהות. נפתור באופן כללי."),
    P("המונה והמכנה שואפים לאינסוף, והסינוס שואף לאפס. אינסוף כפול אפס: צריך לעבוד."),
    P("קודם העצרות. אֶן ועוד שתיים עצרת, זה אֶן ועוד שתיים כפול אֶן ועוד אחת עצרת.", do=show("a-0")),
    P("אז במונה מוציאים גורם משותף, אֶן ועוד אחת עצרת. בסוגריים נשאר ביטוי לינארי.", do=show("a-1")),
    P("ובמכנה, אֶן ועוד אחת עצרת זה אֶן ועוד אחת כפול אֶן עצרת. מוציאים אֶן עצרת, ונשאר אחת.", do=show("a-2")),
    P("המנה של העצרות היא אֶן ועוד אחת. השבר כולו: אֶן ועוד אחת, כפול הביטוי הלינארי.", do=show("a-3")),
    P("עכשיו הסינוס. הארגומנט שלו שואף לאפס. נקרא לו יוּ אֶן.", do=show("a-4")),
    P("כותבים סינוס של יוּ אֶן כיוּ אֶן, כפול סינוס יוּ אֶן חלקי יוּ אֶן. והמנה הזאת שואפת לאחת.", do=show("a-5")),
    P("נשאר: אֶן ועוד אחת, כפול הביטוי הלינארי, כפול סִי ועוד אחת, חלקי אֶן ועוד אחת בריבוע.", do=show("a-6")),
    P("אֶן ועוד אחת מצטמצם פעם אחת, והגבול: אֵיי ועוד שתיים, כפול סִי ועוד אחת.", do=show("a-7", "a-ok")),
    P("למשל, אם אֵיי שלוש וסִי חמש, התשובה שלושים.", do=show("a-8")),
    P("המלכודות: לשכוח את הגורם סִי ועוד אחת מהסינוס, או לצמצם עצרות בלי להוציא גורם משותף.",
      do=show("a-t"), hold=0.5),
], stage=w.eqs("a", ["$(n+2)!=(n+2)(n+1)!$",
                      "מונה: $(n+1)!\\left[(n+2)+(A+1)n\\right]$",
                      "מכנה: $n!\\left[(n+1)-n\\right]=n!$",
                      "שבר: $(n+1)\\left((A+2)n+2\\right)$",
                      "$u_n=\\dfrac{C+1}{(n+1)^2}\\to0$",
                      "$\\sin\\,u_n=u_n\\cdot\\dfrac{\\sin\\,u_n}{u_n},\\quad\\dfrac{\\sin\\,u_n}{u_n}\\to1$",
                      "$(n+1)\\left((A+2)n+2\\right)\\cdot\\dfrac{C+1}{(n+1)^2}\\cdot\\dfrac{\\sin\\,u_n}{u_n}$",
                      "$=(C+1)\\dfrac{(A+2)n+2}{n+1}\\cdot\\dfrac{\\sin\\,u_n}{u_n}\\to(A+2)(C+1)$",
                      "$A=3,\\ C=5:\\ 5\\cdot6=30$"], size=26, gap=4)
         + g.tag("a-ok", "✓ $(A+2)(C+1)$"),
   panel=w.stem(Q["id"], "חשבו את הגבול:<br><span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\frac{(n+2)!+(A+1)\\,n\\,(n+1)!}{(n+1)!-n\\cdot n!}\\,\\sin\\,\\frac{C+1}{(n+1)^2}$</span>")
         + st.card("a-t", "trap", "⚠️ לא לשכוח את $C+1$ מהארגומנט של הסינוס"))

q2 = Scene("q2", "שאלה 2: אחת בחזקת אינסוף", [
    P("שאלה שנייה, בסגנון מבחן: אֶן ועוד אחת חלקי אֶן פחות אחת, בחזקת אֶן בריבוע חלקי אֶן ועוד שתיים."),
    P("הבסיס שואף לאחת, והמעריך שואף לאינסוף. זו צורת אחת בחזקת אינסוף.", do=show("b-0")),
    P("טִי אֶן: הבסיס פחות אחת. מכנה משותף, ויוצא שתיים חלקי אֶן פחות אחת.", do=show("b-1")),
    P("כופלים במעריך: שתיים אֶן בריבוע, חלקי אֶן פחות אחת כפול אֶן ועוד שתיים.", do=show("b-2")),
    P("במונה ובמכנה מעלה שתיים, והמקדמים המובילים שתיים ואחת. המכפלה שואפת לשתיים.", do=show("b-3")),
    P("ולכן הגבול: אִי בריבוע.", do=show("b-4", "b-ok")),
    P("המלכודת: לראות בסיס ששואף לאחת ולכתוב שהגבול אחת. או לכפול רק באֶן, ולא במעריך המלא.",
      do=show("b-t"), hold=0.5),
], stage=w.eqs("b", ["$\\dfrac{n+1}{n-1}\\to1,\\quad\\dfrac{n^2}{n+2}\\to\\infty$",
                      "$t_n=\\dfrac{n+1}{n-1}-1=\\dfrac{2}{n-1}$",
                      "$t_n\\cdot\\dfrac{n^2}{n+2}=\\dfrac{2n^2}{(n-1)(n+2)}$",
                      "$=\\dfrac{2}{\\left(1-\\frac1n\\right)\\left(1+\\frac2n\\right)}\\to2$",
                      "$\\to e^{2}$"], size=36, gap=16)
         + g.tag("b-ok", "✓ $e^2$"),
   panel=w.stem("בסגנון מבחן", "חשבו את הגבול <span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\left(\\dfrac{n+1}{n-1}\\right)^{\\frac{n^2}{n+2}}$</span>.")
         + st.card("b-t", "trap", "⚠️ כופלים במעריך המלא, $\\frac{n^2}{n+2}$"))

q3 = Scene("q3", "שאלה 3: sup ו-inf של סדרה", [
    P("שאלה שלישית, בסגנון מבחן: מצאו סופרמום, אינפימום, מקסימום ומינימום של הקבוצה הזאת."),
    P("הגורם מינוס אחת בחזקת אֶן מחליף סימן. לכן מפצלים: אֶן זוגי, ואֶן אי-זוגי.", do=show("c-0")),
    P("נכתוב את השבר כאחת, פחות שתיים חלקי אֶן בריבוע ועוד אחת. ככל שאֶן גדל, הוא עולה, ושואף לאחת.",
      do=show("c-1")),
    P("באֶן זוגי, האיברים חיוביים: שלוש חמישיות, והלאה עולים לכיוון אחת. אבל אף פעם לא מגיעים.",
      do=show("c-2")),
    P("באֶן אי-זוגי, האיברים שליליים: אפס, מינוס ארבע חמישיות, והלאה יורדים לכיוון מינוס אחת.",
      do=show("c-3")),
    P("כל האיברים בין מינוס אחת לאחת. ויש איברים קרובים כרצוננו לאחת, כי האיברים הזוגיים שואפים אליה.",
      do=show("c-4")),
    P("ולכן הסופרמום אחת, ובאותו אופן האינפימום מינוס אחת.", do=show("c-5", "c-ok")),
    P("שניהם לא שייכים לקבוצה, ולכן אין מקסימום ואין מינימום.", do=show("c-6")),
    P("המלכודת: לבחור את האיבר הראשון, אפס, כמינימום, רק כי הוא הראשון. האיברים האי-זוגיים יורדים מתחתיו.",
      do=show("c-t"), hold=0.5),
], stage=w.eqs("c", ["$(-1)^{2k}=1,\\qquad(-1)^{2k-1}=-1$",
                      "$\\dfrac{n^2-1}{n^2+1}=1-\\dfrac{2}{n^2+1}\\to1$",
                      "$\\dfrac35&lt;\\dfrac{15}{17}&lt;\\dfrac{35}{37}&lt;\\dots\\to1$",
                      "$0&gt;-\\dfrac45&gt;-\\dfrac{12}{13}&gt;\\dots\\to-1$",
                      "$-1&lt;a&lt;1\\quad\\forall a\\in A$",
                      "$\\sup\\,A=1,\\qquad\\inf\\,A=-1$",
                      "$1,-1\\notin A$"], size=32, gap=8)
         + g.tag("c-ok", "✓ sup = 1, inf = −1"),
   panel=w.stem("בסגנון מבחן", "נתונה <span class=\"nobr\">$A=\\left\\{(-1)^n\\dfrac{n^2-1}{n^2+1}:\\ n\\in\\mathbb{N}\\right\\}$</span>. "
                "מצאו $\\sup\\,A$, $\\inf\\,A$, ובדקו אם יש מקסימום ומינימום.")
         + st.card("c-t", "trap", "⚠️ האיבר הראשון אינו בהכרח המינימום"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: עצרות מפשטים בהוצאת גורם משותף, וסינוס של משהו ששואף לאפס כותבים כמנה ששואפת לאחת.",
      do=show("r-1")),
    P("אחת בחזקת אינסוף: אִי בחזקת הגבול של טִי אֶן כפול המעריך המלא.", do=show("r-2")),
    P("וקבוצה עם מינוס אחת בחזקת אֶן מפצלים לזוגיים ולאי-זוגיים.", do=show("r-3")),
    P("סיימתם את הקורס על סדרות וגבולות. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$\\dfrac{\\sin\\,u_n}{u_n}\\to1\\quad(u_n\\to0)$",
                       "$(1+t_n)^{b_n}\\to e^{\\lim t_nb_n}$"], size=44, gap=50, shown=2),
   panel=st.card("r-1", "rule", "🔑 עצרות: גורם משותף. סינוס קטן: $\\frac{\\sin\\,u}{u}\\to1$")
         + st.card("r-2", "rule", "🔑 $1^\\infty$: מכפלה במעריך המלא")
         + st.card("r-3", "rule", "🔑 $(-1)^n$: זוגיים ואי-זוגיים")
         + st.card("r-4", "plain", "🏆 בהצלחה במבחן!"))

VIDEO = Video("S08", "ana_seq", "מבחן מסכם: גבולות של סדרות", [title, q1, q2, q3, recap],
              bank={"22B-A-Q1b": None})
