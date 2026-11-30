/* ana_seq course, level 7: מבוא לאנליזה: גבולות מיוחדים וסדר גדילה */
COURSE_LEVEL("ana_seq", {
  id: "C07", order: 7, icon: "⭐", title: "מבוא לאנליזה: גבולות מיוחדים וסדר גדילה",
  goal: "להכיר את הגבולות המיוחדים ואת סדר הגדילה, ולהשתמש בהם במנות.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>כמה גבולות חוזרים כל הזמן, וכדאי להכיר אותם בעל פה:</p>
<ul>
<li>$q^n\to0$ כאשר $|q|<1$.</li>
<li>$\sqrt[n]{a}\to1$ לכל $a>0$, וגם $\sqrt[n]{n}\to1$.</li>
<li>$\frac{n^k}{a^n}\to0$ לכל $k$ ולכל $a>1$; ‏$\frac{a^n}{n!}\to0$; ‏$\frac{n!}{n^n}\to0$.</li>
</ul>
<div class="lesson-rule">🔑 סדר הגדילה: $\ln n\ll n^k\ll a^n\ll n!\ll n^n$. במנה, מחלקים במהיר ביותר שבמכנה.</div>
<div class="lesson-ex">דוגמה: $\frac{2^n+n^3}{3^n+n}$. מחלקים ב-$3^n$: $\frac{\left(\frac23\right)^n+\frac{n^3}{3^n}}{1+\frac{n}{3^n}}\to\frac{0+0}{1+0}=0$.</div>
<div class="lesson-trap">⚠️ בסכום של חזקות כמו $3^n+5^n$, הבסיס הגדול שולט. מחלקים בו, ולא בבסיס הקטן.</div>
` },
  questions: [
  {
    "id": "C07-Q1",
    "question": "מהו $\\lim_{n\\to\\infty}\\frac{n^5}{1.1^n}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$\\infty$"
      },
      {
        "id": "b",
        "value": "$0$"
      },
      {
        "id": "c",
        "value": "$1$"
      },
      {
        "id": "d",
        "value": "לא קיים"
      }
    ],
    "correctId": "b",
    "explanation": "חזקה של $n$ חלקי $a^n$ עם $a>1$ שואפת ל-**$0$**, גם כש-$a$ קרוב ל-$1$ והחזקה גדולה. בהתחלה המונה גדול יותר, אבל מ-$n$ מסוים האקספוננט עוקף אותו.",
    "recap": "$n^k\\ll a^n$"
  },
  {
    "id": "C07-Q2",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{n\\to\\infty}\\frac{2^n+5^n}{5^n+n^2}$ ?",
      "answer": 1,
      "tol": 0,
      "explain": "מחלקים ב-$5^n$: $\\frac{\\left(\\frac25\\right)^n+1}{1+\\frac{n^2}{5^n}}\\to\\frac{0+1}{1+0}=1$."
    },
    "recap": "מחלקים בבסיס הגדול"
  },
  {
    "id": "C07-Q3",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{n\\to\\infty}\\frac{3^{n+1}+2^n}{3^n+1}$ ?",
      "answer": 3,
      "tol": 0,
      "explain": "$3^{n+1}=3\\cdot3^n$. מחלקים ב-$3^n$: $\\frac{3+\\left(\\frac23\\right)^n}{1+\\frac{1}{3^n}}\\to3$."
    },
    "recap": "$3^{n+1}=3\\cdot3^n$"
  },
  {
    "id": "C07-Q4",
    "question": "מהו $\\lim_{n\\to\\infty}\\frac{n!}{n^n}$ ?",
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
        "value": "$0$"
      },
      {
        "id": "d",
        "value": "$\\infty$"
      }
    ],
    "correctId": "c",
    "explanation": "$\\frac{n!}{n^n}=\\frac{1}{n}\\cdot\\frac{2}{n}\\cdots\\frac{n}{n}\\le\\frac1n$, כי כל שאר הגורמים לכל היותר $1$. לפי הסנדוויץ' הגבול **$0$**.",
    "recap": "$n!\\ll n^n$"
  },
  {
    "bankId": "20B-C-Q2a",
    "recap": "מחלקים בבסיס הגדול: שלושה מקרים לפי b<3, b=3, b>3"
  },
  {
    "id": "C07-Q6",
    "question": "איזו סדרה שואפת ל-$\\infty$ הכי מהר?",
    "options": [
      {
        "id": "a",
        "value": "$n!$"
      },
      {
        "id": "b",
        "value": "$2^n$"
      },
      {
        "id": "c",
        "value": "$n^{10}$"
      },
      {
        "id": "d",
        "value": "$n\\ln n$"
      }
    ],
    "correctId": "a",
    "explanation": "בסדר הגדילה $\\ln n\\ll n^k\\ll a^n\\ll n!$, ולכן **$n!$**. בדיקה: $\\frac{n!}{2^n}\\to\\infty$, ‏$\\frac{n!}{n^{10}}\\to\\infty$.",
    "recap": "סדר הגדילה: ln, חזקה, אקספוננט, עצרת"
  }
],
});
