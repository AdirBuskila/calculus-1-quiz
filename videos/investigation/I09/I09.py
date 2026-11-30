# -*- coding: utf-8 -*-
"""I09 · מבחן מסכם: חקירות מהמבחנים — boss walkthrough (build: tools/video/vid.py I09).

Source: courses/investigation/C09.js (boss: its quiz is 24B-A-Q1, 24B-B-Q1, 24A-B-Q1, 23B-B-Q1, never solved here).
Exam anchors (open questions, bank key None, used by no guided quiz):
  21A-B-Q1  the full investigation of x⁴/(x³-1): vertical x = 1, slant y = x (both sides); max (0,0), min (∛4, 4∛4/3);
            f'' = 6x²(x³+2)/(x³-1)³: inflection only at -∛2 (x = 0 is a double zero with no sign change, x = 1 is
            outside the domain).
  20B-A-Q6a the parameters of g = (x²+a)/(x-b) with an extremum at x = 2 and slant y = x + 7: b = 7, a = -24
            (and a check that x = 2 really is an extremum: g' changes sign there).
Avoided on purpose: 21B-B-Q1 ((x+2)/(x+1))², which the plan proposed: it is the mirror image (x -> -x) of 17B-A-Q1,
already the I02 anchor; the boss functions (x³-1)/x², x³/(x²-1) and its twin 22A-B-Q1, x²eˣ, x·e^{1/x} and its twin
20A-A-Q1; every level-quiz function of the course. Every value is computed with sympy and asserted.
"""
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w

x = w.X
oo = sp.oo
c2, c4 = sp.cbrt(2), sp.cbrt(4)

# ---------------------------------------------------------------- 21A-B-Q1
Q1 = BANK["21A-B-Q1"]
assert Q1.get("correctId") is None and "\\frac{x^4}{x^3-1}" in Q1["question"]
s1 = Q1["solution"].replace(" ", "")
assert "y=x" in s1 and "\\frac{4\\sqrt[3]{4}}{3}" in s1 and "-\\frac{2\\sqrt[3]{2}}{3}" in s1
F = x**4 / (x**3 - 1)
assert sp.factor(x**3 - 1) == (x - 1) * (x**2 + x + 1)
assert w.domain(F) == sp.S.Reals - sp.FiniteSet(1)
assert w.zeros(F) == [0]
assert sp.limit(F, x, 1, "+") == oo and sp.limit(F, x, 1, "-") == -oo
for s in (oo, -oo):
    assert sp.limit(F / x, x, s) == 1 and sp.limit(F - x, x, s) == 0
assert sp.simplify(F - x - x / (x**3 - 1)) == 0
D = sp.diff(F, x)
assert sp.simplify(D - x**3 * (x**3 - 4) / (x**3 - 1)**2) == 0
PD = [0, 1, c4]
SD = w.signs(D, PD)
assert SD == ["+", "0", "-", "x", "-", "0", "+"]
assert F.subs(x, 0) == 0 and sp.simplify(F.subs(x, c4) - 4 * c4 / 3) == 0
DD = sp.diff(F, x, 2)
assert sp.simplify(DD - 6 * x**2 * (x**3 + 2) / (x**3 - 1)**3) == 0
PDD = [-c2, 0, 1]
SDD = w.signs(DD, PDD)
assert SDD == ["+", "0", "-", "0", "-", "x", "+"]          # no sign change at 0
assert sp.simplify(F.subs(x, -c2) + 2 * c2 / 3) == 0
TD = w.SignTable("td", ["$0$", "$1$", "$\\sqrt[3]{4}$"], [
    ("$f'(x)$", SD), ("$f(x)$", ["up", "max", "down", "x", "down", "min", "up"])], size=32)
TDD = w.SignTable("tdd", ["$-\\sqrt[3]{2}$", "$0$", "$1$"], [
    ("$6x^2$", w.signs(6 * x**2, PDD)), ("$x^3+2$", w.signs(x**3 + 2, PDD)),
    ("$(x^3-1)^3$", [c if c != "0" else "x" for c in w.signs((x**3 - 1)**3, PDD)]),
    ("$f''(x)$", SDD), ("$f(x)$", ["cup", "", "cap", "", "cap", "x", "cup"])], size=27)
