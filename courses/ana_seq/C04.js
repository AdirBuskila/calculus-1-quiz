/* ana_seq course, level 4: מבוא לאנליזה: חסומה כפול אפס וכלל הסנדוויץ' */
COURSE_LEVEL("ana_seq", {
  id: "C04", order: 4, icon: "🥪", title: "מבוא לאנליזה: חסומה כפול אפס וכלל הסנדוויץ'",
  goal: "לחשב גבולות בעזרת 'חסומה כפול שואפת ל-0' ובעזרת כלל הסנדוויץ'.",
  source: "ai-verified",
  lesson: { html: String.raw`
<h3>חסומה כפול שואפת לאפס</h3>
<p>אם $b_n\to0$ ו-$|c_n|\le M$ לכל $n$, אז $b_nc_n\to0$, גם כשל-$c_n$ אין גבול.</p>
<div class="lesson-ex">דוגמה: $\frac{\sin n}{n}=\frac1n\cdot\sin n$. ‏$\frac1n\to0$ ו-$|\sin n|\le1$, ולכן הגבול $0$.</div>
<h3>כלל הסנדוויץ'</h3>
<div class="lesson-rule">🔑 אם $a_n\le b_n\le c_n$ (מ-$N$ מסוים), ו-$a_n\to L$ וגם $c_n\to L$, אז $b_n\to L$.</div>
<div class="lesson-ex">דוגמה: $\sqrt[n]{2^n+3^n}$. האיבר הגדול הוא $3^n$:<br>
$3=\sqrt[n]{3^n}\le\sqrt[n]{2^n+3^n}\le\sqrt[n]{2\cdot3^n}=3\sqrt[n]{2}$.<br>
$\sqrt[n]2\to1$, ולכן שני הצדדים שואפים ל-$3$, והגבול $3$.</div>
<div class="lesson-trap">⚠️ אי אפשר לכתוב $\lim\frac{\sin n}{n}=\lim\sin n\cdot\lim\frac1n$: ל-$\sin n$ אין גבול, וכלל המכפלה דורש ששני הגבולות קיימים.</div>
` },
  questions: [
  {
    "id": "C04-Q1",
    "question": "מהו $\\lim_{n\\to\\infty}\\frac{n\\sin n}{n^2+1}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$1$"
      },
      {
        "id": "b",
        "value": "לא קיים, כי ל-$\\sin n$ אין גבול"
      },
      {
        "id": "c",
        "value": "$\\sin1$"
      },
      {
        "id": "d",
        "value": "$0$"
      }
    ],
    "correctId": "d",
    "explanation": "כותבים $\\frac{n}{n^2+1}\\cdot\\sin n$. הגורם הראשון שואף ל-$0$, והשני חסום ב-$1$. לכן הגבול **$0$**. העובדה שאין גבול ל-$\\sin n$ לא מפריעה, כי לא משתמשים בכלל המכפלה.",
    "recap": "שואפת ל-0 כפול חסומה ← 0"
  },
  {
    "id": "C04-Q2",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{n\\to\\infty}\\sqrt[n]{5^n+4^n}$ ?",
      "answer": 5,
      "tol": 0,
      "explain": "$5\\le\\sqrt[n]{5^n+4^n}\\le\\sqrt[n]{2\\cdot5^n}=5\\sqrt[n]2\\to5$. לפי הסנדוויץ' הגבול $5$: האיבר הגדול קובע."
    },
    "recap": "שורש n-י של סכום: האיבר הגדול קובע"
  },
  {
    "id": "C04-Q3",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{n\\to\\infty}\\sum_{k=1}^{n}\\frac{n}{n^2+k}$ ?",
      "answer": 1,
      "tol": 0,
      "explain": "כל אחד מ-$n$ המחוברים בין $\\frac{n}{n^2+n}$ ל-$\\frac{n}{n^2+1}$. לכן $\\frac{n^2}{n^2+n}\\le\\text{sum}\\le\\frac{n^2}{n^2+1}$, ושני החסמים שואפים ל-$1$."
    },
    "recap": "סכום של n מחוברים: חוסמים בקטן כפול n ובגדול כפול n"
  },
  {
    "bankId": "20A-A-Q2a",
    "recap": "השבר שואף ל-0 ו-cos 2n חסום, ולכן המכפלה שואפת ל-0"
  },
  {
    "id": "C04-Q5",
    "question": "נתון $\\frac{n}{n+1}\\le b_n\\le\\frac{n+2}{n}$ לכל $n$. מה נכון?",
    "options": [
      {
        "id": "a",
        "value": "$b_n\\to2$"
      },
      {
        "id": "b",
        "value": "$b_n\\to1$"
      },
      {
        "id": "c",
        "value": "אי אפשר לדעת אם $b_n$ מתכנסת"
      },
      {
        "id": "d",
        "value": "$b_n$ לא חסומה"
      }
    ],
    "correctId": "b",
    "explanation": "שני החסמים שואפים ל-$1$, ולכן לפי הסנדוויץ' **$b_n\\to1$**. אם החסמים היו שואפים לגבולות שונים, אז באמת לא היה אפשר לדעת.",
    "recap": "סנדוויץ': שני הצדדים לאותו גבול"
  }
],
});
