# -*- coding: utf-8 -*-
"""Function-investigation widgets for the חדו"א 1 videos (course `investigation`, I01..I09). Every class is prefixed iv-.
Other courses of this app may import it too (a graph of y = f(x) is useful everywhere).

Math (sympy, so every number on screen is computed):
  X                               the sympy symbol x (real)
  domain(f)                       the real domain of f as a sympy set (continuous_domain over the reals)
  zeros(f)                        the real zeros of f that lie in its domain, sorted
  zeros_raw(expr)                 the real solutions of expr = 0 with no domain check (to show the trap)
  num(f)                          a float function of f for plotting: None where f is undefined or not real

Graph(pfx, xr, yr, w, h, ...)     an SVG plane for y = f(x). The two axes may have different scales (a function graph
                                  rarely fits a square). Methods (every element hidden unless hidden=False):
    fn(id, f, a, b, dash=False)        the graph of f on [a, b] (dash: a dashed line, e.g. a slant asymptote): undefined points and jumps break the curve, values
                                       outside yr are clipped (so a vertical asymptote does not draw a wall)
    vline(id, x, label)                a dashed vertical line (asymptote / excluded x)
    hline(id, y, label)                a dashed horizontal line
    dot(id, x, y, text, hollow=False)  a point; hollow = a point NOT on the graph (open circle)
    label(id, x, y, text)              plain text with unicode (√, ², ≠), never TeX
    band(id, a, b)                     a soft vertical band over a <= x <= b (where the function lives)
  Graph.svg() returns the markup. kind = a (sky), b (amber), c (pink), d (violet), ok (green), bad (red), ink.

NumLine(pfx, lo, hi, ticks, w)    a number line for a domain: shaded intervals, open / closed endpoints, crosses.
    seg(id, a, b, kind)                a shaded piece from a to b (a = None: from the left edge, b = None: to the right)
    end(id, x, closed, kind)           an endpoint: closed (filled, belongs) or open (hollow, does not)
    cross(id, x)                       an excluded point marked with ✕ above it
    tag(id, x, text)                   a short label under the line
  NumLine.svg()

HTML helpers: eqs(pfx, lines) a column of formulas revealed one by one ({pfx}-0, {pfx}-1, …), stem(qid, html),
chip(id, html, kind).
SignTable(pfx, points, rows).html() a sign table; signs(expr, pts) computes one row (sympy-checked).
"""
import html as _html
import math
import re

import sympy as sp

X = sp.Symbol("x", real=True)


# ---------------------------------------------------------------- sympy
def domain(f):
    from sympy.calculus.util import continuous_domain
    return continuous_domain(f, X, sp.S.Reals)


def zeros_raw(expr):
    return sorted(sp.solveset(sp.Eq(expr, 0), X, sp.S.Reals), key=float)


def zeros(f):
    D = domain(f)
    sols = sp.solveset(sp.Eq(f, 0), X, D)
    return sorted((s for s in sols if D.contains(s) == sp.true), key=float)


def num(f):
    g = sp.lambdify(X, f, "mpmath")

    def h(x):
        try:
            v = complex(g(x))
        except (ZeroDivisionError, ValueError, TypeError, OverflowError):
            return None
        if abs(v.imag) > 1e-12 or math.isnan(v.real) or math.isinf(v.real):
            return None
        return v.real
    return h


# ---------------------------------------------------------------- SVG helpers
def esc(s):
    return _html.escape(s, quote=True)


def _f(v):
    return f"{v:.1f}"


def _h(hidden):
    return " h" if hidden else ""


