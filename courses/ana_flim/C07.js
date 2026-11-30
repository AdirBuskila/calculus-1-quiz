/* ana_flim course, level 7: מבוא לאנליזה: צורת 1 בחזקת אינסוף בפונקציות */
COURSE_LEVEL("ana_flim", {
  id: "C07", order: 7, icon: "ℯ", title: "מבוא לאנליזה: צורת 1 בחזקת אינסוף בפונקציות",
  goal: "לחשב גבולות מהצורה 1 בחזקת אינסוף בעזרת המספר e.",
  source: "ai-verified",
  lesson: { html: String.raw`
<div class="lesson-formula">$\lim_{x\to\infty}\left(1+\frac1x\right)^{x}=e,\qquad\lim_{t\to0}(1+t)^{\frac1t}=e$</div>
<div class="lesson-rule">🔑 אם $f(x)\to1$ ו-$g(x)\to\infty$, אז $\lim f(x)^{g(x)}=e^{\lim\left(f(x)-1\right)g(x)}$.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to0}(1+\sin x)^{\frac1x}$. ‏$(f-1)g=\frac{\sin x}{x}\to1$, ולכן הגבול $e$.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to0}(\cos x)^{\frac{1}{x^2}}$. ‏$(\cos x-1)\cdot\frac{1}{x^2}\to-\frac12$, ולכן $e^{-\frac12}$.</div>
<div class="lesson-trap">⚠️ מחשבים את הגבול של $(f-1)g$, ולא של $f\cdot g$. הטעות הנפוצה היא לשכוח את ה-$-1$.</div>
` },
  questions: [
  {
    "id": "C07-Q1",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{x\\to0}(1+2x)^{\\frac1x}=e^k$. מהו $k$ ?",
      "answer": 2,
      "tol": 0,
      "explain": "$(f-1)g=2x\\cdot\\frac1x=2$, ולכן $k=2$."
    },
    "recap": "(f−1)·g"
  },
  {
    "id": "C07-Q2",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{x\\to\\infty}\\left(\\frac{x+1}{x-2}\\right)^x=e^k$. מהו $k$ ?",
      "answer": 3,
      "tol": 0,
      "explain": "$\\frac{x+1}{x-2}-1=\\frac{3}{x-2}$, ו-$\\frac{3x}{x-2}\\to3$. לכן $k=3$."
    },
    "recap": "מפרידים 1 מהבסיס"
  },
  {
    "id": "C07-Q3",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{x\\to0}(\\cos2x)^{\\frac{1}{x^2}}=e^k$. מהו $k$ ?",
      "answer": -2,
      "tol": 0,
      "explain": "$(\\cos2x-1)\\cdot\\frac{1}{x^2}=-\\frac{2\\sin^2x}{x^2}\\to-2$, ולכן $k=-2$."
    },
    "recap": "cos(2x)−1=−2sin²x"
  },
  {
    "bankId": "23S-C-Q4a",
    "recap": "צורת $1^\\infty$: הבסיס $1+\\frac{8x-3}{x^2-3x+7}$, והמכפלה עם $2x$ שואפת ל-16, ולכן $e^{16}$"
  },
  {
    "bankId": "24A-A-Q3a",
    "recap": "צורת $1^\\infty$: $\\frac{-\\tan x}{\\sin2x}\\to-\\frac12$, ולכן $e^{-1/2}$"
  }
],
});
