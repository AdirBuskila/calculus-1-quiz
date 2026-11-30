# -*- coding: utf-8 -*-
"""Source + machine check for the guided course "ana_seq" (Intro to Analysis: sequences and their limits;
bank topic sequences_limits). Recursive sequences are the recursive_seq course and are not repeated here.

  py check.py --write   emit courses/ana_seq/C0N.js (building the spec runs every sympy assert)
  py check.py           verify the emitted files hold exactly the verified content
"""
import pathlib, sys
from fractions import Fraction as F
import sympy as sp
import mpmath

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nhlib import Course, run  # noqa: E402

mpmath.mp.dps = 60
C = Course("ana_seq")
n = sp.Symbol("n", positive=True, integer=True)
x = sp.Symbol("x", real=True)
oo, R, sqrt = sp.oo, sp.Rational, sp.sqrt
lim = lambda e: sp.limit(e, n, oo)
fact, mcq, numeric = C.fact, C.mcq, C.numeric

# ===================================================================== C01  reals, |x|, sup/inf
L1 = r"""
<p>הקורס <b>מבוא לאנליזה</b> פותח בקבוצות של מספרים ממשיים. שני כלים חוזרים בכל הקורס: ערך מוחלט, וחסמים של קבוצה.</p>
<h3>ערך מוחלט כמרחק</h3>
<p>הביטוי $|x-a|$ הוא המרחק בין $x$ ל-$a$ על הציר. לכן:</p>
<div class="lesson-formula">$|x-a|<r\iff a-r<x<a+r$</div>
<p>ואי-שוויון המשולש: $|a+b|\le|a|+|b|$.</p>
<h3>סופרמום ואינפימום</h3>
<ul>
<li><b>חסם מלעיל</b> של $A$: מספר $M$ עם $a\le M$ לכל $a\in A$. לקבוצה חסומה יש הרבה חסמים כאלה.</li>
<li><b>סופרמום</b> $\sup A$: החסם מלעיל <b>הקטן ביותר</b>. אם הוא שייך ל-$A$ הוא גם המקסימום.</li>
<li>אפיון שימושי: $M=\sup A$ אם $M$ חסם מלעיל, ולכל $\varepsilon>0$ יש $a\in A$ עם $a>M-\varepsilon$.</li>
<li>האינפימום $\inf A$ מוגדר באותו אופן מלמטה.</li>
</ul>
<div class="lesson-ex">דוגמה: $A=\left\{1-\frac1n:n\in\mathbb{N}\right\}=\left\{0,\frac12,\frac23,\dots\right\}$.<br>
האיבר הקטן ביותר הוא $0$ (עבור $n=1$), ולכן $\inf A=\min A=0$.<br>
כל האיברים קטנים מ-$1$ ומתקרבים אליו כרצוננו, ולכן $\sup A=1$, אבל $1\notin A$: אין מקסימום.</div>
<div class="lesson-trap">⚠️ הסופרמום לא חייב להיות איבר של הקבוצה. "יש סופרמום" ו"יש מקסימום" הן שתי טענות שונות.</div>
"""
fact("lesson C01: 1-1/n < 1 and -> 1", lim(1 - 1/n) == 1 and all(1 - F(1, k) < 1 for k in range(1, 500)))
q = []
sol = sp.solve_univariate_inequality(sp.Abs(x - 3) < 2, x, relational=False)
q.append(mcq("C01-Q1", r"מהי קבוצת הפתרונות של $|x-3|<2$ ?", [
    (r"$(1,5)$", sol == sp.Interval.open(1, 5)),
    (r"$(-\infty,1)\cup(5,\infty)$", sol == sp.Union(sp.Interval.open(-oo, 1), sp.Interval.open(5, oo))),
    (r"$(-1,5)$", sol == sp.Interval.open(-1, 5)),
    (r"$(1,5]$", sol == sp.Interval.Lopen(1, 5)),
], r"המרחק של $x$ מ-$3$ קטן מ-$2$, כלומר $3-2<x<3+2$: הקטע **$(1,5)$**. האיחוד של שתי הקרניים הוא הפתרון של $|x-3|>2$. בקטע $(-1,5)$ המרכז הוא $2$ ולא $3$. הקצה $5$ לא נכלל כי אי-השוויון חזק.",
    "|x-a|<r פירושו a-r<x<a+r"))
sol2 = sp.solve_univariate_inequality(sp.Abs(2*x + 1) <= 7, x, relational=False)
q.append(numeric("C01-Q2", r"מהו הערך הגדול ביותר של $x$ שמקיים $|2x+1|\le7$ ?", 3, sol2.sup,
                 r"$-7\le2x+1\le7$, ולכן $-8\le2x\le6$ ו-$-4\le x\le3$. הערך הגדול ביותר הוא $3$, והוא נכלל כי אי-השוויון חלש.",
                 "פותחים את הערך המוחלט לשני אי-שוויונות"))
fact("C01-Q2: solution is [-4,3]", sol2 == sp.Interval(-4, 3))
q.append(mcq("C01-Q3", r"נתונה $A=\left\{\frac{n}{n+1}:n\in\mathbb{N}\right\}$. מה נכון?", [
    (r"$\sup A=1$ ו-$1\notin A$", lim(n/(n + 1)) == 1 and all(F(k, k + 1) < 1 for k in range(1, 500))),
    (r"$\sup A=1=\max A$", False),
    (r"$\sup A=\frac12$", False),
    (r"$A$ לא חסומה מלעיל", False),
], r"כל האיברים קטנים מ-$1$, והם מתקרבים ל-$1$ כרצוננו, ולכן **$\sup A=1$**. אין $n$ עם $\frac{n}{n+1}=1$, ולכן $1\notin A$ ואין מקסימום. $\frac12$ הוא דווקא האינפימום (והמינימום, עבור $n=1$).",
    "הסופרמום הוא החסם הקטן ביותר, גם אם אינו שייך לקבוצה"))
