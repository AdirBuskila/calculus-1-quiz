# -*- coding: utf-8 -*-
"""C07 · מבחן מסכם: רציפות מהמבחנים — boss walkthrough (build: tools/video/vid.py C07).

Source: courses/ana_cont/C07.js (boss: 22A-A-Q3a, 19B-A-Q4a, 24A-A-Q5b, 24B-B-Q5a, 18B-A-Q3b, none solved here).
Three exam questions, none in app_config.quiz_ids():
  original "בסגנון מבחן"   ln(1+ax)/x | b | (√(x+4)-2)/x at 0: continuous iff a = b = 1/4; removable iff a = 1/4,
                            b != 1/4; a jump iff a != 1/4; never second kind. (The free parameter questions of the bank
                            are twins of quiz items: 17B-A-Q6a = 24A-A-Q5b, 23B-B-Q3b = 19B-A-Q4a.)
  22A-B-Q3a                ln(x+1) = (3x+2)/(x+2): existence by the IVT on [0, e³-1] (f(0) = -1, f(e³-1) > 0);
                            uniqueness is the official derivative argument (semester B), only named.
  23S-C-Q3b                2x³-x²+x+1 on [-3, 0]: f(-3) = -65, f(0) = 1; uniqueness again only named.
Avoided on purpose: the five boss items above (and 23B-B-Q3b, 17B-A-Q6a, their twins), every quiz item of C01-C06,
and the C01-C06 video anchors (20B-C-Q3a, 18B-A-Q4a, 24B-A-Q6a). Every limit and value is asserted with sympy.
"""
import math
import sympy as sp
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_investigation as w
import w_ana_cont as ac

x = w.X
a = sp.Symbol("a", real=True)
R = sp.Rational
lim = lambda e, p, d="+-": sp.limit(e, x, p, d)

# ---------------------------------------------------------------- Q1: original
for av in (R(1, 4), 2, -3):
    assert lim(sp.log(1 + av * x) / x, 0, "-") == av                               # -> a (also for a<0)
assert lim(sp.log(1 + x) / x, 0) == 1
Q1R = (sp.sqrt(x + 4) - 2) / x
assert lim(Q1R, 0, "+") == R(1, 4)
for v in (R(1, 2), 1, 5, 12):
    assert sp.simplify(Q1R.subs(x, v) - 1 / (sp.sqrt(v + 4) + 2)) == 0

# ---------------------------------------------------------------- Q2: 22A-B-Q3a
Q2 = BANK["22A-B-Q3a"]
assert Q2.get("correctId") is None and "\\ln(x+1)-\\frac{3x+2}{x+2}=0" in Q2["question"]
assert "f(0)=-1<0" in Q2["solution"].replace(" ", "")
F2 = sp.log(x + 1) - (3 * x + 2) / (x + 2)
assert w.domain(F2) == sp.Interval.open(-1, sp.oo)
assert F2.subs(x, 0) == -1
B2 = sp.exp(3) - 1
assert sp.simplify(sp.log(B2 + 1)) == 3
assert sp.simplify((3 * x + 2) / (x + 2) - (3 - 4 / (x + 2))) == 0                 # < 3 for x > -2
assert float(F2.subs(x, B2)) > 0
roots2 = [float(sp.nsolve(F2, x, s)) for s in (2, 5, 10)]
assert max(roots2) - min(roots2) < 1e-9 and 0 < roots2[0] < float(B2)

# ---------------------------------------------------------------- Q3: 23S-C-Q3b
Q3 = BANK["23S-C-Q3b"]
assert Q3.get("correctId") is None and "2x^3-x^2+x+1=0" in Q3["question"] and "[-3,0]" in Q3["question"]
assert "f(-3)=-65<0" in Q3["solution"].replace(" ", "")
F3 = 2 * x**3 - x**2 + x + 1
assert F3.subs(x, -3) == -65 and F3.subs(x, 0) == 1
assert len([r for r in sp.Poly(F3, x).nroots() if abs(sp.im(r)) < 1e-12]) == 1     # (one real root, as stated)

# ---------------------------------------------------------------- figures
g2 = w.Graph("g2", (-0.8, 21), (-2.2, 2.2), w=900, h=320, xticks=[(float(B2), "e³−1")], yticks=[(-1, "-1"), (1, "1")])
g2.fn("g2-f", F2, -0.8, 21, kind="a")
g2.dot("g2-0", 0, -1, "f(0) = −1", dx=16, dy=30, kind="bad")
g2.dot("g2-b", float(B2), float(F2.subs(x, B2)), dx=0, kind="ok")
g2.dot("g2-c", roots2[0], 0, "c", dx=10, dy=-18, kind="b")

