"""Claude Aura: three of the app's own themes, each with one of its own pets. The new theme spreads out from the pet; the open tab moves on."""
import base64, io
from PIL import Image
from kit import *
c = Card('proj-aura', 'Claude Aura: A chat window cycles through three themes, each with a different desk pet and open tab.', '#277B50', 12)
P = 4
# background, sidebar, card, text, muted, accent: from themes/forest, midnight and ember
TH = [('moss', '#277B50', '#F3F6ED', '#E4EADB', '#FFFFFF', '#1C2A1E', '#B9C6B4', '#277B50'),
      ('nori', '#6840C5', '#191A2A', '#11121E', '#26283D', '#EEF0FB', '#565A78', '#BD96FF'),
      ('pip', '#B84F21', '#F8F1E8', '#EDE0D0', '#FFFFFF', '#2B2119', '#D3BEA9', '#B84F21')]
PET = (1010, 560)
for name, *_ in TH:
    im = Image.open(HERE / f'data/{name}.png').convert('RGBA'); im = im.crop(im.getbbox()); b = io.BytesIO(); im.save(b, 'WEBP', quality=82, method=6)
    w, h = im.size; k = 250 / h
    c.defs.append(f'<image id="{name}" width="{f(w * k)}" height="250" x="{f(-w * k / 2)}" y="-250" xlink:href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}"/>')
def scene(i):
    n, bg, win, side, card, ink, mute, acc = TH[i]
    o = [rect(0, 0, 1200, 750, 0, bg), rect(90, 70, 900, 610, 34, win)]
    o.append(f'<path d="M90 104a34 34 0 0 1 34 -34H290V680H124a34 34 0 0 1 -34 -34Z" fill="{side}"/>')
    o += [circ(132 + k * 32, 112, 10, mute) for k in range(3)]
    o += [rect(122, 176 + k * 58, [120, 96, 132, 84, 110][k], 20, 10, acc if k == i else mute) for k in range(5)]
    for k in range(3):       # real tabs
        on = k == i
        o.append(rect(322 + k * 206, 94, 190, 58, 18, card if on else 'none') + circ(354 + k * 206, 123, 11, acc if on else mute) + rect(378 + k * 206, 114, 96, 18, 9, ink if on else mute))
    o += [rect(560, 196, 390, 84, 28, acc), rect(594, 228, [270, 210, 300][i], 20, 10, win)]
    o += [rect(330, 322 + k * 46, w, 22, 11, ink if k == 0 else mute) for k, w in enumerate([[420, 520, 470, 250], [360, 500, 540, 310], [450, 400, 520, 200]][i])]
    o += [rect(322, 556, 628, 88, 30, card), rect(356, 590, 230, 20, 10, mute), circ(902, 600, 25, acc)]
    return ''.join(o)
c.defs += [f'<g id="s{i}">{scene(i)}</g>' for i in range(3)]
c.add('<use href="#s0"/>')
R = 1290
for k in range(1, 4):
    i = k % 3; t = k * P - (0 if k < 3 else .95)
    grow = c.anim([(0, 'transform:scale(0)'), (t, 'transform:scale(0)'), (t + .9, 'transform:scale(1)')] + ([] if k == 3 else [(c.loop - .01, 'transform:scale(1)'), (c.loop, 'transform:scale(0)')]), 'cubic-bezier(.5,0,.3,1)', f'transform-origin:{PET[0]}px {PET[1] - 90}px')
    c.defs.append(f'<clipPath id="k{k}"><circle cx="{PET[0]}" cy="{PET[1] - 90}" r="{R}" class="{grow}"/></clipPath>')
    c.add(f'<g clip-path="url(#k{k})" class="x"><use href="#s{i}"/></g>')
# pets hop in just before their theme spreads
for i, (n, *_) in enumerate(TH):
    x, y = PET[0], 712; a = i * P - .35; stay = P if i < 2 else 3.1
    def T(dy, sx=1, sy=1): return f'transform:translate({x}px,{y + dy}px) scale({sx},{sy});'
    idle = lambda t0: [(t0 + .6, T(0) + 'opacity:1'), (t0 + 1.5, T(0, 1.03, .96) + 'opacity:1'), (t0 + 1.9, T(-46, .97, 1.04) + 'opacity:1'), (t0 + 2.25, T(0, 1.05, .93) + 'opacity:1'), (t0 + 2.5, T(0) + 'opacity:1'), (t0 + stay - .3, T(0) + 'opacity:1'), (t0 + stay - .05, T(330) + 'opacity:0')]
    if i: st = [(0, T(330) + 'opacity:0'), (a, T(330) + 'opacity:0'), (a + .3, T(-34, .96, 1.06) + 'opacity:1'), (a + .48, T(0, 1.07, .9) + 'opacity:1')] + idle(a)
    else: st = [q for q in idle(a) if q[0] > 0] + [(0, T(0, 1.03, .97) + 'opacity:1'), (10.65, T(330) + 'opacity:0'), (10.95, T(-34, .96, 1.06) + 'opacity:1'), (11.13, T(0, 1.07, .9) + 'opacity:1'), (11.25, T(0) + 'opacity:1'), (c.loop, T(0, 1.03, .97) + 'opacity:1')]
    c.add(f'<g class="{c.anim(st, "ease-in-out")}{"" if i == 0 else " x"}" style="{T(0)}"><ellipse rx="92" ry="13" cy="-3" fill="#000" opacity=".22"/><use href="#{n}"/></g>')
c.save()
