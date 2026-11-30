# -*- coding: utf-8 -*-
"""Source + machine check for the guided course "ana_flim" (Intro to Analysis: functions and limits of
functions, incl. epsilon-delta, Heine, trig limits and 1^inf; bank topic function_limits).

  py check.py --write   emit courses/ana_flim/C0N.js (building the spec runs every sympy assert)
  py check.py           verify the emitted files hold exactly the verified content
"""
import pathlib, sys
from fractions import Fraction as F
import sympy as sp
import mpmath

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from nhlib import Course, run  # noqa: E402

C = Course("ana_flim")
x = sp.Symbol("x", real=True)
oo, R, sqrt, sin, cos, tan, exp, log, atan = sp.oo, sp.Rational, sp.sqrt, sp.sin, sp.cos, sp.tan, sp.exp, sp.log, sp.atan
lim = lambda e, a, d="+-": sp.limit(e, x, a, d) if a not in (oo, -oo) else sp.limit(e, x, a)
fact, mcq, numeric = C.fact, C.mcq, C.numeric

# ===================================================================== C01  functions
L1 = r"""
<p>לפני גבולות של פונקציות, חוזרים על המושגים הבסיסיים של פונקציה.</p>
<h3>תחום הגדרה</h3>
<p>מוצאים את כל ה-$x$ שבהם הביטוי מוגדר: מכנה $\ne0$, ביטוי בתוך שורש זוגי $\ge0$, ביטוי בתוך $\ln$ חיובי ממש.</p>
<h3>הרכבה ופונקציה הפוכה</h3>
<ul>
<li>$(f\circ g)(x)=f(g(x))$: קודם $g$, ואז $f$ על התוצאה.</li>
<li>לפונקציה חד-חד-ערכית יש הפוכה. מוצאים אותה כך: פותרים את $y=f(x)$ עבור $x$, ומחליפים את שמות המשתנים.</li>
</ul>
<h3>זוגיות ומחזוריות</h3>
<ul>
<li><b>זוגית</b>: $f(-x)=f(x)$ (סימטרית לציר $y$). <b>אי-זוגית</b>: $f(-x)=-f(x)$.</li>
<li><b>מחזורית</b> עם מחזור $T$: $f(x+T)=f(x)$. המחזור של $\sin(kx)$ ושל $\cos(kx)$ הוא $\frac{2\pi}{|k|}$.</li>
</ul>
<div class="lesson-ex">דוגמה: $f(x)=\frac{2x+1}{x-3}$. פותרים $y=\frac{2x+1}{x-3}$: ‏$y(x-3)=2x+1$, ‏$x(y-2)=3y+1$, ולכן $f^{-1}(x)=\frac{3x+1}{x-2}$.</div>
<div class="lesson-trap">⚠️ מכפלה של אי-זוגית בזוגית היא אי-זוגית, ומכפלה של שתי אי-זוגיות היא זוגית, כמו בחוקי הסימנים.</div>
"""
f1 = (2*x + 1)/(x - 3)
g1 = (3*x + 1)/(x - 2)
fact("lesson C01: inverse", sp.simplify(f1.subs(x, g1) - x) == 0)
q = []
dom = sp.calculus.util.continuous_domain(sqrt(x - 1)/(x - 3), x, sp.S.Reals)
q.append(mcq("C01-Q1", r"מהו תחום ההגדרה של $f(x)=\frac{\sqrt{x-1}}{x-3}$ ?", [
    (r"$[1,3)\cup(3,\infty)$", dom == sp.Union(sp.Interval.Ropen(1, 3), sp.Interval.open(3, oo))),
    (r"$[1,\infty)$", dom == sp.Interval(1, oo)),
    (r"$(1,3)\cup(3,\infty)$", dom == sp.Union(sp.Interval.open(1, 3), sp.Interval.open(3, oo))),
    (r"$x\ne3$", dom == sp.Reals - sp.FiniteSet(3)),
], r"שני תנאים: $x-1\ge0$ (שורש) ו-$x\ne3$ (מכנה). יחד: **$[1,3)\cup(3,\infty)$**. הנקודה $1$ נכללת, כי $\sqrt0=0$ מוגדר.",
    "תחום: כל התנאים יחד, שורש ≥0 ומכנה ≠0"))
fx, gx = x**2 + 1, 2*x - 3
q.append(numeric("C01-Q2", r"$f(x)=x^2+1$ ו-$g(x)=2x-3$. מהו $(f\circ g)(2)$ ?", 2, fx.subs(x, gx.subs(x, 2)),
                 r"קודם $g(2)=2\cdot2-3=1$, ואז $f(1)=1^2+1=2$. מי שמחשב $g(f(2))=g(5)=7$ הפך את סדר ההרכבה.",
                 "f∘g: קודם g ואז f"))
cands = [((3*x + 1)/(x - 2), r"$f^{-1}(x)=\frac{3x+1}{x-2}$"), ((x - 3)/(2*x + 1), r"$f^{-1}(x)=\frac{x-3}{2x+1}$"),
         ((3*x - 1)/(x + 2), r"$f^{-1}(x)=\frac{3x-1}{x+2}$"), ((2*x - 1)/(x + 3), r"$f^{-1}(x)=\frac{2x-1}{x+3}$")]