fact("C01-Q3: min is 1/2 at n=1, increasing", all(F(k, k + 1) < F(k + 1, k + 2) for k in range(1, 300)))
B = [(-1)**k + F(1, k) for k in range(1, 4001)]
q.append(numeric("C01-Q4", r"נתונה $A=\left\{(-1)^n+\frac1n:n\in\mathbb{N}\right\}$. מהו $\sup A$ ?", 1.5, max(B),
                 r"עבור $n$ זוגי האיבר הוא $1+\frac1n$, והגדול שבהם הוא ב-$n=2$: $1+\frac12=1.5$. עבור $n$ אי-זוגי האיבר $-1+\frac1n\le0$. לכן $\sup A=\max A=1.5$.",
                 "מפצלים לזוגיים ולאי-זוגיים"))
fact("C01-Q4: odd terms <= 0, even terms <= 3/2", all(v <= 0 for v in B[0::2]) and all(v <= F(3, 2) for v in B[1::2]))
q.append(mcq("C01-Q5", r"עבור אותה קבוצה $A=\left\{(-1)^n+\frac1n\right\}$, מהו $\inf A$ ?", [
    (r"$-1$, והוא לא שייך ל-$A$", min(B) > -1 and min(B) < -1 + F(1, 3000)),
    (r"$0$, והוא המינימום", False),
    (r"$-1$, והוא המינימום", False),
    (r"$-\frac12$", False),
], r"האיברים האי-זוגיים $-1+\frac1n$ גדולים מ-$-1$ ומתקרבים אליו כרצוננו, ולכן **$\inf A=-1$**. אף איבר לא שווה בדיוק ל-$-1$, ולכן אין מינימום. $0$ הוא רק האיבר עבור $n=1$.",
    "האינפימום: החסם מלרע הגדול ביותר"))
q.append(mcq("C01-Q6", r"$M$ חסם מלעיל של $A$. מה צריך להוסיף כדי ש-$M=\sup A$ ?", [
    (r"לכל $\varepsilon>0$ קיים $a\in A$ עם $a>M-\varepsilon$", True),
    (r"$M\in A$", False),
    (r"לכל $a\in A$ מתקיים $a<M$", False),
    (r"קיים $\varepsilon>0$ ו-$a\in A$ עם $a>M-\varepsilon$", False),
], r"הדרישה היא שאף מספר קטן מ-$M$ לא יהיה חסם: **לכל $\varepsilon>0$ יש איבר מעל $M-\varepsilon$**. השייכות $M\in A$ הופכת אותו למקסימום, וזה לא הכרחי. התנאי $a<M$ רק אומר שוב ש-$M$ חסם. ה'קיים $\varepsilon$' חלש מדי: הוא מתקיים גם לחסם גדול מדי.",
    "sup: חסם, ואין חסם קטן ממנו"))
C.level("C01", 1, "📏", "מבוא לאנליזה: ממשיים, ערך מוחלט, sup ו-inf",
        "לפתור אי-שוויונות עם ערך מוחלט ולמצוא סופרמום ואינפימום של קבוצה.", L1, q)

# ===================================================================== C02  definition of the limit
L2 = r"""
<p>סדרה $a_n$ <b>מתכנסת</b> ל-$L$ אם מרגע מסוים כל האיברים קרובים ל-$L$ כמה שרוצים:</p>
<div class="lesson-formula">$\forall\varepsilon>0\ \exists N\ \forall n>N:\ |a_n-L|<\varepsilon$</div>
<p>סדר הכמתים חשוב: קודם בוחרים $\varepsilon$, ורק אז מחפשים $N$ (שתלוי ב-$\varepsilon$).</p>
<div class="lesson-ex">דוגמה: $a_n=\frac{2n+1}{n}\to2$.<br>
$|a_n-2|=\frac1n$, ו-$\frac1n<\varepsilon$ כאשר $n>\frac1\varepsilon$. לכן אפשר לבחור $N=\frac1\varepsilon$.<br>
למשל עבור $\varepsilon=0.01$ מתאים $N=100$.</div>
<h3>עובדות בסיסיות</h3>
<ul>
<li>לסדרה מתכנסת יש גבול <b>יחיד</b>.</li>
<li>כל סדרה מתכנסת <b>חסומה</b>.</li>
</ul>
<div class="lesson-trap">⚠️ הכיוון ההפוך לא נכון: $(-1)^n$ חסומה אבל לא מתכנסת, כי היא קופצת בין $1$ ל-$-1$.</div>
"""
fact("lesson C02: (2n+1)/n - 2 = 1/n", sp.simplify((2*n + 1)/n - 2 - 1/n) == 0)
q = []
Nmin = min(N for N in range(1, 1000) if all(F(1, k) < F(1, 100) for k in range(N + 1, N + 2000)))
q.append(numeric("C02-Q1", r"$a_n=\frac1n\to0$. עבור $\varepsilon=0.01$, מהו ה-$N$ הקטן ביותר כך ש-$|a_n|<\varepsilon$ לכל $n>N$ ?", 100, Nmin,
                 r"$\frac1n<0.01\iff n>100$. לכן $N=100$: לכל $n>100$ האיבר קטן מ-$0.01$, ו-$a_{100}=0.01$ עצמו כבר לא קטן ממש.",
                 r"פותרים $|a_n-L|<\varepsilon$ עבור $n$"))
Nmin2 = min(N for N in range(1, 1000) if all(abs(F(k, k + 1) - 1) < F(1, 10) for k in range(N + 1, N + 2000)))
q.append(numeric("C02-Q2", r"$a_n=\frac{n}{n+1}\to1$. עבור $\varepsilon=0.1$, מהו ה-$N$ הקטן ביותר כך ש-$|a_n-1|<\varepsilon$ לכל $n>N$ ?", 9, Nmin2,
                 r"$|a_n-1|=\frac{1}{n+1}<0.1\iff n+1>10\iff n>9$. לכן $N=9$.",
                 "מחשבים את המרחק מהגבול ואז פותרים"))