STEM1 = w.stem("בסגנון מבחן", 'נתונה <span class="nobr">$f(x)=\\begin{cases}\\dfrac{\\ln(1+ax)}{x}, &amp; x&lt;0\\\\ '
                              'b, &amp; x=0\\\\ \\dfrac{\\sqrt{x+4}-2}{x}, &amp; x&gt;0\\end{cases}$</span>. '
                              '(א) מתי $f$ רציפה ב-$0$? (ב) מתי $0$ סליקה? (ג) מתי קפיצה?')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של הקורס: רציפות, כמו שהיא מופיעה במבחנים."),
    P("נפתור שלוש שאלות: פרמטרים ומיון בנקודת תפר, ושתי הוכחות קיום של שורש."),
    P("בכל אחת נכתוב את הנימוק המלא, כמו שבודק המבחן רוצה לראות.", hold=0.4),
], stage='<div class="kicker">C07 · מבוא לאנליזה: רציפות</div><h1>מבחן מסכם: רציפות</h1>'
         '<p>לפתור עד הסוף שאלות מבחן: פרמטרים, מיון נקודות אי-רציפות וקיום שורש.</p>',
   layout="title")

q1 = Scene("q1", "שאלה 1: פרמטרים ומיון", [
    P("שאלה ראשונה, בסגנון מבחן. נקודת תפר באפס. מחשבים שלושה מספרים: שמאל, ימין וערך."),
    P("משמאל: לָן של אחת ועוד אֵיי אִקְס, חלקי אִקְס. מכפילים ומחלקים באֵיי, ולָן של אחת ועוד יוּ חלקי יוּ שואף לאחת.",
      do=show("a-0")),
    P("לכן הגבול משמאל הוא אֵיי. ואם אֵיי שווה אפס, הנוסחה היא אפס, והגבול אפס. מתאים.", do=show("a-1")),
    P("מימין: שורש של אִקְס ועוד ארבע, פחות שתיים, חלקי אִקְס. כופלים בצמוד, ונשאר אחת חלקי שורש ועוד שתיים.",
      do=show("a-2")),
    P("הגבול מימין: אחת חלקי ארבע. והערך בנקודה: בִּי.", do=show("a-3")),
    P("סעיף א: רציפה כששלושתם שווים. אֵיי שווה רבע, ובִּי שווה רבע.", do=show("a-4")),
    P("סעיף ב: סליקה כשהגבול קיים אבל שונה מהערך. אֵיי שווה רבע, ובִּי שונה מרבע.", do=show("a-5")),
    P("סעיף ג: קפיצה כשהגבולות סופיים ושונים, כלומר אֵיי שונה מרבע. ובִּי? כל ערך.", do=show("a-6")),
    P("ושימו לב: שני הגבולות סופיים לכל אֵיי. ולכן סוג שני לא יכול לקרות כאן בכלל.", do=show("a-t"), hold=0.5),
], stage=w.eqs("a", ["$\\dfrac{\\ln(1+ax)}{x}=a\\cdot\\dfrac{\\ln(1+ax)}{ax}$",
                     "$\\lim\\limits_{x\\to0^-}f(x)=a$",
                     "$\\dfrac{\\sqrt{x+4}-2}{x}=\\dfrac{1}{\\sqrt{x+4}+2}$",
                     "$\\lim\\limits_{x\\to0^+}f(x)=\\frac14,\\quad f(0)=b$",
                     "(א) רציפה: $a=b=\\frac14$",
                     "(ב) סליקה: $a=\\frac14,\\ b\\neq\\frac14$",
                     "(ג) קפיצה: $a\\neq\\frac14$, כל $b$"], size=34, gap=12),
   panel=STEM1
         + st.card("a-t", "trap", "⚠️ שני הגבולות סופיים תמיד: אין סוג שני"))

q2 = Scene("q2", "שאלה 2: קיום שורש", [
    P("שאלה שנייה, ממבחן. הוכיחו שלמשוואה הזו יש פתרון יחיד. נתחיל מהקיום."),
    P("מגדירים אֶף כאגף שמאל. היא מוגדרת כשאִקְס גדול ממינוס אחת, ורציפה שם, כצירוף של פונקציות רציפות.",
      do=show("b-0", "g2-f")),
    P("באפס: לָן אחת הוא אפס, ונשאר מינוס שתיים חלקי שתיים, כלומר מינוס אחת. שלילי.", do=show("b-1", "g2-0")),
    P("עכשיו צריך נקודה חיובית. השבר הוא שלוש פחות ארבע חלקי אִקְס ועוד שתיים, ולכן הוא תמיד קטן משלוש.",
      do=show("b-2")),
    P("אז נבחר אִקְס שבו הלָן שווה בדיוק שלוש: אִי בשלישית פחות אחת. שם אֶף גדולה משלוש פחות שלוש, כלומר חיובית.",
      do=show("b-3", "g2-b")),
    P("אֶף רציפה בקטע הסגור מאפס עד אִי בשלישית פחות אחת, ובקצוות סימנים הפוכים. לפי ערך הביניים, יש שורש.",
      do=show("b-4", "g2-c")),
    P("את היחידות הפתרון הרשמי מוכיח בעזרת נגזרת, כלי של סמסטר ב. כאן חשוב לכתוב את הקיום עד הסוף.",
      do=show("b-n")),
    P("המלכודת: לעצור באמירה שאֶף שואפת לאינסוף. המשפט צריך נקודה ממשית שבה אֶף חיובית, כמו שמצאנו כאן.",
      do=show("b-t"), hold=0.5),
], stage=f'<div class="iv-col">{g2.svg()}</div>'
         + w.eqs("b", ["$f(x)=\\ln(x+1)-\\dfrac{3x+2}{x+2},\\ \\ x&gt;-1$",
                       "$f(0)=0-1=-1&lt;0$",
                       "$\\dfrac{3x+2}{x+2}=3-\\dfrac{4}{x+2}&lt;3$",
                       "$f(e^3-1)&gt;3-3=0$",
                       "ערך הביניים ב-$[0,\\,e^3-1]$"], size=30, gap=4),
   panel=w.stem(Q2["id"], 'הוכיחו כי למשוואה <span class="nobr">$\\ln(x+1)-\\frac{3x+2}{x+2}=0$</span> יש פתרון יחיד.')
         + st.card("b-n", "plain", "יחידות: בפתרון הרשמי, בעזרת נגזרת")
         + st.card("b-t", "trap", "⚠️ מהגבול: נקודה ממשית עם $f&gt;0$"))