fq = (2*x + 1)/(x - 3)
q.append(mcq("C01-Q3", r"מהי ההפוכה של $f(x)=\frac{2x+1}{x-3}$ ?",
             [(t, sp.simplify(fq.subs(x, c) - x) == 0) for c, t in cands],
             r"פותרים $y=\frac{2x+1}{x-3}$ עבור $x$: ‏$xy-3y=2x+1$, ולכן $x(y-2)=3y+1$ ו-**$x=\frac{3y+1}{y-2}$**. בדיקה: $f\left(f^{-1}(x)\right)=x$. ‏$\frac{x-3}{2x+1}$ היא $\frac1f$, לא ההפוכה.",
             "פותרים y=f(x) עבור x"))
f4 = x**3*cos(x)
q.append(mcq("C01-Q4", r"$f(x)=x^3\cos x$ היא:", [
    (r"אי-זוגית", sp.simplify(f4.subs(x, -x) + f4) == 0),
    (r"זוגית", sp.simplify(f4.subs(x, -x) - f4) == 0),
    (r"לא זוגית ולא אי-זוגית", False),
    (r"גם זוגית וגם אי-זוגית", False),
], r"$x^3$ אי-זוגית ו-$\cos x$ זוגית, ולכן $f(-x)=-x^3\cos x=-f(x)$: **אי-זוגית**. רק פונקציית האפס היא גם זוגית וגם אי-זוגית.",
    "אי-זוגית כפול זוגית: אי-זוגית"))
f5 = sin(3*x) + cos(2*x)
per = sp.simplify(f5.subs(x, x + 2*sp.pi) - f5) == 0
smaller = [j for j in range(1, 12) if all(abs(float((f5.subs(x, x + sp.pi*j/6) - f5).subs(x, v))) < 1e-12 for v in (0.3, 1.1, 2.7))]
q.append(numeric("C01-Q5", r"המחזור הבסיסי של $\sin(3x)+\cos(2x)$ הוא $k\pi$. מהו $k$ ?", 2, 2 if per and not smaller else -1,
                 r"המחזור של $\sin3x$ הוא $\frac{2\pi}{3}$ ושל $\cos2x$ הוא $\pi$. המחזור של הסכום הוא הכפולה המשותפת הקטנה: $2\pi$ (שלוש פעמים $\frac{2\pi}3$ ושתי פעמים $\pi$). לכן $k=2$.",
                 "מחזור של סכום: כפולה משותפת קטנה של המחזורים"))
rng = sp.calculus.util.function_range(x**2 - 4*x + 5, x, sp.S.Reals)
q.append(mcq("C01-Q6", r"מהי התמונה (הטווח) של $f(x)=x^2-4x+5$ ?", [
    (r"$[1,\infty)$", rng == sp.Interval(1, oo)), (r"$(1,\infty)$", rng == sp.Interval.open(1, oo)),
    (r"$\mathbb{R}$", rng == sp.Reals), (r"$[5,\infty)$", rng == sp.Interval(5, oo)),
], r"השלמה לריבוע: $x^2-4x+5=(x-2)^2+1\ge1$, ושוויון ב-$x=2$. לכן **$[1,\infty)$**. $5$ הוא רק $f(0)$.",
    "השלמה לריבוע נותנת את המינימום"))
C.level("C01", 1, "🧩", "מבוא לאנליזה: פונקציות, תחום, הרכבה והפוכה",
        "למצוא תחום ותמונה, להרכיב ולהפוך פונקציות ולזהות זוגיות ומחזוריות.", L1, q)

# ===================================================================== C02  intuitive and one-sided limits
L2 = r"""
<p>$\lim_{x\to a}f(x)=L$ אומר שכאשר $x$ מתקרב ל-$a$ (בלי להיות שווה ל-$a$), הערכים $f(x)$ מתקרבים ל-$L$. הערך $f(a)$ עצמו לא משפיע על הגבול, והוא אפילו לא חייב להיות מוגדר.</p>
<h3>גבולות חד-צדדיים</h3>
<ul>
<li>$\lim_{x\to a^-}f(x)$: מתקרבים משמאל ($x<a$). $\lim_{x\to a^+}f(x)$: מימין.</li>
<li>הגבול קיים <b>אם ורק אם</b> שני הגבולות החד-צדדיים קיימים ושווים.</li>
</ul>
<div class="lesson-ex">דוגמה: $f(x)=\frac{|x|}{x}$. עבור $x>0$ הערך $1$, ועבור $x<0$ הערך $-1$.<br>
לכן $\lim_{x\to0^+}f(x)=1$ ו-$\lim_{x\to0^-}f(x)=-1$, והגבול ב-$0$ <b>לא קיים</b>.</div>
<div class="lesson-trap">⚠️ $\frac{x^2-1}{x-1}$ לא מוגדרת ב-$1$, אבל הגבול שם קיים: עבור $x\ne1$ היא שווה ל-$x+1$, והגבול $2$.</div>
"""
fact("lesson C02: |x|/x one-sided", lim(sp.Abs(x)/x, 0, "+") == 1 and lim(sp.Abs(x)/x, 0, "-") == -1)
q = []
L_ = lim((x**2 - 1)/(x - 1), 1)
q.append(mcq("C02-Q1", r"מהו $\lim_{x\to1}\frac{x^2-1}{x-1}$ ?", [
    (r"$2$", L_ == 2), (r"לא קיים, כי $f(1)$ לא מוגדר", False), (r"$0$", L_ == 0), (r"$1$", L_ == 1),
], r"עבור $x\ne1$ מצמצמים: $\frac{(x-1)(x+1)}{x-1}=x+1\to$ **$2$**. הגבול לא מתעניין בערך בנקודה עצמה.",
    "הגבול לא תלוי ב-f(a)"))
