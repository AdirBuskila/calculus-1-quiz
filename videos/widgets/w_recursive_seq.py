# -*- coding: utf-8 -*-
"""Recursive-sequence widgets for the חדו"א 1 videos (course `recursive_seq`, R01..R08). Every class is prefixed rs-.
Builds on the shared read-only w_investigation (Graph, chip, eqs); nothing here edits it.

Math (exact, sympy):
  terms(f, a1, n)                 [a_1, ..., a_n] for a_{n+1} = f(a_n); f is a python function on sympy numbers
  fixed_points(expr, L)           real solutions of L = f(L) (expr is f(L) as a sympy expression in L)
  dec(v, k=3)                     a short decimal string of a sympy number ("1.75", "2.414")

TermTable(pfx, vals, labels=None)   a horizontal table n | a_n. Column i (1-based) has id {pfx}-c-<i>, hidden.
                                    labels: optional list of HTML strings (TeX allowed) to show instead of decimals.
seq_graph(pfx, vals, yr, ...)       a w_investigation.Graph with the points (n, a_n): ids {pfx}-d-<i>, hidden.
cobweb(G, id, f, a1, steps)         adds the staircase/cobweb path of the iteration to a Graph G (on y = f(x), y = x).
proof(pfx, rows)                    proof lines [(tag, html)] revealed one by one: ids {pfx}-<i>; tag is a short
                                    Hebrew label (בסיס, הנחה, צעד) or "".
"""
import sympy as sp

import w_investigation as w


# ---------------------------------------------------------------- math
def terms(f, a1, n):
    s = [sp.nsimplify(a1)]
    for _ in range(n - 1):
        s.append(sp.simplify(f(s[-1])))
    return s


def fixed_points(expr, L):
    return sorted(sp.solveset(sp.Eq(L, expr), L, sp.S.Reals), key=float)


def dec(v, k=3):
    v = float(v)
    s = f"{v:.{k}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ---------------------------------------------------------------- HTML / SVG
class TermTable:
    def __init__(self, pfx, vals, labels=None, start=1, size=34):
        self.pfx, self.vals, self.start, self.size = pfx, vals, start, size
        self.labels = labels if labels is not None else [f"${dec(v)}$" for v in vals]

    def html(self):
        head = "".join(f'<th id="{self.pfx}-h-{i + self.start}" class="h">$a_{{{i + self.start}}}$</th>'
                       for i in range(len(self.vals)))
        cells = "".join(f'<td id="{self.pfx}-c-{i + self.start}" class="h">{t}</td>'
                        for i, t in enumerate(self.labels))
        return (f'<table class="rs-tab" id="{self.pfx}" dir="ltr" style="font-size:{self.size}px">'
                f'<tr>{head}</tr><tr>{cells}</tr></table>')

    def ids(self, i):
        """the header and the value of term i together"""
        return (f"{self.pfx}-h-{i}", f"{self.pfx}-c-{i}")


def seq_graph(pfx, vals, yr, w_=900, h=420, yticks=None, kind="a", labels=False, n_max=None):
    n_max = n_max or len(vals)
    G = w.Graph(pfx, (0, n_max + 0.6), yr, w=w_, h=h, xname="n", yname="aₙ", yticks=yticks,
                xticks=[(i, str(i)) for i in range(1, n_max + 1)])
    for i, v in enumerate(vals, start=1):
        G.dot(f"{pfx}-d-{i}", i, float(v), w.esc(dec(v, 2)) if labels else None, dx=0, dy=-22, anchor="middle",
              kind=kind)
    return G


def cobweb(G, id_, f, a1, steps, kind="b", hidden=True):
    """the iteration drawn on the plane of y = f(x): up/down to the curve, across to y = x, and again"""
    x = float(a1)
    pts = [(x, 0.0)]
    for _ in range(steps):
        y = float(f(x))
        pts += [(x, y), (y, y)]
        x = y
    d = "M" + " L".join(f"{G.X(px):.1f},{G.Y(py):.1f}" for px, py in pts)
    G.layers["curve"].append(f'<path id="{id_}" class="rs-cob k-{kind}{" h" if hidden else ""}" d="{d}"/>')
    return id_


def proof(pfx, rows, size=32, shown=0):
    out = []
    for i, (tag, body) in enumerate(rows):
        t = f'<span class="rs-tag">{tag}</span>' if tag else '<span class="rs-tag rs-none"></span>'
        out.append(f'<div id="{pfx}-{i}" class="rs-row{"" if i < shown else " h"}">{t}'
                   f'<span class="rs-body">{body}</span></div>')
    return f'<div class="rs-proof" style="font-size:{size}px">{"".join(out)}</div>'