q.append(mcq("C02-Q3", r"איזו טענה היא ההגדרה של $\lim_{n\to\infty}a_n=L$ ?", [
    (r"$\forall\varepsilon>0\ \exists N\ \forall n>N:\ |a_n-L|<\varepsilon$", True),
    (r"$\exists N\ \forall\varepsilon>0\ \forall n>N:\ |a_n-L|<\varepsilon$", False),
    (r"$\exists\varepsilon>0\ \exists N\ \forall n>N:\ |a_n-L|<\varepsilon$", False),
    (r"$\forall\varepsilon>0\ \forall N\ \exists n>N:\ |a_n-L|<\varepsilon$", False),
], r"ה-$N$ נבחר **אחרי** $\varepsilon$ ותלוי בו, וכל האיברים מ-$N$ ואילך קרובים. אם $N$ נבחר לפני כל $\varepsilon$, הסדרה הייתה קבועה מ-$N$ והלאה. '$\exists\varepsilon$' מתקיים לכל סדרה חסומה. האפשרות האחרונה (אינסוף איברים קרובים) מגדירה גבול חלקי, ו-$(-1)^n$ מקיימת אותה עם $L=1$.",
    "לכל ε קיים N: הסדר קובע"))
q.append(mcq("C02-Q4", r"מה נכון לגבי $a_n=(-1)^n$ ?", [
    (r"חסומה ולא מתכנסת", True),
    (r"מתכנסת ל-$0$", False),
    (r"לא חסומה", False),
    (r"מתכנסת ל-$1$", False),
], r"כל האיברים הם $1$ או $-1$, ולכן היא חסומה. איברים סמוכים רחוקים זה מזה ב-$2$, ולכן עבור $\varepsilon=\frac12$ אין $L$ שכל האיברים מ-$N$ ואילך קרובים אליו: **חסומה ולא מתכנסת**.",
    "חסומה לא גוררת מתכנסת"))
fact("C02-Q4: consecutive terms differ by 2", all(abs((-1)**(k + 1) - (-1)**k) == 2 for k in range(1, 100)))
q.append(mcq("C02-Q5", "איזו טענה נכונה?", [
    (r"כל סדרה מתכנסת חסומה", True),
    (r"כל סדרה חסומה מתכנסת", False),
    (r"לסדרה מתכנסת יכולים להיות שני גבולות שונים", False),
    (r"אם $a_n>0$ לכל $n$ ו-$a_n\to L$, אז $L>0$", False),
], r"**סדרה מתכנסת חסומה**: מ-$N$ ואילך האיברים בקטע $(L-1,L+1)$, ולפניו יש רק מספר סופי של איברים. $(-1)^n$ מפריכה את הטענה השנייה. הגבול יחיד. $\frac1n>0$ שואפת ל-$0$, ולכן במעבר לגבול אי-שוויון חזק הופך לחלש: $L\ge0$.",
    "מתכנסת ← חסומה, ובגבול > הופך ל-≥"))
fact("C02-Q5: 1/n > 0 with limit 0", lim(1/n) == 0)
C.level("C02", 2, "🎯", "מבוא לאנליזה: הגדרת הגבול של סדרה",
        "להבין את הגדרת ε-N, למצוא N עבור ε נתון, ולהכיר את הקשר בין התכנסות לחסימות.", L2, q)

# ===================================================================== C03  arithmetic of limits
L3 = r"""
<p>אם $a_n\to a$ ו-$b_n\to b$ (שני גבולות סופיים), אז $a_n\pm b_n\to a\pm b$, ‏$a_nb_n\to ab$, ואם $b\ne0$ גם $\frac{a_n}{b_n}\to\frac ab$.</p>
<h3>מנה של פולינומים</h3>
<p>מחלקים מונה ומכנה בחזקה הגבוהה של $n$ במכנה. אז כל האיברים האחרים שואפים ל-$0$:</p>
<div class="lesson-ex">דוגמה: $\frac{3n^2+n}{2n^2-5}=\frac{3+\frac1n}{2-\frac{5}{n^2}}\to\frac32$.</div>
<ul>
<li>אותה מעלה: היחס בין המקדמים המובילים.</li>
<li>מעלת המכנה גבוהה יותר: הגבול $0$.</li>
<li>מעלת המונה גבוהה יותר: הסדרה שואפת ל-$\pm\infty$.</li>
</ul>
<h3>הפרש שורשים: כפל בצמוד</h3>
<div class="lesson-ex">$\sqrt{n^2+n}-n=\frac{(n^2+n)-n^2}{\sqrt{n^2+n}+n}=\frac{n}{\sqrt{n^2+n}+n}=\frac{1}{\sqrt{1+\frac1n}+1}\to\frac12$.</div>
<div class="lesson-trap">⚠️ $\infty-\infty$ ו-$\frac\infty\infty$ אינם מספרים. הם אומרים רק שצריך לפשט קודם. כללי האריתמטיקה עובדים רק עבור גבולות סופיים (ומכנה שגבולו אינו $0$).</div>
"""
fact("lesson C03: (3n^2+n)/(2n^2-5) -> 3/2", lim((3*n**2 + n)/(2*n**2 - 5)) == R(3, 2))
fact("lesson C03: sqrt(n^2+n)-n -> 1/2", lim(sqrt(n**2 + n) - n) == R(1, 2))
q = []
q.append(numeric("C03-Q1", r"מהו $\lim_{n\to\infty}\frac{4n^3-n}{2n^3+7n^2}$ ?", 2, lim((4*n**3 - n)/(2*n**3 + 7*n**2)),
                 r"אותה מעלה (3) במונה ובמכנה. מחלקים ב-$n^3$: $\frac{4-\frac{1}{n^2}}{2+\frac7n}\to\frac42=2$.",
                 "אותה מעלה: יחס המקדמים המובילים"))
