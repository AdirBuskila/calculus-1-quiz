# -*- coding: utf-8 -*-
"""R07 · ממוצע חשבוני ושורש: אי-שוויון הממוצעים — video script (build: tools/video/vid.py R07).

Source: courses/recursive_seq/C07.js (lesson + goal). Exam anchor: 22A-A-Q1b, a_{n+1}=½(a_n+(A+1)/a_n), a_1=A+B+2,
with example ID digits A=3, B=1 (the exam makes students plug their digits in first): c=4, a_1=6, limit 2; the
general answer √(A+1) is shown at the end. Open question, bank key None, no guided quiz uses it.
Why not the planned 23A-B-Q2b: ½(a_n+7/a_n) from 3 is exactly the quiz item C02-Q5 (its limit √7), a content twin.
22A-B-Q2a (½(a_n+5/a_n)) is kept for the boss video R08.
Avoided on purpose: c=10 from 4 and from 1 (C07 quiz), c=7 (C02-Q5), and every other recursive_seq quiz sequence.
Worked example: c=3, a_1=1 (a_1<√3, the bound only from n=2; a_2=2, a_3=7/4). All asserted with sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_recursive_seq as r

a, Ls, c = sp.symbols("a L c", positive=True)
R = sp.Rational

# ---------------------------------------------------------------- AM-GM and the difference, in general
assert sp.simplify((a + c / a) / 2 - a - (c - a**2) / (2 * a)) == 0
assert sp.simplify(((a + c / a) / 2)**2 - c - ((a - c / a) / 2)**2) == 0          # (x+y)²/4 - xy = (x-y)²/4 >= 0

# ---------------------------------------------------------------- worked example: c=3, a1=1
f1 = lambda t: (t + 3 / t) / 2
T1 = r.terms(f1, 1, 7)
assert T1[:4] == [1, 2, R(7, 4), R(97, 56)]
assert T1[0] < sp.sqrt(3) and all(t >= sp.sqrt(3) for t in T1[1:])
assert all(T1[i + 1] < T1[i] for i in range(1, 6)) and T1[1] > T1[0]               # decreasing only from a_2
assert abs(float(T1[3]) - float(sp.sqrt(3))) < 1e-4

# ---------------------------------------------------------------- exam 22A-A-Q1b with A=3, B=1
Q = BANK["22A-A-Q1b"]
assert Q.get("correctId") is None and "\\frac{A+1}{a_n}" in Q["question"] and "a_1=A+B+2" in Q["question"]
assert "\\sqrt{A+1}" in Q["solution"]
A, B = 3, 1
cc, a1 = A + 1, A + B + 2
assert (cc, a1) == (4, 6)
T3 = r.terms(lambda t: (t + R(cc) / t) / 2, a1, 7)
assert T3[:3] == [6, R(10, 3), R(34, 15)]
assert all(t >= 2 for t in T3) and all(T3[i + 1] < T3[i] for i in range(6))
assert sp.expand(4 - a**2 - (2 - a) * (2 + a)) == 0
assert {s for s in sp.solveset(sp.Eq(Ls, (Ls + 4 / Ls) / 2), Ls) if s > 0} == {2}    # (L = -2 is excluded: L > 0)
Lr = sp.Symbol("Lr", real=True)
assert sp.solveset(sp.Eq(Lr**2, 4), Lr, sp.S.Reals) == sp.FiniteSet(-2, 2)
for AA in range(10):                                                              # every digit: a_1 >= √(A+1)
    for BB in range(10):
        assert AA + BB + 2 >= sp.sqrt(AA + 1)

# ---------------------------------------------------------------- figures
g1 = r.seq_graph("g1", T1[:6], (0, 2.5), w_=860, h=300, yticks=[(1, "1"), (2, "2")])
g1.hline("g1-s", float(sp.sqrt(3)), "√3", kind="ok", lx=6.1)
g3 = r.seq_graph("g3", T3[:6], (0, 6.8), w_=860, h=300, yticks=[(2, "2"), (4, "4"), (6, "6")], kind="b")
g3.hline("g3-2", 2, "2", kind="ok", lx=6.1)

PE = r.proof("pe", [
    ("הצבה", "$A=3,\\ B=1$: $\\ a_{n+1}=\\frac12\\left(a_n+\\frac{4}{a_n}\\right),\\ a_1=6$"),
    ("חיוביות", "$a_1&gt;0$, ואם $a_n&gt;0$ אז $a_{n+1}&gt;0$"),
    ("חסם", "$a_{n+1}\\ge\\sqrt{a_n\\cdot\\frac{4}{a_n}}=2$, וגם $a_1=6\\ge2$"),
    ("יורדת", "$a_{n+1}-a_n=\\dfrac{4-a_n^2}{2a_n}=\\dfrac{(2-a_n)(2+a_n)}{2a_n}\\le0$"),
    ("גבול", "$L^2=4$, $\\ L\\ge0\\ \\Rightarrow\\ L=2$"),
], size=29)

STEM = w.stem(Q["id"], 'הוכיחו כי הסדרה <span class="nobr">$a_{n+1}=\\frac{1}{2}\\left(a_n+\\frac{A+1}{a_n}\\right),'
                       '\\ a_1=A+B+2$</span> מתכנסת וחשבו את גבולה. ($A,B$: ספרות מתעודת הזהות.)')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר סדרה מיוחדת: ממוצע בין איבר לבין קבוע חלקי האיבר."),
    P("את החסם שלה לא מוכיחים באינדוקציה, אלא בכלי חדש: אי-שוויון הממוצעים.", hold=0.4),
], stage='<div class="kicker">R07 · סדרות רקורסיביות</div><h1>ממוצע חשבוני ושורש</h1>'
         '<p>להוכיח התכנסות לסדרה מהצורה חצי של (איבר ועוד קבוע חלקי איבר) בעזרת אי-שוויון הממוצעים, '
         'ולטפל נכון בחסם שמתחיל רק מ-$n=2$.</p>',
   layout="title")

amgm = Scene("amgm", "אי-שוויון הממוצעים", [
    P("אי-שוויון הממוצעים: לכל שני מספרים **חיוביים**, הממוצע החשבוני גדול או שווה לממוצע ההנדסי.",
      do=show("m-0")),
    P("כלומר, $x$ ועוד $y$ חלקי שתיים, גדול או שווה לשורש של $x$ כפול $y$.",
      say="כלומר, אִקְס ועוד וַואי חלקי שתיים, גדול או שווה לשורש של אִקְס כפול וַואי.", do=show("m-1")),
    P("עכשיו הסדרה: $a_{n+1}$ הוא בדיוק הממוצע של $a_n$ ושל $c$ חלקי $a_n$.",
      say="עכשיו הסדרה: אֵיי אֶן ועוד אחת הוא בדיוק הממוצע של אֵיי אֶן ושל סִי חלקי אֵיי אֶן.", do=show("m-2")),
    P("המכפלה שלהם היא $c$, כי $a_n$ מצטמצם. ולכן $a_{n+1}\\ge\\sqrt c$.",
      say="המכפלה שלהם היא סִי, כי אֵיי אֶן מצטמצם. ולכן אֵיי אֶן ועוד אחת גדול או שווה לשורש סִי.",
      do=show("m-3")),
    P("שימו לב לאינדקס: קיבלנו חסם על $a_{n+1}$, כלומר מהאיבר **השני** והלאה. על $a_1$ זה לא אומר כלום.",
      do=show("m-t")),
    P("ועוד דבר: האי-שוויון דורש מספרים חיוביים, אז קודם מראים שכל האיברים חיוביים.", do=show("m-4"), hold=0.4),
], stage='<div class="iv-col">'
         + w.eqs("m", ["$\\dfrac{x+y}{2}\\ge\\sqrt{xy}\\quad(x,y&gt;0)$",
                       "$x=a_n,\\quad y=\\dfrac{c}{a_n}$",
                       "$a_{n+1}=\\dfrac12\\left(a_n+\\dfrac{c}{a_n}\\right)$",
                       "$a_{n+1}\\ge\\sqrt{a_n\\cdot\\dfrac{c}{a_n}}=\\sqrt c$"], size=44, gap=22)
         + "</div>",
   panel=st.card("m-0", "rule", "🔑 ממוצע חשבוני $\\ge$ ממוצע הנדסי")
         + st.card("m-t", "trap", "⚠️ החסם הוא על $a_{n+1}$: מ-$n=2$ והלאה")
         + st.card("m-4", "ex", "קודם: $a_n&gt;0$ לכל $n$"))

ex1 = Scene("ex1", "דוגמה: c=3", [
    P("דוגמה: $c=3$, ו-$a_1=1$. האיבר השני: חצי של אחת ועוד שלוש, כלומר שתיים.",
      do=show("g1-d-1", "g1-d-2", "g1-s")),
    P("האיבר השלישי: חצי של שתיים ועוד שלושה חצאים, כלומר שבעה רבעים. ואז זה כבר כמעט שורש שלוש.",
      do=show("g1-d-3", "g1-d-4", "g1-d-5", "g1-d-6")),
    P("והנה המלכודת בתמונה: $a_1$ מתחת לשורש שלוש, וכל השאר מעליו.", do=show("x-1")),
    P("לכן כותבים: $a_n\\ge\\sqrt3$ לכל $n$ גדול או שווה לשתיים.",
      say="לכן כותבים: אֵיי אֶן גדול או שווה לשורש שלוש, לכל אֶן גדול או שווה לשתיים.", do=show("x-2")),
    P("מונוטוניות: ההפרש הוא $c$ פחות $a_n$ בריבוע, חלקי שתיים $a_n$.",
      say="מונוטוניות: ההפרש הוא סִי פחות אֵיי אֶן בריבוע, חלקי שתיים אֵיי אֶן.", do=show("x-3")),
    P("מהאיבר השני, $a_n$ בריבוע גדול או שווה לשלוש, אז ההפרש קטן או שווה לאפס. יורדת, מ-$a_2$ והלאה.",
      say="מהאיבר השני, אֵיי אֶן בריבוע גדול או שווה לשלוש, אז ההפרש קטן או שווה לאפס. יורדת, מאֵיי שתיים והלאה.",
      do=show("x-4")),
    P("ואיבר ראשון אחד לא משנה התכנסות. לכן הסדרה מתכנסת, ו-$L^2=3$. הגבול חיובי: שורש שלוש.",
      say="ואיבר ראשון אחד לא משנה התכנסות. לכן הסדרה מתכנסת, ואֶל בריבוע שווה שלוש. הגבול חיובי: שורש שלוש.",
      do=show("x-5"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}</div>',
   panel=w.eqs("x0", ["$a_1=1,\\ \\ a_{n+1}=\\dfrac12\\left(a_n+\\dfrac{3}{a_n}\\right)$"], size=34, shown=1)
         + st.card("x-1", "trap", "⚠️ $a_1=1&lt;\\sqrt3$, אבל $a_2=2\\ge\\sqrt3$")
         + st.card("x-2", "rule", "🔑 $a_n\\ge\\sqrt3$ לכל $n\\ge2$")
         + st.card("x-3", "plain", "$a_{n+1}-a_n=\\dfrac{3-a_n^2}{2a_n}$")
         + st.card("x-4", "plain", "$n\\ge2$: $\\ 3-a_n^2\\le0$, יורדת")
         + st.card("x-5", "rule", "🔑 $L^2=3$, $L&gt;0$: $\\ L=\\sqrt3$"))

exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן, עם פרמטרים: $c$ הוא $A$ ועוד אחת, והאיבר הראשון הוא $A$ ועוד $B$ ועוד שתיים.",
      say="שאלה ממבחן, עם פרמטרים: סִי הוא אֵיי ועוד אחת, והאיבר הראשון הוא אֵיי ועוד בִּי ועוד שתיים."),
    P("$A$ ו-$B$ הן ספרות מתעודת הזהות, ומציבים אותן כבר בהתחלה. נניח $A=3$ ו-$B=1$.",
      say="אֵיי ובִּי הן ספרות מתעודת הזהות, ומציבים אותן כבר בהתחלה. נניח שאֵיי שווה שלוש ובִּי שווה אחת.",
      do=show("pe-0")),
    P("אז הקבוע הוא ארבע, והאיבר הראשון שש. האיברים: שש, עשרה שלישים, שלושים וארבע חלקי חמש עשרה.",
      do=show(*[f"g3-d-{i}" for i in range(1, 7)])),
    P("חיוביות: אם $a_n$ חיובי, גם הממוצע חיובי. אינדוקציה קצרה.", do=show("pe-1")),
    P("חסם: לפי אי-שוויון הממוצעים, $a_{n+1}$ גדול או שווה לשורש ארבע, כלומר לשתיים.",
      say="חסם: לפי אי-שוויון הממוצעים, אֵיי אֶן ועוד אחת גדול או שווה לשורש ארבע, כלומר לשתיים.",
      do=show("pe-2", "g3-2")),
    P("וכאן גם $a_1$ עצמו, שש, גדול משתיים. אז החסם נכון לכל $n$, אבל בדקנו את זה, לא הנחנו.",
      do=show("e-1")),
    P("יורדת: ההפרש הוא שתיים פחות $a_n$, כפול שתיים ועוד $a_n$, חלקי שתיים $a_n$. הגורם הראשון לא חיובי.",
      say="יורדת: ההפרש הוא שתיים פחות אֵיי אֶן, כפול שתיים ועוד אֵיי אֶן, חלקי שתיים אֵיי אֶן. הגורם הראשון לא חיובי.",
      do=show("pe-3")),
    P("יורדת וחסומה מלמטה, ולכן מתכנסת. $L^2=4$, והגבול אי-שלילי, אז הגבול שתיים.",
      say="יורדת וחסומה מלמטה, ולכן מתכנסת. אֶל בריבוע שווה ארבע, והגבול אי-שלילי, אז הגבול שתיים.",
      do=show("pe-4")),
    P("ובכלל, לכל ספרות: הגבול הוא שורש של $A$ ועוד אחת.",
      say="ובכלל, לכל ספרות: הגבול הוא שורש של אֵיי ועוד אחת.", do=show("e-2")),
    P("המלכודת: לפתור את משוואת הגבול לפני שהוכחתם שהסדרה מתכנסת.", do=show("e-t"), hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}<div style="width:980px">{PE}</div></div>',
   panel=STEM
         + st.card("e-1", "plain", "$a_1=6\\ge2$: נבדק בנפרד")
         + st.card("e-2", "rule", "🔑 באופן כללי: $L=\\sqrt{A+1}$")
         + st.card("e-t", "trap", "⚠️ $L=f(L)$ רק אחרי שהוכחה התכנסות"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בסדרה של ממוצע, החסם בא מאי-שוויון הממוצעים, ולא מאינדוקציה.", do=show("r-1")),
    P("הוא נותן חסם על $a_{n+1}$, כלומר מהאיבר השני. את $a_1$ בודקים לבד.", do=show("r-2")),
    P("את המונוטוניות קובעים מסימן ההפרש, בעזרת החסם, כמו בכל סדרה אחרת.", do=show("r-3")),
    P("והגבול הוא שורש $c$. ברמה הבאה, הבוס: שאלות מבחן מלאות. נתראה.",
      say="והגבול הוא שורש סִי. ברמה הבאה, הבוס: שאלות מבחן מלאות. נתראה.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$\\dfrac12\\left(a_n+\\dfrac{c}{a_n}\\right)\\ge\\sqrt c$</div></div>',
   panel=st.card("r-1", "rule", "🔑 חסם מאי-שוויון הממוצעים")
         + st.card("r-2", "trap", "⚠️ מ-$n=2$; את $a_1$ בודקים לבד")
         + st.card("r-3", "rule", "🔑 מונוטוניות: סימן ההפרש + החסם")
         + st.card("r-4", "rule", "🔑 $L=\\sqrt c$"))

VIDEO = Video("R07", "recursive_seq", "ממוצע חשבוני ושורש: אי-שוויון הממוצעים", [title, amgm, ex1, exam, recap],
              bank={"22A-A-Q1b": None})
