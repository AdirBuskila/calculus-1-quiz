/* ana_flim course, level 6: מבוא לאנליזה: גבולות טריגונומטריים */
COURSE_LEVEL("ana_flim", {
  id: "C06", order: 6, icon: "📐", title: "מבוא לאנליזה: גבולות טריגונומטריים",
  goal: "להשתמש בגבול sin x/x והמסקנות שלו, ובכלל חסומה כפול אפס.",
  source: "ai-verified",
  lesson: { html: String.raw`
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
` },
  questions: [
  {
    "id": "C06-Q1",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to0}\\frac{\\sin6x}{2x}$ ?",
      "answer": 3,
      "tol": 0,
      "explain": "$\\frac{\\sin6x}{2x}=3\\cdot\\frac{\\sin6x}{6x}\\to3$."
    },
    "recap": "sin(kx)/x → k"
  },
  {
    "id": "C06-Q2",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to0}\\frac{1-\\cos4x}{x^2}$ ?",
      "answer": 8,
      "tol": 0,
      "explain": "$1-\\cos4x=2\\sin^22x$, ולכן $\\frac{2\\sin^22x}{x^2}=2\\cdot4\\cdot\\left(\\frac{\\sin2x}{2x}\\right)^2\\to8$."
    },
    "recap": "1−cos(kx)=2sin²(kx/2)"
  },
  {
    "id": "C06-Q3",
    "question": "מהו $\\lim_{x\\to\\infty}\\frac{\\sin x}{x}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$0$"
      },
      {
        "id": "b",
        "value": "$1$"
      },
      {
        "id": "c",
        "value": "$\\infty$"
      },
      {
        "id": "d",
        "value": "לא קיים"
      }
    ],
    "correctId": "a",
    "explanation": "$|\\sin x|\\le1$ ו-$\\frac1x\\to0$, ולכן **$0$**. הגבול $1$ הוא ב-$x\\to0$ בלבד.",
    "recap": "sin x/x → 1 רק ב-0"
  },
  {
    "id": "C06-Q4",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to0}\\frac{\\tan x-\\sin x}{x^3}$ ?",
      "answer": 0.5,
      "tol": 0,
      "explain": "$\\tan x-\\sin x=\\tan x(1-\\cos x)$. לכן $\\frac{\\tan x}{x}\\cdot\\frac{1-\\cos x}{x^2}\\to1\\cdot\\frac12=0.5$."
    },
    "recap": "מוציאים tan x כגורם משותף"
  },
  {
    "id": "C06-Q5",
    "question": "מהו $\\lim_{x\\to0}x^2\\sin\\frac1x$ ?",
    "options": [
      {
        "id": "a",
        "value": "$1$"
      },
      {
        "id": "b",
        "value": "לא קיים, כי $\\sin\\frac1x$ אין גבול"
      },
      {
        "id": "c",
        "value": "$\\infty$"
      },
      {
        "id": "d",
        "value": "$0$"
      }
    ],
    "correctId": "d",
    "explanation": "$x^2\\to0$ ו-$\\left|\\sin\\frac1x\\right|\\le1$: חסומה כפול שואפת ל-$0$, ולכן **$0$**.",
    "recap": "חסומה כפול 0"
  },
  {
    "bankId": "21A-B-Q3a",
    "recap": "צמוד במונה, ואז sin(x/2)/(x/2) → 1 ← 1/2"
  }
],
});