assert w.signs((x**3 - 1)**3, PDD)[5] == "0"
FC4, FC2 = float(4 * c4 / 3), float(-2 * c2 / 3)


def graph(pf, vis=()):
    h = lambda k: k not in vis
    g = w.Graph(pf, (-3, 3.6), (-6, 7), w=900, h=285, xticks=[(-2, "-2"), (-1, "-1"), (1, "1"), (2, "2"), (3, "3")],
                yticks=[(-4, "-4"), (2, "2"), (5, "5")])
    g.fn(f"{pf}-s", x, -3, 3.6, kind="d", dash=True, hidden=h("s"))
    g.fn(f"{pf}-f", F, -3, 3.6, n=2000, hidden=h("f"))
    g.vline(f"{pf}-v", 1, kind="bad", hidden=h("v"))
    g.dot(f"{pf}-M", 0, 0, "(0, 0) max", dx=-14, dy=-18, anchor="end", kind="ok", hidden=h("M"))
    g.dot(f"{pf}-m", float(c4), FC4, "min", dx=18, dy=30, kind="ok", hidden=h("m"))
    g.dot(f"{pf}-i", float(-c2), FC2, "פיתול", dx=-14, dy=34, anchor="end", kind="b", hidden=h("i"))
    return g


G1, G2, G3 = graph("ga"), graph("gb", vis="f v s".split()), graph("gc", vis="f v s M m".split())

# ---------------------------------------------------------------- 20B-A-Q6a
Q2 = BANK["20B-A-Q6a"]
assert Q2.get("correctId") is None and "\\frac{x^2+a}{x-b}" in Q2["question"] and "y=x+7" in Q2["question"]
s2 = Q2["solution"].replace(" ", "")
assert "b=7" in s2 and "a=4-4b=-24" in s2
a, b = sp.symbols("a b", real=True)
g = (x**2 + a) / (x - b)
gp = sp.diff(g, x)
assert sp.simplify(gp - (x**2 - 2 * b * x - a) / (x - b)**2) == 0
assert sp.limit(g / x, x, oo) == 1
assert sp.simplify(sp.limit((g - x).subs({a: 5, b: 3}), x, oo) - 3) == 0          # sanity: the limit is b
assert sp.simplify(g - x - (b * x + a) / (x - b)) == 0
sol = sp.solve([sp.Eq(gp.subs(x, 2).as_numer_denom()[0], 0), sp.Eq(b, 7)], [a, b], dict=True)
assert sol == [{a: -24, b: 7}]
G = g.subs({a: -24, b: 7})
assert sp.factor(sp.diff(G, x)) == (x - 12) * (x - 2) / (x - 7)**2
assert w.signs(sp.diff(G, x), [2, 7, 12]) == ["+", "0", "-", "x", "-", "0", "+"]   # x = 2 is a real extremum (max)
assert sp.limit(G - (x + 7), x, oo) == 0

STEM1 = w.stem(Q1["id"], 'חקרו את <span class="nobr">$f(x)=\\dfrac{x^4}{x^3-1}$</span>: תחום, עלייה וירידה, קיצון, '
                         'קמירות, פיתול, אסימפטוטות.')
STEM2 = w.stem(Q2["id"], 'נתונה <span class="nobr">$g(x)=\\dfrac{x^2+a}{x-b}$</span>. ל-$g$ יש קיצון מקומי ב-$x=2$, '
                         'והישר $y=x+7$ אסימפטוטה משופעת באינסוף. מצאו את $a$ ואת $b$.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של החקירות. נפתור יחד שתי שאלות אמיתיות ממבחנים, סעיף אחרי סעיף."),
    P("הראשונה, חקירה מלאה של פונקציה רציונלית. והשנייה, חקירה הפוכה: מוצאים פרמטרים מתוך תכונות."),
    P("עצרו את הסרטון לפני כל סעיף, ונסו לבד.", hold=0.4),
], stage='<div class="kicker">I09 · חקירת פונקציה</div><h1>מבחן מסכם: חקירות מהמבחנים</h1>'
         '<p>לפתור חקירות מלאות מהמבחנים, ברצף, בלי להחמיץ סעיף.</p>', layout="title")

