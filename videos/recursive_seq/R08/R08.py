# -*- coding: utf-8 -*-
"""R08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py R08).

Source: courses/recursive_seq/C08.js (boss: lesson checklist + goal). Walkthrough of two full exam questions the boss
quiz does not use (both open questions, bank key None):
  17A-A-Q2a  a_1=1, a_{n+1}=a_n/3+3: bound a_n<=4.5, increasing by induction, Weierstrass, L=4.5
             (its first terms were the R01 exam part; R01 only guessed, the proof is new here)
  22A-B-Q2a  a_1=5, a_{n+1}=½(a_n+5/a_n): bound a_n>=√5 (AM-GM inside the induction), decreasing by the ratio
             a_{n+1}/a_n=½(1+5/a_n²)<=1, L=√5
Avoided on purpose: the boss quiz items 24A-B-Q2b (√(a_n+20) from 4), 24B-B-Q2b (3/(2+1/a_n) from 2),
24A-A-Q2b (6/(5-a_n) from 1), 23B-B-Q2b (√(20+a_n) from 0) and their twins 25B-B-Q2a, 18B-A-Q2; 22B-A-Q2b
(its parameters B=C=0 give exactly 24B-B-Q2b); 23A-B-Q2b (= the C02-Q5 quiz item); every level-quiz sequence.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_recursive_seq as r

a, Ls = sp.symbols("a L", positive=True)
R = sp.Rational

# ---------------------------------------------------------------- 17A-A-Q2a
Q1 = BANK["17A-A-Q2a"]
assert Q1.get("correctId") is None and "\\frac{a_n}{3}+3" in Q1["question"]
assert "L=4.5" in Q1["solution"].replace(" ", "")
T1 = r.terms(lambda t: t / 3 + 3, 1, 7)
assert T1[:3] == [1, R(10, 3), R(37, 9)] and all(T1[i] < T1[i + 1] <= R(9, 2) for i in range(6))
assert sp.solve(sp.Eq(Ls, Ls / 3 + 3), Ls) == [R(9, 2)]
assert R(9, 2) / 3 + 3 == R(9, 2)                                             # the step returns exactly to 4.5

# ---------------------------------------------------------------- 22A-B-Q2a
Q2 = BANK["22A-B-Q2a"]
assert Q2.get("correctId") is None and "\\frac{5}{a_n}" in Q2["question"] and "a_1=5" in Q2["question"]
assert "L=\\sqrt{5}" in Q2["solution"]
T2 = r.terms(lambda t: (t + 5 / t) / 2, 5, 7)
assert T2[:3] == [5, 3, R(7, 3)]
assert all(t >= sp.sqrt(5) for t in T2) and all(T2[i + 1] < T2[i] for i in range(6))
assert sp.simplify((a + 5 / a) / 2 / a - (1 + 5 / a**2) / 2) == 0
assert {s for s in sp.solveset(sp.Eq(Ls, (Ls + 5 / Ls) / 2), Ls) if s > 0} == {sp.sqrt(5)}
Lr = sp.Symbol("Lr", real=True)
assert sp.solveset(sp.Eq(Lr**2, 5), Lr, sp.S.Reals) == sp.FiniteSet(-sp.sqrt(5), sp.sqrt(5))

# ---------------------------------------------------------------- figures
g1 = r.seq_graph("g1", T1[:6], (0, 5.4), w_=860, h=260, yticks=[(1, "1"), (3, "3"), (4.5, "4.5")])
g1.hline("g1-L", 4.5, "4.5", kind="ok", lx=6.1)
g2 = r.seq_graph("g2", T2[:6], (0, 5.6), w_=860, h=260, yticks=[(1, "1"), (3, "3"), (5, "5")], kind="b")
g2.hline("g2-L", float(sp.sqrt(5)), "√5", kind="ok", lx=6.1)

PR1 = r.proof("p", [
    ("ניחוש", "$1,\\ \\frac{10}{3},\\ \\frac{37}{9},\\ \\dots$; $\\ L=\\frac L3+3\\Rightarrow L=4.5$"),
    ("חסם", "$a_1=1\\le4.5$; $\\ a_n\\le4.5\\Rightarrow\\frac{a_n}{3}+3\\le1.5+3=4.5$"),
    ("עולה", "$a_2=\\frac{10}{3}\\ge a_1$; $\\ a_{n+1}\\ge a_n\\Rightarrow\\frac{a_{n+1}}{3}+3\\ge\\frac{a_n}{3}+3$"),
    ("", "כלומר $a_{n+2}\\ge a_{n+1}$"),
    ("משפט", "עולה וחסומה מלמעלה: מתכנסת"),
    ("גבול", "$L=\\frac L3+3\\ \\Rightarrow\\ \\frac23L=3\\ \\Rightarrow\\ L=4.5$"),
], size=29)

PR2 = r.proof("q", [
    ("ניחוש", "$5,\\ 3,\\ \\frac73,\\ \\dots$; $\\ L^2=5$"),
    ("חסם", "$a_1=5&gt;\\sqrt5$; $\\ a_n&gt;\\sqrt5&gt;0\\Rightarrow a_{n+1}\\ge\\sqrt{a_n\\cdot\\frac{5}{a_n}}=\\sqrt5$"),
    ("יורדת", "$\\dfrac{a_{n+1}}{a_n}=\\dfrac12\\left(1+\\dfrac{5}{a_n^2}\\right)\\le\\dfrac12(1+1)=1$"),
    ("משפט", "יורדת וחסומה מלמטה: מתכנסת"),
    ("גבול", "$L^2=5$, $\\ a_n&gt;0\\Rightarrow L\\ge0\\Rightarrow L=\\sqrt5$"),
], size=29)

S1 = w.stem(Q1["id"], 'נתונה הסדרה <span class="nobr">$a_1=1,\\ a_{n+1}=\\dfrac{a_n}{3}+3$</span>. '
                      'הוכח שהסדרה מתכנסת וחשב את גבולה.')
S2 = w.stem(Q2["id"], 'הוכיחו כי הסדרה הבאה מתכנסת ומצאו את גבולה: '
                      '<span class="nobr">$a_1=5,\\ a_{n+1}=\\dfrac{1}{2}\\left(a_n+\\dfrac{5}{a_n}\\right)$</span>.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה הבוס של הקורס. נפתור שתי שאלות מבחן אמיתיות, מההתחלה ועד הסוף."),
    P("בכל אחת נעבור על כל רשימת הבדיקה, כמו שכותבים במבחן.", hold=0.4),
], stage='<div class="kicker">R08 · סדרות רקורסיביות</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>להוכיח התכנסות וחישוב גבול של סדרות רקורסיביות מהמבחנים, מההתחלה ועד הסוף.</p>',
   layout="title")

check = Scene("check", "רשימת הבדיקה", [
    P("רשימת הבדיקה: קודם ניחוש. איברים, ונקודות שבת, כדי לדעת לאן לכוון.", do=show("c-1")),
    P("אחר כך חסם באינדוקציה, עם בסיס על $a_1$ עצמו.", do=show("c-2")),
    P("ואז מונוטוניות: הפרש, מנה, או אינדוקציה. כותבים במפורש עולה או יורדת.", do=show("c-3")),
    P("המשפט: מונוטונית וחסומה, ולכן מתכנסת. ורק בסוף, הגבול ופסילת המועמד הלא נכון.", do=show("c-4")),
    P("כל שלב מקבל ניקוד בנפרד. גם תשובה חלקית שווה נקודות, אז כותבים כל שלב.", do=show("c-5"), hold=0.4),
], stage='<div class="iv-col">'
         + st.card("c-1", "ex", "1. ניחוש: איברים ו-$L=f(L)$")
         + st.card("c-2", "ex", "2. חסם: בסיס, הנחה, צעד")
         + st.card("c-3", "ex", "3. מונוטוניות: הפרש, מנה או אינדוקציה")
         + st.card("c-4", "ex", "4. משפט, ו-5. גבול עם נימוק")
         + st.card("c-5", "rule", "🔑 כל שלב שווה נקודות")
         + "</div>",
   layout="full")

q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה: $a_1=1$, והכלל $a_n$ חלקי שלוש, ועוד שלוש.",
      say="שאלה ראשונה: אֵיי אחת שווה אחת, והכלל: אֵיי אֶן חלקי שלוש, ועוד שלוש.",
      do=show(*[f"g1-d-{i}" for i in range(1, 7)])),
    P("ניחוש: אחת, עשרה שלישים, שלושים ושבע תשיעיות. עולה. ונקודת השבת: $L$ שליש ועוד שלוש, כלומר ארבע וחצי.",
      say="ניחוש: אחת, עשרה שלישים, שלושים ושבע תשיעיות. עולה. ונקודת השבת: אֶל שווה שליש אֶל ועוד שלוש, כלומר ארבע וחצי.",
      do=show("p-0", "g1-L")),
    P("חסם מלמעלה: $a_n\\le4.5$. בסיס: אחת. צעד: חלקי שלוש זה אחת וחצי, ועוד שלוש זה בדיוק ארבע וחצי.",
      say="חסם מלמעלה: אֵיי אֶן קטן או שווה לארבע וחצי. בסיס: אחת. צעד: חלקי שלוש זה אחת וחצי, ועוד שלוש זה בדיוק ארבע וחצי.",
      do=show("p-1")),
    P("עולה, באינדוקציה. בסיס: עשרה שלישים גדול מאחת. הנחה: $a_{n+1}\\ge a_n$.", do=show("p-2")),
    P("צעד: מחלקים בשלוש ומוסיפים שלוש לשני הצדדים, ומקבלים $a_{n+2}\\ge a_{n+1}$.", do=show("p-3")),
    P("שימו לב: מניחים על $n$ ומוכיחים על $n$ ועוד אחת. להניח את מה שצריך להוכיח זו טעות נפוצה.",
      do=show("t-1")),
    P("משפט: עולה וחסומה מלמעלה, ולכן מתכנסת.", do=show("p-4")),
    P("ורק עכשיו הגבול: $L$ שווה שליש $L$ ועוד שלוש, כלומר שני שלישים $L$ שווה שלוש, ו-$L=4.5$.",
      say="ורק עכשיו הגבול: אֶל שווה שליש אֶל ועוד שלוש, כלומר שני שלישים אֶל שווה שלוש, ואֶל שווה ארבע וחצי.",
      do=show("p-5"), hold=0.5),
], stage=f'<div class="iv-col">{g1.svg()}<div style="width:980px">{PR1}</div></div>',
   panel=S1
         + st.card("t-1", "trap", "⚠️ מניחים על $n$, מוכיחים על $n+1$")
         + st.card("k-1", "rule", "🔑 התשובה: $L=4.5$").replace("card rule h", "card rule h"))

q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה: $a_1=5$, והכלל חצי של $a_n$ ועוד חמש חלקי $a_n$.",
      say="שאלה שנייה: אֵיי אחת שווה חמש, והכלל: חצי של אֵיי אֶן ועוד חמש חלקי אֵיי אֶן.",
      do=show(*[f"g2-d-{i}" for i in range(1, 7)])),
    P("ניחוש: חמש, שלוש, שבעה שלישים. יורדת. ומשוואת השבת נותנת $L^2=5$.",
      say="ניחוש: חמש, שלוש, שבעה שלישים. יורדת. ומשוואת השבת נותנת אֶל בריבוע שווה חמש.",
      do=show("q-0", "g2-L")),
    P("חסם מלמטה: $a_n>\\sqrt5$. בסיס: חמש גדול משורש חמש.", say="חסם מלמטה: אֵיי אֶן גדול משורש חמש. בסיס: חמש גדול משורש חמש."),
    P("צעד: מההנחה, $a_n$ חיובי. לכן מותר להפעיל את אי-שוויון הממוצעים, ויוצא שורש חמש.",
      say="צעד: מההנחה, אֵיי אֶן חיובי. לכן מותר להפעיל את אי-שוויון הממוצעים, ויוצא שורש חמש.", do=show("q-1")),
    P("יורדת: הפעם בעזרת המנה. $a_{n+1}$ חלקי $a_n$ הוא חצי של אחת ועוד חמש חלקי $a_n$ בריבוע.",
      say="יורדת: הפעם בעזרת המנה. אֵיי אֶן ועוד אחת חלקי אֵיי אֶן הוא חצי של, אחת ועוד חמש חלקי אֵיי אֶן בריבוע.",
      do=show("q-2")),
    P("מהחסם, $a_n$ בריבוע לפחות חמש, אז השבר לכל היותר אחת, והמנה לכל היותר אחת. והאיברים חיוביים: יורדת.",
      say="מהחסם, אֵיי אֶן בריבוע לפחות חמש, אז השבר לכל היותר אחת, והמנה לכל היותר אחת. והאיברים חיוביים: יורדת."),
    P("המנה עובדת רק כשהאיברים חיוביים. ושימו לב לסדר: המונוטוניות נשענת על החסם, אז החסם בא קודם.",
      do=show("t-2")),
    P("יורדת וחסומה מלמטה, ולכן מתכנסת. $L^2=5$, והאיברים חיוביים, אז הגבול שורש חמש.",
      say="יורדת וחסומה מלמטה, ולכן מתכנסת. אֶל בריבוע שווה חמש, והאיברים חיוביים, אז הגבול שורש חמש.",
      do=show("q-3", "q-4"), hold=0.5),
], stage=f'<div class="iv-col">{g2.svg()}<div style="width:980px">{PR2}</div></div>',
   panel=S2
         + st.card("t-2", "trap", "⚠️ מנה $\\le1$ אומרת יורדת רק כש-$a_n&gt;0$; והחסם קודם"))

recap = Scene("recap", "סיכום", [
    P("לסיכום הקורס: שתי שאלות, אותו שלד.", do=show("r-1")),
    P("ניחוש, חסם, מונוטוניות, משפט, גבול. הכלים משתנים: אינדוקציה, הפרש, מנה, אי-שוויון הממוצעים.",
      do=show("r-2")),
    P("ובכל פסילה של מועמד, נימוק מהחסם, מהסימן או מהכיוון.", do=show("r-3")),
    P("עכשיו תורכם: ארבע שאלות מבחן בבוס. בהצלחה!", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col"><div class="iv-big">ניחוש → חסם → מונוטוניות → משפט → גבול</div></div>',
   panel=st.card("r-1", "rule", "🔑 אותו שלד לכל שאלה")
         + st.card("r-2", "rule", "🔑 אינדוקציה, הפרש, מנה, ממוצעים")
         + st.card("r-3", "rule", "🔑 פסילה עם נימוק")
         + st.card("r-4", "ex", "🏆 ארבע שאלות מבחן מחכות"))

VIDEO = Video("R08", "recursive_seq", "בוס: שאלות מבחן אמיתיות", [title, check, q1, q2, recap],
              bank={"17A-A-Q2a": None, "22A-B-Q2a": None})