class Graph:
    def __init__(self, pfx, xr, yr, w=900, h=560, xticks=None, yticks=None, xname="x", yname="y", pad=40, grid=True):
        (x0, x1), (y0, y1) = xr, yr
        self.pfx, self.xr, self.yr, self.pad = pfx, xr, yr, pad
        self.kx = (w - 2 * pad) / (x1 - x0)
        self.ky = (h - 2 * pad) / (y1 - y0)
        self.w, self.h = w, h
        self.layers = {"band": [], "line": [], "curve": [], "dot": [], "label": []}
        rng = lambda a, b: [(i, str(i)) for i in range(math.ceil(a), math.floor(b) + 1) if i != 0]
        self.xticks = xticks if xticks is not None else rng(x0, x1)
        self.yticks = yticks if yticks is not None else rng(y0, y1)
        self.xname, self.yname, self.grid = xname, yname, grid

    def X(self, x):
        return self.pad + (x - self.xr[0]) * self.kx

    def Y(self, y):
        return self.pad + (self.yr[1] - y) * self.ky

    # -- elements
    def fn(self, id_, f, a, b, n=600, kind="a", hidden=True, width=None, dash=False):
        """f: a sympy expression in X, or a python float function returning None where undefined"""
        g = num(f) if isinstance(f, sp.Basic) else f
        y0, y1 = self.yr
        lo, hi = y0 - (y1 - y0) * 0.02, y1 + (y1 - y0) * 0.02
        segs, cur, prev = [], [], None
        for i in range(n + 1):
            x = a + (b - a) * i / n
            y = g(x)
            if y is None:
                if cur:
                    segs.append(cur)
                cur, prev = [], None
                continue
            inside = lo <= y <= hi
            if prev is not None:
                px, py = prev
                p_in = lo <= py <= hi
                if p_in and not inside:                 # leaving the frame: end at the edge
                    yb = hi if y > hi else lo
                    cur.append((px + (x - px) * (yb - py) / (y - py), yb))
                    segs.append(cur)
                    cur = []
                elif not p_in and inside:               # entering: start at the edge (unless it is a jump)
                    yb = hi if py > hi else lo
                    if abs(y - yb) < (y1 - y0) * 0.5:
                        cur = [(px + (x - px) * (yb - py) / (y - py), yb)]
            if inside:
                cur.append((x, y))
            prev = (x, y)
        if cur:
            segs.append(cur)
        d = " ".join("M" + " L".join(f"{_f(self.X(x))},{_f(self.Y(y))}" for x, y in s) for s in segs if len(s) > 1)
        st = f' style="stroke-width:{width}"' if width else ""
        dc = " iv-dash" if dash else ""
        self.layers["curve"].append(f'<path id="{id_}" class="iv-cv{dc} k-{kind}{_h(hidden)}" d="{d}"{st}/>')
        return id_

    def vline(self, id_, x, label=None, kind="bad", hidden=True, ly=None):
        y0, y1 = self.yr
        t = ""
        if label:
            t = (f'<text class="iv-lb k-{kind}" x="{_f(self.X(x) + 10)}" y="{_f(self.Y(ly if ly is not None else y1) + 30)}">'
                 f'{esc(label)}</text>')
        self.layers["line"].append(f'<g id="{id_}" class="{_h(hidden).strip()}"><line class="iv-dl k-{kind}" '
                                   f'x1="{_f(self.X(x))}" x2="{_f(self.X(x))}" y1="{_f(self.Y(y0))}" y2="{_f(self.Y(y1))}"/>'
                                   f'{t}</g>')
        return id_

    def hline(self, id_, y, label=None, kind="d", hidden=True, lx=None):
        x0, x1 = self.xr
        t = ""
        if label:
            t = (f'<text class="iv-lb k-{kind}" x="{_f(self.X(lx if lx is not None else x0) + 8)}" y="{_f(self.Y(y) - 12)}">'
                 f'{esc(label)}</text>')
        self.layers["line"].append(f'<g id="{id_}" class="{_h(hidden).strip()}"><line class="iv-dl k-{kind}" '
                                   f'x1="{_f(self.X(x0))}" x2="{_f(self.X(x1))}" y1="{_f(self.Y(y))}" y2="{_f(self.Y(y))}"/>'
                                   f'{t}</g>')
        return id_

    def band(self, id_, a, b, kind="ok", hidden=True):
        y0, y1 = self.yr
        a = self.xr[0] if a is None else a
        b = self.xr[1] if b is None else b
        self.layers["band"].append(f'<rect id="{id_}" class="iv-band k-{kind}{_h(hidden)}" x="{_f(self.X(a))}" '
                                   f'y="{_f(self.Y(y1))}" width="{_f(self.X(b) - self.X(a))}" '
                                   f'height="{_f(self.Y(y0) - self.Y(y1))}"/>')
        return id_

    def dot(self, id_, x, y, text=None, dx=14, dy=-16, anchor="start", hidden=True, kind="ink", hollow=False):
        px, py = self.X(x), self.Y(y)
        t = (f'<text class="iv-pt k-{kind}" x="{_f(px + dx)}" y="{_f(py + dy)}" text-anchor="{anchor}">{esc(text)}</text>'
             if text else "")
        cls = "iv-hole" if hollow else f"iv-dot k-{kind}"
        self.layers["dot"].append(f'<g id="{id_}" class="{_h(hidden).strip()}">'
                                  f'<circle class="{cls}" cx="{_f(px)}" cy="{_f(py)}" r="9"/>{t}</g>')
        return id_

    def label(self, id_, x, y, text, kind="ink", anchor="start", hidden=True, size=None):
        st = f' style="font-size:{size}px"' if size else ""
        self.layers["label"].append(f'<text id="{id_}" class="iv-lb k-{kind}{_h(hidden)}" x="{_f(self.X(x))}" '
                                    f'y="{_f(self.Y(y))}" text-anchor="{anchor}"{st}>{esc(text)}</text>')
        return id_

    # -- the frame
    def _axes(self):
        (x0, x1), (y0, y1) = self.xr, self.yr
        ax_y = min(max(0, y0), y1)
        ax_x = min(max(0, x0), x1)
        o = []
        if self.grid:
            for v, _ in self.xticks:
                o.append(f'<line class="iv-grid" x1="{_f(self.X(v))}" x2="{_f(self.X(v))}" y1="{_f(self.Y(y0))}" '
                         f'y2="{_f(self.Y(y1))}"/>')
            for v, _ in self.yticks:
                o.append(f'<line class="iv-grid" y1="{_f(self.Y(v))}" y2="{_f(self.Y(v))}" x1="{_f(self.X(x0))}" '
                         f'x2="{_f(self.X(x1))}"/>')
        m = f"{self.pfx}-ah"
        o.append(f'<defs><marker id="{m}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" '
                 f'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#9aa0cf"/></marker></defs>')
        o.append(f'<line class="iv-ax" x1="{_f(self.X(x0) - 10)}" x2="{_f(self.X(x1) + 18)}" y1="{_f(self.Y(ax_y))}" '
                 f'y2="{_f(self.Y(ax_y))}" marker-end="url(#{m})"/>')
        o.append(f'<line class="iv-ax" y1="{_f(self.Y(y0) + 10)}" y2="{_f(self.Y(y1) - 18)}" x1="{_f(self.X(ax_x))}" '
                 f'x2="{_f(self.X(ax_x))}" marker-end="url(#{m})"/>')
        o.append(f'<text class="iv-an" x="{_f(self.X(x1) + 24)}" y="{_f(self.Y(ax_y) + 9)}">{esc(self.xname)}</text>')
        o.append(f'<text class="iv-an" x="{_f(self.X(ax_x))}" y="{_f(self.Y(y1) - 28)}" text-anchor="middle">'
                 f'{esc(self.yname)}</text>')
        for v, t in self.xticks:
            o.append(f'<line class="iv-tk" x1="{_f(self.X(v))}" x2="{_f(self.X(v))}" y1="{_f(self.Y(ax_y) - 6)}" '
                     f'y2="{_f(self.Y(ax_y) + 6)}"/><text class="iv-tl" x="{_f(self.X(v))}" y="{_f(self.Y(ax_y) + 32)}" '
                     f'text-anchor="middle">{esc(t)}</text>')
        for v, t in self.yticks:
            o.append(f'<line class="iv-tk" y1="{_f(self.Y(v))}" y2="{_f(self.Y(v))}" x1="{_f(self.X(ax_x) - 6)}" '
                     f'x2="{_f(self.X(ax_x) + 6)}"/><text class="iv-tl" x="{_f(self.X(ax_x) - 12)}" '
                     f'y="{_f(self.Y(v) + 9)}" text-anchor="end">{esc(t)}</text>')
        return o

    def svg(self, scale=1.0):
        body = self._axes()
        for k in ("band", "line", "curve", "dot", "label"):
            body += self.layers[k]
        W, H = self.w + 80, self.h + 70
        return (f'<svg class="iv-plot" id="{self.pfx}" viewBox="-30 -50 {W} {H}" width="{W * scale:.0f}" '
                f'height="{H * scale:.0f}" direction="ltr">' + "".join(body) + "</svg>")


