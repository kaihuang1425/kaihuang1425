"""Trial Match: a patient record is read, trials light up as fits or not, a research nurse checks each fit."""
from kit import *
c = Card('win-trialmatch', 'Trial Match: A patient record is scanned; 3 of 12 trials light up as fits, and a research nurse checks each one.', '#A8C7FA', 10)
c.defs.append('<linearGradient id="g" x1="0" x2="1"><stop stop-color="#4285F4"/><stop offset=".55" stop-color="#9B72CB"/><stop offset="1" stop-color="#D96570"/></linearGradient>'
              '<linearGradient id="v" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#9B72CB" stop-opacity="0"/><stop offset="1" stop-color="#9B72CB" stop-opacity=".35"/></linearGradient>'
              '<clipPath id="sheet"><rect x="70" y="92" width="380" height="566" rx="30"/></clipPath>')
# the record
c.add(rect(70, 92, 380, 566, 30), circ(162, 192, 56, '#D3E3FD'), '<path d="M162 156a23 23 0 1 1 0 46a23 23 0 0 1 0-46M122 231c4-20 20-28 40-28s36 8 40 28a56 56 0 0 1-80 0" fill="#062E6F"/>',
      rect(240, 160, 160, 24, 12, '#062E6F'), rect(240, 204, 104, 18, 9, '#A9B8D0'))
S0, S1 = .4, 3.4
for i, w in enumerate([300, 232, 280, 190, 300, 250]):
    y = 296 + i * 56; t = S0 + (y - 92) / 566 * (S1 - S0)
    c.add(rect(110, y, w, 22, 11, '#5B8DEF', f'class="{c.anim([(0, "fill:#D5DEEE"), (t, "fill:#D5DEEE"), (t + .25, "fill:#5B8DEF"), (9.5, "fill:#5B8DEF"), (9.8, "fill:#D5DEEE")])}"'))
sc = c.anim([(0, 'transform:translateY(-130px)'), (S0, 'transform:translateY(-20px)'), (S1, 'transform:translateY(570px)'), (S1 + .4, 'transform:translateY(720px)')])
c.add(f'<g clip-path="url(#sheet)" class="x"><g class="{sc}">', rect(70, -18, 380, 110, 0, 'url(#v)'), rect(70, 88, 380, 10, 0, 'url(#g)'), '</g></g>')
# the trials
X, Y, TW, TH, G = 510, 92, 196, 128, 18
FIT = [2, 3, 10]; when = [1.3, 2.0, 1.7, 2.9, 1.0, 3.3, 2.3, 1.5, 3.1, 2.6, 3.6, 2.1]
def spot(i): return X + (i % 3) * (TW + G), Y + (i // 3) * (TH + G)
nurse_at = {2: 5.0, 3: 6.3, 10: 7.6}
for i in range(12):
    x, y = spot(i); t = when[i]; ok = i in FIT
    end = 'opacity:1;transform:scale(1)' if ok else 'opacity:.34;transform:scale(.94)'
    c.add(f'<g class="{c.anim([(0, "opacity:1;transform:scale(1)"), (t, "opacity:1;transform:scale(1)"), (t + .16, "opacity:1;transform:scale(" + ("1.08" if ok else "1") + ")"), (t + .5, end), (9.4, end), (9.8, "opacity:1;transform:scale(1)")], EASE, "transform-box:fill-box;transform-origin:center")}" style="{end};transform-box:fill-box;transform-origin:center">',
          rect(x, y, TW, TH, 24), rect(x + 24, y + 32, 72, 20, 10, '#062E6F'), rect(x + 24, y + 70, 54, 14, 7, '#A9B8D0'), rect(x + 24, y + 94, 72, 14, 7, '#D5DEEE'),
          circ(x + 146, y + 64, 32, '#E8EDF5'),
          f'<g class="{c.pop(t, 9.4)}">', circ(x + 146, y + 64, 32, '#1E8E3E' if ok else '#8A94A6'), glyph(TICK if ok else CROSS, x + 146, y + 64, 1.15 if ok else 1, w=8), '</g></g>')
for i, t in nurse_at.items():      # the nurse's own mark: a ring round the whole trial
    x, y = spot(i)
    c.add(f'<rect x="{x - 3}" y="{y - 3}" width="{TW + 6}" height="{TH + 6}" rx="27" fill="none" stroke="url(#g)" stroke-width="11" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="0" class="{c.anim([(0, "stroke-dashoffset:1;opacity:0"), (t + .28, "stroke-dashoffset:1;opacity:0"), (t + .3, "stroke-dashoffset:1;opacity:1"), (t + .85, "stroke-dashoffset:0;opacity:1"), (9.4, "stroke-dashoffset:0;opacity:1"), (9.7, "stroke-dashoffset:0;opacity:0")])}"/>')
def T(p): return f'transform:translate({p[0]}px,{p[1]}px)'
stand = {i: (spot(i)[0] + 24, spot(i)[1] + TH - 6) for i in FIT}
st = [(0, T((1290, 560))), (4.2, T((1290, 560)))]
for i, t in nurse_at.items(): st += [(t, T(stand[i])), (t + .85, T(stand[i]))]
st += [(9.2, T(stand[10])), (9.7, T((1290, 700)))]
c.add(f'<g class="{c.anim(st, "cubic-bezier(.45,0,.2,1)")}" style="{T(stand[10])}">', circ(0, 0, 58, '#fff'), circ(0, 0, 50, '#062E6F'),
      '<path d="M-27 6C-30 -34 30 -34 27 6L30 22H-30Z" fill="#3B2416"/><circle cy="6" r="22" fill="#F0C3A0"/><path d="M-26 -8L-22 -36Q0 -44 22 -36L26 -8Q0 -18 -26 -8Z" fill="#fff"/><path d="M0 -36V-18M-9 -27H9" stroke="#D96570" stroke-width="7"/><path d="M-9 13Q0 21 9 13" stroke="#8A4B2E" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="-8" cy="4" r="3" fill="#3B2416"/><circle cx="8" cy="4" r="3" fill="#3B2416"/></g>')
c.save()
