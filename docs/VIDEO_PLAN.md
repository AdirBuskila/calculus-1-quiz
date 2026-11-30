# Video plan: חדו"א 1

One video per guided level (4-6 min, presenter Shosh). Video id = course letter + level number
(I03 = investigation/C03). Boss levels become 2-3-question exam walkthroughs of questions the boss quiz does not use.
Rules: `course-factory/docs/video-agent-brief.md`. Every anchor id below is in questions.json and NOT in
`app_config.quiz_ids()` (asserted when this file was generated). Anchors and examples are candidates: the course agent
re-checks them against ALL of its course's level `questions` (steps included) for content twins and may switch to an
original "בסגנון מבחן". Within one course, do not reuse an anchor another level of the course already uses.

Quiz ids (never solved in a video): 20B-C-Q4a, 22B-A-Q2a, 23B-B-Q1, 23B-B-Q2b, 23B-B-Q4a, 24A-A-Q2b, 24A-A-Q3b, 24A-A-Q6a, 24A-B-Q1, 24A-B-Q2b, 24A-B-Q5a, 24B-A-Q1, 24B-A-Q2a, 24B-A-Q2b, 24B-A-Q5a, 24B-B-Q1, 24B-B-Q2b.

Known content twins to avoid: 22A-B-Q1 (= 24B-B-Q1, boss), 20A-A-Q1 (= 23B-B-Q1, boss), 25B-B-Q1 (close to the I01 quiz
$xe^{1/(x-3)}$), 23S-C-Q1 (close to the C07 quiz $xe^{-x^2/2}$), 18B-A-Q1 (close to the boss $x^3/(x^2-1)$),
23S-C-Q2a (= the R01/R04 quiz $\frac{a_n}2+1$), 25B-B-Q2a (the boss's $\sqrt{20+a_n}$), 22A-A-Q2b (= N08 quiz
$x\arctan x^2$), 23B-B-Q2a (= N08 quiz $\frac{1}{2+\cos x}$), and 17B-A-Q4a, 22A-B-Q5a, 25B-B-Q5a, 21A-B-Q5a,
24B-B-Q6a, 22A-A-Q5a, 22B-B-Q3a (the mvt_ineq level quizzes quote them).

## 📈 חקירת פונקציה (`investigation`, letter I)

| video | level | title | goal | boss | worked examples (plan) | exam anchor |
|---|---|---|---|---|---|---|
| I01 | C01 | תחום הגדרה וחיתוכים | למצוא את תחום ההגדרה של פונקציה ואת נקודות החיתוך שלה עם הצירים, בלי להכניס נקודה שמחוץ לתחום. |  | $\frac{x+2}{x^2-4x}$ (two zeros of the denominator; x-intercept $(-2,0)$; no y-intercept); $\sqrt{x+1}\,\ln(3-x)$ (root and ln together; intercepts at $x=-1$ and $x=2$) | 23A-B-Q1 parts א-ב: $\frac{\ln x-1}{\ln x}$, domain $x>0,\ x\neq1$, only $(e,0)$, no y-intercept |
| I02 | C02 | נגזרת ראשונה: עלייה וירידה | לגזור, לפרק לגורמים ולבנות טבלת סימנים כדי לקבוע באילו קטעים הפונקציה עולה ובאילו יורדת. |  | $x^3-12x$ (sign table); $\frac{x^2+3}{x-1}$ (an undefined point inside the table) | 17B-A-Q1 increase/decrease of $\left(\frac{x-2}{x-1}\right)^2$ |
| I03 | C03 | נקודות קיצון | לסווג נקודה קריטית כמקסימום, מינימום או כלום, ולחשב את ערך ה-y שלה. |  | $x^4-4x^3$ (a critical point that is not an extremum); $(x-1)e^{-x}$ | 20B-A-Q1 extrema of $\frac{e^{2x}}{x}$ (min at $x=\frac12$; $x=0$ outside the domain) |
| I04 | C04 | קמירות ונקודות פיתול | לקבוע לפי סימן הנגזרת השנייה לאן הגרף מתעקל, ולזהות נקודת פיתול אמיתית. |  | $x^3-6x^2+1$ (one inflection); $x^4-6x^2$ (two) | 19B-A-Q1 convexity of $\frac{2x^2}{x^2-1}$: the sign changes at $\pm1$ but no inflection (outside the domain) |
| I05 | C05 | אסימפטוטות אנכיות ואופקיות | לחשב גבולות חד-צדדיים ולקבוע איפה יש אסימפטוטה אנכית ואיפה אופקית, בכל צד בנפרד. |  | $\frac{x+1}{x-2}$ (vertical + horizontal); $xe^{-x}$ (horizontal on one side only) | 19A-A-Q1 asymptotes of $\frac{e^{-x}}{1-x}$ |
| I06 | C06 | אסימפטוטה משופעת | לחשב a ו-b לכל צד בנפרד, בחילוק פולינומים או בגבול עם אקספוננט, ולקבוע אם יש אסימפטוטה משופעת. |  | $\frac{x^2-3x}{x+1}$ (polynomial division); $\sqrt{x^2+2x}$ (a different slant asymptote on each side) | 20B-C-Q1 slant asymptote of $\frac{x^3}{2(x+1)^2}$: $y=\frac x2-1$ |
| I07 | C07 | חקירה מלאה: פונקציה עם אקספוננט | להריץ את כל רשימת החקירה על פונקציה עם אקספוננט, כולל סימטריה, שלוש נקודות פיתול ואסימפטוטה אופקית. |  | full investigation of $(x+1)e^{-x}$ (no symmetry, horizontal on one side) | 24A-A-Q1 investigation of $\frac{e^x}{x^2}$ (no intercepts, vertical at 0, horizontal at $-\infty$) |
| I08 | C08 | חקירה מלאה: פונקציה רציונלית | לחלק פולינומים ולהריץ את כל רשימת החקירה על פונקציה רציונלית עם אסימפטוטה אנכית ומשופעת. |  | full investigation of $\frac{x^2+3}{x+1}$ | 17A-A-Q1 investigation of $\frac{4x^2-2x-1}{x-1}$ (slant $y=4x+2$) |
| I09 | C09 | מבחן מסכם: חקירות מהמבחנים | לפתור ארבע חקירות מלאות מהמבחנים, ברצף, בלי להחמיץ סעיף. | ✔ | 2-3 exam investigations, part by part | 21B-B-Q1 $\left(\frac{x+2}{x+1}\right)^2$; 21A-B-Q1 $\frac{x^4}{x^3-1}$ |