q1a = Scene("q1a", "שאלה 1: תחום ואסימפטוטות", [
    P("שאלה ראשונה: חקרו את $\\frac{x^4}{x^3-1}$.", say="שאלה ראשונה: חקרו את אִקְס ברביעית, חלקי אִקְס בשלישית פחות אחת."),
    P("תחום: $x^3-1=(x-1)(x^2+x+1)$, ולגורם הריבועי אין שורשים. ולכן רק $1$ נפסלת.", say="תחום: אִקְס בשלישית פחות אחת מתפרק לאִקְס פחות אחת, כפול גורם ריבועי שאין לו שורשים. ולכן רק אחת נפסלת.",
      do=show("a-0")),
    P("חיתוך: המונה מתאפס רק באפס, והנקודה היחידה היא הראשית.", do=show("a-1")),
    P("ליד $1$: המונה שואף ל-$1$. מימין הגבול $\\infty$, ומשמאל $-\\infty$. אנכית $x=1$.", say="ליד אחת: המונה שואף לאחת. מימין המכנה חיובי והגבול אינסוף, ומשמאל מינוס אינסוף. אנכית אִקְס שווה אחת.",
      do=show("a-2", "ga-f", "ga-v")),
    P("משופעת: $\\frac{f(x)}{x}=\\frac{x^3}{x^3-1}\\to1$. כלומר $a=1$.", say="משופעת: אֶף חלקי אִקְס הוא אִקְס בשלישית חלקי אִקְס בשלישית פחות אחת, ששואף לאחת. אֵיי שווה אחת.",
      do=show("a-3")),
    P("ו-$b$: $f(x)-x=\\frac{x}{x^3-1}\\to0$. בשני הצדדים: $y=x$.", say="ובִּי: אֶף פחות אִקְס הוא אִקְס חלקי אִקְס בשלישית פחות אחת, ששואף לאפס. בשני הצדדים: וַואי שווה אִקְס.",
      do=show("a-4", "ga-s")),
], stage=f'<div class="iv-col">{G1.svg()}</div>',
   panel=STEM1
         + w.eqs("a", ["$x^3-1=(x-1)(x^2+x+1)$ · $x\\neq1$", "$(0,0)$",
                       "$x\\to1^{\\pm}$: $\\left[\\dfrac{1}{0^{\\pm}}\\right]=\\pm\\infty$",
                       "$a=\\lim\\dfrac{x^3}{x^3-1}=1$", "$b=\\lim\\dfrac{x}{x^3-1}=0$ · $y=x$"], size=30, gap=6))

q1b = Scene("q1b", "שאלה 1: עלייה וקיצון", [
    P("נגזרת, בכלל המנה: $f'=\\frac{4x^3(x^3-1)-x^4\\cdot3x^2}{(x^3-1)^2}$.", say="נגזרת, בכלל המנה: ארבע אִקְס בשלישית כפול המכנה, פחות אִקְס ברביעית כפול שלוש אִקְס בריבוע.", do=show("b-0")),
    P("מסדרים: $f'(x)=\\frac{x^3(x^3-4)}{(x^3-1)^2}$.", say="מסדרים: אִקְס בשלישית, כפול אִקְס בשלישית פחות ארבע, חלקי המכנה בריבוע.", do=show("b-1")),
    P("אפסים: אפס, ושורש שלישי של ארבע. ואחת באמצע, מחוץ לתחום.", do=show("b-2")),
    P("הסימנים: פלוס, מינוס, מינוס, פלוס. $x^3$ שומר על הסימן של $x$, כי החזקה אי-זוגית.", say="הסימנים: פלוס, מינוס, מינוס, פלוס. אִקְס בשלישית שומר על הסימן של אִקְס, כי החזקה אי-זוגית.",
      do=show("td-r0", "td-r1")),
    P("מקסימום מקומי באפס, אפס. ומינימום מקומי בשורש שלישי של ארבע.", do=show("gb-M", "gb-m")),
    P("הערך שם: $\\frac{4\\sqrt[3]{4}}{3}$, כי $x^3=4$ שם.", say="הערך שם: ארבע כפול שורש שלישי של ארבע, חלקי שלוש. כי אִקְס בשלישית שווה שם ארבע.", do=show("b-3"),
      hold=0.3),
], stage=f'<div class="iv-col">{G2.svg()}{TD.html()}</div>',
   panel=w.eqs("b", ["$f'=\\dfrac{4x^3(x^3-1)-x^4\\cdot3x^2}{(x^3-1)^2}$", "$f'(x)=\\dfrac{x^3(x^3-4)}{(x^3-1)^2}$",
                     "$x=0,\\ \\ x=\\sqrt[3]{4}$"], size=32, gap=8)
         + st.card("b-3", "rule", "max $(0,0)$ · min $\\left(\\sqrt[3]{4},\\ \\frac{4\\sqrt[3]{4}}{3}\\right)$"))