q.append(mcq("C02-Q2", r"מהו $\lim_{x\to0}\frac{|x|}{x}$ ?", [
    (r"לא קיים", lim(sp.Abs(x)/x, 0, "+") != lim(sp.Abs(x)/x, 0, "-")), (r"$1$", False), (r"$-1$", False), (r"$0$", False),
], r"מימין הערך $1$ ומשמאל $-1$. הגבולות החד-צדדיים שונים, ולכן הגבול **לא קיים**. $1$ ו-$-1$ הם רק הגבולות החד-צדדיים.",
    "גבולות חד-צדדיים שונים ← אין גבול"))
pw = sp.Piecewise((x**2, x < 2), (3*x - 2, True))
q.append(numeric("C02-Q3", r"$f(x)=x^2$ עבור $x<2$ ו-$f(x)=3x-2$ עבור $x\ge2$. מהו $\lim_{x\to2}f(x)$ ?", 4, lim(pw, 2),
                 r"משמאל: $2^2=4$. מימין: $3\cdot2-2=4$. שני הגבולות החד-צדדיים שווים, ולכן הגבול $4$.",
                 "בנקודת תפר: גבול מכל צד"))
fact("C02-Q3: one-sided both 4", lim(x**2, 2, "-") == 4 and lim(3*x - 2, 2, "+") == 4)
L_ = lim(exp(1/x), 0, "-")
q.append(mcq("C02-Q4", r"מהו $\lim_{x\to0^-}e^{\frac1x}$ ?", [
    (r"$0$", L_ == 0), (r"$+\infty$", L_ == oo), (r"$1$", L_ == 1), (r"לא קיים", False),
], r"משמאל $x<0$, ולכן $\frac1x\to-\infty$ ו-$e^{\frac1x}\to$ **$0$**. מימין הגבול היה $+\infty$, ולכן הצד חשוב.",
    "1/x משמאל ל-0 שואף ל-−∞"))
fl = [sp.floor(F(3) - F(1, 10**k)) for k in range(1, 8)]
q.append(numeric("C02-Q5", r"מהו $\lim_{x\to3^-}\lfloor x\rfloor$ ? (הערך השלם: המספר השלם הגדול ביותר שאינו גדול מ-$x$)", 2, fl[-1],
                 r"עבור $2\le x<3$ מתקיים $\lfloor x\rfloor=2$, ולכן הגבול משמאל $2$. מימין הוא $3$, ולכן ב-$3$ עצמו אין גבול.",
                 "ערך שלם: קבוע בין שלמים, קופץ בשלם"))
fact("C02-Q5: floor just below 3 is 2", all(v == 2 for v in fl))
C.level("C02", 2, "👀", "מבוא לאנליזה: גבול של פונקציה וגבולות חד-צדדיים",
        "להבין מהו גבול של פונקציה, לחשב גבולות חד-צדדיים ולקבוע אם הגבול קיים.", L2, q)

# ===================================================================== C03  epsilon-delta and Heine
L3 = r"""
<p>ההגדרה המדויקת (קושי):</p>
<div class="lesson-formula">$\lim_{x\to a}f(x)=L\iff\forall\varepsilon>0\ \exists\delta>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon$</div>
<div class="lesson-ex">דוגמה לינארית: $\lim_{x\to2}(3x-1)=5$. ‏$|f(x)-5|=|3x-6|=3|x-2|$, וזה קטן מ-$\varepsilon$ כאשר $|x-2|<\frac\varepsilon3$. לכן $\delta=\frac\varepsilon3$.</div>
<div class="lesson-ex">דוגמה ריבועית: $\lim_{x\to3}x^2=9$. ‏$|x^2-9|=|x-3|\cdot|x+3|$.<br>
מגבילים קודם $\delta\le1$: אז $2<x<4$ ו-$|x+3|<7$. לכן $|x^2-9|<7|x-3|$, ומספיק $\delta=\min\left\{1,\frac\varepsilon7\right\}$.</div>
<h3>הגדרת היינה (בעזרת סדרות)</h3>
<p>$\lim_{x\to a}f(x)=L$ אם ורק אם לכל סדרה $x_n\to a$ עם $x_n\ne a$ מתקיים $f(x_n)\to L$.</p>
<div class="lesson-rule">🔑 להוכחה שגבול <b>לא</b> קיים: מוצאים שתי סדרות ששואפות ל-$a$, שעליהן $f$ שואפת לגבולות שונים.</div>
<div class="lesson-trap">⚠️ ה-$\delta$ תלוי ב-$\varepsilon$. 'קיים $\delta$ אחד לכל $\varepsilon$' הוא סדר כמתים הפוך, ולא ההגדרה.</div>
"""
q = []