## 🔁 סדרות רקורסיביות והתכנסות (`recursive_seq`, letter R)

| video | level | title | goal | boss | worked examples (plan) | exam anchor |
|---|---|---|---|---|---|---|
| R01 | C01 | מחשבים איברים וקוראים את הסדרה | לחשב כמה איברים של סדרה רקורסיבית ולנחש מהם אם היא עולה, יורדת או מתנודדת. |  | $a_1=2,\ a_{n+1}=\frac{a_n+6}{2}$ (increasing); $a_1=1,\ a_{n+1}=3-a_n$ (oscillating) | 17A-A-Q2a: first terms of $a_{n+1}=\frac{a_n}{3}+3$ and the guess (not the proof) |
| R02 | C02 | נקודת שבת: הגבול המועמד | למצוא מהכלל הרקורסיבי את הערכים שהגבול יכול לקבל, ולבחור ביניהם. |  | $a_{n+1}=\sqrt{3a_n+4}$ (fixed points $4$, $-1$); $a_{n+1}=a_n^2$ (two fixed points, depends on $a_1$) | 17B-A-Q2 fixed points of $2-\frac{1}{2+a_n}$: $\pm\sqrt3$, pick $\sqrt3$ |
| R03 | C03 | חסימה באינדוקציה | להוכיח באינדוקציה שסדרה רקורסיבית חסומה, ולבחור חסם שמתאים גם לאיבר הראשון. |  | $a_1=1,\ a_{n+1}=\sqrt{6+a_n}$ bounded by $3$; a bound that fails at the first term | 18B-A-Q2 the bound $a_n>1$ of $\frac{3a_n}{2a_n+1}$ |
| R04 | C04 | מונוטוניות: עולה או יורדת | להוכיח שסדרה רקורסיבית עולה או יורדת, בשתי שיטות: הפרש ואינדוקציה. |  | $a_{n+1}=\frac{a_n+6}{2}$ by the difference; $\sqrt{6+a_n}$ by induction | 22B-B-Q2a monotonicity of $\frac{2a_n}{a_n+3}$ (decreasing to 0) |
| R05 | C05 | ההוכחה המלאה: סדרות שורש | להרכיב הוכחת התכנסות שלמה לסדרה עם שורש ולבחור את הגבול הנכון. |  | full proof for $a_1=1,\ a_{n+1}=\sqrt{3a_n+4}$ | 19B-A-Q2a $\sqrt{5a_n-6},\ a_1=4$ (two fixed points: 2 and 3) |
| R06 | C06 | רקורסיה עם שבר | להוכיח חסימה ומונוטוניות לסדרה מהצורה מונה קבוע חלקי (קבוע פחות איבר), בלי לטעות בכיוון אי-השוויון. |  | $a_1=0,\ a_{n+1}=\frac{3}{4-a_n}$ (fixed points 1 and 3) | 20B-A-Q2a $3-\frac{2}{a_n},\ a_1=\frac32$ |
| R07 | C07 | ממוצע חשבוני ושורש: אי-שוויון הממוצעים | להוכיח התכנסות לסדרה מהצורה חצי של (איבר ועוד קבוע חלקי איבר) בעזרת אי-שוויון הממוצעים, ולטפל נכון בחסם שמתחיל רק מ-$n=2$. |  | $a_1=1,\ a_{n+1}=\frac12\left(a_n+\frac{3}{a_n}\right)$ | 23A-B-Q2b $\frac12\left(a_n+\frac{7}{a_n}\right),\ a_1=3$ |
| R08 | C08 | בוס: שאלות מבחן אמיתיות | להוכיח התכנסות וחישוב גבול של סדרות רקורסיביות מהמבחנים, מההתחלה ועד הסוף. | ✔ | 2-3 full exam proofs | 22A-B-Q2a $\frac12\left(a_n+\frac5{a_n}\right)$; 22B-A-Q2b (parameters); 17A-A-Q2a (the proof) |

