/* ana_flim course, level 3: מבוא לאנליזה: הגדרת ε-δ והגדרת היינה */
COURSE_LEVEL("ana_flim", {
  id: "C03", order: 3, icon: "🔬", title: "מבוא לאנליזה: הגדרת ε-δ והגדרת היינה",
  goal: "למצוא δ עבור ε נתון, ולהשתמש בהגדרת היינה כדי להראות שגבול לא קיים.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>ההגדרה המדויקת (קושי):</p>
<div class="lesson-formula">$\lim_{x\to a}f(x)=L\iff\forall\varepsilon>0\ \exists\delta>0:\ 0<|x-a|<\delta\Rightarrow|f(x)-L|<\varepsilon$</div>
<div class="lesson-ex">דוגמה לינארית: $\lim_{x\to2}(3x-1)=5$. ‏$|f(x)-5|=|3x-6|=3|x-2|$, וזה קטן מ-$\varepsilon$ כאשר $|x-2|<\frac\varepsilon3$. לכן $\delta=\frac\varepsilon3$.</div>
<div class="lesson-ex">דוגמה ריבועית: $\lim_{x\to3}x^2=9$. ‏$|x^2-9|=|x-3|\cdot|x+3|$.<br>
מגבילים קודם $\delta\le1$: אז $2<x<4$ ו-$|x+3|<7$. לכן $|x^2-9|<7|x-3|$, ומספיק $\delta=\min\left\{1,\frac\varepsilon7\right\}$.</div>
<h3>הגדרת היינה (בעזרת סדרות)</h3>
<p>$\lim_{x\to a}f(x)=L$ אם ורק אם לכל סדרה $x_n\to a$ עם $x_n\ne a$ מתקיים $f(x_n)\to L$.</p>
<div class="lesson-rule">🔑 להוכחה שגבול <b>לא</b> קיים: מוצאים שתי סדרות ששואפות ל-$a$, שעליהן $f$ שואפת לגבולות שונים.</div>
<div class="lesson-trap">⚠️ ה-$\delta$ תלוי ב-$\varepsilon$. 'קיים $\delta$ אחד לכל $\varepsilon$' הוא סדר כמתים הפוך, ולא ההגדרה.</div>
` },
  questions: [
  {
    "id": "C03-Q1",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{x\\to2}(3x-1)=5$. עבור $\\varepsilon=0.03$, מהו ה-$\\delta$ הגדול ביותר שעובד?",
      "answer": 0.01,
      "tol": 0,
      "explain": "$|3x-1-5|=3|x-2|<0.03\\iff|x-2|<0.01$. לכן $\\delta=\\frac{\\varepsilon}{3}=0.01$."
    },
    "recap": "לינארית: δ=ε חלקי השיפוע"
  },
  {
    "id": "C03-Q2",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{x\\to1}(5-2x)=3$. עבור $\\varepsilon=0.1$, מהו ה-$\\delta$ הגדול ביותר שעובד?",
      "answer": 0.05,
      "tol": 0,
      "explain": "$|5-2x-3|=|2-2x|=2|x-1|<0.1\\iff|x-1|<0.05$. השיפוע השלילי לא משנה: בערך מוחלט הוא $2$."
    },
    "recap": "השיפוע בערך מוחלט"
  },
  {
    "id": "C03-Q3",
    "question": "איזה $\\delta$ מוכיח ש-$\\lim_{x\\to3}x^2=9$ לכל $\\varepsilon>0$ ?",
    "options": [
      {
        "id": "a",
        "value": "$\\delta=\\frac{\\varepsilon}{3}$"
      },
      {
        "id": "b",
        "value": "$\\delta=\\min\\left\\{1,\\frac{\\varepsilon}{7}\\right\\}$"
      },
      {
        "id": "c",
        "value": "$\\delta=\\sqrt{\\varepsilon}$"
      },
      {
        "id": "d",
        "value": "$\\delta=\\varepsilon$"
      }
    ],
    "correctId": "b",
    "explanation": "$|x^2-9|=|x-3||x+3|$. עם $\\delta\\le1$ יש $|x+3|<7$, ולכן **$\\min\\left\\{1,\\frac\\varepsilon7\\right\\}$** מספיק. האחרים לא מגבילים את $|x+3|$: למשל עבור $\\delta=\\varepsilon$ ו-$\\varepsilon=0.1$, ב-$x=3.09$ מתקבל $|x^2-9|\\approx0.55>0.1$.",
    "recap": "ריבועית: מגבילים δ≤1 ואז חוסמים את הגורם השני"
  },
  {
    "id": "C03-Q4",
    "question": "האם קיים $\\lim_{x\\to0}\\sin\\frac1x$ ?",
    "options": [
      {
        "id": "a",
        "value": "כן, הגבול $0$, כי $\\sin$ חסומה"
      },
      {
        "id": "b",
        "value": "כן, הגבול $1$"
      },
      {
        "id": "c",
        "value": "לא: על $x_n=\\frac{1}{n\\pi}$ הערכים $0$, ועל $y_n=\\frac{1}{\\frac\\pi2+2\\pi n}$ הערכים $1$"
      },
      {
        "id": "d",
        "value": "כן, כי $f$ חסומה ולכן יש לה גבול"
      }
    ],
    "correctId": "c",
    "explanation": "שתי הסדרות שואפות ל-$0$, אבל $f(x_n)=\\sin(n\\pi)=0$ ו-$f(y_n)=\\sin\\left(\\frac\\pi2+2\\pi n\\right)=1$. לפי היינה **הגבול לא קיים**. חסימות לא מבטיחה גבול, ו'חסומה כפול אפס' דורש גורם ששואף ל-$0$.",
    "recap": "היינה: שתי סדרות, שני גבולות שונים ← אין גבול"
  },
  {
    "id": "C03-Q5",
    "question": "איזו טענה היא ההגדרה של $\\lim_{x\\to a}f(x)=L$ ?",
    "options": [
      {
        "id": "a",
        "value": "$\\forall\\varepsilon>0\\ \\exists\\delta>0:\\ 0<|x-a|<\\delta\\Rightarrow|f(x)-L|<\\varepsilon$"
      },
      {
        "id": "b",
        "value": "$\\exists\\delta>0\\ \\forall\\varepsilon>0:\\ 0<|x-a|<\\delta\\Rightarrow|f(x)-L|<\\varepsilon$"
      },
      {
        "id": "c",
        "value": "$\\forall\\delta>0\\ \\exists\\varepsilon>0:\\ 0<|x-a|<\\delta\\Rightarrow|f(x)-L|<\\varepsilon$"
      },
      {
        "id": "d",
        "value": "$\\forall\\varepsilon>0\\ \\exists\\delta>0:\\ |f(x)-L|<\\varepsilon\\Rightarrow0<|x-a|<\\delta$"
      }
    ],
    "correctId": "a",
    "explanation": "קודם $\\varepsilon$ (כמה קרוב רוצים להיות ל-$L$), ואז $\\delta$ (כמה קרוב צריך להיות ל-$a$). בגרסה השנייה $\\delta$ אחד עובד לכל $\\varepsilon$, כלומר $f$ קבועה ליד $a$. השלישית מתקיימת לכל פונקציה חסומה. ברביעית כיוון הגרירה הפוך.",
    "recap": "לכל ε קיים δ, והגרירה מ-x אל f(x)"
  }
],
});
