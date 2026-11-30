/* ana_flim course, level 4: מבוא לאנליזה: גבולות 0/0, פירוק וכפל בצמוד */
COURSE_LEVEL("ana_flim", {
  id: "C04", order: 4, icon: "🧮", title: "מבוא לאנליזה: גבולות 0/0, פירוק וכפל בצמוד",
  goal: "לחשב גבולות מצורה 0/0 בעזרת פירוק לגורמים וכפל בצמוד.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>פונקציות אלמנטריות (פולינומים, שורשים, $\sin$, $e^x$, $\ln$ וצירופים שלהם) רציפות בתחום ההגדרה. לכן כשהצבה ישירה נותנת מספר, זה הגבול.</p>
<h3>צורה $\frac00$</h3>
<ul>
<li><b>פירוק לגורמים</b>: אם המונה והמכנה מתאפסים ב-$a$, לשניהם יש גורם $(x-a)$. מצמצמים אותו ומציבים.</li>
<li><b>כפל בצמוד</b>: כשיש הפרש שורשים, כופלים ב-$\sqrt{A}+\sqrt{B}$ ומשתמשים ב-$(\sqrt A-\sqrt B)(\sqrt A+\sqrt B)=A-B$.</li>
</ul>
<div class="lesson-ex">דוגמה: $\lim_{x\to3}\frac{x^2-5x+6}{x^2-9}=\lim_{x\to3}\frac{(x-3)(x-2)}{(x-3)(x+3)}=\frac{1}{6}$.</div>
<div class="lesson-ex">דוגמה: $\lim_{x\to0}\frac{\sqrt{x+1}-1}{x}=\lim_{x\to0}\frac{x}{x\left(\sqrt{x+1}+1\right)}=\frac12$.</div>
<div class="lesson-trap">⚠️ $\frac{c}{0}$ עם $c\ne0$ אינה צורה לא מוגדרת: הגבולות החד-צדדיים אינסופיים, ובודקים סימן מכל צד.</div>
` },
  questions: [
  {
    "id": "C04-Q1",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to2}\\frac{x^2-4}{x^2-3x+2}$ ?",
      "answer": 4,
      "tol": 0,
      "explain": "$\\frac{(x-2)(x+2)}{(x-2)(x-1)}=\\frac{x+2}{x-1}\\to\\frac41=4$."
    },
    "recap": "פירוק: הגורם x−a מצטמצם"
  },
  {
    "id": "C04-Q2",
    "step": {
      "type": "numeric",
      "prompt": "מהו $\\lim_{x\\to4}\\frac{\\sqrt x-2}{x-4}$ ?",
      "answer": 0.25,
      "tol": 0,
      "explain": "$x-4=(\\sqrt x-2)(\\sqrt x+2)$, ולכן השבר הוא $\\frac{1}{\\sqrt x+2}\\to\\frac14=0.25$."
    },
    "recap": "x−4 הוא הפרש ריבועים של √x ו-2"
  },
  {
    "id": "C04-Q3",
    "question": "מהו $\\lim_{x\\to1}\\frac{x^3-1}{x-1}$ ?",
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
        "value": "לא קיים"
      },
      {
        "id": "d",
        "value": "$3$"
      }
    ],
    "correctId": "d",
    "explanation": "$x^3-1=(x-1)(x^2+x+1)$, ולכן השבר הוא $x^2+x+1\\to$ **$3$**.",
    "recap": "הפרש חזקות שלישיות"
  },
  {
    "bankId": "20B-C-Q4b",
    "recap": "0/0 עם הפרש שורשים: כפל בצמוד, צמצום x−2 ← 1/8"
  },
  {
    "bankId": "25B-B-Q4a",
    "recap": "צמוד במונה וגם במכנה, צמצום 2−x ← 3"
  },
  {
    "id": "C04-Q6",
    "question": "מהו $\\lim_{x\\to2}\\frac{x+2}{x-2}$ ?",
    "options": [
      {
        "id": "a",
        "value": "$0$"
      },
      {
        "id": "b",
        "value": "לא קיים: משמאל $-\\infty$ ומימין $+\\infty$"
      },
      {
        "id": "c",
        "value": "$1$"
      },
      {
        "id": "d",
        "value": "$+\\infty$"
      }
    ],
    "correctId": "b",
    "explanation": "זו צורה $\\frac40$, לא $\\frac00$. משמאל המכנה שלילי וקטן: $-\\infty$. מימין: $+\\infty$. הגבולות החד-צדדיים שונים, ולכן **הגבול לא קיים**.",
    "recap": "c/0: בודקים סימן מכל צד"
  }
],
});