def worst(f, a, L, d):
    """sup of |f(x)-L| over a dense grid of 0<|x-a|<d"""
    return max(abs(f(a + d * t) - L) for t in [mpmath.mpf(s) / 2000 for s in range(-1999, 2000) if s != 0])


fl1 = lambda t: 3 * t - 1
d1 = mpmath.mpf("0.01")
fact("C03-Q1: delta=eps/3 works and nothing larger", worst(fl1, 2, 5, d1) < mpmath.mpf("0.03") and abs(fl1(2 + d1 * mpmath.mpf("1.001")) - 5) > mpmath.mpf("0.03"))
q.append(numeric("C03-Q1", r"$\lim_{x\to2}(3x-1)=5$. עבור $\varepsilon=0.03$, מהו ה-$\delta$ הגדול ביותר שעובד?", 0.01, F(3, 100) / 3,
                 r"$|3x-1-5|=3|x-2|<0.03\iff|x-2|<0.01$. לכן $\delta=\frac{\varepsilon}{3}=0.01$.",
                 "לינארית: δ=ε חלקי השיפוע"))
fl2 = lambda t: 5 - 2 * t
d2 = mpmath.mpf("0.05")
fact("C03-Q2: delta=0.05", worst(fl2, 1, 3, d2) < mpmath.mpf("0.1") and abs(fl2(1 + d2 * mpmath.mpf("1.001")) - 3) > mpmath.mpf("0.1"))
q.append(numeric("C03-Q2", r"$\lim_{x\to1}(5-2x)=3$. עבור $\varepsilon=0.1$, מהו ה-$\delta$ הגדול ביותר שעובד?", 0.05, F(1, 10) / 2,
                 r"$|5-2x-3|=|2-2x|=2|x-1|<0.1\iff|x-1|<0.05$. השיפוע השלילי לא משנה: בערך מוחלט הוא $2$.",
                 "השיפוע בערך מוחלט"))
sq = lambda t: t * t
cand = {
    "min": lambda e: min(1, e / 7), "e3": lambda e: e / 3, "sqrt": lambda e: mpmath.sqrt(e), "e": lambda e: e,
}
works = {k: all(worst(sq, 3, 9, mpmath.mpf(f(mpmath.mpf(e)))) < e for e in (mpmath.mpf("0.001"), mpmath.mpf("0.1"), 1, 10, 100))
         for k, f in cand.items()}
q.append(mcq("C03-Q3", r"איזה $\delta$ מוכיח ש-$\lim_{x\to3}x^2=9$ לכל $\varepsilon>0$ ?", [
    (r"$\delta=\min\left\{1,\frac{\varepsilon}{7}\right\}$", works["min"]),
    (r"$\delta=\frac{\varepsilon}{3}$", works["e3"]),
    (r"$\delta=\sqrt{\varepsilon}$", works["sqrt"]),
    (r"$\delta=\varepsilon$", works["e"]),
], r"$|x^2-9|=|x-3||x+3|$. עם $\delta\le1$ יש $|x+3|<7$, ולכן **$\min\left\{1,\frac\varepsilon7\right\}$** מספיק. האחרים לא מגבילים את $|x+3|$: למשל עבור $\delta=\varepsilon$ ו-$\varepsilon=0.1$, ב-$x=3.09$ מתקבל $|x^2-9|\approx0.55>0.1$.",
    "ריבועית: מגבילים δ≤1 ואז חוסמים את הגורם השני"))
fact("C03-Q3: counterexample for delta=eps", abs(F(309, 100)**2 - 9) > F(1, 10))
s1 = [sin(1/(1/(k*sp.pi))) for k in range(1, 6)]
s2 = [sin(1/(1/(sp.pi/2 + 2*sp.pi*k))) for k in range(1, 6)]
q.append(mcq("C03-Q4", r"האם קיים $\lim_{x\to0}\sin\frac1x$ ?", [
    (r"לא: על $x_n=\frac{1}{n\pi}$ הערכים $0$, ועל $y_n=\frac{1}{\frac\pi2+2\pi n}$ הערכים $1$", all(v == 0 for v in s1) and all(v == 1 for v in s2)),
    (r"כן, הגבול $0$, כי $\sin$ חסומה", False),
    (r"כן, הגבול $1$", False),
    (r"כן, כי $f$ חסומה ולכן יש לה גבול", False),
], r"שתי הסדרות שואפות ל-$0$, אבל $f(x_n)=\sin(n\pi)=0$ ו-$f(y_n)=\sin\left(\frac\pi2+2\pi n\right)=1$. לפי היינה **הגבול לא קיים**. חסימות לא מבטיחה גבול, ו'חסומה כפול אפס' דורש גורם ששואף ל-$0$.",
    "היינה: שתי סדרות, שני גבולות שונים ← אין גבול"))
