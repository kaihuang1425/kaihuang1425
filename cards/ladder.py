"""Ladder: five rungs of hints. You climb only as far as you need: plain words, a nudge, the approach, then you write the code yourself.
Rungs four and five stay unused, because the answer was never handed over."""
from kit import *
c = Card('proj-ladder', 'Ladder: A character climbs 3 of 5 hint rungs, gets the idea, and writes the code without using the last two.', '#3B5BDB', 11)
INK, YEL = '#14246B', '#FFD43B'
RY = [600, 484, 368, 252, 136]; T = [.7, 2.7, 4.7]; END = 10.3
c.add('<path d="M128 700V52" stroke="#fff" stroke-width="30" stroke-linecap="round"/>')
for i, y in enumerate(RY):
    off, on = 'fill:#6F88EA', f'fill:{YEL}'
    cls = c.anim([(0, off), (T[i] + .42, off), (T[i] + .55, on), (END, on), (END + .3, off)]) if i < 3 else ''
    c.add(rect(128, y - 15, 324, 30, 0, on[5:] if i < 3 else off[5:], f'class="{cls}"' if cls else ''))
    ring = c.anim([(0, 'fill:#fff'), (T[i] + .42, 'fill:#fff'), (T[i] + .55, on), (END, on), (END + .3, 'fill:#fff')]) if i < 3 else ''
    c.add(circ(128, y, 40, YEL if i < 3 else '#fff', f'class="{ring}"' if ring else ''), text(str(i + 1), 128, y + 19, 54, 600, 'middle', 0, f'fill="{INK}"'))
c.add('<path d="M452 700V52" stroke="#fff" stroke-width="30" stroke-linecap="round"/>')
# the page on the right
X, Y = 560, 92
c.add(rect(X, Y, 570, 566, 36))
def scene(t0, t1, body, still=False):
    c.add(f'<g class="{c.show(t0, t1, .35, "opacity:0;transform:scale(.86)", "opacity:1;transform:scale(1)", .2)}{"" if still else " x"}">', body, '</g>')
cx = X + 285
# waiting: the problem, unread
c.add(f'<g class="{c.anim([(0, "opacity:1"), (1.1, "opacity:1"), (1.3, "opacity:0"), (END + .35, "opacity:0"), (END + .6, "opacity:1")])} x">', *[rect(X + 60, Y + 84 + i * 66, w, 26, 13, '#C9D2F5') for i, w in enumerate([440, 380, 450, 300, 420, 340, 200])], '</g>')
# 1: said in plain words
scene(1.25, 3.0, f'<path d="M{X + 70} {Y + 120}a40 40 0 0 1 40 -40H{X + 460}a40 40 0 0 1 40 40V{Y + 350}a40 40 0 0 1 -40 40H{X + 230}L{X + 140} {Y + 478}V{Y + 390}H{X + 110}a40 40 0 0 1 -40 -40Z" fill="#DCE4FF"/>' + rect(X + 124, Y + 150, 322, 34, 17, INK) + rect(X + 124, Y + 218, 250, 34, 17, INK) + rect(X + 124, Y + 286, 290, 34, 17, INK))
# 2: a question back
scene(3.25, 5.0, text('?', cx, Y + 440, 480, 500, 'middle', 0, 'fill="#3B5BDB"'))
# 3: the approach
bulb = f'<g transform="translate({cx} {Y + 254})">'
scene(5.25, 6.6, bulb + ''.join(f'<path d="M0 -196V-236" transform="rotate({a})" stroke="{YEL}" stroke-width="22" stroke-linecap="round"/>' for a in (-100, -60, -20, 20, 60, 100)) +
      f'<path d="M-62 112C-62 70 -122 40 -122 -36A122 122 0 0 1 122 -36C122 40 62 70 62 112Z" fill="{YEL}"/><path d="M-54 146H54M-38 184H38" stroke="{INK}" stroke-width="24" stroke-linecap="round"/><path d="M-34 -20L0 18L34 -20M0 18V110" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
# then their own code, line by line
rows = [(0, [(150, '#7048E8'), (210, INK)]), (54, [(110, '#7048E8'), (180, INK)]), (108, [(230, INK)]), (108, [(90, '#7048E8'), (150, '#2F9E44')]), (54, [(130, '#7048E8'), (120, INK)])]
t = 6.8
for r, (ind, parts) in enumerate(rows):
    x = X + 60 + ind
    for w, col in parts:
        c.defs.append(f'<clipPath id="w{r}{x}"><rect x="{x}" y="{Y + 80 + r * 74}" width="{w}" height="34" class="{c.anim([(0, "transform:scaleX(0)"), (t, "transform:scaleX(0)"), (t + .2, "transform:scaleX(1)")], "linear", f"transform-origin:{x}px 0")}"/></clipPath>')
        c.add(f'<g clip-path="url(#w{r}{x})"><g class="{c.anim([(0, "opacity:1"), (END, "opacity:1"), (END + .3, "opacity:0"), (c.loop, "opacity:0")])}">', rect(x, Y + 82 + r * 74, w, 30, 15, col), '</g></g>')
        x += w + 20; t += .22
c.add(f'<g class="{c.pop(t + .1, END)}">', circ(X + 480, Y + 480, 62, '#2F9E44'), glyph(TICK, X + 480, Y + 480, 2.1, w=8), '</g>')
# the climber
def P(x, y, sx=1, sy=1): return f'transform:translate({f(x)}px,{f(y)}px) scale({sx},{sy})'
gy = [716] + [RY[i] - 15 for i in range(3)]
st = [(0, P(300, gy[0]))]
for i, t0 in enumerate(T):
    a, b = gy[i], gy[i + 1]
    st += [(t0, P(300, a)), (t0 + .14, P(300, a, 1.14, .8)), (t0 + .36, P(300, b - 44, .92, 1.12)), (t0 + .5, P(300, b, 1.12, .84)), (t0 + .64, P(300, b))]
top = gy[3]; j = t + .2
for k in range(2): st += [(j + k * .5, P(300, top)), (j + k * .5 + .1, P(300, top, 1.1, .86)), (j + k * .5 + .28, P(300, top - 40, .95, 1.08)), (j + k * .5 + .45, P(300, top, 1.08, .9))]
st += [(j + 1.0, P(300, top)), (END, P(300, top)), (END + .5, P(300, gy[0]))]
smile = c.anim([(0, 'opacity:0'), (T[2] + .5, 'opacity:0'), (T[2] + .6, 'opacity:1'), (END, 'opacity:1'), (END + .1, 'opacity:0')])
flat = c.anim([(0, 'opacity:1'), (T[2] + .5, 'opacity:1'), (T[2] + .6, 'opacity:0'), (END, 'opacity:0'), (END + .1, 'opacity:1')])
c.add(f'<g class="{c.anim(st, "ease-in-out")}" style="{P(300, top)}"><path d="M-22 -16V-2M22 -16V-2" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><rect x="-52" y="-104" width="104" height="94" rx="42" fill="#FF922B" stroke="{INK}" stroke-width="8"/><circle cx="-18" cy="-64" r="7.5" fill="{INK}"/><circle cx="18" cy="-64" r="7.5" fill="{INK}"/>'
      f'<path d="M-14 -40Q0 -26 14 -40" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" class="{smile}"/><path d="M-10 -36H10" stroke="{INK}" stroke-width="7" stroke-linecap="round" class="{flat} x"/></g>')
c.save()
