"""Builds the animated project cards for the profile README.

GitHub shows each SVG through <img>, so there are no scripts, no web fonts and no outside files.
Every word is therefore drawn as an outline, and all motion is CSS inside the file.
The un-animated state of every element is its finished state: that is the still for reduced motion.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = Path(__file__).parent
OUT = HERE.parent / 'assets'
_font = TTFont(HERE / 'data/GoogleSansFlex.ttf', lazy=True)
_cmap = _font.getBestCmap()
_upm = _font['head'].unitsPerEm
_sets = {}

def f(n):
    s = f'{n:.2f}'.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s

def text(s, x, y, size, wght=400, anchor='start', track=-0.02, attrs=''):
    gs = _sets.setdefault(wght, _font.getGlyphSet(location={'wght': wght, 'opsz': 72}))
    k = size / _upm
    names = [_cmap[ord(c)] for c in s]
    adv = [gs[n].width * k + track * size for n in names]
    x -= {'start': 0, 'middle': sum(adv) / 2, 'end': sum(adv)}[anchor]
    d = ''
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs, ntos=lambda v: f(round(v, 1)))
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d += pen.getCommands(); x += a
    return f'<path {attrs} d="{d}"/>'

EASE = 'cubic-bezier(.2,.7,.2,1)'

class Card:
    W, H = 1200, 750
    def __init__(self, name, label, bg, loop):
        self.name, self.label, self.bg, self.loop = name, label, bg, loop
        self.css, self.body, self.defs, self._k = [], [], [], {}
    def add(self, *s): self.body.append(''.join(s))
    def anim(self, stops, ease='linear', extra=''):
        """stops: [(seconds, css)]; returns a class name. Holds the first and last stop to the ends of the loop."""
        stops = sorted(stops, key=lambda s: s[0])
        if stops[0][0] > 0: stops = [(0, stops[0][1])] + stops
        if stops[-1][0] < self.loop: stops.append((self.loop, stops[-1][1]))
        body = ''.join(f'{f(t / self.loop * 100)}%{{{c}}}' for t, c in stops)
        key = (body, ease, extra)
        if key not in self._k:
            n = f'a{len(self._k)}'
            self._k[key] = n
            self.css.append(f'.{n}{{animation:{n} {f(self.loop)}s {ease} infinite;{extra}}}@keyframes {n}{{{body}}}')
        return self._k[key]
    def show(self, t0, t1=None, d=.45, frm='opacity:0', to='opacity:1', out=.3):
        """Appear at t0, leave at t1 (default: just before the loop ends)."""
        t1 = self.loop - out if t1 is None else t1
        return self.anim([(0, frm), (t0, frm), (t0 + d, to), (t1, to), (t1 + out, frm)], EASE,
                         'transform-box:fill-box;transform-origin:center' if 'scale' in frm + to else '')
    def pop(self, t0, t1=None, s=.4, d=.45):
        return self.show(t0, t1, d, f'opacity:0;transform:scale({s})', 'opacity:1;transform:scale(1)')
    def rise(self, t0, t1=None, dy=30, d=.55):
        return self.show(t0, t1, d, f'opacity:0;transform:translateY({dy}px)', 'opacity:1;transform:none')
    def save(self):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {self.W} {self.H}" '
               f'width="{self.W}" height="{self.H}" role="img" aria-label="{self.label}">'
               f'<style>{"".join(self.css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.x{{display:none}}}}</style>'
               f'<defs><clipPath id="card"><rect width="{self.W}" height="{self.H}" rx="36"/></clipPath>{"".join(self.defs)}</defs>'
               f'<g clip-path="url(#card)"><rect width="{self.W}" height="{self.H}" fill="{self.bg}"/>{"".join(self.body)}</g></svg>')
        p = OUT / f'{self.name}.svg'
        p.write_text(svg, encoding='utf-8', newline='\n')
        print(f'{p.name:22} {len(svg) / 1024:6.0f} KB  loop {self.loop}s')

TICK = 'M-13 1 L-4 11 L14 -10'
CROSS = 'M-10 -10 L10 10 M10 -10 L-10 10'
def glyph(d, x, y, s=1, stroke='#fff', w=6, cls=''):
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})"><path class="{cls}" d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></g>'
def rect(x, y, w, h, r=0, fill='#fff', more=''):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(r)}" fill="{fill}" {more}/>'
def circ(x, y, r, fill='#fff', more=''):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" {more}/>'

class Counter:
    """A number that steps through real values; digits are drawn once and reused."""
    def __init__(self, card, id, size, wght=400, width=.59):
        self.c, self.id, self.w = card, id, size * width
        card.defs += [text(str(d), 0, 0, size, wght, 'middle', 0, f'id="{id}{d}"') for d in range(10)]
    def run(self, marks, end, x, y, fill, still=True, tail=''):
        """marks: [(second, value)]; the last value holds until end and is the still. tail: extra svg after the number, given the right edge."""
        for j, (t, n) in enumerate(marks):
            last = j + 1 == len(marks); t2 = end if last else marks[j + 1][0]; s = str(n)
            dx = self.w / 2 if len(s) == 1 else 0
            cls = self.c.anim(([(0, 'opacity:0')] if t > 0 else []) + [(t, 'opacity:1'), (t2, 'opacity:0')], 'step-end')
            self.c.add(f'<g fill="{fill}" class="{cls}{"" if last and still else " x"}">', *[f'<use href="#{self.id}{ch}" x="{f(x + dx + (i - (len(s) - 1) / 2) * self.w)}" y="{f(y)}"/>' for i, ch in enumerate(s)], '</g>')