class NumLine:
    def __init__(self, pfx, lo, hi, ticks, w=900, h=150, pad=50):
        self.pfx, self.lo, self.hi, self.w, self.h, self.pad = pfx, lo, hi, w, h, pad
        self.k = (w - 2 * pad) / (hi - lo)
        self.ticks = ticks
        self.y = 62
        self.layers = {"seg": [], "mark": []}

    def X(self, x):
        return self.pad + (x - self.lo) * self.k

    def seg(self, id_, a, b, kind="ok", hidden=True):
        xa = self.X(a) if a is not None else 4
        xb = self.X(b) if b is not None else self.w - 4
        self.layers["seg"].append(f'<rect id="{id_}" class="iv-seg k-{kind}{_h(hidden)}" x="{_f(xa)}" '
                                  f'y="{_f(self.y - 9)}" width="{_f(xb - xa)}" height="18" rx="9"/>')
        return id_

    def end(self, id_, x, closed, kind="ok", hidden=True):
        cls = f"iv-dot k-{kind}" if closed else "iv-hole"
        self.layers["mark"].append(f'<circle id="{id_}" class="{cls}{_h(hidden)}" cx="{_f(self.X(x))}" cy="{self.y}" r="12"/>')
        return id_

    def cross(self, id_, x, hidden=True):
        self.layers["mark"].append(f'<g id="{id_}" class="{_h(hidden).strip()}"><circle class="iv-hole" '
                                   f'cx="{_f(self.X(x))}" cy="{self.y}" r="12"/><text class="iv-x" x="{_f(self.X(x))}" '
                                   f'y="{self.y - 26}" text-anchor="middle">✕</text></g>')
        return id_

    def tag(self, id_, x, text, kind="ink", hidden=True):
        self.layers["mark"].append(f'<text id="{id_}" class="iv-lb k-{kind}{_h(hidden)}" x="{_f(self.X(x))}" '
                                   f'y="{self.y - 28}" text-anchor="middle">{esc(text)}</text>')
        return id_

    def svg(self):
        m = f"{self.pfx}-ah"
        o = [f'<defs><marker id="{m}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" '
             f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9aa0cf"/></marker></defs>',
             f'<line class="iv-ax" x1="4" x2="{self.w - 4}" y1="{self.y}" y2="{self.y}" marker-start="url(#{m})" '
             f'marker-end="url(#{m})"/>']
        for v, t in self.ticks:
            o.append(f'<line class="iv-tk" x1="{_f(self.X(v))}" x2="{_f(self.X(v))}" y1="{self.y - 8}" y2="{self.y + 8}"/>'
                     f'<text class="iv-tl" x="{_f(self.X(v))}" y="{self.y + 48}" text-anchor="middle">{esc(t)}</text>')
        o += self.layers["seg"] + self.layers["mark"]
        return (f'<svg class="iv-nl" id="{self.pfx}" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'direction="ltr">' + "".join(o) + "</svg>")


# ---------------------------------------------------------------- HTML helpers
_HEB = re.compile(r"[֐-׿]")


def _rtl(t):
    """a formula line that also holds Hebrew words is read right to left: wrap it in an RTL isolate (the column is LTR)"""
    return f'<span class="iv-rtl" dir="rtl" style="unicode-bidi:isolate">{t}</span>' if _HEB.search(t) else t


def eqs(pfx, lines, size=38, gap=14, shown=0):
    rows = "".join(f'<div id="{pfx}-{i}" class="iv-eq{"" if i < shown else " h"}">{_rtl(t)}</div>'
                   for i, t in enumerate(lines))
    return f'<div class="iv-eqs" style="font-size:{size}px;gap:{gap}px">{rows}</div>'


def stem(qid, html_):
    return f'<div class="qstem"><span class="qid">{esc(qid)}</span>{html_}</div>'


def chip(id_, html_, kind="ok", hidden=True):
    return f'<div id="{id_}" class="iv-chip {kind}{" h" if hidden else ""}">{html_}</div>'


# ---------------------------------------------------------------- sign table (added for I02..I09)
def _mid(a, b):
    if a == -sp.oo and b == sp.oo:
        return sp.Integer(0)
    if a == -sp.oo:
        return b - 1
    if b == sp.oo:
        return a + 1
    return (a + b) / 2


def signs(expr, pts):
    """one sign-table row for expr: [sign on (-oo,p0), mark at p0, sign on (p0,p1), ..., sign on (pn,oo)].
    Every interval is checked with sympy to hold no zero and no pole of expr (so the sign at the test point is the sign
    on the whole interval). Marks: "0" (expr = 0), "x" (undefined there), "" (defined, nonzero)."""
    pts = sorted(pts, key=float)
    edges = [-sp.oo] + list(pts) + [sp.oo]
    num_, den_ = sp.fraction(sp.together(expr))
    out = []
    for i in range(len(edges) - 1):
        a, b = edges[i], edges[i + 1]
        I = sp.Interval.open(a, b)
        for part in (num_, den_):
            assert sp.solveset(sp.Eq(part, 0), X, I) == sp.EmptySet, ("zero/pole inside", expr, a, b)
        v = sp.N(expr.subs(X, _mid(a, b)))
        assert v != 0
        out.append("+" if v > 0 else "-")
        if i < len(pts):
            p = pts[i]
            if sp.simplify(den_.subs(X, p)) == 0:
                out.append("x")
            else:
                out.append("0" if sp.simplify(num_.subs(X, p)) == 0 else "")
    return out


_CELL = {"+": '<span class="iv-sp">+</span>', "-": '<span class="iv-sm">−</span>', "0": "0",
         "x": '<span class="iv-sx">‖</span>', "up": '<span class="iv-sp">↗</span>', "down": '<span class="iv-sm">↘</span>',
         "cup": '<span class="iv-sp">∪</span>', "cap": '<span class="iv-sm">∩</span>', "": ""}


class SignTable:
    """A sign table (LTR, x grows to the right). points: header labels ($TeX$ ok) of the critical points, in order.
    rows: [(label_html, cells)] where cells has 2n+1 entries (interval, point, interval, ...): "+", "-", "0", "x"
    (undefined, drawn ‖), "up"/"down" (arrows), "cup"/"cap", "" or any html. Row i has id {pfx}-r{i} (hidden unless
    hidden=False). Point column j can be highlighted: {pfx}-hl{j} (a ring behind the header label)."""

    def __init__(self, pfx, points, rows, size=34, hidden=True):
        self.pfx, self.points, self.rows, self.size, self.hidden = pfx, points, rows, size, hidden

    def html(self):
        n = len(self.points)
        h = ['<tr class="iv-st-x"><th class="iv-st-l">$x$</th>']
        for j, p in enumerate(self.points):
            h.append('<td class="iv-st-i"></td>')
            h.append(f'<th class="iv-st-p"><span id="{self.pfx}-hl{j}" class="iv-st-hl h"></span><span class="iv-st-pv">{p}</span></th>')
        h.append('<td class="iv-st-i"></td></tr>')
        for i, (lab, cells) in enumerate(self.rows):
            assert len(cells) == 2 * n + 1, (lab, cells)
            cls = "iv-st-r" + (" h" if self.hidden else "")
            h.append(f'<tr id="{self.pfx}-r{i}" class="{cls}"><th class="iv-st-l">{lab}</th>')
            for k, c in enumerate(cells):
                tag = "iv-st-i" if k % 2 == 0 else "iv-st-p"
                h.append(f'<td class="{tag}">{_CELL.get(c, c)}</td>')
            h.append("</tr>")
        return (f'<table class="iv-st" id="{self.pfx}" style="font-size:{self.size}px">' + "".join(h) + "</table>")