e2 = (n**2 + 1)/(n**3 - 2)
q.append(mcq("C03-Q2", r"מהו $\lim_{n\to\infty}\frac{n^2+1}{n^3-2}$ ?", [
    (r"$0$", lim(e2) == 0), (r"$1$", lim(e2) == 1), (r"$\infty$", lim(e2) == oo), (r"$-\frac12$", lim(e2) == R(-1, 2)),
], r"מעלת המכנה (3) גדולה ממעלת המונה (2). מחלקים ב-$n^3$: $\frac{\frac1n+\frac{1}{n^3}}{1-\frac{2}{n^3}}\to\frac01=$ **$0$**. $-\frac12$ הוא הערך ב-$n=0$ ולא הגבול.",
    "מעלת מכנה גבוהה יותר: הגבול 0"))
e3 = 2*n**3/(n**2 + 1)
q.append(mcq("C03-Q3", r"מהו $\lim_{n\to\infty}\frac{2n^3}{n^2+1}$ ?", [
    (r"$\infty$", lim(e3) == oo), (r"$2$", lim(e3) == 2), (r"$0$", lim(e3) == 0), (r"$1$", lim(e3) == 1),
], r"מעלת המונה גבוהה יותר. מחלקים ב-$n^2$: $\frac{2n}{1+\frac{1}{n^2}}$, המונה שואף ל-$\infty$ והמכנה ל-$1$, ולכן **$\infty$**. $2$ היה נכון רק אם המעלות היו שוות.",
    "מעלת מונה גבוהה יותר: ±∞"))
q.append(numeric("C03-Q4", r"מהו $\lim_{n\to\infty}\left(\sqrt{n^2+4n}-n\right)$ ?", 2, lim(sqrt(n**2 + 4*n) - n),
                 r"כפל בצמוד: $\frac{4n}{\sqrt{n^2+4n}+n}=\frac{4}{\sqrt{1+\frac4n}+1}\to\frac42=2$.",
                 "∞−∞ עם שורש: כופלים בצמוד"))
q.append({"bankId": "24B-B-Q3a", "recap": "הפרש שני שורשים: כפל בצמוד, ואז חלוקה ב-n ← 3/2"})
ex = [lim((n + 1) - n), lim(n**2 - n), lim(n - n)]
q.append(mcq("C03-Q6", r"$a_n\to\infty$ ו-$b_n\to\infty$. מה אפשר לומר על $\lim(a_n-b_n)$ ?", [
    (r"אי אפשר לדעת בלי פרטים נוספים", len(set(ex)) == 3),
    (r"הגבול תמיד $0$", False),
    (r"הגבול תמיד $\infty$", False),
    (r"הגבול לא קיים לעולם", False),
], r"זו צורה $\infty-\infty$, והתוצאה תלויה בסדרות: $(n+1)-n\to1$, ‏$n^2-n\to\infty$, ‏$n-n\to0$. לכן **אי אפשר לדעת** בלי לפשט.",
    "∞−∞ אינו 0: צריך לפשט"))
C.level("C03", 3, "➗", "מבוא לאנליזה: אריתמטיקה של גבולות",
        "לחשב גבולות של מנות פולינומים והפרשי שורשים בעזרת חלוקה בחזקה המובילה וכפל בצמוד.", L3, q)

# ===================================================================== C04  bounded x zero, sandwich
L4 = r"""
<h3>חסומה כפול שואפת לאפס</h3>
<p>אם $b_n\to0$ ו-$|c_n|\le M$ לכל $n$, אז $b_nc_n\to0$, גם כשל-$c_n$ אין גבול.</p>
<div class="lesson-ex">דוגמה: $\frac{\sin n}{n}=\frac1n\cdot\sin n$. ‏$\frac1n\to0$ ו-$|\sin n|\le1$, ולכן הגבול $0$.</div>
<h3>כלל הסנדוויץ'</h3>
<div class="lesson-rule">🔑 אם $a_n\le b_n\le c_n$ (מ-$N$ מסוים), ו-$a_n\to L$ וגם $c_n\to L$, אז $b_n\to L$.</div>
<div class="lesson-ex">דוגמה: $\sqrt[n]{2^n+3^n}$. האיבר הגדול הוא $3^n$:<br>
$3=\sqrt[n]{3^n}\le\sqrt[n]{2^n+3^n}\le\sqrt[n]{2\cdot3^n}=3\sqrt[n]{2}$.<br>
$\sqrt[n]2\to1$, ולכן שני הצדדים שואפים ל-$3$, והגבול $3$.</div>
<div class="lesson-trap">⚠️ אי אפשר לכתוב $\lim\frac{\sin n}{n}=\lim\sin n\cdot\lim\frac1n$: ל-$\sin n$ אין גבול, וכלל המכפלה דורש ששני הגבולות קיימים.</div>
"""
fact("lesson C04: (2^n+3^n)^(1/n) -> 3", abs(mpmath.power(2**4000 + 3**4000, mpmath.mpf(1) / 4000) - 3) < 1e-3 and lim(3*2**(1/n)) == 3)
q = []
q.append(mcq("C04-Q1", r"מהו $\lim_{n\to\infty}\frac{n\sin n}{n^2+1}$ ?", [
    (r"$0$", lim(n/(n**2 + 1)) == 0), (r"$1$", False), (r"לא קיים, כי ל-$\sin n$ אין גבול", False), (r"$\sin1$", False),
], r"כותבים $\frac{n}{n^2+1}\cdot\sin n$. הגורם הראשון שואף ל-$0$, והשני חסום ב-$1$. לכן הגבול **$0$**. העובדה שאין גבול ל-$\sin n$ לא מפריעה, כי לא משתמשים בכלל המכפלה.",
    "שואפת ל-0 כפול חסומה ← 0"))
