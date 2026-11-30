# -*- coding: utf-8 -*-
"""Helpers for the ana_cont videos (C01..C07). No CSS of its own; classes would be prefixed ac-.

bidi(scenes)   the shared w_investigation.eqs column is LTR; a formula line that also holds Hebrew words
               ("$g$ רציפה ב-$[a,b]$") then renders its words in the wrong order. bidi() wraps the content of every
               such line in an RTL isolate, in place, for all scenes of a video.
"""
import re

_HEB = re.compile(r"[֐-׿]")
_EQ = re.compile(r'(<div id="[^"]+" class="iv-eq(?: h)?">)(.*?)(</div>)')


def _fix(html):
    def rep(m):
        body = m.group(2)
        if not _HEB.search(body) or body.startswith('<span class="ac-rtl"'):
            return m.group(0)
        return f'{m.group(1)}<span class="ac-rtl" dir="rtl" style="unicode-bidi:isolate">{body}</span>{m.group(3)}'
    return _EQ.sub(rep, html)


def bidi(scenes):
    for S in scenes:
        S.stage, S.panel = _fix(S.stage), _fix(S.panel)
    return scenes