## ∫ בחירת שיטת אינטגרציה (`integration`, letter N)

| video | level | title | goal | boss | worked examples (plan) | exam anchor |
|---|---|---|---|---|---|---|
| N01 | C01 | הטבלה ופנימית לינארית | לפתור אינטגרלים שהם שורה בטבלה, כולל פנימית לינארית ומונה שהוא נגזרת המכנה. |  | $\int\sin(4x-1)\,dx$; $\int\frac{e^x}{e^x+2}\,dx$ | 23B-B-Q5b $\int\frac{e^{-x}-e^x}{e^{-x}+e^x}dx$ (numerator = minus the denominator's derivative) |
| N02 | C02 | הצבה: פנימית ונגזרתה | לזהות פונקציה פנימית שנגזרתה מופיעה באינטגרנד, ולבצע את ההצבה בלי להשאיר x. |  | $\int x^2\sqrt{x^3+1}\,dx$; $\int\frac{e^{\tan x}}{\cos^2x}dx$ | 24B-B-Q5b $\int x\cos(x^2)dx$ |
| N03 | C03 | בחלקים: פולינום כפול eˣ, sin, cos | לבחור u כפולינום ולפתור אינטגרל מכפלה בסיבוב אחד או בשניים. |  | $\int(x+2)e^{3x}dx$; $\int x^2\sin x\,dx$ (two rounds) | original בסגנון מבחן (the bank's only poly x trig integral is in the N09 boss quiz) |
| N04 | C04 | בחלקים: ln ו-arctan | לזהות ש-ln ו-arctan הם תמיד u, ולפתור אינטגרלים שבהם הם לבדם או כפולים בפולינום. |  | $\int x^2\ln x\,dx$; $\int\ln(x^2+1)dx$ | 21A-B-Q3b $\int(x+1)\arctan x\,dx$ (not 25B-B-Q2b too: same pattern) |
| N05 | C05 | שברים: חלוקה ושברים חלקיים | לבדוק דרגות, לחלק כשצריך, ולפרק מכנה עם גורמים לינאריים לשברים חלקיים. |  | $\int\frac{x+4}{x^2+x-2}dx$; $\int\frac{x^2}{x-2}dx$ (division) | 20B-C-Q2b $\int\frac{x^3+2x+5}{x^2-1}dx$ (the C05/C07 quiz asks only the first step of $\frac{x^3+2}{x^2-1}$: different numerator, but check) |
| N06 | C06 | מכנה ריבועי, גורם כפול והשלמה לריבוע | להשלים לריבוע כש-Δ שלילית, לפרק מונה מעל ריבועי, ולכתוב צורת פירוק נכונה לגורם כפול. |  | $\int\frac{dx}{x^2+6x+13}$; $\int\frac{dx}{(x-1)^2(x+1)}$ | 22B-B-Q6a $\int\frac{dx}{(x+1)(x^2+4x+5)}$ |
| N07 | C07 | איזו שיטה? בחירה בין הצבה, חלקים ושברים | להסתכל על אינטגרל ולבחור שיטה אחת נכונה, ולדעת למה האחרות נכשלות. |  | three short integrals: a method for each and why the others fail | 20B-A-Q4b (substitution) + 19B-A-Q3b $\int\arcsin x$ (parts) |
| N08 | C08 | הצבות מיוחדות: eˣ, √x, טריגונומטריה | להחליף $e^x$, שורש או $\tan(x/2)$ כך שהאינטגרל יהפוך לרציונלי, ולהמשיך עד הסוף. |  | $\int\frac{dx}{1+\sqrt x}$; $\int\frac{e^{2x}}{e^x+1}dx$ | 20A-A-Q5b (fourth root) or 22B-B-Q2b ($\tan\frac x2$). Not 23B-B-Q2a: twin of a C08 quiz item |
| N09 | C09 | מבחן מסכם: אינטגרלים ממבחנים | לבחור שיטה ולהשלים חמישה אינטגרלים אמיתיים מהמבחנים, כל אחד בשיטה אחרת. | ✔ | 2-3 exam integrals: choose the method, then solve | 17A-A-Q5b; 18B-A-Q5b; 23A-B-Q3b |

## ⚖️ אי-שוויונות עם משפט לגרנז׳ (`mvt_ineq`, letter M)

| video | level | title | goal | boss | worked examples (plan) | exam anchor |
|---|---|---|---|---|---|---|
| M01 | C01 | משפט לגרנז' ותנאיו | לנסח את משפט לגרנז' ורול, לבדוק מתי הם חלים, ולמצוא את הנקודה $c$ במקרים פשוטים. |  | $x^2$ on $[1,3]$ (find $c$); $\sqrt[3]{x}$ on $[-1,1]$ (a failed condition) | 21A-B-Q4a: for a quadratic, $c$ is the midpoint |
| M02 | C02 | לחסום את f'(c) | לחסום את $f'(c)$ לפי מיקום $c$ בקטע, ולהכפיל בחזרה בארך הקטע. |  | $\ln(1+x)$ once the interval is known; $\sqrt{x}$ on $[4,4+h]$ | original בסגנון מבחן |
| M03 | C03 | בחירת הפונקציה והקטע | לבחור פונקציה וקטע כך שהמנה של לגרנז' תהיה הביטוי שבאמצע האי-שוויון, ושהתנאים יתקיימו. |  | $e^x-1$ vs $x$; $\arctan$ on $[0,x]$ | 19A-A-Q2b $1\le\frac{b\ln b-a\ln a}{b-a}\le2$ ($f=x\ln x$) |
| M04 | C04 | שני קצוות חופשיים: a ו-b | להפעיל לגרנז' בקטע $[a,b]$ כללי, ולהחליט איזה קצה נותן את החסם התחתון ואיזה את העליון. |  | $\sqrt b-\sqrt a$ with two free endpoints; $e^b-e^a$ | 18B-A-Q5a $3e<\frac{be^{b^2}-ae^{a^2}}{b-a}<9e^4$ |
| M05 | C05 | חסם על |f'|: אי-שוויונות מהצורה |f(b)−f(a)| ≤ M|b−a| | למצוא חסם על $|f'|$ בכל התחום ולהסיק ממנו אי-שוויון בין שני ערכים כלשהם של הפונקציה. |  | $|\sin b-\sin a|\le|b-a|$; $|\arctan b-\arctan a|\le|b-a|$ | original בסגנון מבחן (25B-B-Q5a is quoted by the C03/C05 quizzes) |
| M06 | C06 | פונקציית עזר ומונוטוניות | להפוך אי-שוויון לשאלה על סימן של פונקציית עזר, ולהכריע בין מונוטוניות לקיצון. |  | $x-\frac{x^3}{6}<\sin x$ by monotonicity; an inequality settled by an extremum | 23A-B-Q4a $(x+2)\sqrt{4-x^2}\le3\sqrt3$ (auxiliary function, absolute max) |
| M07 | C07 | רול ושורשים | להשתמש ברול כדי להוכיח שלמשוואה יש פתרון ולספור כמה פתרונות יש לה. |  | $x^3+3x-1=0$ has exactly one root; counting roots with Rolle | original בסגנון מבחן (21A-B-Q5a is the C07-Q1 twin) |
| M08 | C08 | בונים הוכחה: סדר ובאגים | לסדר הוכחה מלאה של אי-שוויון עם לגרנז' ולאתר שורה שגויה בהוכחה. |  | one full proof, then find the wrong line in another | original בסגנון מבחן |
| M09 | C09 | מבחן מסכם: הוכחות אי-שוויון מהמבחנים | להוכיח ארבעה אי-שוויונות מהמבחנים, בחירת שיטה מתאימה בכל פעם. | ✔ | 2-3 exam proofs | 21A-B-Q4a if M01 did not use it, 23A-B-Q4a if M06 did not, otherwise originals |