f2 = [mpmath.power(5**k + 4**k, mpmath.mpf(1) / k) for k in (500, 2000, 8000)]
q.append(numeric("C04-Q2", r"מהו $\lim_{n\to\infty}\sqrt[n]{5^n+4^n}$ ?", 5, 5,
                 r"$5\le\sqrt[n]{5^n+4^n}\le\sqrt[n]{2\cdot5^n}=5\sqrt[n]2\to5$. לפי הסנדוויץ' הגבול $5$: האיבר הגדול קובע.",
                 "שורש n-י של סכום: האיבר הגדול קובע"))
fact("C04-Q2: numeric -> 5 and bounds", all(5 <= v <= 5 * mpmath.power(2, mpmath.mpf(1) / k) for v, k in zip(f2, (500, 2000, 8000))) and abs(f2[-1] - 5) < 1e-3)
S = lambda m: sum(F(m, m * m + k) for k in range(1, m + 1))
q.append(numeric("C04-Q3", r"מהו $\lim_{n\to\infty}\sum_{k=1}^{n}\frac{n}{n^2+k}$ ?", 1, lim(n**2/(n**2 + n)),
                 r"כל אחד מ-$n$ המחוברים בין $\frac{n}{n^2+n}$ ל-$\frac{n}{n^2+1}$. לכן $\frac{n^2}{n^2+n}\le\text{sum}\le\frac{n^2}{n^2+1}$, ושני החסמים שואפים ל-$1$.",
                 "סכום של n מחוברים: חוסמים בקטן כפול n ובגדול כפול n"))
fact("C04-Q3: bounds hold and same limit", all(F(m * m, m * m + m) <= S(m) <= F(m * m, m * m + 1) for m in range(1, 60))
     and lim(n**2/(n**2 + 1)) == 1)
q.append({"bankId": "20A-A-Q2a", "recap": "השבר שואף ל-0 ו-cos 2n חסום, ולכן המכפלה שואפת ל-0"})
q.append(mcq("C04-Q5", r"נתון $\frac{n}{n+1}\le b_n\le\frac{n+2}{n}$ לכל $n$. מה נכון?", [
    (r"$b_n\to1$", lim(n/(n + 1)) == 1 and lim((n + 2)/n) == 1),
    (r"$b_n\to2$", False),
    (r"אי אפשר לדעת אם $b_n$ מתכנסת", False),
    (r"$b_n$ לא חסומה", False),
], r"שני החסמים שואפים ל-$1$, ולכן לפי הסנדוויץ' **$b_n\to1$**. אם החסמים היו שואפים לגבולות שונים, אז באמת לא היה אפשר לדעת.",
    "סנדוויץ': שני הצדדים לאותו גבול"))
C.level("C04", 4, "🥪", "מבוא לאנליזה: חסומה כפול אפס וכלל הסנדוויץ'",
        "לחשב גבולות בעזרת 'חסומה כפול שואפת ל-0' ובעזרת כלל הסנדוויץ'.", L4, q)

# ===================================================================== C05  monotone and bounded
L5 = r"""
<div class="lesson-rule">🔑 <b>משפט:</b> סדרה עולה וחסומה מלעיל מתכנסת (לסופרמום של איבריה). סדרה יורדת וחסומה מלרע מתכנסת (לאינפימום).</div>
<h3>איך בודקים מונוטוניות</h3>
<ul>
<li>ההפרש: $a_{n+1}-a_n\ge0$ לכל $n$ פירושו שהסדרה עולה.</li>
<li>היחס, כשכל האיברים חיוביים: $\frac{a_{n+1}}{a_n}\le1$ פירושו שהסדרה יורדת.</li>
</ul>
<div class="lesson-ex">דוגמה: $a_n=\frac{2^n}{n!}$. היחס $\frac{a_{n+1}}{a_n}=\frac{2}{n+1}\le1$ לכל $n\ge1$, ולכן הסדרה יורדת. היא חיובית, כלומר חסומה מלרע ב-$0$, ולכן מתכנסת.<br>
את הגבול מוצאים מ-$a_{n+1}=\frac{2}{n+1}a_n$: במעבר לגבול $L=0\cdot L$, כלומר $L=0$.</div>
<p>סדרות שמוגדרות בנוסחת נסיגה ($a_{n+1}=f(a_n)$) הן היישום המרכזי של המשפט. יש להן קורס נפרד: "סדרות רקורסיביות והתכנסות".</p>
<div class="lesson-trap">⚠️ צריך את שני התנאים. $a_n=n$ עולה ולא מתכנסת. $(-1)^n$ חסומה ולא מתכנסת.</div>
"""
fact("lesson C05: 2^n/n! ratio = 2/(n+1)", sp.simplify(sp.combsimp((2**(n + 1)/sp.factorial(n + 1))/(2**n/sp.factorial(n))) - 2/(n + 1)) == 0)
fact("lesson C05: 2^n/n! -> 0", lim(2**n/sp.factorial(n)) == 0)
q = []
d1 = sp.simplify((n + 1)/(n + 2) - n/(n + 1))
q.append(mcq("C05-Q1", r"מה נכון לגבי $a_n=\frac{n}{n+1}$ ?", [
    (r"עולה וחסומה מלעיל ב-$1$, ולכן מתכנסת", sp.simplify(d1 - 1/((n + 1)*(n + 2))) == 0),
    (r"יורדת וחסומה מלרע, ולכן מתכנסת", False),
    (r"עולה ולא חסומה", False),
    (r"לא מונוטונית", False),
], r"$a_{n+1}-a_n=\frac{1}{(n+1)(n+2)}>0$, ולכן הסדרה **עולה**. וגם $\frac{n}{n+1}<1$. עולה וחסומה מלעיל, ולכן מתכנסת (לגבול $1$).",
    "הפרש חיובי: עולה; חסם: n/(n+1)<1"))