q1c = Scene("q1c", "שאלה 1: קמירות ופיתול", [
    P("נגזרת שנייה, אחרי צמצום: $f''(x)=\\frac{6x^2(x^3+2)}{(x^3-1)^3}$.", say="נגזרת שנייה. אחרי גזירה וצמצום: שש אִקְס בריבוע, כפול אִקְס בשלישית ועוד שתיים, חלקי המכנה בשלישית.",
      do=show("c-0")),
    P("אפסים: מינוס שורש שלישי של שתיים, ואפס. ואחת, מחוץ לתחום.", do=show("tdd-r0", "tdd-r1", "tdd-r2")),
    P("הסימנים: פלוס, מינוס, מינוס, פלוס.", do=show("tdd-r3", "tdd-r4")),
    P("מלכודת ראשונה: ב-$0$ הגורם הוא $x^2$, **בריבוע**. אין החלפת סימן, ואין פיתול.", say="המלכודת הראשונה: באפס הנגזרת השנייה מתאפסת, אבל הגורם הוא אִקְס **בריבוע**. אין החלפת סימן, ואין פיתול.",
      do=show("c-t1")),
    P("המלכודת השנייה: באחת הסימן מתחלף, אבל אחת לא בתחום.", do=show("c-t2")),
    P("ולכן נקודת פיתול אחת בלבד, במינוס שורש שלישי של שתיים. הערך: מינוס שתיים כפול שורש שלישי של שתיים, חלקי שלוש.",
      do=show("gc-i", "c-1")),
    P("וכל זה מופיע גם בפתרון הרשמי.", hold=0.4),
], stage=f'<div class="iv-col">{G3.svg()}{TDD.html()}</div>',
   panel=w.eqs("c", ["$f''(x)=\\dfrac{6x^2(x^3+2)}{(x^3-1)^3}$"], size=32)
         + st.card("c-t1", "trap", "⚠️ $x=0$: $x^2$ לא משנה סימן, אין פיתול")
         + st.card("c-t2", "trap", "⚠️ $x=1$: מחוץ לתחום")
         + st.card("c-1", "rule", "🔑 פיתול $\\left({-\\sqrt[3]{2}},\\ {-\\frac{2\\sqrt[3]{2}}{3}}\\right)$"))

