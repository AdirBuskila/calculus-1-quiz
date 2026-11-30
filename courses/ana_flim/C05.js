/* ana_flim course, level 5: מבוא לאנליזה: גבולות באינסוף */
COURSE_LEVEL("ana_flim", {
  id: "C05", order: 5, icon: "♾️", title: "מבוא לאנליזה: גבולות באינסוף",
  goal: "לחשב גבולות ב-±∞, לטפל בשורשים ב-−∞ ולמצוא פרמטרים לפי גבול נתון.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>ב-$x\to\pm\infty$ עובדים כמו בסדרות: מחלקים בחזקה המובילה.</p>
<div class="lesson-rule">🔑 $\sqrt{x^2}=|x|$. כאשר $x\to-\infty$, $|x|=-x$. לכן הוצאת $x$ מתוך שורש ב-$-\infty$ מוסיפה מינוס.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to-\infty}\frac{\sqrt{x^2+1}}{x}=\lim_{x\to-\infty}\frac{|x|\sqrt{1+\frac{1}{x^2}}}{x}=-1$, כי $\frac{|x|}{x}=-1$ עבור $x<0$.</div>
<h3>מציאת פרמטרים</h3>
<p>אם $\lim_{x\to\infty}\left(f(x)-ax-b\right)=0$, אז $a=\lim\frac{f(x)}{x}$ ו-$b=\lim\left(f(x)-ax\right)$. דרך אחרת: מביאים למכנה משותף ודורשים שהמקדמים של החזקות הגבוהות במונה יתאפסו.</p>
<div class="lesson-trap">⚠️ $\sqrt{x^2+6x}-x$ ב-$+\infty$ היא צורה $\infty-\infty$ (צמוד), אבל ב-$-\infty$ היא $\infty+\infty=\infty$.</div>
` },
  questions: [
  {
    "id": "C05-Q1",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to\\infty}\\frac{2x^2-x}{5x^2+3}$ ?",
      "answer": 0.4,
      "tol": 0,
      "explain": "אותה מעלה: $\\frac25=0.4$."
    },
    "recap": "יחס המקדמים המובילים"
  },
  {
    "id": "C05-Q2",
    "question": "מהו $\\lim_{x\\to-\\infty}\\frac{\\sqrt{x^2+4}}{2x}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$\\frac12$"
      },
      {
        "id": "b",
        "value": "$0$"
      },
      {
        "id": "c",
        "value": "$-\\frac12$"
      },
      {
        "id": "d",
        "value": "$-\\infty$"
      }
    ],
    "correctId": "c",
    "explanation": "$\\sqrt{x^2+4}=|x|\\sqrt{1+\\frac4{x^2}}$, ו-$\\frac{|x|}{2x}=-\\frac12$ עבור $x<0$. לכן **$-\\frac12$**. $\\frac12$ הוא הגבול ב-$+\\infty$.",
    "recap": "ב-−∞: √(x²)=−x"
  },
  {
    "id": "C05-Q3",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to+\\infty}\\left(\\sqrt{x^2+6x}-x\\right)$ ?",
      "answer": 3,
      "tol": 0,
      "explain": "צמוד: $\\frac{6x}{\\sqrt{x^2+6x}+x}=\\frac{6}{\\sqrt{1+\\frac6x}+1}\\to3$."
    },
    "recap": "∞−∞ עם שורש: צמוד"
  },
  {
    "bankId": "19A-A-Q5a",
    "recap": "צמוד במכנה, ואז חלוקה ב-√x ← √2"
  },
  {
    "bankId": "19B-A-Q5a",
    "recap": "צמוד, ואז √(x²)=|x|=−x ב-−∞ ← −2"
  },
  {
    "bankId": "21A-B-Q2a",
    "recap": "מכנה משותף: מקדם x³ מתאפס (a=−1), ואז מקדם x² (b=a) ← a=b=−1"
  }
],
});
