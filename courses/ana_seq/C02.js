/* ana_seq course, level 2: מבוא לאנליזה: הגדרת הגבול של סדרה */
COURSE_LEVEL("ana_seq", {
  id: "C02", order: 2, icon: "🎯", title: "מבוא לאנליזה: הגדרת הגבול של סדרה",
  goal: "להבין את הגדרת ε-N, למצוא N עבור ε נתון, ולהכיר את הקשר בין התכנסות לחסימות.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>סדרה $a_n$ <b>מתכנסת</b> ל-$L$ אם מרגע מסוים כל האיברים קרובים ל-$L$ כמה שרוצים:</p>
<div class="lesson-formula">$\forall\varepsilon>0\ \exists N\ \forall n>N:\ |a_n-L|<\varepsilon$</div>
<p>סדר הכמתים חשוב: קודם בוחרים $\varepsilon$, ורק אז מחפשים $N$ (שתלוי ב-$\varepsilon$).</p>
<div class="lesson-ex">דוגמה: $a_n=\frac{2n+1}{n}\to2$.<br>
$|a_n-2|=\frac1n$, ו-$\frac1n<\varepsilon$ כאשר $n>\frac1\varepsilon$. לכן אפשר לבחור $N=\frac1\varepsilon$.<br>
למשל עבור $\varepsilon=0.01$ מתאים $N=100$.</div>
<h3>עובדות בסיסיות</h3>
<ul>
<li>לסדרה מתכנסת יש גבול <b>יחיד</b>.</li>
<li>כל סדרה מתכנסת <b>חסומה</b>.</li>
</ul>
<div class="lesson-trap">⚠️ הכיוון ההפוך לא נכון: $(-1)^n$ חסומה אבל לא מתכנסת, כי היא קופצת בין $1$ ל-$-1$.</div>
` },
  questions: [
  {
    "id": "C02-Q1",
    "step": {
      "type": "numeric",
      "prompt": "$a_n=\\frac1n\\to0$. עבור $\\varepsilon=0.01$, מהו ה-$N$ הקטן ביותר כך ש-$|a_n|<\\varepsilon$ לכל $n>N$ ?",
      "answer": 100,
      "tol": 0,
      "explain": "$\\frac1n<0.01\\iff n>100$. לכן $N=100$: לכל $n>100$ האיבר קטן מ-$0.01$, ו-$a_{100}=0.01$ עצמו כבר לא קטן ממש."
    },
    "recap": "פותרים $|a_n-L|<\\varepsilon$ עבור $n$"
  },
  {
    "id": "C02-Q2",
    "step": {
      "type": "numeric",
      "prompt": "$a_n=\\frac{n}{n+1}\\to1$. עבור $\\varepsilon=0.1$, מהו ה-$N$ הקטן ביותר כך ש-$|a_n-1|<\\varepsilon$ לכל $n>N$ ?",
      "answer": 9,
      "tol": 0,
      "explain": "$|a_n-1|=\\frac{1}{n+1}<0.1\\iff n+1>10\\iff n>9$. לכן $N=9$."
    },
    "recap": "מחשבים את המרחק מהגבול ואז פותרים"
  },
  {
    "id": "C02-Q3",
    "question": "איזו טענה היא ההגדרה של $\\lim_{n\\to\\infty}a_n=L$ ?",
    "options": [
      {
        "id": "a",
        "value": "$\\exists N\\ \\forall\\varepsilon>0\\ \\forall n>N:\\ |a_n-L|<\\varepsilon$"
      },
      {
        "id": "b",
        "value": "$\\exists\\varepsilon>0\\ \\exists N\\ \\forall n>N:\\ |a_n-L|<\\varepsilon$"
      },
      {
        "id": "c",
        "value": "$\\forall\\varepsilon>0\\ \\exists N\\ \\forall n>N:\\ |a_n-L|<\\varepsilon$"
      },
      {
        "id": "d",
        "value": "$\\forall\\varepsilon>0\\ \\forall N\\ \\exists n>N:\\ |a_n-L|<\\varepsilon$"
      }
    ],
    "correctId": "c",
    "explanation": "ה-$N$ נבחר **אחרי** $\\varepsilon$ ותלוי בו, וכל האיברים מ-$N$ ואילך קרובים. אם $N$ נבחר לפני כל $\\varepsilon$, הסדרה הייתה קבועה מ-$N$ והלאה. '$\\exists\\varepsilon$' מתקיים לכל סדרה חסומה. האפשרות האחרונה (אינסוף איברים קרובים) מגדירה גבול חלקי, ו-$(-1)^n$ מקיימת אותה עם $L=1$.",
    "recap": "לכל ε קיים N: הסדר קובע"
  },
  {
    "id": "C02-Q4",
    "question": "מה נכון לגבי $a_n=(-1)^n$ ?",
    "options": [
      {
        "id": "a",
        "value": "חסומה ולא מתכנסת"
      },
      {
        "id": "b",
        "value": "מתכנסת ל-$0$"
      },
      {
        "id": "c",
        "value": "לא חסומה"
      },
      {
        "id": "d",
        "value": "מתכנסת ל-$1$"
      }
    ],
    "correctId": "a",
    "explanation": "כל האיברים הם $1$ או $-1$, ולכן היא חסומה. איברים סמוכים רחוקים זה מזה ב-$2$, ולכן עבור $\\varepsilon=\\frac12$ אין $L$ שכל האיברים מ-$N$ ואילך קרובים אליו: **חסומה ולא מתכנסת**.",
    "recap": "חסומה לא גוררת מתכנסת"
  },
  {
    "id": "C02-Q5",
    "question": "איזו טענה נכונה?",
    "options": [
      {
        "id": "a",
        "value": "כל סדרה חסומה מתכנסת"
      },
      {
        "id": "b",
        "value": "לסדרה מתכנסת יכולים להיות שני גבולות שונים"
      },
      {
        "id": "c",
        "value": "אם $a_n>0$ לכל $n$ ו-$a_n\\to L$, אז $L>0$"
      },
      {
        "id": "d",
        "value": "כל סדרה מתכנסת חסומה"
      }
    ],
    "correctId": "d",
    "explanation": "**סדרה מתכנסת חסומה**: מ-$N$ ואילך האיברים בקטע $(L-1,L+1)$, ולפניו יש רק מספר סופי של איברים. $(-1)^n$ מפריכה את הטענה השנייה. הגבול יחיד. $\\frac1n>0$ שואפת ל-$0$, ולכן במעבר לגבול אי-שוויון חזק הופך לחלש: $L\\ge0$.",
    "recap": "מתכנסת ← חסומה, ובגבול > הופך ל-≥"
  }
],
});
