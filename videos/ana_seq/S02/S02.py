# -*- coding: utf-8 -*-
"""S02 · הגדרת הגבול של סדרה — video script (build: tools/video/vid.py S02).

Source: courses/ana_seq/C02.js (lesson + goal). Exam anchor: original question בסגנון מבחן (bank={}): prove by the
eps-N definition that (2n-1)/(n+3) -> 2 (|a_n - 2| = 7/(n+3), N = ceil(7/eps)). The bank has no free eps-N question.
Worked examples: a_n = (3n+1)/(n+2) -> 3 (|a_n-3| = 5/(n+2); eps = 0.5 gives N = 8 on a graph, eps = 0.1 gives
N = 48: N depends on eps), and b_n = sin(n*pi/2) = 1, 0, -1, 0, ... which has no limit (eps = 1/2 fails for every L).
Avoided on purpose: every C02 quiz item (1/n with eps 0.01, n/(n+1) with eps 0.1, the quantifier-order choice,
(-1)^n, the true/false list about bounded / convergent sequences is not posed or answered as a list).
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide
import stage as st
import w_investigation as w
import w_integration as g

n = sp.Symbol("n", positive=True, integer=True)
eps = sp.Symbol("epsilon", positive=True)

# ---------------------------------------------------------------- example 1: (3n+1)/(n+2) -> 3
a = (3 * n + 1) / (n + 2)
assert sp.limit(a, n, sp.oo) == 3
assert sp.simplify(3 - a - 5 / (n + 2)) == 0                      # |a_n - 3| = 5/(n+2)  (a_n < 3)


def smallest_N(dist, e, upto=1000):
    """the smallest N with dist(n) < e for every n > N (dist decreasing, so checking up to `upto` is enough)"""
    bad = [k for k in range(1, upto) if not dist(k) < e]
    return max(bad) if bad else 0


d1 = lambda k: sp.Rational(5, k + 2)
assert smallest_N(d1, sp.Rational(1, 2)) == 8 and d1(8) == sp.Rational(1, 2)
assert smallest_N(d1, sp.Rational(1, 10)) == 48 and d1(48) == sp.Rational(1, 10) and d1(49) < sp.Rational(1, 10)

# ---------------------------------------------------------------- example 2: sin(n pi/2) has no limit
bvals = [sp.sin(k * sp.pi / 2) for k in range(1, 9)]
assert bvals == [1, 0, -1, 0, 1, 0, -1, 0]
# |1 - L| < 1/2 and |-1 - L| < 1/2 would give 2 = |1 - (-1)| < 1: impossible, for every L
assert all(not (abs(1 - L) < 0.5 and abs(-1 - L) < 0.5) for L in [x / 100 for x in range(-300, 301)])

# ---------------------------------------------------------------- exam (original): (2n-1)/(n+3) -> 2
c = (2 * n - 1) / (n + 3)
assert sp.limit(c, n, sp.oo) == 2
assert sp.simplify(2 - c - 7 / (n + 3)) == 0                      # |a_n - 2| = 7/(n+3)
for e in (sp.Rational(1, 2), sp.Rational(1, 10), sp.Rational(1, 1000), sp.Rational(3, 1)):
    N = math.ceil(7 / e)
    assert all(sp.Rational(7, k + 3) < e for k in range(N + 1, N + 200))

# ---------------------------------------------------------------- graph of example 1 with the eps = 0.5 band
G = w.Graph("g1", (0, 20.8), (1, 3.7), w=860, h=330, xname="n", yname="aₙ",
            xticks=[(k, str(k)) for k in (2, 4, 6, 8, 10, 12, 14, 16, 18, 20)],
            yticks=[(1.5, "1.5"), (2.5, "2.5"), (3, "3"), (3.5, "3.5")])
G.layers["band"].append(f'<rect id="g1-band" class="iv-band k-ok h" x="{G.X(0):.1f}" y="{G.Y(3.5):.1f}" '
                        f'width="{G.X(20.8) - G.X(0):.1f}" height="{G.Y(2.5) - G.Y(3.5):.1f}"/>')
G.hline("g1-L", 3, "L = 3", kind="d")
for k in range(1, 21):
    G.dot(f"g1-d{k}", k, float(a.subs(n, k)), kind="a" if k <= 8 else "ok")
G.vline("g1-N", 8.5, "N = 8", kind="b")
OUT = [f"g1-d{k}" for k in range(1, 9)]
IN = [f"g1-d{k}" for k in range(9, 21)]

# graph of sin(n pi/2)
H = w.Graph("g2", (0, 8.8), (-1.6, 1.6), w=860, h=260, xname="n", yname="bₙ",
            xticks=[(k, str(k)) for k in range(1, 9)], yticks=[(-1, "-1"), (1, "1")])
for k, v in enumerate(bvals, start=1):
    H.dot(f"g2-d{k}", k, float(v), kind="c")

title = Scene("title", "", [
    P("בסרטון הזה נבין מה זה בדיוק גבול של סדרה."),
    P("נראה את הגדרת אפסילון ואֶן, נמצא אֶן עבור אפסילון נתון, ונראה סדרה שאין לה גבול."),
    P("ובסוף נוכיח גבול לפי ההגדרה, כמו שמבקשים במבחן.", hold=0.4),
], stage='<div class="kicker">S02 · מבוא לאנליזה: סדרות וגבולות</div><h1>הגדרת הגבול של סדרה</h1>'
         '<p>להבין את הגדרת ε-N, למצוא N עבור ε נתון, ולהכיר את הקשר בין התכנסות לחסימות.</p>',
   layout="title")

idea = Scene("idea", "ההגדרה", [
    P("מה פירוש המשפט: הסדרה אֵיי אֶן שואפת לאֶל?"),
    P("שאיברי הסדרה נעשים קרובים לאֶל כרצוננו, ונשארים קרובים מנקודה מסוימת והלאה.", do=show("d-0")),
    P("כמה קרובים? אפסילון. זה המרחק שמישהו אחר בוחר, וגם קטן מאוד.", do=show("d-1")),
    P("ואנחנו צריכים לענות לו במקום, אֶן גדולה, שאחריו כל האיברים במרחק קטן מאפסילון.", do=show("d-2")),
    P("וזה צריך לעבוד לכל אפסילון חיובי. זו כל ההגדרה.", do=show("d-3")),
    P("בתמונה: פס ברוחב אפסילון מכל צד של אֶל. מאֶן גדולה והלאה, כל הנקודות בתוך הפס.", do=show("d-r"),
      hold=0.4),
], stage=w.eqs("d", ["$a_n\\to L$",
                      "$|a_n-L|&lt;\\varepsilon$",
                      "$\\exists N:\\ \\forall n&gt;N$",
                      "$\\forall\\varepsilon&gt;0\\ \\exists N\\ \\forall n&gt;N:\\ |a_n-L|&lt;\\varepsilon$"],
                size=42, gap=26),
   panel=st.card("d-r", "rule", "🔑 מאֶן מסוים והלאה: כל האיברים בתוך הפס $(L-\\varepsilon,L+\\varepsilon)$"))

ex1 = Scene("ex1", "דוגמה: מציאת N", [
    P("דוגמה: הסדרה שלוש אֶן ועוד אחת, חלקי אֶן ועוד שתיים. היא שואפת לשלוש.", do=show("a-0", "g1-L")),
    P("נצייר את האיברים הראשונים. הם עולים לכיוון שלוש.", do=show(*OUT, *IN)),
    P("ניקח אפסילון חצי: פס משתיים וחצי עד שלוש וחצי.", do=show("g1-band")),
    P("נחשב את המרחק משלוש: אחרי כינוס לשבר אחד, הוא חמש חלקי אֶן ועוד שתיים.", do=show("a-1")),
    P("המרחק קטן מחצי כאשר אֶן ועוד שתיים גדול מעשר, כלומר אֶן גדול משמונה.", do=show("a-2")),
    P("ואכן, האיבר השמיני נמצא בדיוק על קצה הפס, ומהתשיעי והלאה כולם בפנים. אֶן שווה שמונה.",
      do=show("g1-N")),
    P("ועכשיו אפסילון קטן יותר, עשירית: צריך אֶן ועוד שתיים גדול מחמישים. אֶן שווה ארבעים ושמונה.",
      do=show("a-3")),
    P("אפסילון קטן יותר דורש אֶן גדול יותר. אֶן תלוי באפסילון, וזה בסדר גמור.", do=show("a-t"), hold=0.4),
], stage=f'<div class="iv-col">{G.svg(scale=0.92)}</div>'
         + w.eqs("a", ["$a_n=\\dfrac{3n+1}{n+2}\\to3$",
                        "$|a_n-3|=\\dfrac{5}{n+2}$",
                        "$\\varepsilon=0.5:\\ n+2&gt;10\\Rightarrow N=8$",
                        "$\\varepsilon=0.1:\\ n+2&gt;50\\Rightarrow N=48$"], size=32, gap=8),
   panel=st.card("a-t", "rule", "🔑 $N$ תלוי ב-$\\varepsilon$: אפסילון קטן, $N$ גדול"))

ex2 = Scene("ex2", "סדרה בלי גבול", [
    P("ומה אם אין גבול? דוגמה: סינוס של אֶן פאי חלקי שתיים.", do=show("b-0")),
    P("האיברים: אחת, אפס, מינוס אחת, אפס, ושוב אחת. הם חוזרים במחזור.",
      do=show(*[f"g2-d{k}" for k in range(1, 9)], "b-1")),
    P("כל האיברים בין מינוס אחת לאחת, כך שהסדרה חסומה. אבל האם יש לה גבול?"),
    P("נניח שיש גבול אֶל, וניקח אפסילון חצי. הפס סביב אֶל ברוחב אחת בסך הכול.", do=show("b-2")),
    P("מאֶן מסוים והלאה כל האיברים בפס. אבל אחת ומינוס אחת ממשיכים להופיע אחרי כל אֶן.", do=show("b-3")),
    P("שניהם בתוך פס ברוחב אחת? המרחק ביניהם שתיים. זה בלתי אפשרי.", do=show("b-4")),
    P("וזה נכון לכל אֶל, ולכן לסדרה אין גבול. חסומה, ובכל זאת לא מתכנסת.", do=show("b-t"), hold=0.4),
], stage=f'<div class="iv-col">{H.svg(scale=0.92)}</div>'
         + w.eqs("b", ["$b_n=\\sin\\,\\dfrac{n\\pi}{2}$",
                        "$1,\\ 0,\\ -1,\\ 0,\\ 1,\\ 0,\\ -1,\\ \\dots$",
                        "$\\varepsilon=\\tfrac12:\\ (L-\\tfrac12,\\ L+\\tfrac12)$",
                        "$|1-L|&lt;\\tfrac12$ וגם $|-1-L|&lt;\\tfrac12$",
                        "$2=|1-(-1)|&lt;\\tfrac12+\\tfrac12=1$ ✗"], size=32, gap=8),
   panel=st.card("b-t", "trap", "⚠️ חסומה לא אומר מתכנסת"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: הוכיחו לפי ההגדרה שהגבול של הסדרה הזאת הוא שתיים."),
    P("שלב ראשון, תמיד: מחשבים את המרחק מהגבול ומפשטים אותו.", do=show("e-0")),
    P("מכנה משותף: במונה, שתיים אֶן פחות אחת, פחות שתיים אֶן ועוד שש. נשאר מינוס שבע.", do=show("e-1")),
    P("והערך המוחלט מוריד את המינוס: המרחק הוא שבע חלקי אֶן ועוד שלוש.", do=show("e-2")),
    P("שלב שני: מתי זה קטן מאפסילון? כאשר אֶן ועוד שלוש גדול משבע חלקי אפסילון.", do=show("e-3")),
    P("שלב שלישי, ההוכחה עצמה: יהי אפסילון חיובי. נבחר אֶן גדולה טבעי, שגדול או שווה לשבע חלקי אפסילון.",
      do=show("e-4")),
    P("אז לכל אֶן גדול מאֶן גדולה: אֶן ועוד שלוש גדול משבע חלקי אפסילון.", do=show("e-5")),
    P("ולכן המרחק, שבע חלקי אֶן ועוד שלוש, קטן מאפסילון. וזה בדיוק מה שההגדרה דורשת.", do=show("e-6", "e-ok")),
    P("המלכודת: לבדוק אפסילון אחד, למשל עשירית, ולהכריז שהוכחנו. ההוכחה צריכה אֶן לכל אפסילון.",
      do=show("e-t")),
    P("ועוד מלכודת: לשכוח את הערך המוחלט. כאן ההפרש שלילי, והמרחק הוא שבע חלקי אֶן ועוד שלוש, לא מינוס.",
      hold=0.5),
], stage=w.eqs("e", ["$\\left|\\dfrac{2n-1}{n+3}-2\\right|$",
                      "$=\\left|\\dfrac{2n-1-2n-6}{n+3}\\right|=\\left|\\dfrac{-7}{n+3}\\right|$",
                      "$=\\dfrac{7}{n+3}$",
                      "$\\dfrac{7}{n+3}&lt;\\varepsilon\\iff n+3&gt;\\dfrac7\\varepsilon$",
                      "$N\\in\\mathbb{N},\\ \\ N\\ge\\dfrac7\\varepsilon$",
                      "$n&gt;N\\Rightarrow n+3&gt;\\dfrac7\\varepsilon$",
                      "$\\Rightarrow\\left|a_n-2\\right|=\\dfrac{7}{n+3}&lt;\\varepsilon$"], size=30, gap=6)
         + g.tag("e-ok", "✓ לכל ε יש N"),
   panel=w.stem("בסגנון מבחן", "הוכיחו לפי הגדרת הגבול: <span class=\"nobr\">$\\lim\\limits_{n\\to\\infty}\\dfrac{2n-1}{n+3}=2$</span>.")
         + st.card("e-t", "trap", "⚠️ בדיקה של $\\varepsilon$ אחד אינה הוכחה: $N$ כנוסחה ב-$\\varepsilon$"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: גבול פירושו שלכל אפסילון יש אֶן, שאחריו כל האיברים במרחק קטן מאפסילון.", do=show("r-1")),
    P("כדי למצוא אֶן: מפשטים את המרחק מהגבול, ופותרים את אי-השוויון.", do=show("r-2")),
    P("אֶן תלוי באפסילון, ובהוכחה כותבים אותו כנוסחה באפסילון.", do=show("r-3")),
    P("ואם תמיד יש איברים רחוקים, כמו בסדרה שקופצת, אין גבול. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage=w.eqs("rs", ["$\\forall\\varepsilon&gt;0\\ \\exists N\\ \\forall n&gt;N:\\ |a_n-L|&lt;\\varepsilon$"],
                size=40, shown=1),
   panel=st.card("r-1", "rule", "🔑 לכל $\\varepsilon$ יש $N$")
         + st.card("r-2", "rule", "🔑 מפשטים את $|a_n-L|$ ופותרים")
         + st.card("r-3", "rule", "🔑 $N$ כנוסחה ב-$\\varepsilon$")
         + st.card("r-4", "trap", "⚠️ חסומה לא אומר מתכנסת"))

VIDEO = Video("S02", "ana_seq", "הגדרת הגבול של סדרה", [title, idea, ex1, ex2, exam, recap], bank={})