a3 = lambda k: F(3**k, sp.factorial(k))
first = min(k for k in range(1, 50) if a3(k + 1) < a3(k))
q.append(numeric("C05-Q2", r"$a_n=\frac{3^n}{n!}$. מהו ה-$n$ הקטן ביותר שעבורו $a_{n+1}<a_n$ ?", 3, first,
                 r"$\frac{a_{n+1}}{a_n}=\frac{3}{n+1}$, וזה קטן מ-$1$ כאשר $n>2$. לכן $n=3$. (עבור $n=2$ יש שוויון: $a_2=a_3=4.5$.) מכאן והלאה הסדרה יורדת.",
                 r"היחס $\frac{a_{n+1}}{a_n}$ קטן מ-1"))
fact("C05-Q2: a2 = a3 = 9/2", a3(2) == a3(3) == F(9, 2))
q.append(mcq("C05-Q3", r"סדרה עולה וחסומה מלעיל. לאן היא מתכנסת?", [
    (r"לסופרמום של קבוצת איבריה", True), (r"לאיבר הראשון שלה", False), (r"לאינפימום של קבוצת איבריה", False), (r"ל-$\infty$", False),
], r"האיברים עולים ומתקרבים לחסם הקטן ביותר שלהם, כלומר ל-**$\sup$**. האיבר הראשון הוא דווקא האינפימום (והמינימום) של סדרה עולה. סדרה חסומה לא שואפת ל-$\infty$.",
    "עולה וחסומה ← הגבול הוא ה-sup"))
P = lambda m: sum(F(1, k * k) for k in range(1, m + 1))
q.append(mcq("C05-Q4", r"$a_n=1+\frac{1}{2^2}+\frac{1}{3^2}+\dots+\frac{1}{n^2}$. מה נכון?", [
    (r"עולה וחסומה מלעיל ב-$2$, ולכן מתכנסת", all(P(m) < 2 - F(1, m) + F(1, 10**9) for m in range(1, 200))),
    (r"עולה ולא חסומה, ולכן שואפת ל-$\infty$", False),
    (r"יורדת, ולכן מתכנסת", False),
    (r"לא מונוטונית", False),
], r"כל איבר מוסיף מחובר חיובי, ולכן הסדרה עולה. חסם: $\frac{1}{k^2}<\frac{1}{k(k-1)}=\frac{1}{k-1}-\frac1k$ עבור $k\ge2$, והסכום טלסקופי: $a_n<1+1-\frac1n<2$. **עולה וחסומה, ולכן מתכנסת.**",
    "סכום חיובי: עולה; חסם בעזרת טלסקופ"))
fact("C05-Q4: 1/k^2 < 1/(k-1)-1/k for k>=2", all(F(1, k * k) < F(1, k - 1) - F(1, k) for k in range(2, 300)))
H = lambda m: sum(F(1, k) for k in range(1, m + 1))
q.append(mcq("C05-Q5", r"$h_n=1+\frac12+\frac13+\dots+\frac1n$. ההפרשים $\frac{1}{n+1}$ שואפים ל-$0$. מה נכון?", [
    (r"עולה ולא חסומה, ולכן שואפת ל-$\infty$", all(H(2**k) >= 1 + F(k, 2) for k in range(0, 11))),
    (r"עולה וחסומה, כי ההפרשים שואפים ל-$0$", False),
    (r"מתכנסת ל-$2$", False),
    (r"יורדת", False),
], r"מקבצים: $\frac13+\frac14\ge\frac12$, ‏$\frac15+\dots+\frac18\ge\frac12$, וכן הלאה. לכן $h_{2^k}\ge1+\frac k2$, והסדרה **לא חסומה**. היא עולה, ולכן שואפת ל-$\infty$. הפרשים קטנים לא מבטיחים התכנסות.",
    "הרמונית: עולה ולא חסומה"))
C.level("C05", 5, "📈", "מבוא לאנליזה: סדרות מונוטוניות וחסומות",
        "לבדוק מונוטוניות בעזרת הפרש או יחס, ולהשתמש במשפט 'מונוטונית וחסומה מתכנסת'.", L5, q)

# ===================================================================== C06  the number e
L6 = r"""
<p>הסדרה $\left(1+\frac1n\right)^n$ עולה וחסומה (ב-$3$), ולכן מתכנסת. הגבול שלה הוא המספר $e\approx2.718$.</p>
<div class="lesson-formula">$\left(1+\frac1n\right)^n\to e,\qquad\left(1+\frac an\right)^n\to e^{a}$</div>
<p>ובאופן כללי: אם $x_n\to\infty$ אז $\left(1+\frac{1}{x_n}\right)^{x_n}\to e$.</p>
<h3>צורת $1^\infty$</h3>
<div class="lesson-rule">🔑 אם הבסיס הוא $1+t_n$ עם $t_n\to0$, והמעריך $b_n$, אז $(1+t_n)^{b_n}\to e^{\lim t_nb_n}$.</div>
<div class="lesson-ex">דוגמה: $\left(\frac{n+3}{n+1}\right)^n=\left(1+\frac{2}{n+1}\right)^n$. כאן $t_n=\frac{2}{n+1}$, ו-$t_n\cdot n=\frac{2n}{n+1}\to2$. הגבול: $e^2$.</div>
<div class="lesson-trap">⚠️ $1^\infty$ אינו $1$. הבסיס שואף ל-$1$ אבל המעריך גדל, והתוצאה תלויה במכפלה $t_nb_n$.</div>
"""
fact("lesson C06: ((n+3)/(n+1))^n -> e^2", lim(((n + 3)/(n + 1))**n) == sp.exp(2))
q = []
L_ = lim((1 + 3/n)**n)
q.append(mcq("C06-Q1", r"מהו $\lim_{n\to\infty}\left(1+\frac3n\right)^n$ ?", [
    (r"$e^3$", L_ == sp.exp(3)), (r"$1$", L_ == 1), (r"$e$", L_ == sp.E), (r"$3e$", L_ == 3*sp.E),
], r"זו הנוסחה $\left(1+\frac an\right)^n\to e^a$ עם $a=3$: **$e^3$**. התשובה $1$ היא הטעות '$1^\infty=1$'.",
    r"$\left(1+\frac an\right)^n\to e^a$"))
