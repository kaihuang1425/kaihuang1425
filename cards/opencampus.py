"""Open Campus: a walk on the real campus plan (OpenStreetMap), Gower Street gates to the Portico, the Japanese Garden and Gordon Square.
The walker is Jeremy Bentham in his hat. A stamp pops at each stop, as in the tour."""
import re, math
from kit import *
c = Card('proj-opencampus', 'Open Campus: Jeremy Bentham crosses a map of UCL’s Bloomsbury campus, collecting stamps at the Portico, Japanese Garden, and Gordon Square.', '#392049', 13)
svg = (HERE / 'data/campus-map.svg').read_text(encoding='utf-8')
plan = svg[svg.index('-->') + 3:svg.rindex('</svg>')]
plan = re.sub(r'\s*\n\s*', '', plan)
WALK = [((590, 747), .3), ((626, 747), .7), ((752, 747), 2.6), ((752, 747), 3.7), ((802, 747), 4.4), ((838, 776), 4.95), ((859, 815), 5.5), ((859, 815), 6.6), ((925, 815), 7.2), ((983, 815), 7.7), ((985, 1066), 9.4), ((1003, 1069), 9.6), ((1048, 1078), 10.0)]
STOPS = [((752, 747), 2.7), ((859, 815), 5.6), ((1048, 1078), 10.1)]
END = 12.5
def lerp(a, b, u): return a + (b - a) * u
def walker(t):
    if t <= WALK[0][1]: return WALK[0][0]
    for (p, a), (q, b) in zip(WALK, WALK[1:]):
        if t <= b: u = (t - a) / (b - a); return lerp(p[0], q[0], u), lerp(p[1], q[1], u)
    return WALK[-1][0]