q3 = Scene("q3", "שאלה 3: פולינום", [
    P("שאלה שלישית, ממבחן: פתרון של משוואה פולינומית בקטע ממינוס שלוש עד אפס."),
    P("פולינום רציף בכל מקום, ובפרט בקטע הסגור ממינוס שלוש עד אפס. את המשפט הזה כותבים במפורש.", do=show("c-0")),
    P("במינוס שלוש: שתיים כפול מינוס עשרים ושבע, פחות תשע, פחות שלוש, ועוד אחת. יוצא מינוס שישים וחמש.",
      do=show("c-1")),
    P("ובאפס: אחת. חיובי.", do=show("c-2")),
    P("סימנים הפוכים בקצוות, ורציפות: לפי משפט ערך הביניים יש פתרון בקטע.", do=show("c-3")),
    P("כמו בשאלה הקודמת, את היחידות הפתרון הרשמי מראה בנגזרת. הקיום הוא החלק של הרציפות.", do=show("c-n")),
    P("המלכודת: לחשב רק את הסימנים ולשכוח לכתוב שהפונקציה רציפה. בלי זה ההוכחה חסרה.", do=show("c-t"), hold=0.5),
], stage=w.eqs("c", ["$f(x)=2x^3-x^2+x+1$ רציפה ב-$[-3,0]$",
                     "$f(-3)=-54-9-3+1=-65&lt;0$",
                     "$f(0)=1&gt;0$",
                     "$\\exists\\,c\\in(-3,0):\\ f(c)=0$"], size=38, gap=24),
   panel=w.stem(Q3["id"], 'הוכיחו שלמשוואה <span class="nobr">$2x^3-x^2+x+1=0$</span> קיים פתרון ממשי אחד בקטע $[-3,0]$.')
         + st.card("c-n", "plain", "יחידות: בפתרון הרשמי, בעזרת נגזרת")
         + st.card("c-t", "trap", "⚠️ לכתוב במפורש: רציפה בקטע"))

recap = Scene("recap", "סיכום", [
    P("לסיכום, שלושה סוגי שאלות. פרמטרים: גבול משמאל, גבול מימין וערך, ושלושתם שווים.", do=show("s-1")),
    P("מיון: קודם בודקים אם הגבולות סופיים, ואחר כך אם הם שווים.", do=show("s-2")),
    P("ושורש: פונקציה רציפה בקטע סגור, שתי נקודות עם סימנים הפוכים, ומשפט ערך הביניים.", do=show("s-3")),
    P("וכותבים כל נימוק במפורש. בהצלחה במבחן!", do=show("s-4"), hold=0.6),
], stage='<div class="iv-col">'
         + "".join(f'<div class="iv-mid">{t}</div>' for t in
                   ("$\\lim\\limits_{x\\to a^-}f=\\lim\\limits_{x\\to a^+}f=f(a)$", "$f(a)\\cdot f(b)&lt;0\\ \\Rightarrow\\ \\exists\\,c$"))
         + "</div>",
   panel=st.card("s-1", "rule", "🔑 פרמטרים: שמאל = ימין = ערך")
         + st.card("s-2", "rule", "🔑 מיון: סופיים? שווים?")
         + st.card("s-3", "rule", "🔑 שורש: רציפה + סימנים הפוכים")
         + st.card("s-4", "trap", "⚠️ כל נימוק במפורש"))

VIDEO = Video("C07", "ana_cont", "מבחן מסכם: רציפות", ac.bidi([title, q1, q2, q3, recap]),
              bank={"22A-B-Q3a": None, "23S-C-Q3b": None})
