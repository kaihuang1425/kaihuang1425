"""UCLuster Too: the team's own HPL measurement from the qualifier talk.
Same problem, same 256 ranks. One node: 93 s and 91 kJ. Four nodes: 48 s and 149 kJ. Played 13 times faster than real; one bolt is 30 kJ.
Blocks finish in the order an LU solve finishes them, so the grid speeds up towards the end."""
from kit import *
c = Card('win-ciuk', 'UCLuster Too: The same computation takes 93 seconds and 3 energy bolts on one node, versus 48 seconds and 5 bolts on four nodes.', '#1C1D22', 12)
SPEED, S = 93 / 7.0, .6
num = Counter(c, 'n', 104, 400)
c.defs.append('<path id="bolt" d="M8 -40L-24 8H-3L-9 40L25 -9H3Z"/>' + text('s', 0, 0, 62, 400, 'start', 0, 'id="sec"'))
def mix(a, b, u): return '#' + ''.join(f'{round(int(a[i:i+2], 16) * (1 - u) + int(b[i:i+2], 16) * u):02X}' for i in (1, 3, 5))
def grad(u): return mix('#4285F4', '#9B72CB', u / .55) if u < .55 else mix('#9B72CB', '#D96570', (u - .55) / .45)
for cx, nodes, secs, joules, still in ((318, 1, 93, 90863, ''), (882, 4, 48, 149308, '')):
    T = secs / SPEED; done = S + T; end = 11.3
    # machines
    for i in range(nodes):
        x = cx + (i - (nodes - 1) / 2) * 112
        c.add(rect(x - 48, 34, 96, 72, 14, '#34363D'), rect(x - 34, 52, 40, 8, 4, '#5A5E66'), rect(x - 34, 68, 40, 8, 4, '#5A5E66'), rect(x - 34, 84, 40, 8, 4, '#5A5E66'))
        bl = [(0, 'fill:#5A5E66'), (S, 'fill:#5A5E66')]; t = S; k = i
        while t < done: bl += [(t, f'fill:{"#6DD58C" if k % 2 else "#2F6B42"}')]; t += .22; k += 1
        bl += [(done, 'fill:#6DD58C'), (end, 'fill:#6DD58C')]
        c.add(circ(x + 26, 70, 9, '#6DD58C', f'class="{c.anim(bl, "step-end")}"'))
    # 16 x 16 ranks of work
    U, x0, y0 = 22, cx - 8 * 22, 130
    cell = lambda i, j: f'M{x0 + j * U + 1.5} {y0 + i * U + 1.5}h{U - 3}v{U - 3}h-{U - 3}z'
    c.add(f'<path fill="#2F3138" d="{"".join(cell(i, j) for i in range(16) for j in range(16))}"/>')
    for k in range(16):
        t = S + T * (1 - (1 - (k + 1) / 16) ** 3); t = max(t - .12, S)
        c.add(f'<path fill="{grad(k / 15)}" class="{c.anim([(0, "opacity:0"), (t, "opacity:0"), (t + .12, "opacity:1"), (end, "opacity:1"), (end + .4, "opacity:0")])}" d="{"".join(cell(i, j) for i in range(16) for j in range(16) if min(i, j) == k)}"/>')
    # the clock
    marks = [(0, 0)] + [(S + q * .25, round(q * .25 * SPEED)) for q in range(1, int(T / .25 - .2) + 1)] + [(done, secs)]   # both clocks tick together
    num.run(marks, 11.9, cx - 24, 592, '#fff')
    c.add(f'<use href="#sec" x="{cx + 50}" y="592" fill="#9AA0A6"/>')
    # energy
    b = round(joules / 30000)
    for j in range(b):
        t = S + T * (j + 1) / b
        x = cx + (j - (b - 1) / 2) * 62
        c.add(f'<use href="#bolt" x="{f(x)}" y="662" fill="#45402F"/>', f'<g class="{c.anim([(0, "opacity:0"), (t - .2, "opacity:0"), (t, "opacity:1"), (end, "opacity:1"), (end + .4, "opacity:0")])}"><use href="#bolt" x="{f(x)}" y="662" fill="#FDD663"/></g>')
c.add(rect(599, 50, 2, 640, 1, '#34363D'))
c.save()
