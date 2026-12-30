"""Keystone: three alerts. The evidence lands beside each payment, a verdict follows, the analyst confirms.
The three verdicts and what leads to them are the system's own: CLOSE, RFI, ESCALATE."""
from kit import *
c = Card('win-keystone', 'Keystone: Three payment alerts arrive in turn. Evidence documents appear beside each, then an analyst clicks a verdict: CLOSE, RFI, or ESCALATE.', '#0F4F45', 12.6)
P = 4.2
OK, ASK, BAD = '#6DD58C', '#FDD663', '#FF9E8F'
CASES = [('CLOSE', OK, [OK, OK, OK]), ('RFI', ASK, [OK, ASK, OK]), ('ESCALATE', BAD, [OK, OK, BAD])]
INK = '#0B2F2A'
DX = [598, 792, 986]
# alerts waiting: the row moves up one place per case
q = []
for k in range(3): q += [(k * P, 'transform:translateX(0)'), (k * P + 3.75, 'transform:translateX(0)'), (k * P + 4.15, 'transform:translateX(-124px)'), (k * P + 4.199, 'transform:translateX(-124px)')]
c.defs.append('<clipPath id="q"><rect x="60" y="500" width="496" height="190"/></clipPath>')
c.add(f'<g clip-path="url(#q)"><g class="{c.anim(q, "ease-in-out")}">', *[rect(70 + i * 124, 530, 104, 124, 20, '#2B7467') + circ(122 + i * 124, 578, 25, '#0F4F45') + rect(98 + i * 124, 620, 48, 12, 6, '#0F4F45') for i in range(6)], '</g></g>')
def coin(x, y, r): return circ(x, y, r, '#0F4F45') + text('£', x, y + r * .42, r * 1.2, 500, 'middle', 0, 'fill="#fff"')
for k, (word, col, docs) in enumerate(CASES):
    t0 = k * P; end = t0 + 3.75; last = k == 2; x = '' if last else ' x'
    def on(t, frm='opacity:0', d=.4, to='opacity:1'): return c.anim([(0, frm), (max(t, .001), frm), (t + d, to), (end, to), (end + .3, 'opacity:0')], EASE, 'transform-box:fill-box;transform-origin:center')
    # links behind everything
    for j, dc in enumerate(docs):
        td = t0 + .75 + j * .4
        c.add(f'<path d="M280 250H{DX[j] + 80}" stroke="{dc}" stroke-width="12" class="{on(td)}{x}"/>' if j == 0 else f'<path d="M{DX[j - 1] + 80} 250H{DX[j] + 80}" stroke="{dc}" stroke-width="12" class="{on(td)}{x}"/>')
    # the payment; the first one slides in as the loop ends, so the card never opens empty
    enter = c.anim([(0, 'opacity:1;transform:none'), (end, 'opacity:1;transform:none'), (end + .3, 'opacity:0;transform:none'), (12.1, 'opacity:0;transform:translateY(70px) scale(.7)'), (12.55, 'opacity:1;transform:none')], EASE, 'transform-box:fill-box;transform-origin:center') if k == 0 else on(t0 + .05, 'opacity:0;transform:translateY(70px) scale(.7)', .5, 'opacity:1;transform:none')
    c.add(f'<g class="{enter}{x}">', rect(70, 92, 400, 330, 34), coin(166, 194, 58),
          rect(250, 158, 118, 28, 14, INK), rect(250, 206, 116, 20, 10, '#B9CCC8'), rect(108, 296, 320, 20, 10, '#D8E4E1'), rect(108, 338, 250, 20, 10, '#D8E4E1'),
          '<path d="M452 60L508 158Q512 168 500 168H404Q392 168 396 158Z" fill="#FDD663" stroke="#0F4F45" stroke-width="10" stroke-linejoin="round"/><path d="M452 96V128M452 146V147" stroke="#0B2F2A" stroke-width="12" stroke-linecap="round"/></g>')
    # the evidence
    for j, dc in enumerate(docs):
        td = t0 + .75 + j * .4; X = DX[j]
        c.add(f'<g class="{on(td, "opacity:0;transform:translate(120px,-40px) rotate(9deg)", .5, "opacity:1;transform:none")}{x}">')
        if dc == ASK: c.add(f'<rect x="{X}" y="142" width="160" height="216" rx="22" fill="#0F4F45" stroke="{ASK}" stroke-width="8" stroke-dasharray="20 15"/>', text('?', X + 80, 288, 118, 500, 'middle', 0, f'fill="{ASK}"'))
        else:
            c.add(rect(X, 142, 160, 216, 22), rect(X + 26, 178, 86, 18, 9, INK), rect(X + 26, 214, 108, 13, 6.5, '#C5D5D1'), rect(X + 26, 240, 90, 13, 6.5, '#C5D5D1'),
                  circ(X + 80, 306, 30, '#1E8E3E' if dc == OK else '#C5221F'), glyph(TICK if dc == OK else 'M0 -13V3M0 14V14.5', X + 80, 306, 1.05, w=8))
        c.add('</g>')
    # the verdict, then the analyst's click
    tv = t0 + 2.1; tc = t0 + 2.95
    press = c.anim([(0, 'opacity:0;transform:scale(.6)'), (tv, 'opacity:0;transform:scale(.6)'), (tv + .4, 'opacity:1;transform:scale(1)'), (tc, 'opacity:1;transform:scale(1)'), (tc + .12, 'opacity:1;transform:scale(.93)'), (tc + .32, 'opacity:1;transform:scale(1)'), (end, 'opacity:1;transform:scale(1)'), (end + .3, 'opacity:0;transform:scale(1)')], EASE, 'transform-box:fill-box;transform-origin:center')
    size = 92; bx, bw = 598, 548
    ring = c.anim([(0, 'opacity:0;transform:scale(1)'), (tc + .1, 'opacity:0;transform:scale(.95)'), (tc + .14, 'opacity:.8;transform:scale(1)'), (tc + .7, 'opacity:0;transform:scale(1.12)')], 'ease-out', 'transform-box:fill-box;transform-origin:center')
    c.add(f'<rect x="{bx}" y="496" width="{bw}" height="172" rx="86" fill="none" stroke="{col}" stroke-width="10" class="{ring} x"/>')
    c.add(f'<g class="{press}{x}">', rect(bx, 496, bw, 172, 86, col), text(word, bx + bw / 2, 616, size, 600, 'middle', .01, f'fill="{INK}"'), '</g>')
cur = []
for k in range(3):
    t0 = k * P
    cur += [(t0, 'transform:translate(1290px,800px)'), (t0 + 2.2, 'transform:translate(1290px,800px)'), (t0 + 2.9, 'transform:translate(1084px,628px)'), (t0 + 3.05, 'transform:translate(1084px,628px) scale(.86)'), (t0 + 3.25, 'transform:translate(1084px,628px)'), (t0 + 3.6, 'transform:translate(1084px,628px)'), (t0 + 4.1, 'transform:translate(1290px,800px)')]
c.add(f'<g class="{c.anim(cur, "ease-in-out")}" style="transform:translate(1084px,628px)"><path d="M0 0V96L24 75L40 112L62 102L46 67L78 64Z" fill="#fff" stroke="#0B2F2A" stroke-width="8" stroke-linejoin="round"/></g>')
c.save()
