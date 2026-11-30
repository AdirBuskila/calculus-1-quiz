# -*- coding: utf-8 -*-
"""R04 · מונוטוניות: עולה או יורדת — video script (build: tools/video/vid.py R04).

Source: courses/recursive_seq/C04.js (lesson + goal). Exam scene: an ORIGINAL "בסגנון מבחן" question (bank={}):
a_1=2, a_{n+1}=5a_n/(a_n+4): bound a_n>1 (a_{n+1}-1=4(a_n-1)/(a_n+4)), decreasing by induction through
5/(1+4/a_n), limit 1 (0 ruled out by the bound). The plan's anchor 22B-B-Q2a is now a quiz/boss item of ana_seq
(app_config.quiz_ids()); every other bank sequence is used by another video or is a twin of a quiz sequence.
Avoided on purpose: every recursive_seq quiz sequence, in particular √(a_n+6) from 1 (C04-Q2/Q3: the plan's
induction example was replaced), √(a_n+3), 4/(a_n+1), 2-a_n, 1/a_n (C04-Q1), a_n/2+1 (C04-Q4/Q5), √(2+a_n) (C04-Q6).
Worked examples: (a_n+6)/2 from 2 by the difference (6-a_n)/2 with the bound a_n<6; √(2a_n+3) from 1 by induction
(the R03 sequence); 3-a_n as the decreasing-f warning. Everything asserted with sympy.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_recursive_seq as r

a, b, Ls = sp.symbols("a b L", real=True)
R = sp.Rational

# ---------------------------------------------------------------- method A: (a+6)/2
f1 = (a + 6) / 2
assert sp.simplify(f1 - a - (6 - a) / 2) == 0
T1 = r.terms(lambda t: (t + 6) / 2, 2, 8)
assert all(t < 6 for t in T1) and all(T1[i + 1] > T1[i] for i in range(7))

# ---------------------------------------------------------------- method B: sqrt(2a+3)
f2 = sp.sqrt(2 * a + 3)
assert sp.diff(f2, a).subs(a, 1) > 0 and sp.solveset(sp.diff(f2, a) > 0, a, sp.Interval.open(-R(3, 2), sp.oo)) == sp.Interval.open(-R(3, 2), sp.oo)
T2 = r.terms(lambda t: sp.sqrt(2 * t + 3), 1, 6)
assert T2[1] == sp.sqrt(5) and T2[1] > T2[0] and all(T2[i + 1] > T2[i] for i in range(5))
assert r.terms(lambda t: 3 - t, 1, 4) == [1, 2, 1, 2]                    # decreasing f: the order flips every step

# ---------------------------------------------------------------- exam (original): a_1=2, a_{n+1}=5a_n/(a_n+4)
f3 = 5 * a / (a + 4)
assert sp.simplify(f3 - 5 / (1 + 4 / a)) == 0
assert sp.simplify(f3 - 1 - 4 * (a - 1) / (a + 4)) == 0                    # a_{n+1}-1 = 4(a_n-1)/(a_n+4) > 0 when a_n > 1
assert sp.simplify(f3 - a - a * (1 - a) / (a + 4)) == 0                    # a_{n+1}-a_n < 0 when a_n > 1
assert sp.simplify(sp.diff(f3, a) - 20 / (a + 4)**2) == 0                  # increasing for a > 0
T3 = r.terms(lambda t: 5 * t / (t + 4), 2, 6)
assert T3[:3] == [2, R(5, 3), R(25, 17)] and all(1 < T3[i + 1] < T3[i] for i in range(5))
assert sp.solveset(sp.Eq(Ls, 5 * Ls / (Ls + 4)), Ls, sp.S.Reals) == sp.FiniteSet(0, 1)
assert sp.factor(Ls**2 - Ls) == Ls * (Ls - 1)

# ---------------------------------------------------------------- figures
g1 = r.seq_graph("g1", T1[:6], (0, 7), w_=860, h=300, yticks=[(2, "2"), (4, "4"), (6, "6")])
g1.hline("g1-6", 6, "6", kind="ok", lx=6.1)
g3 = r.seq_graph("g3", T3, (0.8, 2.2), w_=860, h=185, yticks=[(1, "1"), (2, "2")], kind="c")

PA = r.proof("pa", [
    ("הפרש", "$a_{n+1}-a_n=\\dfrac{a_n+6}{2}-a_n=\\dfrac{6-a_n}{2}$"),
    ("חסם", "$a_n&lt;6$ (אינדוקציה, כמו ברמה הקודמת)"),
    ("סימן", "$6-a_n&gt;0$, ולכן $a_{n+1}-a_n&gt;0$: <b>עולה</b>"),
], size=32)
PB = r.proof("pb", [
    ("בסיס", "$a_2=\\sqrt5&gt;1=a_1$"),
    ("הנחה", "$a_n&lt;a_{n+1}$"),
    ("צעד", "$2a_n+3&lt;2a_{n+1}+3$"),
    ("", "השורש עולה: $\\sqrt{2a_n+3}&lt;\\sqrt{2a_{n+1}+3}$"),
    ("מסקנה", "$a_{n+1}&lt;a_{n+2}$: <b>עולה</b>"),
], size=32)
PE = r.proof("pe", [
    ("חסם", "$a_{n+1}-1=\\dfrac{4(a_n-1)}{a_n+4}&gt;0$, ולכן $a_n&gt;1$"),
    ("כתיבה", "$a_{n+1}=\\dfrac{5}{1+\\frac{4}{a_n}}$"),
    ("בסיס", "$a_2=\\frac53&lt;2=a_1$"),
    ("הנחה", "$a_{n+1}&lt;a_n$"),
    ("צעד", "$\\dfrac{4}{a_{n+1}}&gt;\\dfrac{4}{a_n}$, ולכן $1+\\dfrac{4}{a_{n+1}}&gt;1+\\dfrac{4}{a_n}$"),
    ("", "$\\dfrac{5}{1+\\frac{4}{a_{n+1}}}&lt;\\dfrac{5}{1+\\frac{4}{a_n}}$, כלומר $a_{n+2}&lt;a_{n+1}$"),
], size=24)

STEM = w.stem("בסגנון מבחן", 'נתונה הסדרה <span class="nobr">$a_1=2,\\ a_{n+1}=\\dfrac{5a_n}{a_n+4}$</span>. '
                       'הוכיחו כי הסדרה מתכנסת וחשבו את הגבול שלה.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הקודם הוכחנו שסדרה חסומה. עכשיו נוכיח את החלק השני: שהיא עולה, או שהיא יורדת."),
    P("נלמד שתי שיטות, ומתי כל אחת עובדת.", hold=0.4),
], stage='<div class="kicker">R04 · סדרות רקורסיביות</div><h1>מונוטוניות: עולה או יורדת</h1>'
         '<p>להוכיח שסדרה רקורסיבית עולה או יורדת, בשתי שיטות: הפרש ואינדוקציה.</p>',
   layout="title")

mA = Scene("mA", "שיטה א: הפרש", [
    P("שיטה ראשונה: מחשבים את ההפרש $a_{n+1}-a_n$, וכותבים אותו כביטוי ב-$a_n$ בלבד."),
    P("דוגמה: $a_1=2$, ו-$a_{n+1}=\\frac{a_n+6}{2}$. ההפרש יוצא $\\frac{6-a_n}{2}$.",
      say="דוגמה: אֵיי אחת שווה שתיים, ואֵיי אֶן ועוד אחת שווה אֵיי אֶן ועוד שש, חלקי שתיים. ההפרש יוצא שש פחות אֵיי אֶן, חלקי שתיים.",
      do=show("pa-0", *[f"g1-d-{i}" for i in range(1, 7)])),
    P("עכשיו השאלה: מה הסימן שלו? זה תלוי ב-$a_n$. אם $a_n$ קטן משש, הוא חיובי. אם גדול, שלילי."),
    P("ולכן צריך קודם חסם. מוכיחים באינדוקציה ש-$a_n<6$, ושש היא בדיוק נקודת השבת.", do=show("pa-1", "g1-6", "a-r")),
    P("עם החסם, שש פחות $a_n$ חיובי, ההפרש חיובי, והסדרה עולה.", do=show("pa-2")),
    P("המלכודת: לחשב הפרש בלי חסם. אז אי אפשר להכריע את הסימן.", do=show("a-t"), hold=0.4),
], stage=f'<div class="iv-col">{g1.svg()}<div style="width:900px">{PA}</div></div>',
   panel=st.card("a-r", "rule", "🔑 קודם חסם, אחר כך סימן ההפרש")
         + st.card("a-t", "trap", "⚠️ הפרש בלי חסם: הסימן לא ידוע"))

mB = Scene("mB", "שיטה ב: אינדוקציה", [
    P("שיטה שנייה: אינדוקציה על אי-השוויון $a_n<a_{n+1}$ עצמו."),
    P("ניקח את הסדרה מהסרטון הקודם: $a_1=1$, ו-$a_{n+1}=\\sqrt{2a_n+3}$.",
      say="ניקח את הסדרה מהסרטון הקודם: אֵיי אחת שווה אחת, ואֵיי אֶן ועוד אחת שווה שורש של שתיים אֵיי אֶן ועוד שלוש."),
    P("בסיס: $a_2=\\sqrt5$, וזה גדול מאחת.", say="בסיס: אֵיי שתיים שווה שורש חמש, וזה גדול מאחת.", do=show("pb-0")),
    P("הנחה: $a_n<a_{n+1}$.", do=show("pb-1")),
    P("צעד: מפעילים על שני הצדדים בדיוק את הפעולות של הכלל: כפול שתיים, ועוד שלוש.", do=show("pb-2")),
    P("ואז שורש. השורש עולה, ולכן הכיוון נשמר, ומקבלים $a_{n+1}<a_{n+2}$.", do=show("pb-3", "pb-4")),
    P("השיטה הזו עובדת רק כשהפונקציה של הכלל **עולה**.", do=show("b-r")),
    P("בכלל כמו שלוש פחות $a_n$ הפונקציה יורדת. היא הופכת את אי-השוויון בכל צעד, והסדרה קופצת.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="iv-col"><div style="width:900px">{PB}</div></div>',
   panel=st.card("b-r", "rule", "🔑 אינדוקציה עובדת כש-$f$ <b>עולה</b>")
         + st.card("b-t", "trap", "⚠️ $f(x)=3-x$ יורדת: $1,\\ 2,\\ 1,\\ 2,\\ \\dots$"))

exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: $a_1=2$, ו-$a_{n+1}$ שווה חמש $a_n$ חלקי $a_n$ ועוד ארבע.",
      say="ועכשיו שאלה בסגנון מבחן: אֵיי אחת שווה שתיים, ואֵיי אֶן ועוד אחת שווה חמש אֵיי אֶן, חלקי אֵיי אֶן ועוד ארבע."),
    P("האיברים: שתיים, חמש שלישיות, עשרים וחמש חלקי שבע עשרה. נראה שהסדרה יורדת.",
      do=show(*[f"g3-d-{i}" for i in range(1, 7)])),
    P("קודם חסם: $a_{n+1}-1$ שווה ארבעה כפול $a_n-1$, חלקי $a_n+4$. אם $a_n$ גדול מאחת, גם $a_{n+1}$ גדול מאחת.",
      say="קודם חסם: אֵיי אֶן ועוד אחת פחות אחת, שווה ארבע כפול אֵיי אֶן פחות אחת, חלקי אֵיי אֶן ועוד ארבע. אם אֵיי אֶן גדול מאחת, גם אֵיי אֶן ועוד אחת גדול מאחת.",
      do=show("pe-0")),
    P("עכשיו מחלקים מונה ומכנה ב-$a_n$: מקבלים חמש חלקי, אחת ועוד ארבע חלקי $a_n$.",
      say="עכשיו מחלקים מונה ומכנה באֵיי אֶן: מקבלים חמש חלקי, אחת ועוד ארבע חלקי אֵיי אֶן.", do=show("pe-1")),
    P("בסיס: חמש שלישיות קטן משתיים. הנחה: $a_{n+1}<a_n$.",
      say="בסיס: חמש שלישיות קטן משתיים. הנחה: אֵיי אֶן ועוד אחת קטן מאֵיי אֶן.", do=show("pe-2", "pe-3")),
    P("צעד: הופכים. כשהמספרים חיוביים, ההיפוך הופך את הכיוון. ואז כפול ארבע, ועוד אחת.", do=show("pe-4")),
    P("ועוד היפוך, שהופך את הכיוון בחזרה, וכפול חמש: $a_{n+2}<a_{n+1}$. הסדרה יורדת.",
      say="ועוד היפוך, שהופך את הכיוון בחזרה, וכפול חמש: אֵיי אֶן ועוד שתיים קטן מאֵיי אֶן ועוד אחת. הסדרה יורדת.",
      do=show("pe-5", "e-1")),
    P("יורדת וחסומה מלמטה באחת, ולכן מתכנסת. הגבול מקיים $L^2-L=0$: אפס, או אחת.",
      say="יורדת וחסומה מלמטה באחת, ולכן מתכנסת. הגבול מקיים אֶל בריבוע פחות אֶל שווה אפס: אפס, או אחת.",
      do=show("e-2")),
    P("כל האיברים גדולים מאחת, ולכן הגבול לא קטן מאחת. הגבול הוא אחת.", do=show("e-3")),
    P("המלכודת: שני פתרונות למשוואה. רק החסם מראה איזה מהם נכון.", do=show("e-t"), hold=0.5),
], stage=f'<div class="iv-col">{g3.svg()}<div style="width:960px">{PE}</div></div>',
   panel=STEM
         + st.card("e-1", "rule", "🔑 יורדת וחסומה מלמטה ב-$1$")
         + st.card("e-2", "plain", "$L=\\dfrac{5L}{L+4}\\ \\Rightarrow\\ L(L-1)=0$")
         + st.card("e-3", "rule", "🔑 $a_n&gt;1$, ולכן $L=1$")
         + st.card("e-t", "trap", "⚠️ שני פתרונות: החסם בוחר"))

recap = Scene("recap", "סיכום", [
    P("לסיכום, שתי שיטות להוכיח מונוטוניות.", do=show("r-1")),
    P("הפרש: כותבים את $a_{n+1}-a_n$ כביטוי ב-$a_n$, וקובעים את הסימן בעזרת החסם.", do=show("r-2")),
    P("אינדוקציה: בסיס, הנחה, ומפעילים את הכלל על שני הצדדים. רק כשהפונקציה עולה.", do=show("r-3")),
    P("ברמה הבאה נחבר הכול להוכחת התכנסות מלאה. נתראה.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">$a_{n+1}-a_n\\ \\gtrless\\ 0$</div>'
         '<div class="iv-mid" style="color:var(--muted)">$a_n&lt;a_{n+1}\\ \\Rightarrow\\ f(a_n)&lt;f(a_{n+1})$</div></div>',
   panel=st.card("r-1", "rule", "🔑 שתי שיטות")
         + st.card("r-2", "rule", "🔑 הפרש + חסם")
         + st.card("r-3", "rule", "🔑 אינדוקציה, כש-$f$ עולה")
         + st.card("r-4", "trap", "⚠️ היפוך ופונקציה יורדת הופכים כיוון"))

VIDEO = Video("R04", "recursive_seq", "מונוטוניות: עולה או יורדת", [title, mA, mB, exam, recap], bank={})