q2 = Scene("q2", "שאלה 2: פרמטרים", [
    P("שאלה שנייה: $g(x)=\\frac{x^2+a}{x-b}$, עם קיצון ב-$x=2$ ואסימפטוטה $y=x+7$.", say="שאלה שנייה: נתונה אִקְס בריבוע ועוד אֵיי, חלקי אִקְס פחות בִּי. יש לה קיצון בשתיים, ואסימפטוטה וַואי שווה אִקְס ועוד שבע.",
      do=show("q-0")),
    P("נתחיל מהאסימפטוטה. השיפוע $\\lim\\frac{g(x)}{x}$ יוצא $1$ לכל $a$ ו-$b$. זה מתאים לישר.", say="נתחיל מהאסימפטוטה. השיפוע, הגבול של גִ'י חלקי אִקְס, יוצא אחת לכל אֵיי ובִּי. זה מתאים לישר.", do=show("qe-0")),
    P("החותך: $g(x)-x=\\frac{bx+a}{x-b}\\to b$. ולכן $b=7$.", say="החותך: אֶף פחות אִקְס הוא בִּי אִקְס ועוד אֵיי, חלקי אִקְס פחות בִּי. הגבול הוא בִּי. ולכן בִּי שווה שבע.",
      do=show("qe-1")),
    P("עכשיו הקיצון. הנגזרת: $g'(x)=\\frac{x^2-2bx-a}{(x-b)^2}$.", say="עכשיו הקיצון. הנגזרת: אִקְס בריבוע פחות שתיים בִּי אִקְס פחות אֵיי, חלקי אִקְס פחות בִּי בריבוע.",
      do=show("qe-2")),
    P("בקיצון $g'(2)=0$: $4-4b-a=0$. עם $b=7$: $a=-24$.", say="בנקודת קיצון הנגזרת מתאפסת: ארבע פחות ארבע בִּי פחות אֵיי שווה אפס. עם בִּי שווה שבע: אֵיי שווה מינוס עשרים וארבע.",
      do=show("qe-3")),
    P("ובדיקה שחוסכת טעות: עם הערכים האלה, המונה של $g'$ הוא $(x-2)(x-12)$.", say="ובדיקה שחוסכת טעות: עם הערכים האלה המונה של הנגזרת הוא אִקְס פחות שתיים, כפול אִקְס פחות שתים עשרה.",
      do=show("qe-4")),
    P("ב-$2$ הסימן עובר מפלוס למינוס: באמת קיצון, מקסימום. התשובה: $a=-24$, $b=7$.", say="בשתיים הסימן עובר מפלוס למינוס, ולכן זה באמת קיצון: מקסימום. התשובה: אֵיי מינוס עשרים וארבע, בִּי שבע.",
      do=show("q-6"), hold=0.5),
], stage='<div class="iv-col">' + w.eqs("qe", [
    "$\\lim\\dfrac{g(x)}{x}=\\lim\\dfrac{x^2+a}{x(x-b)}=1$",
    "$g-x=\\dfrac{bx+a}{x-b}\\to b\\ \\Rightarrow\\ b=7$",
    "$g'(x)=\\dfrac{x^2-2bx-a}{(x-b)^2}$",
    "$g'(2)=0:\\ 4-4b-a=0\\ \\Rightarrow\\ a=-24$",
    "$g'(x)=\\dfrac{(x-2)(x-12)}{(x-7)^2}$"], size=38, gap=22) + '</div>',
   panel=STEM2.replace('class="qstem"', 'class="qstem h" id="q-0"')
         + st.card("q-6", "rule", "🔑 $a=-24$, $b=7$ · ב-$x=2$: מקסימום ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום המבחן: קודם תחום, ואחר כך אסימפטוטות. הן מכינות את טבלאות הסימנים.", do=show("r-1")),
    P("בכל טבלה: נקודות מחוץ לתחום מפרידות קטעים, אבל הן לא קיצון ולא פיתול.", do=show("r-2")),
    P("גורם בחזקה זוגית לא משנה סימן. אפס של הנגזרת השנייה בלי החלפת סימן הוא לא פיתול.", do=show("r-3")),
    P("ובשאלת פרמטרים, בודקים בסוף שהתנאים באמת מתקיימים. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col">'
         + "".join(f'<div class="iv-mid">{t}</div>' for t in ("תחום → אסימפטוטות", "$f'$ → קיצון", "$f''$ → פיתול"))
         + "</div>",
   panel=st.card("r-1", "rule", "🔑 תחום ואסימפטוטות קודם")
         + st.card("r-2", "trap", "⚠️ מחוץ לתחום: לא קיצון, לא פיתול")
         + st.card("r-3", "trap", "⚠️ חזקה זוגית: אין החלפת סימן")
         + st.card("r-4", "rule", "🔑 פרמטרים: בודקים בסוף"))

VIDEO = Video("I09", "investigation", "מבחן מסכם: חקירות מהמבחנים", [title, q1a, q1b, q1c, q2, recap],
              bank={"21A-B-Q1": None, "20B-A-Q6a": None})
