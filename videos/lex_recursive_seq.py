# -*- coding: utf-8 -*-
"""Lexicon additions for the recursive_seq videos (R01..R08): sequence terms with a letter index.
a_1, a_2 already work (a + a digit index). An index n+1 is read "אֵיי אֶן ועוד אחת" only as one token, so a sum
a_n + 1 in a script always gets its own say= ("אֵיי אֶן, ועוד אחת")."""

TEX_TOKENS = {
    "a_n": "אֵיי אֶן",
    "a_{n+1}": "אֵיי אֶן ועוד אחת",
    "a_{n+2}": "אֵיי אֶן ועוד שתיים",
    "a_k": "אֵיי קֵיי",
    "a_{k+1}": "אֵיי קֵיי ועוד אחת",
    "a_n^2": "אֵיי אֶן בריבוע",
    "L": "אֶל",
    "M": "אֶם",
    r"\dots": "וכן הלאה",
}
