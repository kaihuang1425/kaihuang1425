"""EXITUS: a replay of two real runs of the simulator (Blackthorn Manor, crowd seed 27).
Fire in the kitchen: 144 of 144 get out. Fire in the entrance hall: 115 of 144."""
import json
from kit import *

R = json.loads((HERE / 'data/exitus-runs.json').read_text())
M = json.loads((HERE / 'data/blackthorn-manor.json').read_text())
c = Card('proj-exitus', 'EXITUS: On a manor floor plan with 144 people, all escape a kitchen fire; when the fire moves to the entrance hall, 115 escape.', '#E2522B', 16)
K, X0, Y0 = 27, 44, 78            # pixels per metre, plan origin
RUNS = [('kitchen', .5, 5.6), ('hall', 8.0, 5.8)]   # name, start second in the loop, seconds on screen
RESET = 7.2                       # everyone walks back in, the fire moves
W = M['width']
px = lambda x: X0 + x * K
py = lambda y: Y0 + y * K

def cells(runs): return {i for a in range(0, len(runs), 2) for i in range(runs[a], runs[a] + runs[a + 1])}
def merge(cs, w):
    """Cover a set of grid cells with few rectangles."""
    cs, out = set(cs), []
    while cs:
        a = min(cs); x, y = a % w, a // w; n = 1
        while x + n < w and a + n in cs: n += 1
        m = 1
        while all((y + m) * w + x + i in cs for i in range(n)): m += 1
        cs -= {(y + j) * w + x + i for j in range(m) for i in range(n)}
        out.append((x, y, n, m))
    return out
def path(cs, w, u): return ''.join(f'M{f(px(x*u))} {f(py(y*u))}h{f(n*u*K)}v{f(m*u*K)}h{f(-n*u*K)}z' for x, y, n, m in merge(cs, w))

c.add(rect(X0 - 16, Y0 - 16, 32 * K + 32, 22 * K + 32, 22, '#1D0F0B'))
c.add(f'<path fill="#33190F" d="{path(set().union(*[cells(r["cells"]) for r in M["rooms"]]), W, .25)}"/>')
c.add(f'<path fill="#5A3221" d="{path(set().union(*[cells(p["cells"]) for p in M["props"]]), W, .25)}"/>')

