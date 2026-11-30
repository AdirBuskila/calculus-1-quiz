# -*- coding: utf-8 -*-
"""Integration widgets for the חדו"א 1 videos (course `integration`, N01..N09). Every class is prefixed ig-.
Formulas are $TeX$ (the engine renders them); every element is hidden until shown unless hidden=False.

Math helpers (sympy):
  X                       the sympy symbol x (real)
  is_anti(F, f, var=X)    F' == f (simplify, then a numeric fallback at sample points): every antiderivative on
                          screen is asserted with it

HTML:
  parts(pfx, u, dv, du, v)      the integration-by-parts table: u | dv on top, du | v below.
                                ids {pfx}-u, {pfx}-dv, {pfx}-du, {pfx}-v (cells), {pfx} the frame (always shown)
  subst(pfx, rows)              a substitution box (t = …, dt = …, dx = …): ids {pfx}-0, {pfx}-1, …
  methods(pfx, rows)            a method table, rows (integral, method, reason): ids {pfx}-r{i} (row),
                                {pfx}-m{i} (method chip), {pfx}-w{i} (reason)
  tag(id, html, kind)           a small chip (kind: ok, bad, warn, sub, parts, frac)
"""
import sympy as sp

X = sp.Symbol("x", real=True)
_PTS = [sp.Rational(13, 10), sp.Rational(27, 10), sp.Rational(4, 10), sp.Rational(9, 2), sp.Rational(7, 3)]


def is_anti(F, f, var=X):
    d = sp.diff(F, var) - f
    if sp.simplify(d) == 0:
        return True
    good = 0
    for p in _PTS:
        try:
            v = complex(sp.N(d.subs(var, p), 30))
        except Exception:
            continue
        if abs(v) > 1e-12:
            return False
        good += 1
    return good >= 3


def _h(hidden):
    return " h" if hidden else ""


def parts(pfx, u, dv, du, v, hidden=True, size=36):
    cell = lambda k, lab, tex: (f'<div id="{pfx}-{k}" class="ig-cell{_h(hidden)}"><span class="ig-lab">{lab}</span>'
                                f'<span class="ig-val">{tex}</span></div>')
    return (f'<div id="{pfx}" class="ig-parts" style="font-size:{size}px">' + cell("u", "u", u) + cell("dv", "dv", dv)
            + cell("du", "du", du) + cell("v", "v", v) + "</div>")


def subst(pfx, rows, hidden=True, size=36):
    r = "".join(f'<div id="{pfx}-{i}" class="ig-srow{_h(hidden)}">{t}</div>' for i, t in enumerate(rows))
    return f'<div id="{pfx}" class="ig-sub" style="font-size:{size}px">{r}</div>'


def methods(pfx, rows, hidden=True, size=32):
    o = []
    for i, (integral, method, why) in enumerate(rows):
        o.append(f'<div id="{pfx}-r{i}" class="ig-mrow{_h(hidden)}"><div class="ig-mi">{integral}</div>'
                 f'<div id="{pfx}-m{i}" class="ig-chip ig-mm{_h(hidden)}">{method}</div>'
                 f'<div id="{pfx}-w{i}" class="ig-mw{_h(hidden)}">{why}</div></div>')
    return f'<div id="{pfx}" class="ig-mt" style="font-size:{size}px">' + "".join(o) + "</div>"


def tag(id_, html_, kind="ok", hidden=True):
    return f'<div id="{id_}" class="ig-chip {kind}{_h(hidden)}">{html_}</div>'