def smooth(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
WIDE = (888, 912, 1.875)
def cam(t):
    """Close behind the walker, then pulling out until the whole route is on show."""
    n = 9; w = [walker(max(0, t + (i - n // 2) * .16)) for i in range(n)]
    x, y = sum(p[0] for p in w) / n, sum(p[1] for p in w) / n
    u = smooth((t - 6.9) / 3.0) * (1 - smooth((t - END) / .5))
    if t > END: x, y = 640, 747
    s = lerp(3.5, WIDE[2], u); x, y = lerp(x + 24, WIDE[0], u), lerp(y, WIDE[1], u)
    x = max(568 + 600 / s, min(1208 - 600 / s, x)); y = max(626 + 375 / s, min(1166 - 375 / s, y))
    return x, y, s
times = [i * .2 for i in range(int(c.loop / .2) + 1)]
def tf(x, y, s): return f'transform:translate({f(600 - x * s)}px,{f(375 - y * s)}px) scale({f(s)})'
def at(p, t):
    x, y, s = cam(t); return (p[0] - x) * s + 600, (p[1] - y) * s + 375
STILL = 11
# trail, measured along the walk
seg = [0]
for (p, _), (q, _) in zip(WALK, WALK[1:]): seg.append(seg[-1] + math.dist(p, q))
def gone(t):
    if t <= WALK[0][1]: return 0
    for i, ((p, a), (q, b)) in enumerate(zip(WALK, WALK[1:])):
        if t <= b: return lerp(seg[i], seg[i + 1], (t - a) / (b - a))
    return seg[-1]
L = seg[-1]
trail = c.anim([(t, f'stroke-dashoffset:{f(L - gone(t))};opacity:1') for _, t in WALK] + [(END, 'stroke-dashoffset:0;opacity:1'), (END + .3, 'stroke-dashoffset:0;opacity:0')])
c.add(f'<g class="{c.anim([(t, tf(*cam(t))) for t in times])}" style="{tf(*cam(STILL))}">', plan,
      f'<path d="M{" L".join(f"{p[0]} {p[1]}" for p, _ in WALK)}" fill="none" stroke="#FDD663" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{f(L)} {f(L)}" class="{trail}"/></g>')
# stamps
ART = {0: '<path d="M-34 -10L0 -32L34 -10ZM-34 26H34" /><path d="M-24 -4V20M-8 -4V20M8 -4V20M24 -4V20"/>',
       1: '<path d="M-36 -24Q0 -16 36 -24M-28 -4H28M-20 -20V32M20 -20V32"/>',
       2: '<path d="M0 34V4M0 18L14 6M0 26L-12 14"/><path d="M0 8C-34 10 -36 -16 -18 -20C-16 -38 16 -38 18 -20C36 -16 34 10 0 8Z"/>'}
for i, (p, t) in enumerate(STOPS):
    off = [(-14, 96), (-14, 98), (112, -34)][i]
    def pos(q): x, y = at(p, q); return f'transform:translate({f(x + off[0])}px,{f(y + off[1])}px)'
    c.add(f'<g class="{c.anim([(q, pos(q)) for q in times])}" style="{pos(STILL)}"><g class="{c.anim([(0, "opacity:0;transform:scale(2.2) rotate(-24deg)"), (t, "opacity:0;transform:scale(2.2) rotate(-24deg)"), (t + .28, "opacity:1;transform:scale(.94) rotate(-8deg)"), (t + .42, "opacity:1;transform:scale(1) rotate(-8deg)"), (END, "opacity:1;transform:scale(1) rotate(-8deg)"), (END + .3, "opacity:0;transform:scale(1) rotate(-8deg)")])}" style="transform:rotate(-8deg)">',
          circ(0, 0, 66, '#fff'), f'<circle r="56" fill="none" stroke="#7B3FA0" stroke-width="5" stroke-dasharray="7 6"/><g fill="none" stroke="#4B2264" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round">{ART[i]}</g></g></g>')
# Bentham
def me(t): x, y = at(walker(t), t); return f'transform:translate({f(x)}px,{f(y)}px)'
bob = [(0, 'transform:none')]; t = .3
while t < 10:
    m = walker(t) != walker(t + .15)
    bob.append((t, 'transform:translateY(-9px) rotate(-3deg)' if m and int(t / .2 + .01) % 2 else 'transform:rotate(3deg)' if m else 'transform:none')); t += .2
bob.append((10.1, 'transform:none'))
hide = c.anim([(0, 'opacity:1'), (END, 'opacity:1'), (END + .3, 'opacity:0'), (c.loop, 'opacity:1')])
c.add(f'<g class="{c.anim([(q, me(q)) for q in times])}" style="{me(STILL)}"><g class="{hide}"><ellipse cy="4" rx="34" ry="11" fill="#1E0F28" opacity=".55"/><g class="{c.anim(bob)}">',
      '<path d="M-30 2C-34 -34 -22 -50 0 -50S34 -34 30 2Z" fill="#6B4226" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><path d="M-9 -48L0 -22L9 -48Z" fill="#fff"/>'
      '<path d="M-29 -76C-38 -52 -30 -44 -22 -44H22C30 -44 38 -52 29 -76Z" fill="#D8D2CB"/><circle cy="-70" r="24" fill="#F0C3A0"/><circle cx="-8" cy="-68" r="3.2" fill="#3B2416"/><circle cx="8" cy="-68" r="3.2" fill="#3B2416"/><path d="M-7 -57Q0 -52 7 -57" stroke="#8A4B2E" stroke-width="3" fill="none" stroke-linecap="round"/>'
      '<path d="M-52 -80Q0 -98 52 -80Q0 -70 -52 -80Z" fill="#E9C46A" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><path d="M-25 -84C-24 -116 24 -116 25 -84Q0 -92 -25 -84Z" fill="#E9C46A"/><path d="M-25 -86Q0 -95 25 -86L25 -93Q0 -102 -25 -93Z" fill="#4B2264"/></g></g></g>')
c.add(text('© OpenStreetMap', 28, 724, 34, 500, 'start', 0, 'fill="#fff" opacity=".75"'))
c.save()