# fire: cells appear in time steps, from the recorded run
def at(run, sec): return run[1] + min(1, sec / R[run[0]]['dur']) * run[2]
for run, end in ((RUNS[0], RESET), (RUNS[1], c.loop - .5)):
    r = R[run[0]]; steps = {}
    fc = r['fire']
    for i in range(0, len(fc), 3):
        if fc[i + 2] == 1: steps.setdefault(int(fc[i] // 5), set()).add(int(fc[i + 1]))
    for s, cs in sorted(steps.items()):
        t = at(run, s * 5)
        cls = c.anim([(0, 'opacity:0'), (t, 'opacity:0'), (t + .35, 'opacity:1'), (end, 'opacity:1'), (end + .3, 'opacity:0')])
        still = '' if run[0] == 'hall' else ' x'
        c.add(f'<path class="{cls}{still}" fill="{["#FFC046", "#FF9A3C", "#FF7A2F", "#F2602A"][min(3, s // 3)]}" d="{path(cs, r["fw"], .5)}"/>')

c.add(f'<path fill="#F8E3CB" d="{path(cells(M["walls"]) - set().union(*[cells(p["cells"]) for p in M["props"]]) - cells(M.get("windows", [])), W, .25)}"/>')
c.add(f'<path fill="#B98E72" d="{path(cells(M.get("windows", [])), W, .25)}"/>')
c.add(f'<path fill="#6DD58C" stroke="#6DD58C" stroke-width="9" d="{path(set().union(*[cells(e["cells"]) for e in M["exits"]]), W, .25)}"/>')

# people
def simplify(p, eps):
    """Drop points a straight, evenly timed walk would pass through anyway."""
    if len(p) < 3: return p
    (t0, x0, y0), (t1, x1, y1) = p[0], p[-1]
    worst, k = 0, 0
    for i in range(1, len(p) - 1):
        u = (p[i][0] - t0) / (t1 - t0); d = max(abs(x0 + (x1 - x0) * u - p[i][1]), abs(y0 + (y1 - y0) * u - p[i][2]))
        if d > worst: worst, k = d, i
    return [p[0], p[-1]] if worst <= eps else simplify(p[:k + 1], eps)[:-1] + simplify(p[k:], eps)

order = {}
for run in RUNS:
    order[run[0]] = []
    for i, p in enumerate(R[run[0]]['people']):
        gone = next((s for s, q in enumerate(p) if q[2] in (3, 4)), None)
        # paths are sampled once a second, so the last one out can leave after the last sample
        order[run[0]].append((gone, p[gone][2]) if gone is not None else (len(p) - 1, 3))
    assert sum(st == 3 for _, st in order[run[0]]) == R[run[0]]['out']
who = []
for i in range(144):
    stops, base = [], ''
    for run, end in ((RUNS[0], RESET), (RUNS[1], c.loop - .5)):
        p = R[run[0]]['people'][i]; gone, st = order[run[0]][i]
        pts = simplify([(s, px(q[0]), py(q[1])) for s, q in enumerate(p[:gone + 1])], 6)
        if run is RUNS[0]: stops.append((0, f'transform:translate({f(pts[0][1])}px,{f(pts[0][2])}px);opacity:1'))
        for s, x, y in pts: stops.append((at(run, s), f'transform:translate({pts and round(x)}px,{round(y)}px);opacity:1'))
        x, y = round(pts[-1][1]), round(pts[-1][2]); t = at(run, gone)
        here = f'transform:translate({x}px,{y}px);'
        if st == 3: stops += [(t + .12, here + 'opacity:0'), (end + .1, here + 'opacity:0')]; base = here + 'opacity:0'
        else: stops += [(t + .15, here + 'opacity:1;fill:#E5262B'), (end, here + 'opacity:1;fill:#E5262B')]; base = here + 'fill:#E5262B'
        n = R['hall']['people'][i][0] if run is RUNS[0] else R['kitchen']['people'][i][0]
        stops.append((end + (.45 if run is RUNS[0] else .4), f'transform:translate({round(px(n[0]))}px,{round(py(n[1]))}px);opacity:{1 if run is RUNS[1] or run is RUNS[0] else 0}'))
    if 'fill' in base: stops = [(t, q if 'fill' in q else q + ';fill:#FFF3E2') for t, q in stops]
    who.append(f'<circle r="7.5" class="{c.anim(stops)}" style="{base}"/>')
c.add('<g fill="#FFF3E2" stroke="#1D0F0B" stroke-width="1.5">', *who, '</g>')

# the flame that gets picked up and moved
kx, ky = (px(v) if i == 0 else py(v) for i, v in enumerate(R['kitchen']['spot']))
hx, hy = (px(v) if i == 0 else py(v) for i, v in enumerate(R['hall']['spot']))
T = lambda x, y, s: f'transform:translate({f(x)}px,{f(y)}px) scale({s})'
mv = c.anim([(0, T(kx, ky, 1)), (RESET - .1, T(kx, ky, 1)), (RESET + .15, T(kx, ky - 30, 1.5)), (RESET + .6, T(hx, hy - 30, 1.5)), (RESET + .8, T(hx, hy, 1)),
             (c.loop - .5, T(hx, hy, 1)), (c.loop - .3, T(hx, hy - 30, 1.5)), (c.loop - .05, T(kx, ky, 1)), (c.loop, T(kx, ky, 1))], 'ease-in-out')
c.add(f'<g class="{mv}" style="{T(hx, hy, 1)}"><path d="M0 -36C6 -18 26 -10 26 12A26 26 0 0 1 -26 12C-26 0 -17 -5 -14 -16C-8 -12 -5 -8 -4 -3C2 -12 3 -24 0 -36Z" fill="#FFC046" stroke="#1D0F0B" stroke-width="5"/><path d="M2 2C5 10 12 12 12 21A12 12 0 0 1 -12 21C-12 14 -2 12 2 2Z" fill="#E2522B"/></g>')

# right column: one dot per person, filled when they are out
GX, GY, G = 957, 208, 18.4
out = {r[0]: sorted((s, i) for i, (s, st) in enumerate(order[r[0]]) if st == 3) for r in RUNS}
lost = sorted(s for s, st in order['hall'] if st == 4)
OFF, ON, RED = 'fill:#B53C1B', 'fill:#fff', 'fill:#1D0F0B'
for k in range(144):
    t1 = at(RUNS[0], out['kitchen'][k][0]); stops = [(0, OFF), (t1, OFF), (t1 + .12, ON), (RESET, ON), (RESET + .4, OFF)]
    if k < 115: t2, end = at(RUNS[1], out['hall'][k][0]), ON
    else: t2, end = at(RUNS[1], lost[143 - k]), RED
    stops += [(t2, OFF), (t2 + .12, end), (c.loop - .5, end), (c.loop - .1, OFF)]
    c.add(circ(GX + (k % 12) * G, GY + (11 - k // 12) * G, 6.6, end[5:], f'class="{c.anim(stops)}"'))
# exit sign over it: a doorway and an arrow
c.add('<g transform="translate(1058 126)" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M-6 -40H40V40H-6"/><path d="M-62 0H8M-14 -22L8 0L-14 22"/></g>')
# the count, in steps, from the recorded exits
digits = {d: text(str(d), 0, 0, 132, 400, 'middle', 0, f'id="d{d}"') for d in range(10)}
c.defs += digits.values()
def number(n, cls, extra=''):
    s = str(n); w = 78
    return f'<g class="{cls}{extra}">' + ''.join(f'<use href="#d{ch}" x="{f(1058 + (i - (len(s) - 1) / 2) * w)}" y="600"/>' for i, ch in enumerate(s)) + '</g>'
c.add('<g fill="#fff">')
for run, end in ((RUNS[0], RESET), (RUNS[1], c.loop - .35)):
    times = [s for s, _ in out[run[0]]]; total = len(times); marks = []
    for j in range(17):
        t = run[1] + run[2] * j / 16; n = sum(at(run, s) <= t + 1e-6 for s in times)
        if not marks or marks[-1][1] != n: marks.append((t, n))
    assert marks[-1][1] == R[run[0]]['out']
    if run is RUNS[0]: marks[0] = (0, 0)
    else: marks[0] = (RESET, 0)
    for j, (t, n) in enumerate(marks):
        t2 = marks[j + 1][0] if j + 1 < len(marks) else end
        last = j + 1 == len(marks)
        c.add(number(n, c.anim(([(0, 'opacity:0')] if t > 0 else []) + [(t, 'opacity:1'), (t2, 'opacity:0')], 'step-end'), '' if last and run is RUNS[1] else ' x'))
c.add('</g>')
c.save()
