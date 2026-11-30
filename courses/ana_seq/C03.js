/* ana_seq course, level 3: מבוא לאנליזה: אריתמטיקה של גבולות */
COURSE_LEVEL("ana_seq", {
  id: "C03", order: 3, icon: "➗", title: "מבוא לאנליזה: אריתמטיקה של גבולות",
  goal: "לחשב גבולות של מנות פולינומים והפרשי שורשים בעזרת חלוקה בחזקה המובילה וכפל בצמוד.",
  source: "ai-verified",
  lesson: { html: String.raw`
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
` },
  questions: [
  {
    "id": "C03-Q1",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{n\\to\\infty}\\frac{4n^3-n}{2n^3+7n^2}$ ?",
      "answer": 2,
      "tol": 0,
      "explain": "אותה מעלה (3) במונה ובמכנה. מחלקים ב-$n^3$: $\\frac{4-\\frac{1}{n^2}}{2+\\frac7n}\\to\\frac42=2$."
    },
    "recap": "אותה מעלה: יחס המקדמים המובילים"
  },
  {
    "id": "C03-Q2",
    "question": "מהו $\\lim_{n\\to\\infty}\\frac{n^2+1}{n^3-2}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$1$"
      },
      {
        "id": "b",
        "value": "$0$"
      },
      {
        "id": "c",
        "value": "$\\infty$"
      },
      {
        "id": "d",
        "value": "$-\\frac12$"
      }
    ],
    "correctId": "b",
    "explanation": "מעלת המכנה (3) גדולה ממעלת המונה (2). מחלקים ב-$n^3$: $\\frac{\\frac1n+\\frac{1}{n^3}}{1-\\frac{2}{n^3}}\\to\\frac01=$ **$0$**. $-\\frac12$ הוא הערך ב-$n=0$ ולא הגבול.",
    "recap": "מעלת מכנה גבוהה יותר: הגבול 0"
  },
  {
    "id": "C03-Q3",
    "question": "מהו $\\lim_{n\\to\\infty}\\frac{2n^3}{n^2+1}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$2$"
      },
      {
        "id": "b",
        "value": "$0$"
      },
      {
        "id": "c",
        "value": "$\\infty$"
      },
      {
        "id": "d",
        "value": "$1$"
      }
    ],
    "correctId": "c",
    "explanation": "מעלת המונה גבוהה יותר. מחלקים ב-$n^2$: $\\frac{2n}{1+\\frac{1}{n^2}}$, המונה שואף ל-$\\infty$ והמכנה ל-$1$, ולכן **$\\infty$**. $2$ היה נכון רק אם המעלות היו שוות.",
    "recap": "מעלת מונה גבוהה יותר: ±∞"
  },
  {
    "id": "C03-Q4",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{n\\to\\infty}\\left(\\sqrt{n^2+4n}-n\\right)$ ?",
      "answer": 2,
      "tol": 0,
      "explain": "כפל בצמוד: $\\frac{4n}{\\sqrt{n^2+4n}+n}=\\frac{4}{\\sqrt{1+\\frac4n}+1}\\to\\frac42=2$."
    },
    "recap": "∞−∞ עם שורש: כופלים בצמוד"
  },
  {
    "bankId": "24B-B-Q3a",
    "recap": "הפרש שני שורשים: כפל בצמוד, ואז חלוקה ב-n ← 3/2"
  },
  {
    "id": "C03-Q6",
    "question": "$a_n\\to\\infty$ ו-$b_n\\to\\infty$. מה אפשר לומר על $\\lim(a_n-b_n)$ ?",
    "options": [
      {
        "id": "a",
        "value": "אי אפשר לדעת בלי פרטים נוספים"
      },
      {
        "id": "b",
        "value": "הגבול תמיד $0$"
      },
      {
        "id": "c",
        "value": "הגבול תמיד $\\infty$"
      },
      {
        "id": "d",
        "value": "הגבול לא קיים לעולם"
      }
    ],
    "correctId": "a",
    "explanation": "זו צורה $\\infty-\\infty$, והתוצאה תלויה בסדרות: $(n+1)-n\\to1$, ‏$n^2-n\\to\\infty$, ‏$n-n\\to0$. לכן **אי אפשר לדעת** בלי לפשט.",
    "recap": "∞−∞ אינו 0: צריך לפשט"
  }
],
});