q.append(mcq("C03-Q5", r"איזו טענה היא ההגדרה של $\lim_{x\to a}f(x)=L$ ?", [
    (r"$\forall\varepsilon>0\ \exists\delta>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon$", True),
    (r"$\exists\delta>0\ \forall\varepsilon>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon$", False),
    (r"$\forall\delta>0\ \exists\varepsilon>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon$", False),
    (r"$\forall\varepsilon>0\ \exists\delta>0:\ |f(x)-L|<\varepsilon\Rightarrow0<|x-a|<\delta$", False),
], r"קודם $\varepsilon$ (כמה קרוב רוצים להיות ל-$L$), ואז $\delta$ (כמה קרוב צריך להיות ל-$a$). בגרסה השנייה $\delta$ אחד עובד לכל $\varepsilon$, כלומר $f$ קבועה ליד $a$. השלישית מתקיימת לכל פונקציה חסומה. ברביעית כיוון הגרירה הפוך.",
    "לכל ε קיים δ, והגרירה מ-x אל f(x)"))
C.level("C03", 3, "🔬", "מבוא לאנליזה: הגדרת ε-δ והגדרת היינה",
        "למצוא δ עבור ε נתון, ולהשתמש בהגדרת היינה כדי להראות שגבול לא קיים.", L3, q)

# ===================================================================== C04  algebra: factor, conjugate
L4 = r"""
<p>פונקציות אלמנטריות (פולינומים, שורשים, $\sin$, $e^x$, $\ln$ וצירופים שלהם) רציפות בתחום ההגדרה. לכן כשהצבה ישירה נותנת מספר, זה הגבול.</p>
<h3>צורה $\frac00$</h3>
<ul>
<li><b>פירוק לגורמים</b>: אם המונה והמכנה מתאפסים ב-$a$, לשניהם יש גורם $(x-a)$. מצמצמים אותו ומציבים.</li>
<li><b>כפל בצמוד</b>: כשיש הפרש שורשים, כופלים ב-$\sqrt{A}+\sqrt{B}$ ומשתמשים ב-$(\sqrt A-\sqrt B)(\sqrt A+\sqrt B)=A-B$.</li>
</ul>
<div class="lesson-ex">דוגמה: $\lim_{x\to3}\frac{x^2-5x+6}{x^2-9}=\lim_{x\to3}\frac{(x-3)(x-2)}{(x-3)(x+3)}=\frac{1}{6}$.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to0}\frac{\sqrt{x+1}-1}{x}=\lim_{x\to0}\frac{x}{x\left(\sqrt{x+1}+1\right)}=\frac12$.</div>
<div class="lesson-trap">⚠️ $\frac{c}{0}$ עם $c\ne0$ אינה צורה לא מוגדרת: הגבולות החד-צדדיים אינסופיים, ובודקים סימן מכל צד.</div>
"""
fact("lesson C04", lim((x**2 - 5*x + 6)/(x**2 - 9), 3) == R(1, 6) and lim((sqrt(x + 1) - 1)/x, 0) == R(1, 2))
q = []
q.append(numeric("C04-Q1", r"מהו $\lim_{x\to2}\frac{x^2-4}{x^2-3x+2}$ ?", 4, lim((x**2 - 4)/(x**2 - 3*x + 2), 2),
                 r"$\frac{(x-2)(x+2)}{(x-2)(x-1)}=\frac{x+2}{x-1}\to\frac41=4$.",
                 "פירוק: הגורם x−a מצטמצם"))
q.append(numeric("C04-Q2", r"מהו $\lim_{x\to4}\frac{\sqrt x-2}{x-4}$ ?", 0.25, lim((sqrt(x) - 2)/(x - 4), 4),
                 r"$x-4=(\sqrt x-2)(\sqrt x+2)$, ולכן השבר הוא $\frac{1}{\sqrt x+2}\to\frac14=0.25$.",
                 "x−4 הוא הפרש ריבועים של √x ו-2"))
L_ = lim((x**3 - 1)/(x - 1), 1)
q.append(mcq("C04-Q3", r"מהו $\lim_{x\to1}\frac{x^3-1}{x-1}$ ?", [
    (r"$3$", L_ == 3), (r"$0$", L_ == 0), (r"$1$", L_ == 1), (r"לא קיים", False),
], r"$x^3-1=(x-1)(x^2+x+1)$, ולכן השבר הוא $x^2+x+1\to$ **$3$**.",
    "הפרש חזקות שלישיות"))
