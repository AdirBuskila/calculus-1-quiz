/* ana_seq course, level 6: מבוא לאנליזה: המספר e וצורת 1 בחזקת אינסוף */
COURSE_LEVEL("ana_seq", {
  id: "C06", order: 6, icon: "ℯ", title: "מבוא לאנליזה: המספר e וצורת 1 בחזקת אינסוף",
  goal: "לזהות צורת 1 בחזקת אינסוף ולחשב את הגבול בעזרת המספר e.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>הסדרה $\left(1+\frac1n\right)^n$ עולה וחסומה (ב-$3$), ולכן מתכנסת. הגבול שלה הוא המספר $e\approx2.718$.</p>
<div class="lesson-formula">$\left(1+\frac1n\right)^n\to e,\qquad\left(1+\frac an\right)^n\to e^{a}$</div>
<p>ובאופן כללי: אם $x_n\to\infty$ אז $\left(1+\frac{1}{x_n}\right)^{x_n}\to e$.</p>
<h3>צורת $1^\infty$</h3>
<div class="lesson-rule">🔑 אם הבסיס הוא $1+t_n$ עם $t_n\to0$, והמעריך $b_n$, אז $(1+t_n)^{b_n}\to e^{\lim t_nb_n}$.</div>
<div class="lesson-ex">דוגמה: $\left(\frac{n+3}{n+1}\right)^n=\left(1+\frac{2}{n+1}\right)^n$. כאן $t_n=\frac{2}{n+1}$, ו-$t_n\cdot n=\frac{2n}{n+1}\to2$. הגבול: $e^2$.</div>
<div class="lesson-trap">⚠️ $1^\infty$ אינו $1$. הבסיס שואף ל-$1$ אבל המעריך גדל, והתוצאה תלויה במכפלה $t_nb_n$.</div>
` },
  questions: [
  {
    "id": "C06-Q1",
    "question": "מהו $\\lim_{n\\to\\infty}\\left(1+\\frac3n\\right)^n$ ?",
    "options": [
      {
        "id": "a",
        "value": "$1$"
      },
      {
        "id": "b",
        "value": "$e$"
      },
      {
        "id": "c",
        "value": "$e^3$"
      },
      {
        "id": "d",
        "value": "$3e$"
      }
    ],
    "correctId": "c",
    "explanation": "זו הנוסחה $\\left(1+\\frac an\\right)^n\\to e^a$ עם $a=3$: **$e^3$**. התשובה $1$ היא הטעות '$1^\\infty=1$'.",
    "recap": "$\\left(1+\\frac an\\right)^n\\to e^a$"
  },
  {
    "id": "C06-Q2",
    "question": "מהו $\\lim_{n\\to\\infty}\\left(1-\\frac1n\\right)^n$ ?",
    "options": [
      {
        "id": "a",
        "value": "$\\frac1e$"
      },
      {
        "id": "b",
        "value": "$e$"
      },
      {
        "id": "c",
        "value": "$1$"
      },
      {
        "id": "d",
        "value": "$0$"
      }
    ],
    "correctId": "a",
    "explanation": "$a=-1$, ולכן **$e^{-1}=\\frac1e$**. הבסיס קטן מ-$1$, אבל הוא מתקרב ל-$1$ מהר מספיק כדי שהגבול לא יהיה $0$.",
    "recap": "a=−1 נותן 1/e"
  },
  {
    "id": "C06-Q3",
    "question": "מהו $\\lim_{n\\to\\infty}\\left(1+\\frac1n\\right)^{2n}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$e$"
      },
      {
        "id": "b",
        "value": "$2e$"
      },
      {
        "id": "c",
        "value": "$1$"
      },
      {
        "id": "d",
        "value": "$e^2$"
      }
    ],
    "correctId": "d",
    "explanation": "$\\left(1+\\frac1n\\right)^{2n}=\\left[\\left(1+\\frac1n\\right)^n\\right]^2\\to$ **$e^2$**. המעריך $2$ מכפיל את החזקה, לא את $e$.",
    "recap": "מעריך כפול 2 ← e בריבוע"
  },
  {
    "id": "C06-Q4",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{n\\to\\infty}\\left(\\frac{n+2}{n-1}\\right)^n=e^k$. מהו $k$ ?",
      "answer": 3,
      "tol": 0,
      "explain": "$\\frac{n+2}{n-1}=1+\\frac{3}{n-1}$. ‏$t_n\\cdot n=\\frac{3n}{n-1}\\to3$, ולכן $k=3$."
    },
    "recap": "כותבים את הבסיס כ-$1+t_n$ ומחשבים $\\lim t_nb_n$"
  },
  {
    "id": "C06-Q5",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{n\\to\\infty}\\left(1+\\frac{1}{n^2}\\right)^n=e^k$. מהו $k$ ?",
      "answer": 0,
      "tol": 0,
      "explain": "$t_n=\\frac{1}{n^2}$ והמעריך $n$: $t_n\\cdot n=\\frac1n\\to0$. לכן הגבול $e^0=1$, כלומר $k=0$. הבסיס מתקרב ל-$1$ מהר מדי ביחס למעריך."
    },
    "recap": "$\\lim t_nb_n=0$, ולכן הגבול 1"
  },
  {
    "id": "C06-Q6",
    "step": {
      "type": "numeric",
      "prompt": "$\\lim_{n\\to\\infty}\\left(\\frac{2n+1}{2n-1}\\right)^n=e^k$. מהו $k$ ?",
      "answer": 1,
      "tol": 0,
      "explain": "$\\frac{2n+1}{2n-1}=1+\\frac{2}{2n-1}$, ו-$\\frac{2n}{2n-1}\\to1$. לכן $k=1$ והגבול $e$."
    },
    "recap": "מפרידים 1 מהבסיס"
  }
],
});
