# -*- coding: utf-8 -*-
"""I07 · חקירה מלאה: פונקציה עם אקספוננט — video script (build: tools/video/vid.py I07).

Source: courses/investigation/C07.js (lesson + goal). Exam anchor: 24A-A-Q1, the whole investigation of eˣ/x²
(no intercepts; increasing x<0 and x>2, decreasing (0,2); min (2, e²/4); f'' = eˣ(x²-4x+6)/x⁴ > 0: ∪ on both branches,
no inflection; vertical x = 0, horizontal y = 0 at -∞ only), an open question (bank key None) that no guided quiz uses.
The bank solution notes that the official part ג had a sign error and gives the corrected f'' sign; the video follows
the corrected (sympy-checked) solution.
Avoided on purpose: the C07 quiz function x·e^{-x²/2} (symmetry, extrema, three inflections, asymptotes), its twins
23S-C-Q1 (2x·e^{-x²/2}) and 22B-B-Q1 (x·e^{1-2x²}), the lesson's (x-1)eˣ, the boss's x²eˣ and every other quiz function.
Worked example: (x+1)e^{-x} (neither even nor odd; max (0,1); inflection (1, 2/e); y = 0 at +∞ only).
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w

x = w.X
oo = sp.oo

# ---------------------------------------------------------------- example: (x+1) e^{-x}
F1 = (x + 1) * sp.exp(-x)
assert w.domain(F1) == sp.S.Reals
assert sp.simplify(F1.subs(x, -x) - (1 - x) * sp.exp(x)) == 0
assert F1.subs(x, 1) != F1.subs(x, -1) and F1.subs(x, 1) != -F1.subs(x, -1)      # neither even nor odd
assert F1.subs(x, 0) == 1 and w.zeros(F1) == [-1]
D1 = sp.diff(F1, x)
assert sp.simplify(D1 + x * sp.exp(-x)) == 0
assert w.signs(D1, [0]) == ["+", "0", "-"]
DD1 = sp.diff(F1, x, 2)
assert sp.simplify(DD1 - (x - 1) * sp.exp(-x)) == 0
assert w.signs(DD1, [1]) == ["-", "0", "+"]
assert F1.subs(x, 1) == 2 * sp.exp(-1)
assert sp.limit(F1, x, oo) == 0 and sp.limit(F1, x, -oo) == -oo and sp.limit(F1 / x, x, -oo) == oo
T1 = w.SignTable("t1", ["$0$", "$1$"], [
    ("$f'$", w.signs(D1, [0, 1])), ("$f''$", w.signs(DD1, [0, 1])),
    ("$f$", ["up", "max", "down", "", "down"]), ("", ["cap", "", "cap", "", "cup"])], size=32)
assert w.signs(D1, [0, 1]) == ["+", "0", "-", "", "-"] and w.signs(DD1, [0, 1]) == ["-", "", "-", "0", "+"]

# ---------------------------------------------------------------- exam 24A-A-Q1
Q = BANK["24A-A-Q1"]
assert Q.get("correctId") is None and "\\frac{e^x}{x^2}" in Q["question"]
sol = Q["solution"].replace(" ", "")
assert "\\frac{e^x\\cdot(x-2)}{x^3}" in sol and "x^2-4x+6" in sol and "אסימפטוטהאופקיתלגרףהפונקציהבמינוסאינסוף" in sol
F3 = sp.exp(x) / x**2
assert w.domain(F3) == sp.S.Reals - sp.FiniteSet(0)
assert w.zeros(F3) == []
D3 = sp.diff(F3, x)
assert sp.simplify(D3 - sp.exp(x) * (x - 2) / x**3) == 0
P3 = [0, 2]
S3 = [w.signs(x - 2, P3), w.signs(x**3, P3), w.signs(D3, P3)]
S3[1][1] = "x"
assert S3[2] == ["+", "x", "-", "0", "+"]
assert F3.subs(x, 2) == sp.exp(2) / 4
DD3 = sp.diff(F3, x, 2)
assert sp.simplify(DD3 - sp.exp(x) * (x**2 - 4 * x + 6) / x**4) == 0
assert sp.expand((x - 2)**2 + 2) == x**2 - 4 * x + 6
assert sp.limit(F3, x, 0, "+") == oo and sp.limit(F3, x, 0, "-") == oo
assert sp.limit(F3, x, -oo) == 0 and sp.limit(F3, x, oo) == oo and sp.limit(F3 / x, x, oo) == oo
T3 = w.SignTable("t3", ["$0$", "$2$"], [
    ("$x-2$", S3[0]), ("$x^3$", S3[1]), ("$f'(x)$", S3[2]), ("$f(x)$", ["up", "x", "down", "min", "up"])], size=32)
E24 = float(sp.exp(2) / 4)

# ---------------------------------------------------------------- figures
def graph1(pf, hid):
    g = w.Graph(pf, (-2, 6), (-3, 1.5), w=900, h=330, xticks=[(-1, "-1"), (1, "1"), (2, "2"), (4, "4")],
                yticks=[(-2, "-2"), (-1, "-1"), (1, "1")])
    g.fn(f"{pf}-f", F1, -2, 6, hidden=hid)
    g.dot(f"{pf}-y", 0, 1, "(0, 1) max", dx=-14, dy=-18, anchor="end", kind="ok", hidden=hid)
    g.dot(f"{pf}-x", -1, 0, "(−1, 0)", dx=-14, dy=34, anchor="end", kind="ink", hidden=hid)
    g.dot(f"{pf}-i", 1, 2 / math.e, "(1, 2/e)", dx=16, dy=-18, kind="b", hidden=hid)
    g.hline(f"{pf}-h", 0, "y = 0", kind="ok", lx=4.4)
    return g


g1, g1b = graph1("g1", True), graph1("g1b", False)

def graph3(pf, hid):
    g = w.Graph(pf, (-4, 4), (-0.6, 8), w=900, h=320, xticks=[(-3, "-3"), (-1, "-1"), (1, "1"), (2, "2"), (3, "3")],
                yticks=[(2, "2"), (4, "4"), (6, "6")])
    g.fn(f"{pf}-f", F3, -4, 4, n=1600, hidden=hid)
    g.vline(f"{pf}-v", 0, kind="bad", hidden=hid)
    g.dot(f"{pf}-m", 2, E24, "(2, e²/4) min", dx=16, dy=-18, kind="ok", hidden=hid)
    g.label(f"{pf}-h", -3.9, 0.35, "y = 0 (משמאל)", kind="ok", size=26)
    return g


g3, g3c = graph3("g3", True), graph3("g3c", False)

STEM = w.stem(Q["id"], 'חקרו את <span class="nobr">$f(x)=\\dfrac{e^x}{x^2}$</span>: תחום, חיתוכים, עלייה וירידה, '
                       'קיצון, קמירות, פיתול, אסימפטוטות.')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחבר את כל הצעדים לחקירה אחת מלאה, של פונקציה עם אקספוננט."),
    P("נעבור על רשימת הבדיקה, נוסיף סימטריה, ונריץ אותה מההתחלה עד הסוף."),
    P("ובסוף נחקור עד הסוף פונקציה ממבחן.", hold=0.4),
], stage='<div class="kicker">I07 · חקירת פונקציה</div><h1>חקירה מלאה: פונקציה עם אקספוננט</h1>'
         '<p>להריץ את כל רשימת החקירה על פונקציה עם אקספוננט, כולל סימטריה, נקודות פיתול ואסימפטוטה אופקית.</p>',
   layout="title")

plan = Scene("plan", "רשימת הבדיקה", [
    P("רשימת הבדיקה, תמיד באותו סדר. ראשון: תחום הגדרה, חיתוכים עם הצירים, וסימטריה.", do=show("p-1")),
    P("שני: הנגזרת הראשונה. עלייה, ירידה, וקיצון.", do=show("p-2")),
    P("שלישי: הנגזרת השנייה. כיוון העקמומיות, ונקודות פיתול.", do=show("p-3")),
    P("רביעי: אסימפטוטות. אנכית, אופקית, ומשופעת, כל צד בנפרד.", do=show("p-4")),
    P("סימטריה: אם $f(-x)=f(x)$, הפונקציה זוגית, והגרף סימטרי סביב ציר $y$.", say="סימטריה: אם אֶף של מינוס אִקְס שווה אֶף של אִקְס, הפונקציה זוגית, והגרף סימטרי סביב ציר וַואי.",
      do=show("p-5")),
    P("ואם $f(-x)=-f(x)$, היא אי-זוגית, והגרף סימטרי סביב הראשית. אז מספיק לחקור חצי.", say="ואם אֶף של מינוס אִקְס שווה מינוס אֶף של אִקְס, היא אי-זוגית, והגרף סימטרי סביב הראשית. אז מספיק לחקור חצי.",
      do=show("p-6")),
    P("ועם אקספוננט זכרו: אִי בחזקת משהו תמיד חיובי. הוא לא מתאפס, ולא משנה סימן.", do=show("p-r"), hold=0.3),
], stage='<div class="iv-col">'
         + st.card("p-1", "ex", "1. תחום, חיתוכים, סימטריה")
         + st.card("p-2", "ex", "2. $f'$: עלייה, ירידה, קיצון")
         + st.card("p-3", "ex", "3. $f''$: $\\cup$ / $\\cap$, פיתול")
         + st.card("p-4", "ex", "4. אסימפטוטות: אנכית, אופקית, משופעת")
         + "</div>",
   panel=st.card("p-5", "plain", "זוגית: $f(-x)=f(x)$")
         + st.card("p-6", "plain", "אי-זוגית: $f(-x)=-f(x)$")
         + st.card("p-r", "rule", "🔑 $e^{g}&gt;0$: לא מתאפס, לא משנה סימן"))

ex1 = Scene("ex1", "דוגמה: מתחילים", [
    P("הדוגמה: $f(x)=(x+1)e^{-x}$. התחום: כל הישר.",
      say="הדוגמה: אֶף של אִקְס שווה אִקְס ועוד אחת, כפול אִי בחזקת מינוס אִקְס. התחום: כל הישר.", do=show("a-0")),
    P("סימטריה: $f(-x)=(1-x)e^{x}$. זה לא $f(x)$, וגם לא $-f(x)$.", say="סימטריה: אֶף של מינוס אִקְס הוא אחת פחות אִקְס, כפול אִי בחזקת אִקְס. זה לא אֶף, וגם לא מינוס אֶף.",
      do=show("a-1")),
    P("למשל, $f(-1)=0$, ו-$f(1)=\\frac2e$. ולכן לא זוגית ולא אי-זוגית.", say="למשל, אֶף של מינוס אחת הוא אפס, ואֶף של אחת הוא שתיים חלקי אִי. ולכן לא זוגית ולא אי-זוגית."),
    P("חיתוכים: $f(0)=1$. והאקספוננט לא מתאפס, אז הפונקציה מתאפסת רק ב-$x=-1$.", say="חיתוכים: אֶף של אפס שווה אחת. והאקספוננט לא מתאפס, אז הפונקציה מתאפסת רק במינוס אחת.",
      do=show("a-2", "g1-f", "g1-y", "g1-x")),
    P("נגזרת: $f'=e^{-x}-(x+1)e^{-x}=-xe^{-x}$.", say="נגזרת: אִי בחזקת מינוס אִקְס, פחות אִקְס ועוד אחת כפול אִי בחזקת מינוס אִקְס. נשאר מינוס אִקְס כפול אִי בחזקת מינוס אִקְס.",
      do=show("a-3")),
    P("חיובית לפני אפס, ושלילית אחריו. מקסימום מקומי באפס, אחת.", do=show("t1-r0", "t1-r2")),
    P("נגזרת שנייה: $f''(x)=(x-1)e^{-x}$. שלילית לפני $1$, וחיובית אחריה.", say="נגזרת שנייה: אִקְס פחות אחת, כפול אִי בחזקת מינוס אִקְס. שלילית לפני אחת, וחיובית אחריה.",
      do=show("a-4", "t1-r1", "t1-r3")),
    P("החלפת סימן בתוך התחום: נקודת פיתול באחת, שתיים חלקי אִי.", do=show("g1-i"), hold=0.3),
], stage=f'<div class="iv-col">{g1.svg()}{T1.html()}</div>',
   panel=w.eqs("a", ["$f(x)=(x+1)e^{-x}$", "$f(-x)=(1-x)e^{x}$", "$(0,1)$, $({-1},0)$",
                     "$f'(x)=-xe^{-x}$", "$f''(x)=(x-1)e^{-x}$"], size=36, gap=10))

ex1b = Scene("ex1b", "דוגמה: אסימפטוטות", [
    P("נשארו האסימפטוטות. הפונקציה מוגדרת בכל מקום, ולכן אין אנכית.", ),
    P("ב-$+\\infty$: כמנה, $\\frac{x+1}{e^x}$. לופיטל נותן $\\frac{1}{e^x}$, ששואף ל-$0$.", say="באינסוף: כותבים כמנה, אִקְס ועוד אחת חלקי אִי בחזקת אִקְס. לופיטל נותן אחת חלקי אִי בחזקת אִקְס, ששואף לאפס.",
      do=show("c-1", "g1b-h")),
    P("ולכן $y=0$ אסימפטוטה אופקית מימין.", say="ולכן וַואי שווה אפס אסימפטוטה אופקית מימין.", do=show("c-2")),
    P("ב-$-\\infty$: $x+1\\to-\\infty$, והאקספוננט ל-$\\infty$. הפונקציה שואפת ל-$-\\infty$.", say="במינוס אינסוף: אִקְס ועוד אחת שואף למינוס אינסוף, והאקספוננט לאינסוף. הפונקציה שואפת למינוס אינסוף.",
      do=show("c-3")),
    P("ו-$\\frac fx\\to\\infty$, ולכן גם משופעת אין שם. האסימפטוטה היחידה: $y=0$, מימין בלבד.", say="ואֶף חלקי אִקְס שואף לאינסוף, ולכן גם משופעת אין שם. האסימפטוטה היחידה: וַואי שווה אפס, מימין בלבד.",
      do=show("c-4"), hold=0.4),
], stage=f'<div class="iv-col">{g1b.svg()}</div>',
   panel=st.card("c-1", "ex", "$x\\to+\\infty$: $\\dfrac{x+1}{e^{x}}\\to\\dfrac{1}{e^{x}}\\to0$")
         + st.card("c-2", "rule", "🔑 $y=0$ ב-$+\\infty$")
         + st.card("c-3", "ex", "$x\\to-\\infty$: $f\\to-\\infty$")
         + st.card("c-4", "plain", "$\\dfrac fx=\\left(1+\\frac1x\\right)e^{-x}\\to\\infty$: אין משופעת"))

exam = Scene("exam", "שאלה ממבחן: חלק ראשון", [
    P("ועכשיו שאלה ממבחן: חקרו את $\\frac{e^x}{x^2}$.",
      say="ועכשיו שאלה ממבחן: חקרו את אִי בחזקת אִקְס, חלקי אִקְס בריבוע."),
    P("התחום: $x\\neq0$. ציר $y$: אפס לא בתחום. ציר $x$: האקספוננט לא מתאפס. אין חיתוכים.", say="התחום: אִקְס שונה מאפס. ציר וַואי: אפס לא בתחום. ציר אִקְס: האקספוננט לא מתאפס. אין חיתוכים בכלל.",
      do=show("e-0")),
    P("כלל המנה, ואחרי צמצום ב-$x$: $f'(x)=\\frac{e^x(x-2)}{x^3}$.", say="כלל המנה, ואחרי צמצום באִקְס: אִי בחזקת אִקְס, כפול אִקְס פחות שתיים, חלקי אִקְס בשלישית.", do=show("e-1")),
    P("האקספוננט חיובי. הסימן תלוי ב-$x-2$, וב-$x^3$, שמשנה סימן באפס.", say="האקספוננט חיובי. הסימן תלוי באִקְס פחות שתיים, ובאִקְס בשלישית, שמשנה סימן באפס.",
      do=show("t3-r0", "t3-r1", "t3-r2")),
    P("עולה כש-$x<0$, יורדת בין $0$ ל-$2$, ועולה אחרי $2$.", say="עולה כשאִקְס שלילי, יורדת בין אפס לשתיים, ועולה אחרי שתיים.", do=show("t3-r3", "g3-f", "g3-v")),
    P("מינימום מקומי ב-$x=2$. הערך: $\\frac{e^2}{4}$.", say="מינימום מקומי בשתיים. הערך: אִי בריבוע חלקי ארבע.", do=show("g3-m", "e-2"), hold=0.3),
], stage=f'<div class="iv-col">{g3.svg()}{T3.html()}</div>',
   panel=STEM
         + w.eqs("e", ["$x\\neq0$ · אין חיתוכים", "$f'(x)=\\dfrac{e^x(x-2)}{x^3}$"], size=34, gap=8)
         + st.card("e-2", "rule", "🔑 מינימום מקומי $\\left(2,\\ \\frac{e^2}{4}\\right)$"))

exam2 = Scene("exam2", "שאלה ממבחן: חלק שני", [
    P("נגזרת שנייה: $f''(x)=\\frac{e^x(x^2-4x+6)}{x^4}$.", say="נגזרת שנייה: אִי בחזקת אִקְס, כפול אִקְס בריבוע פחות ארבע אִקְס ועוד שש, חלקי אִקְס ברביעית.",
      do=show("f-0")),
    P("המכנה חיובי. והגורם הריבועי הוא $(x-2)^2+2$. הוא תמיד חיובי.", say="המכנה חיובי. והגורם הריבועי הוא אִקְס פחות שתיים בריבוע, ועוד שתיים. הוא תמיד חיובי.", do=show("f-1")),
    P("ולכן הנגזרת השנייה חיובית בכל התחום. הגרף כלפי מעלה, בשני הענפים, ואין נקודת פיתול.", do=show("f-2")),
    P("שימו לב: בפתרון הרשמי נפלה כאן טעות סימן משמאל לאפס. הסימן הנכון הוא חיובי, כמו שהגרף מראה.",
      do=show("f-t")),
    P("אסימפטוטות: באפס, מונה חיובי ומכנה $0^+$. הגבול $\\infty$ משני הצדדים: אנכית $x=0$.", say="אסימפטוטות: באפס, מונה חיובי ומכנה ששואף לאפס חיובי. הגבול אינסוף משני הצדדים: אנכית אִקְס שווה אפס.",
      do=show("f-3")),
    P("ב-$-\\infty$ האקספוננט שואף ל-$0$: $y=0$ משמאל. וב-$+\\infty$ אין אופקית ואין משופעת.", say="במינוס אינסוף האקספוננט שואף לאפס: וַואי שווה אפס, משמאל. ובאינסוף האקספוננט מנצח, ואין אופקית ואין משופעת.",
      do=show("f-4", "g3c-h"), hold=0.5),
], stage=f'<div class="iv-col">{g3c.svg()}</div>',
   panel=w.eqs("f", ["$f''(x)=\\dfrac{e^x(x^2-4x+6)}{x^4}$", "$x^2-4x+6=(x-2)^2+2&gt;0$"], size=32, gap=8)
         + st.card("f-2", "rule", "🔑 $f''&gt;0$: $\\cup$ בשני הענפים, אין פיתול")
         + st.card("f-t", "trap", "⚠️ הפתרון הרשמי טעה בסימן ל-$x&lt;0$")
         + st.card("f-3", "plain", "$\\lim\\limits_{x\\to0^{\\pm}}f=+\\infty$: אנכית $x=0$")
         + st.card("f-4", "plain", "$y=0$ ב-$-\\infty$ בלבד"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חקירה מלאה היא רשימה קבועה. תחום, חיתוכים וסימטריה.", do=show("r-1")),
    P("נגזרת ראשונה לעלייה ולקיצון. נגזרת שנייה לכיוון ולפיתול.", do=show("r-2")),
    P("ואסימפטוטות, כל צד בנפרד. עם אקספוננט, הצדדים כמעט תמיד שונים.", do=show("r-3")),
    P("והאקספוננט חיובי: הוא לא מתאפס ולא משנה סימן. נתראה ברמה הבאה.", do=show("r-4"), hold=0.6),
], stage='<div class="iv-col">'
         + "".join(f'<div class="iv-mid">{t}</div>' for t in ("תחום · חיתוכים · סימטריה", "$f'$ · $f''$", "אסימפטוטות"))
         + "</div>",
   panel=st.card("r-1", "rule", "🔑 תחום, חיתוכים, סימטריה")
         + st.card("r-2", "rule", "🔑 $f'$: קיצון · $f''$: פיתול")
         + st.card("r-3", "rule", "🔑 אסימפטוטות: כל צד בנפרד")
         + st.card("r-4", "rule", "🔑 $e^{g}&gt;0$"))

VIDEO = Video("I07", "investigation", "חקירה מלאה: פונקציה עם אקספוננט",
              [title, plan, ex1, ex1b, exam, exam2, recap], bank={"24A-A-Q1": None})