L_ = lim((1 - 1/n)**n)
q.append(mcq("C06-Q2", r"מהו $\lim_{n\to\infty}\left(1-\frac1n\right)^n$ ?", [
    (r"$\frac1e$", L_ == sp.exp(-1)), (r"$e$", L_ == sp.E), (r"$1$", L_ == 1), (r"$0$", L_ == 0),
], r"$a=-1$, ולכן **$e^{-1}=\frac1e$**. הבסיס קטן מ-$1$, אבל הוא מתקרב ל-$1$ מהר מספיק כדי שהגבול לא יהיה $0$.",
    "a=−1 נותן 1/e"))
L_ = lim((1 + 1/n)**(2*n))
q.append(mcq("C06-Q3", r"מהו $\lim_{n\to\infty}\left(1+\frac1n\right)^{2n}$ ?", [
    (r"$e^2$", L_ == sp.exp(2)), (r"$e$", L_ == sp.E), (r"$2e$", L_ == 2*sp.E), (r"$1$", L_ == 1),
], r"$\left(1+\frac1n\right)^{2n}=\left[\left(1+\frac1n\right)^n\right]^2\to$ **$e^2$**. המעריך $2$ מכפיל את החזקה, לא את $e$.",
    "מעריך כפול 2 ← e בריבוע"))
q.append(numeric("C06-Q4", r"$\lim_{n\to\infty}\left(\frac{n+2}{n-1}\right)^n=e^k$. מהו $k$ ?", 3, sp.log(lim(((n + 2)/(n - 1))**n)),
                 r"$\frac{n+2}{n-1}=1+\frac{3}{n-1}$. ‏$t_n\cdot n=\frac{3n}{n-1}\to3$, ולכן $k=3$.",
                 r"כותבים את הבסיס כ-$1+t_n$ ומחשבים $\lim t_nb_n$"))
q.append(numeric("C06-Q5", r"$\lim_{n\to\infty}\left(1+\frac{1}{n^2}\right)^n=e^k$. מהו $k$ ?", 0, sp.log(lim((1 + 1/n**2)**n)),
                 r"$t_n=\frac{1}{n^2}$ והמעריך $n$: $t_n\cdot n=\frac1n\to0$. לכן הגבול $e^0=1$, כלומר $k=0$. הבסיס מתקרב ל-$1$ מהר מדי ביחס למעריך.",
                 r"$\lim t_nb_n=0$, ולכן הגבול 1"))
q.append(numeric("C06-Q6", r"$\lim_{n\to\infty}\left(\frac{2n+1}{2n-1}\right)^n=e^k$. מהו $k$ ?", 1, sp.log(lim(((2*n + 1)/(2*n - 1))**n)),
                 r"$\frac{2n+1}{2n-1}=1+\frac{2}{2n-1}$, ו-$\frac{2n}{2n-1}\to1$. לכן $k=1$ והגבול $e$.",
                 "מפרידים 1 מהבסיס"))
C.level("C06", 6, "ℯ", "מבוא לאנליזה: המספר e וצורת 1 בחזקת אינסוף",
        "לזהות צורת 1 בחזקת אינסוף ולחשב את הגבול בעזרת המספר e.", L6, q)

# ===================================================================== C07  special limits
L7 = r"""
<p>כמה גבולות חוזרים כל הזמן, וכדאי להכיר אותם בעל פה:</p>
<ul>
<li>$q^n\to0$ כאשר $|q|<1$.</li>
<li>$\sqrt[n]{a}\to1$ לכל $a>0$, וגם $\sqrt[n]{n}\to1$.</li>
<li>$\frac{n^k}{a^n}\to0$ לכל $k$ ולכל $a>1$; ‏$\frac{a^n}{n!}\to0$; ‏$\frac{n!}{n^n}\to0$.</li>
</ul>
<div class="lesson-rule">🔑 סדר הגדילה: $\ln n\ll n^k\ll a^n\ll n!\ll n^n$. במנה, מחלקים במהיר ביותר שבמכנה.</div>
<div class="lesson-ex">דוגמה: $\frac{2^n+n^3}{3^n+n}$. מחלקים ב-$3^n$: $\frac{\left(\frac23\right)^n+\frac{n^3}{3^n}}{1+\frac{n}{3^n}}\to\frac{0+0}{1+0}=0$.</div>
<div class="lesson-trap">⚠️ בסכום של חזקות כמו $3^n+5^n$, הבסיס הגדול שולט. מחלקים בו, ולא בבסיס הקטן.</div>
"""
fact("lesson C07: (2^n+n^3)/(3^n+n) -> 0", lim((2**n + n**3)/(3**n + n)) == 0)
fact("lesson C07: n^(1/n) -> 1, n!/n^n -> 0", lim(n**(1/n)) == 1 and lim(sp.factorial(n)/n**n) == 0)
q = []
L_ = lim(n**5/R(11, 10)**n)
q.append(mcq("C07-Q1", r"מהו $\lim_{n\to\infty}\frac{n^5}{1.1^n}$ ?", [
    (r"$0$", L_ == 0), (r"$\infty$", L_ == oo), (r"$1$", L_ == 1), (r"לא קיים", False),
], r"חזקה של $n$ חלקי $a^n$ עם $a>1$ שואפת ל-**$0$**, גם כש-$a$ קרוב ל-$1$ והחזקה גדולה. בהתחלה המונה גדול יותר, אבל מ-$n$ מסוים האקספוננט עוקף אותו.",
    r"$n^k\ll a^n$"))