q.append({"bankId": "20B-C-Q4b", "recap": "0/0 עם הפרש שורשים: כפל בצמוד, צמצום x−2 ← 1/8"})
q.append({"bankId": "25B-B-Q4a", "recap": "צמוד במונה וגם במכנה, צמצום 2−x ← 3"})
Lm, Lp = lim((x + 2)/(x - 2), 2, "-"), lim((x + 2)/(x - 2), 2, "+")
q.append(mcq("C04-Q6", r"מהו $\lim_{x\to2}\frac{x+2}{x-2}$ ?", [
    (r"לא קיים: משמאל $-\infty$ ומימין $+\infty$", Lm == -oo and Lp == oo),
    (r"$0$", False), (r"$1$", False), (r"$+\infty$", False),
], r"זו צורה $\frac40$, לא $\frac00$. משמאל המכנה שלילי וקטן: $-\infty$. מימין: $+\infty$. הגבולות החד-צדדיים שונים, ולכן **הגבול לא קיים**.",
    "c/0: בודקים סימן מכל צד"))
C.level("C04", 4, "🧮", "מבוא לאנליזה: גבולות 0/0, פירוק וכפל בצמוד",
        "לחשב גבולות מצורה 0/0 בעזרת פירוק לגורמים וכפל בצמוד.", L4, q)

# ===================================================================== C05  limits at infinity
L5 = r"""
<p>ב-$x\to\pm\infty$ עובדים כמו בסדרות: מחלקים בחזקה המובילה.</p>
<div class="lesson-rule">🔑 $\sqrt{x^2}=|x|$. כאשר $x\to-\infty$, $|x|=-x$. לכן הוצאת $x$ מתוך שורש ב-$-\infty$ מוסיפה מינוס.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to-\infty}\frac{\sqrt{x^2+1}}{x}=\lim_{x\to-\infty}\frac{|x|\sqrt{1+\frac{1}{x^2}}}{x}=-1$, כי $\frac{|x|}{x}=-1$ עבור $x<0$.</div>
<h3>מציאת פרמטרים</h3>
<p>אם $\lim_{x\to\infty}\left(f(x)-ax-b\right)=0$, אז $a=\lim\frac{f(x)}{x}$ ו-$b=\lim\left(f(x)-ax\right)$. דרך אחרת: מביאים למכנה משותף ודורשים שהמקדמים של החזקות הגבוהות במונה יתאפסו.</p>
<div class="lesson-trap">⚠️ $\sqrt{x^2+6x}-x$ ב-$+\infty$ היא צורה $\infty-\infty$ (צמוד), אבל ב-$-\infty$ היא $\infty+\infty=\infty$.</div>
"""
fact("lesson C05", lim(sqrt(x**2 + 1)/x, -oo) == -1 and lim(sqrt(x**2 + 6*x) - x, -oo) == oo)
q = []
q.append(numeric("C05-Q1", r"מהו $\lim_{x\to\infty}\frac{2x^2-x}{5x^2+3}$ ?", 0.4, lim((2*x**2 - x)/(5*x**2 + 3), oo),
                 r"אותה מעלה: $\frac25=0.4$.", "יחס המקדמים המובילים"))
L_ = lim(sqrt(x**2 + 1)/x, -oo)
q.append(mcq("C05-Q2", r"מהו $\lim_{x\to-\infty}\frac{\sqrt{x^2+4}}{2x}$ ?", [
    (r"$-\frac12$", lim(sqrt(x**2 + 4)/(2*x), -oo) == R(-1, 2)), (r"$\frac12$", False), (r"$0$", False), (r"$-\infty$", False),
], r"$\sqrt{x^2+4}=|x|\sqrt{1+\frac4{x^2}}$, ו-$\frac{|x|}{2x}=-\frac12$ עבור $x<0$. לכן **$-\frac12$**. $\frac12$ הוא הגבול ב-$+\infty$.",
    "ב-−∞: √(x²)=−x"))
q.append(numeric("C05-Q3", r"מהו $\lim_{x\to+\infty}\left(\sqrt{x^2+6x}-x\right)$ ?", 3, lim(sqrt(x**2 + 6*x) - x, oo),
                 r"צמוד: $\frac{6x}{\sqrt{x^2+6x}+x}=\frac{6}{\sqrt{1+\frac6x}+1}\to3$.", "∞−∞ עם שורש: צמוד"))
q.append({"bankId": "19A-A-Q5a", "recap": "צמוד במכנה, ואז חלוקה ב-√x ← √2"})
q.append({"bankId": "19B-A-Q5a", "recap": "צמוד, ואז √(x²)=|x|=−x ב-−∞ ← −2"})
q.append({"bankId": "21A-B-Q2a", "recap": "מכנה משותף: מקדם x³ מתאפס (a=−1), ואז מקדם x² (b=a) ← a=b=−1"})
C.level("C05", 5, "♾️", "מבוא לאנליזה: גבולות באינסוף",
        "לחשב גבולות ב-±∞, לטפל בשורשים ב-−∞ ולמצוא פרמטרים לפי גבול נתון.", L5, q)

