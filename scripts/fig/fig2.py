# -*- coding: utf-8 -*-
"""图二·义理：760×420 SVG，所立之界。标目居中，所通之韵环列，朱色断语压底。
用法 python3 scripts/fig/fig2.py [n...]（缺省全渲）
"""
import math, os, sys
from xml.sax.saxutils import escape
from data import DATA

W, H = 760, 420
PAPER = '#F7F4EE'
INK = '#25211D'
ZHE = '#994433'
FADE = '#7C6D5C'
LINE = '#D9CFBF'
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'docs', 'assets', 'fig2')


def build(n):
    d = [x for x in DATA if x['no'] == n][0]
    cx, cy = 380, 196
    ring = []
    m = d['heads']
    if len(m) > 1:
        r = 132
        step = 2 * math.pi / max(1, len(m[:9]))
        for i, ch in enumerate(m[:9]):
            a = -math.pi / 2 + i * step
            x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 0.84
            ring.append('<text x="%.1f" y="%.1f" font-size="25" fill="%s" text-anchor="middle">%s</text>'
                        % (x, y, ZHE if ch == d['h0'] else FADE, escape(ch)))
    duan = d['duan']
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="%(W)d" height="%(H)d" viewBox="0 0 %(W)d %(H)d">
<rect width="%(W)d" height="%(H)d" fill="%(P)s"/>
<rect x="20" y="20" width="%(w2)d" height="%(h2)d" fill="none" stroke="%(L)s"/>
<circle cx="%(cx)d" cy="%(cy)d" r="86" fill="none" stroke="%(L)s" stroke-width="2"/>
<text x="%(cx)d" y="%(ty)d" font-size="104" fill="%(I)s" text-anchor="middle" font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif">%(name)s</text>
%(ring)s
<text x="%(cx)d" y="352" font-size="21" fill="%(Z)s" text-anchor="middle" font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif">%(duan)s</text>
<text x="%(cx)d" y="386" font-size="14" fill="%(F)s" text-anchor="middle" font-family="Noto Serif CJK SC, Noto Serif SC, Songti SC, serif">第 %(n)d 课　卷%(juan)s　　%(ji)s　润泽说 道可道之康熙字典</text>
</svg>''' % dict(W=W, H=H, P=PAPER, L=LINE, I=INK, Z=ZHE, F=FADE, name=escape(d['h0']),
                cx=cx, cy=cy, ty=cy + 36, ring='\n'.join(ring), duan=escape(duan),
                n=n, juan=d['juan'], ji=d['ji'].split('·')[0].strip(), w2=W - 40, h2=H - 40)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, '%03d.svg' % n), 'w', encoding='utf-8').write(svg)
    print('fig2', n, d['h0'])


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or [x['no'] for x in DATA]
    for n in ns:
        build(n)