q.append(numeric("C07-Q2", r"מהו $\lim_{n\to\infty}\frac{2^n+5^n}{5^n+n^2}$ ?", 1, lim((2**n + 5**n)/(5**n + n**2)),
                 r"מחלקים ב-$5^n$: $\frac{\left(\frac25\right)^n+1}{1+\frac{n^2}{5^n}}\to\frac{0+1}{1+0}=1$.",
                 "מחלקים בבסיס הגדול"))
q.append(numeric("C07-Q3", r"מהו $\lim_{n\to\infty}\frac{3^{n+1}+2^n}{3^n+1}$ ?", 3, lim((3**(n + 1) + 2**n)/(3**n + 1)),
                 r"$3^{n+1}=3\cdot3^n$. מחלקים ב-$3^n$: $\frac{3+\left(\frac23\right)^n}{1+\frac{1}{3^n}}\to3$.",
                 r"$3^{n+1}=3\cdot3^n$"))
L_ = lim(sp.factorial(n)/n**n)
q.append(mcq("C07-Q4", r"מהו $\lim_{n\to\infty}\frac{n!}{n^n}$ ?", [
    (r"$0$", L_ == 0), (r"$1$", L_ == 1), (r"$e$", L_ == sp.E), (r"$\infty$", L_ == oo),
], r"$\frac{n!}{n^n}=\frac{1}{n}\cdot\frac{2}{n}\cdots\frac{n}{n}\le\frac1n$, כי כל שאר הגורמים לכל היותר $1$. לפי הסנדוויץ' הגבול **$0$**.",
    r"$n!\ll n^n$"))
q.append({"bankId": "20B-C-Q2a", "recap": "מחלקים בבסיס הגדול: שלושה מקרים לפי b<3, b=3, b>3"})
facts6 = [lim(sp.factorial(n)/2**n) == oo, lim(sp.factorial(n)/n**10) == oo, lim(sp.factorial(n)/(n*sp.log(n))) == oo]
q.append(mcq("C07-Q6", "איזו סדרה שואפת ל-$\\infty$ הכי מהר?", [
    (r"$n!$", all(facts6)), (r"$2^n$", False), (r"$n^{10}$", False), (r"$n\ln n$", False),
], r"בסדר הגדילה $\ln n\ll n^k\ll a^n\ll n!$, ולכן **$n!$**. בדיקה: $\frac{n!}{2^n}\to\infty$, ‏$\frac{n!}{n^{10}}\to\infty$.",
    "סדר הגדילה: ln, חזקה, אקספוננט, עצרת"))
C.level("C07", 7, "⭐", "מבוא לאנליזה: גבולות מיוחדים וסדר גדילה",
        "להכיר את הגבולות המיוחדים ואת סדר הגדילה, ולהשתמש בהם במנות.", L7, q)

# ===================================================================== C08  boss
L8 = r"""
<p>ארבע שאלות מבחן אמיתיות על גבולות של סדרות. לפני כל אחת, זהו את הצורה ובחרו כלי:</p>
<table>
<tr><th>מה רואים</th><th>הכלי</th></tr>
<tr><td>$\sqrt[n]{\text{sum}}$ של חזקות</td><td>סנדוויץ': האיבר הגדול קובע</td></tr>
<tr><td>הפרש שורשים ($\infty-\infty$)</td><td>כפל בצמוד</td></tr>
<tr><td>שואפת ל-$0$ כפול $\sin$ או $\cos$</td><td>חסומה כפול אפס</td></tr>
<tr><td>בסיס שואף ל-$1$, מעריך ל-$\infty$</td><td>המספר $e$: ‏$e^{\lim t_nb_n}$</td></tr>
<tr><td>נוסחת נסיגה</td><td>מונוטונית וחסומה, ואז מעבר לגבול</td></tr>
</table>
<div class="lesson-rule">🔑 בשאלה עם פרמטרים ($A,B,C$ מתעודת הזהות), הציבו אותם כבר בהתחלה וכתבו את הפתרון למספרים שלכם.</div>
<div class="lesson-trap">⚠️ כתבו את הנימוק לכל מעבר (איזה משפט, למה הגורם חסום). במבחן הנימוק שווה נקודות.</div>
"""
q = [
    {"bankId": "19A-A-Q2a", "recap": r"סנדוויץ': $7^{2n}$ הוא האיבר הגדול, ו-$\sqrt[2n]{3}\to1$, ולכן 7"},
    {"bankId": "24A-B-Q3a", "recap": "בסיס 1+2n/(n²+3n−2) ומעריך n: המכפלה שואפת ל-2 ← e²"},
    {"bankId": "22A-A-Q2a", "recap": "כפל בצמוד נותן שבר ששואף ל-0, כפול sin חסום ← 0"},
    {"bankId": "22B-B-Q2a", "recap": "חיובית ויורדת (אינדוקציה), ולכן מתכנסת; L=2L/(L+3) ← L=0"},
]
fact("boss 19A-A-Q2a: -> 7", abs(mpmath.power(3**500 + 7**1000 + mpmath.mpf(500) / 501, mpmath.mpf(1) / 1000) - 7) < 1e-2)
fact("boss 24A-B-Q3a: -> e^2", lim(((n**2 + 5*n - 2)/(n**2 + 3*n - 2))**n) == sp.exp(2))
fact("boss 22B-B-Q2a: L=2L/(L+3) roots 0,-1", set(sp.solve(sp.Symbol('L') * (sp.Symbol('L') + 3) - 2 * sp.Symbol('L'))) == {0, -1})
C.level("C08", 8, "🏆", "מבחן מסכם: גבולות של סדרות מהמבחנים",
        "לפתור עד הסוף שאלות מבחן על גבולות של סדרות, כל אחת בכלי אחר.", L8, q, boss=True)

if __name__ == "__main__":
    run(C)