# ===================================================================== C06  trig limits
L6 = r"""
<div class="lesson-formula">$\lim_{x\to0}\frac{\sin x}{x}=1$</div>
<p>ההוכחה בסנדוויץ': ליד $0$ מתקיים $\cos x\le\frac{\sin x}{x}\le1$, ושני הצדדים שואפים ל-$1$.</p>
<h3>מסקנות</h3>
<ul>
<li>$\frac{\sin(kx)}{x}=k\cdot\frac{\sin(kx)}{kx}\to k$.</li>
<li>$\frac{\tan x}{x}=\frac{\sin x}{x}\cdot\frac{1}{\cos x}\to1$.</li>
<li>$1-\cos x=2\sin^2\frac x2$, ולכן $\frac{1-\cos x}{x^2}\to\frac12$.</li>
</ul>
<div class="lesson-ex">דוגמה: $\frac{\sin5x}{\sin3x}=\frac{\sin5x}{5x}\cdot\frac{3x}{\sin3x}\cdot\frac53\to\frac53$.</div>
<div class="lesson-rule">🔑 חסומה כפול שואפת ל-$0$: $x\sin\frac1x\to0$ כאשר $x\to0$.</div>
<div class="lesson-trap">⚠️ $\frac{\sin x}{x}\to1$ רק כאשר $x\to0$. כאשר $x\to\infty$ הגבול $0$ (חסומה חלקי ששואפת לאינסוף).</div>
"""
fact("lesson C06", lim(sin(5*x)/sin(3*x), 0) == R(5, 3) and lim((1 - cos(x))/x**2, 0) == R(1, 2) and lim(x*sin(1/x), 0) == 0)
q = []
q.append(numeric("C06-Q1", r"מהו $\lim_{x\to0}\frac{\sin6x}{2x}$ ?", 3, lim(sin(6*x)/(2*x), 0),
                 r"$\frac{\sin6x}{2x}=3\cdot\frac{\sin6x}{6x}\to3$.", "sin(kx)/x → k"))
q.append(numeric("C06-Q2", r"מהו $\lim_{x\to0}\frac{1-\cos4x}{x^2}$ ?", 8, lim((1 - cos(4*x))/x**2, 0),
                 r"$1-\cos4x=2\sin^22x$, ולכן $\frac{2\sin^22x}{x^2}=2\cdot4\cdot\left(\frac{\sin2x}{2x}\right)^2\to8$.",
                 "1−cos(kx)=2sin²(kx/2)"))
L_ = lim(sin(x)/x, oo)
q.append(mcq("C06-Q3", r"מהו $\lim_{x\to\infty}\frac{\sin x}{x}$ ?", [
    (r"$0$", L_ == 0), (r"$1$", L_ == 1), (r"$\infty$", L_ == oo), (r"לא קיים", False),
], r"$|\sin x|\le1$ ו-$\frac1x\to0$, ולכן **$0$**. הגבול $1$ הוא ב-$x\to0$ בלבד.",
    "sin x/x → 1 רק ב-0"))
q.append(numeric("C06-Q4", r"מהו $\lim_{x\to0}\frac{\tan x-\sin x}{x^3}$ ?", 0.5, lim((tan(x) - sin(x))/x**3, 0),
                 r"$\tan x-\sin x=\tan x(1-\cos x)$. לכן $\frac{\tan x}{x}\cdot\frac{1-\cos x}{x^2}\to1\cdot\frac12=0.5$.",
                 "מוציאים tan x כגורם משותף"))
L_ = lim(x**2*sin(1/x), 0)
q.append(mcq("C06-Q5", r"מהו $\lim_{x\to0}x^2\sin\frac1x$ ?", [
    (r"$0$", L_ == 0), (r"$1$", L_ == 1), (r"לא קיים, כי $\sin\frac1x$ אין גבול", False), (r"$\infty$", L_ == oo),
], r"$x^2\to0$ ו-$\left|\sin\frac1x\right|\le1$: חסומה כפול שואפת ל-$0$, ולכן **$0$**.",
    "חסומה כפול 0"))
q.append({"bankId": "21A-B-Q3a", "recap": "צמוד במונה, ואז sin(x/2)/(x/2) → 1 ← 1/2"})
C.level("C06", 6, "📐", "מבוא לאנליזה: גבולות טריגונומטריים",
        "להשתמש בגבול sin x/x והמסקנות שלו, ובכלל חסומה כפול אפס.", L6, q)

# ===================================================================== C07  1^inf for functions
L7 = r"""
<div class="lesson-formula">$\lim_{x\to\infty}\left(1+\frac1x\right)^{x}=e,\qquad\lim_{t\to0}(1+t)^{\frac1t}=e$</div>
<div class="lesson-rule">🔑 אם $f(x)\to1$ ו-$g(x)\to\infty$, אז $\lim f(x)^{g(x)}=e^{\lim\left(f(x)-1\right)g(x)}$.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to0}(1+\sin x)^{\frac1x}$. ‏$(f-1)g=\frac{\sin x}{x}\to1$, ולכן הגבול $e$.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to0}(\cos x)^{\frac{1}{x^2}}$. ‏$(\cos x-1)\cdot\frac{1}{x^2}\to-\frac12$, ולכן $e^{-\frac12}$.</div>
<div class="lesson-trap">⚠️ מחשבים את הגבול של $(f-1)g$, ולא של $f\cdot g$. הטעות הנפוצה היא לשכוח את ה-$-1$.</div>
"""
fact("lesson C07", lim((1 + sin(x))**(1/x), 0) == sp.E and lim(cos(x)**(1/x**2), 0) == exp(R(-1, 2)))
q = []
q.append(numeric("C07-Q1", r"$\lim_{x\to0}(1+2x)^{\frac1x}=e^k$. מהו $k$ ?", 2, sp.log(lim((1 + 2*x)**(1/x), 0)),
                 r"$(f-1)g=2x\cdot\frac1x=2$, ולכן $k=2$.", "(f−1)·g"))
