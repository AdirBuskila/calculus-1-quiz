# -*- coding: utf-8 -*-
"""Widgets for the mvt_ineq videos (M01..M09, course "אי-שוויונות עם משפט לגרנז׳"). Classes are prefixed mv-.
Builds on the shared read-only w_investigation.Graph (never edited here).

  secant(g, id, f, a, b, ext, kind)   the chord of y = f(x) through (a, f(a)) and (b, f(b)), drawn on [a-ext, b+ext]
  tangent(g, id, f, c, half, kind)    the tangent line of f at c, drawn on [c-half, c+half]
  slope(f, a, b)                      the chord slope (f(b)-f(a))/(b-a), simplified (sympy)
  proof(pfx, lines)                   numbered proof lines {pfx}-0.. (hidden), each with a ✗ mark {pfx}-x-i and a
                                      ✓ mark {pfx}-v-i; mark = show the mark id
  chain(id, html)                     one centred formula row (an inequality chain), hidden
"""
import sympy as sp

import w_investigation as w

X = w.X


def slope(f, a, b):
    return sp.simplify((f.subs(X, b) - f.subs(X, a)) / (b - a))


def secant(g, id_, f, a, b, ext=0.0, kind="b", hidden=True):
    m = slope(f, a, b)
    line = f.subs(X, a) + m * (X - a)
    return g.fn(id_, line, float(a) - ext, float(b) + ext, n=4, kind=kind, hidden=hidden, width=4)


def tangent(g, id_, f, c, half=1.0, kind="c", hidden=True):
    d = sp.diff(f, X).subs(X, c)
    line = f.subs(X, c) + d * (X - c)
    return g.fn(id_, line, float(c) - half, float(c) + half, n=4, kind=kind, hidden=hidden, width=4)


def proof(pfx, lines, size=30):
    rows = []
    for i, t in enumerate(lines):
        rows.append(f'<div id="{pfx}-{i}" class="mv-line h"><span class="mv-n">{i + 1}</span>'
                    f'<span class="mv-t">{t}</span><b id="{pfx}-x-{i}" class="mv-mk bad h">✗</b>'
                    f'<b id="{pfx}-v-{i}" class="mv-mk ok h">✓</b></div>')
    return f'<div class="mv-proof" style="font-size:{size}px">{"".join(rows)}</div>'


def chain(id_, html_, size=40, hidden=True):
    return f'<div id="{id_}" class="mv-chain{" h" if hidden else ""}" style="font-size:{size}px">{html_}</div>'