q.append(numeric("C07-Q2", r"$\lim_{x\to\infty}\left(\frac{x+1}{x-2}\right)^x=e^k$. מהו $k$ ?", 3, sp.log(lim(((x + 1)/(x - 2))**x, oo)),
                 r"$\frac{x+1}{x-2}-1=\frac{3}{x-2}$, ו-$\frac{3x}{x-2}\to3$. לכן $k=3$.", "מפרידים 1 מהבסיס"))
q.append(numeric("C07-Q3", r"$\lim_{x\to0}(\cos2x)^{\frac{1}{x^2}}=e^k$. מהו $k$ ?", -2, sp.log(lim(cos(2*x)**(1/x**2), 0)),
                 r"$(\cos2x-1)\cdot\frac{1}{x^2}=-\frac{2\sin^2x}{x^2}\to-2$, ולכן $k=-2$.",
                 "cos(2x)−1=−2sin²x"))
q.append({"bankId": "23S-C-Q4a", "recap": r"צורת $1^\infty$: הבסיס $1+\frac{8x-3}{x^2-3x+7}$, והמכפלה עם $2x$ שואפת ל-16, ולכן $e^{16}$"})
q.append({"bankId": "24A-A-Q3a", "recap": r"צורת $1^\infty$: $\frac{-\tan x}{\sin2x}\to-\frac12$, ולכן $e^{-1/2}$"})
C.level("C07", 7, "ℯ", "מבוא לאנליזה: צורת 1 בחזקת אינסוף בפונקציות",
        "לחשב גבולות מהצורה 1 בחזקת אינסוף בעזרת המספר e.", L7, q)

# ===================================================================== C08  boss
L8 = r"""
<p>חמש שאלות מבחן אמיתיות. רשימת בדיקה:</p>
<ul>
<li>קודם מציבים. מספר: סיימתם. $\frac00$: פירוק או צמוד. $\frac c0$: בודקים צדדים.</li>
<li>שורשים ב-$\pm\infty$: צמוד, ואז $\sqrt{x^2}=|x|$ עם הסימן הנכון.</li>
<li>$\sin$ קטן: מכינים $\frac{\sin u}{u}$ עם אותו $u$ במונה ובמכנה.</li>
<li>$1^\infty$: ‏$e^{\lim(f-1)g}$.</li>
<li>פרמטרים: דורשים שהחזקות הגבוהות יתאפסו, ואז משווים את הגבול שנשאר.</li>
</ul>
<div class="lesson-trap">⚠️ בשאלת פרמטרים, כתבו למה הגבול לא קיים בשאר הערכים. זה חלק מהתשובה.</div>
"""
q = [
    {"bankId": "20B-A-Q4a", "recap": "צמוד: המונה (1+b)x²+ax, ולכן b=−1, ואז a/2=3 ← a=6"},
    {"bankId": "24B-B-Q4b", "recap": "מכנה משותף: מקדם x⁴ מתאפס ← a=3, והשאר שואף ל-0 ← b=0"},
    {"bankId": "20A-A-Q3a", "recap": r"צורת $1^\infty$: $\frac{\cos x-1}{\sin^22x}\to-\frac18$, ולכן $e^{-1/8}$"},
    {"bankId": "23A-B-Q5a", "recap": r"צורת $1^\infty$: $\frac{x-1}{\sin(2x-2)}\to\frac12$, ולכן $\sqrt e$"},
    {"bankId": "19A-A-Q3a", "recap": r"צורת $1^\infty$ עם צמוד: המעריך שואף ל-$-\frac{1}{24}$, ולכן $e^{-1/24}$"},
]
a, b = sp.symbols("a b", real=True)
fact("boss 20B-A-Q4a: a=6,b=-1 gives 3", lim(x*(sqrt(x**2 + x + 6) - sqrt(x**2 + x)), oo) == 3)
fact("boss 24B-B-Q4b: a=3,b=0", lim(3*x**4/(x**3 + 2*x + 9) - 3*x, oo) == 0)
fact("boss 20A-A-Q3a", lim(cos(x)**(1/sin(2*x)**2), 0) == exp(R(-1, 8)))
fact("boss 23A-B-Q5a", lim(x**(1/sin(2*x - 2)), 1) == exp(R(1, 2)))
fact("boss 19A-A-Q3a", lim((4/(1 + sqrt(9 + x)))**(1/sin(x)), 0) == exp(R(-1, 24)))
C.level("C08", 8, "🏆", "מבחן מסכם: גבולות של פונקציות מהמבחנים",
        "לפתור עד הסוף שאלות מבחן על גבולות של פונקציות: צמוד, פרמטרים ו-1 בחזקת אינסוף.", L8, q, boss=True)

if __name__ == "__main__":
    run(C)
